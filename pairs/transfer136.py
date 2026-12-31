"""Reproduce the two signs of a fixed real 136-qubit pair code."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
from refine import run, require

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--qubits',type=int,choices=[136],default=136)
    options=parser.parse_args()
    require(options.workers>=1,'worker count')
    vec=json.loads(Path(__file__).with_name('transfer136.json').read_bytes())['136']
    require(len(vec)==69,'pair count')
    with ProcessPoolExecutor(options.workers) as pool:
        for p,sign in [(19965518,1),(19966056,-1)]:
            result=run(vec,[(1,0)]*len(vec),p,pool.map)
            print(json.dumps(result),flush=True)
            require((result['lo_1e15']>0 if sign==1 else result['hi_1e15']<0),'unresolved sign')

if __name__=='__main__':
    main()
