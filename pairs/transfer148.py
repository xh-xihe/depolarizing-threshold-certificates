"""Reproduce the two signs of a fixed real 148-qubit pair code."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
from refine import run, require

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--qubits',type=int,choices=[148],default=148)
    options=parser.parse_args()
    require(options.workers>=1,'worker count')
    vec=json.loads(Path(__file__).with_name('transfer148.json').read_bytes())['148']
    require(len(vec)==75,'pair count')
    with ProcessPoolExecutor(options.workers) as pool:
        for p,sign in [(19988825,1),(19989035,-1)]:
            result=run(vec,[(1,0)]*len(vec),p,pool.map)
            print(json.dumps(result),flush=True)
            require((result['lo_1e15']>0 if sign==1 else result['hi_1e15']<0),'unresolved sign')

if __name__=='__main__':
    main()
