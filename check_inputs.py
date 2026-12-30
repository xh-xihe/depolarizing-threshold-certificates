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
    ("2214484", "0.00887433112973", 262144,
     "13d9cacf97a07535efece54ab7f5d1360e0c4c9901dcf2cf93f136b7b887fc07"),
    ("221448405", "0.00887473363368", 262144,
     "22a2b45914d7b7fb1b0e9f8b40e68876e16ffbcfb126aca7a010e8aee97b1667"),
    ("22144845", "0.00887835539554", 262144,
     "89a2804c41681443393147c37125b157a1c839b9288dbea731a598959c6cbf99"),
    ("221448465", "0.00887956234018", 262144,
     "6419867d4c094cdccdcd80383ce44f5836069085afd3a87e8bce5cf8b15a87eb"),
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
    print("Input and angle checks passed. Run each full verifier to check its harmonic margin.")
