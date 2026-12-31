"""Reproduce the two signs of a fixed real 124-qubit pair code."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
from refine import run, require

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--qubits',type=int,choices=[124],default=124)
    options=parser.parse_args()
    require(options.workers>=1,'worker count')
    vec=json.loads(Path(__file__).with_name('transfer124.json').read_bytes())['124']
    require(len(vec)==63,'pair count')
    with ProcessPoolExecutor(options.workers) as pool:
        for p,sign in [(19939013,1),(19939091,-1)]:
            result=run(vec,[(1,0)]*len(vec),p,pool.map)
            print(json.dumps(result),flush=True)
            require((result['lo_1e15']>0 if sign==1 else result['hi_1e15']<0),'unresolved sign')

if __name__=='__main__':
    main()
