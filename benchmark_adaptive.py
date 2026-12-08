"""Same seed, array outputs, same NumPy backend; no claims about other libraries."""
import json,time,statistics,tracemalloc,platform
import numpy as np
from src.adaptive import walk
def baseline(n):
    a=np.random.default_rng(42).choice([0,np.pi/3,-np.pi/3],size=n)
    return np.r_[0.,np.cumsum(np.cos(a))],np.r_[0.,np.cumsum(np.sin(a))]
def run():
    rows=[]
    for n in (10000,100000,1000000):
        ref=baseline(n)
        funcs={"numpy_full":lambda:baseline(n),"segmented":lambda:walk(n,seed=42,max_block=4096)[:2],"adaptive":lambda:walk(n,seed=42,max_block=n)[:2]}
        for name,fn in funcs.items():
            np.testing.assert_allclose(fn(),ref,rtol=0,atol=1e-8)
            times=[]
            for _ in range(7):
                start=time.perf_counter_ns(); out=fn(); times.append((time.perf_counter_ns()-start)/1e6);del out
            tracemalloc.start();out=fn();peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop();del out
            rows.append({"n":n,"engine":name,"median_ms":statistics.median(times),"samples_ms":times,"peak_traced_bytes":peak})
    result={"numpy":np.__version__,"python":platform.python_version(),"rows":rows}
    print(json.dumps(result,indent=2))
    with open("adaptive-evidence.json","w") as f:json.dump(result,f,indent=2)
if __name__=="__main__":run()
