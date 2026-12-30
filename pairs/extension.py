"""Direct coherent information of signed real pair states on 90 or 92 qubits.
Run from the repository root. See EXTENSION.md for the derivation.
"""
from pathlib import Path
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from refine import require, run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--qubits', type=int, choices=[90, 92])
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    require(args.workers >= 1, "worker count")
    data = json.loads(Path(__file__).with_name('extension.json').read_bytes())
    pool = ProcessPoolExecutor(args.workers) if args.workers > 1 else None
    try:
        for n, low, high in [(90, 19809466, 19809482), (92, 19809808, 19809824)]:
            if args.qubits is not None and n != args.qubits:
                continue
            u = data[str(n)]
            require(len(u) == n//2 + 1, "length")
            for p in [low, high]:
                result = run(u, [(1, 0)]*len(u), p, pool.map if pool else map)
                print(json.dumps(result), flush=True)
                require(result['lo_1e15'] > 0 if p == low else result['hi_1e15'] < 0,
                        "unexpected sign or unresolved interval")
    finally:
        if pool:
            pool.shutdown()


if __name__ == '__main__':
    main()
