"""Quick input and angle checks only. Run each verify_release.py for full verification."""
from pathlib import Path
import hashlib
import importlib.util
import json
from fractions import Fraction

ROOT = Path(__file__).resolve().parent
POINTS = [
    ("221448372051", "0.0088720808963", 131072,
     "e2fbb3c5b0ee51f2b7b45ebbe05872b922822e07b279568ae49cf7014a3be46c"),
    ("2214483881", "0.00887337310112", 262144,
     "e362254e5efcaf077d14440a394ab82dafccc5f7c75eb477dc0cb95597fe63e0"),
]

def require(value, message):
    if not value:
        raise RuntimeError(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(label, exponent, cells, manifest_digest):
    folder = ROOT / ("certificate_" + label)
    manifest = folder / "pins.json"
    require(digest(manifest) == manifest_digest, "unexpected input manifest")
    pins = json.loads(manifest.read_bytes())
    for key, expected in pins.items():
        require(digest(folder / key) == expected, "file changed " + key)
    cfg = json.loads((folder / "choice.json").read_bytes())
    require(cfg["p"] == cfg["p_boost"] == "." + label, "noise mismatch")
    require(cfg["s"] == exponent and cfg["nsteps"] == cells, "grid or exponent mismatch")
    spec = importlib.util.spec_from_file_location("angle_" + label, folder / "angle.py")
    angle = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(angle)
    rec = angle.report(cfg["p"], cfg["s"], cfg["p_boost"])
    require(rec["angle_pass"] and Fraction(rec["angle_margin_lower"]) > 0, "angle inequality")
    print("q = 0" + cfg["p"], "verified lower angle slack", rec["angle_margin_lower"])

if __name__ == "__main__":
    for point in POINTS:
        check(*point)
    print("Input and angle checks passed. Run both full verifiers to check the harmonic margins.")
