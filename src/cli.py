import argparse,json
from .adaptive import _endpoint
def main():
    p=argparse.ArgumentParser(description="SIGMA bounded seeded walk")
    p.add_argument("--steps",type=int,default=100)
    p.add_argument("--seed",type=int,required=True)
    p.add_argument("--budget",type=int,default=64*1024*1024)
    a=p.parse_args()
    endpoint, receipt = _endpoint(a.steps, seed=a.seed, budget_bytes=a.budget)
    print(json.dumps({"plan":receipt,"endpoint":endpoint},allow_nan=False))
