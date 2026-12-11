"""Bounded array-output random walk; explicit budget for array payloads, not RSS."""
import operator
import numpy as np

def _integer(x):
    if isinstance(x,(bool,np.bool_)): raise TypeError("integer required")
    return operator.index(x)

def plan(iterations, budget_bytes, *, max_block=65536):
    n,b,m=map(_integer,(iterations,budget_bytes,max_block))
    if not 0<=n<=1_000_000 or b<0 or m<1: raise ValueError("invalid resource envelope")
    output=16*(n+1)
    # choice population: 24 bytes; angles and one trig array: 16 bytes/step.
    # Conservative allowance for NumPy temporary payloads: 64 bytes/step + 4096.
    fixed=output+4096
    if b<fixed or (n and b<fixed+64): raise MemoryError("array payload budget insufficient")
    block=min(n,m,(b-fixed)//64)
    return {"iterations":n,"block":block,"estimated_payload_bytes":fixed+64*block,
            "output_bytes":output,"mode":"empty" if n==0 else "full" if block==n else "segmented"}

def _cumulative_block(angles, trig, target, carry):
    trig(angles, out=target)
    target[0] += carry
    np.cumsum(target, out=target)


def walk(iterations, *, seed, budget_bytes=64*1024*1024, max_block=65536):
    if seed is None: raise ValueError("explicit seed required")
    p=plan(iterations,budget_bytes,max_block=max_block)
    n=p["iterations"]; block=p["block"]
    rng=np.random.default_rng(seed)
    x=np.empty(n+1);y=np.empty(n+1);x[0]=y[0]=0
    for start in range(0,n,block or 1):
        end=min(start+block,n)
        angles=rng.choice([0,np.pi/3,-np.pi/3],size=end-start)
        for out,trig in ((x,np.cos),(y,np.sin)):
            target=out[start+1:end+1]
            _cumulative_block(angles, trig, target, out[start])
    return x,y,p


def _endpoint(iterations, *, seed, budget_bytes):
    """Compute the CLI endpoint with the same plan and additions as walk."""
    receipt = plan(iterations, budget_bytes)
    count = receipt["iterations"]
    block = receipt["block"]
    rng = np.random.default_rng(seed)
    x = y = 0.0
    if count:
        buffer = np.empty(block)
        for start in range(0, count, block):
            length = min(block, count - start)
            angles = rng.choice([0, np.pi / 3, -np.pi / 3], size=length)
            target = buffer[:length]
            _cumulative_block(angles, np.cos, target, x)
            x = target[-1]
            _cumulative_block(angles, np.sin, target, y)
            y = target[-1]
    return [float(x), float(y)], receipt
