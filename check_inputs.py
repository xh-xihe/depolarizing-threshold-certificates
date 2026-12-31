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
    ("22144847", "0.00887996462071", 262144,
     "44ffbd077c6af083be0ec1519c3f6535b7cc9ebaeb97be9e00eff4c1f8e620a8"),
    ("221448476", "0.00888044733469", 262144,
     "0b0050da73712054c886525d698d5effc1fedd91e438bf563a17819dbfa38a00"),
    ("221448477", "0.00888052778461", 262144,
     "523f449f1649dea91c229f5e98e934e2c50d13858abcbc21bed1684ae3c57f11"),
    ("221448479", "0.00888068868240", 262144,
     "26a64d0a9359cfa45d12d604ce8edd1addc1027e72c0a97b0521d6c8dbf506c6"),
    ("22144848", "0.00888076913027", 262144,
     "f3256e5b0ea7eea634f154298a40683bcd8bf2017d446c8bf8d5853f9ba7a113"),
    ("221448481", "0.00888084957745", 262144,
     "29c85b439e7866b1904c909a3cf998c7685599fb563167a42b8ab606190c97b1"),
    ("221448487", "0.00888133224610", 262144,
     "8b5ca3a28741002982a88dff38d0daced484c7dc30e340c88360cb86496ee091"),
    ("221448488", "0.00888141268848", 262144,
     "cd206f37e95cc5dd9c247dc2ef565dc902249e413da1d82eec17be98f78f1da5"),
    ("221448489", "0.00888149313016", 262144,
     "276757e32434dae6fe2269a96600b2c3f6e1a03d6a456ff11a166bdf3d5bed81"),
    ("221448494", "0.00888189532830", 262144,
     "f5777117ff34747ced11899ae449f2a3cbf99836034b33f16642d4774c7ee436"),
    ("221448497", "0.00888213663895", 262144,
     "73fc8c09758a4d68dbf46d547255af573e11ed478a35ee551818bd45414da3f2"),
    ("2214485", "0.00888237794341", 262144,
     "13b3bbf05813f84274de15f30cc7f48cb3ab8705173a2c141974e5b4fddffc6d"),
    ("221448498", "0.00888221707445", 262144,
     "49bb69e74dbf8dbf2c1e6db20a7bacd2c7bbc5a4b74824cca5c6d003b51a1544"),
    ("221448502", "0.00888253880963", 262144,
     "8832637b101608dad36585c843dd98d8f9d4c06a2ae27cd6717666d2c30c37ac"),
    ("221448503", "0.00888261924171", 262144,
     "8063431d2e5cce0b3216e3f94caa823743ea33f3fc6996c88e7a670592001b97"),
    ("221448500", "0.00888237794341", 262144,
     "bb415c8dbfbcbf3d3c10cb5745d1efa6eac98b94f7f892bce75c39df9fd253a1"),
    ("221448504", "0.00888269967310", 262144,
     "9afec91e7f5f61e4a55ad3e69bdec0b08f818e5ff092d9eba5ba5fd9850b9663"),
    ("221448502_buffered", "0.00888253880963", 262144,
     "45fb93725b49eef3282a2c21b4e296377100e180e0566174f154331202c880f3"),
    ("221448505", "0.00888278010380", 262144,
     "efbf6a42242d2fb530afe012bddeff29d7e1995d6e404577a5985cd8ec6ee9f8"),
    ("221448506", "0.00888286053382", 262144,
     "5860eef9f127d66c71c48af18b31f39b36746afa3cbd9dcd0fdfdc278661b16d"),
    ("221448504_buffered", "0.00888269967310", 262144,
     "46ab76b911e6221d3660e6f33f93d351d3d115d3c12c64efc573144630acbb33"),
    ("221448508", "0.00888302139180", 262144,
     "7bfb566ae55bc10dbd31bb1ed4075eb9de8fbff50b5313a54c5fa4768aff9104"),
    ("221448507", "0.00888294096316", 262144,
     "d9ffe1428fd14d54cf30c6d1b2e71f0126ff9e4e21a6fa2e61959cc1673aa1bd"),
    ("2214485107", "0.00888323854572", 262144,
     "94b5a66803e9a59ac5ae4b58e5b1cd15cf55dd02fb0ac72a361075dade0a97c0"),
    ("2214485079", "0.00888301334897", 262144,
     "ccfe195a81e63a12bdf58c1122ea4f24282d887a656073cac332fd3a59b09025"),
    ("2214485117", "0.00888331897183", 262144,
     "c6234a5695a78e0c8326ffdecee750d6e6c938822b3878ccb722861d05f8abc5"),
    ("2214485085", "0.00888306160587", 262144,
     "776f08eb148920d9497a65ea629ffadfc654b32007a2f7069881d52111ed34d5"),
    ("2214485123", "0.00888336722717", 262144,
     "6140daa66cd3f5335665fa746cbfc08cbbae3a6fecfae8107c0f269798c8aa12"),
    ("2214485086", "0.00888306964866", 262144,
     "49636c5975aea83c6133cdd3d0a73163181f0b891df7622fa5072246d21079e9"),
    ("2214485125", "0.00888338331222", 262144,
     "0a4647d11f69569eb04618840948cc483a02b9b424cc557e94864e94fe7dde74"),
    ("2214485090", "0.00888310181976", 262144,
     "8ed292bc0a549a9a4fed17dd6fa923e80e7496cb80e856126a9d5f48b5ec801b"),
    ("2214485128", "0.00888340743976", 262144,
     "5ccf0cc375457b3c60df1ed127af939ddbe58abcacdeacc0a1d7116fc726cb82"),
    ("2214485092", "0.00888311790527", 262144,
     "7ec8c76b2abe706e7262717b10c028e71a4c90ab63ac7f1dedb57c6701f54e55"),
    ("2214485136", "0.00888347177955", 262144,
     "25d09a14cbb76b5216a2c90bf3f815cb4ecbd13d7b2b551523f52995b14a6d2c"),
    ("2214485099", "0.00888317420434", 262144,
     "359de0b4f91611b2f6b138fd5eac7352299db97635a8d03d23997fa58efca923"),
    ("2214485142", "0.00888352003410", 262144,
     "94e6041d831c04ba15497ef1e0ab29acbf2d5641473311728c4cdae95b05df56"),
    ("2214485104", "0.00888321441776", 262144,
     "5b95001ab59c72943692213b276bffe74d31c21cade0f22289e964e0a2def8ac"),
    ("2214485146", "0.00888355220367", 262144,
     "823572d31c7cb393303870ac9529d5eb4c42166f12372009d03bdfe285370745"),
    ("2214485116", "0.00888331092925", 262144,
     "1b31343122be8746eafe430df4cc96157eff9c5f25545c9035afbebed2c599e9"),
    ("2214485155", "0.00888362458479", 262144,
     "8d913e2e8464092b22ef5a17767e57b0e9dc527920e7a900cc2ad540a6dee605"),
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
    require(cfg["p"] == cfg["p_boost"] == "." + label.removesuffix("_buffered"), "noise mismatch")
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
