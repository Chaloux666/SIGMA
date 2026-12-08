"""Equal seeded inputs and list outputs; no speed threshold in CI."""
import json, platform, statistics, time, tracemalloc
import numpy as np
from src.fractal_generator import generate_fractal, generate_fractal_fast

def main():
    rows=[]
    for n in (100,10000,100000):
        ref=generate_fractal(n,seed=42)
        alt=generate_fractal_fast(n,seed=42)
        np.testing.assert_allclose(alt,ref,rtol=0,atol=1e-8)
        runs={"reference":[],"vectorized":[]}
        funcs={"reference":generate_fractal,"vectorized":generate_fractal_fast}
        for repeat in range(5):
            for name in (("reference","vectorized") if repeat%2==0 else ("vectorized","reference")):
                start=time.perf_counter_ns()
                result=funcs[name](n,seed=42)
                elapsed=time.perf_counter_ns()-start
                runs[name].append(elapsed/1e6)
                del result
        med={k:statistics.median(v) for k,v in runs.items()}
        peaks={}
        for name,fn in funcs.items():
            tracemalloc.start()
            result=fn(n,seed=42)
            peaks[name]=tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
            del result
        rows.append({"steps":n,"samples_ms":runs,"median_ms":med,"speedup":med["reference"]/med["vectorized"],"tracemalloc_peak_bytes":peaks})
    out={"python":platform.python_version(),"numpy":np.__version__,"machine":platform.machine(),"scope":"same seeded list outputs; tracemalloc is not RSS","rows":rows}
    print(json.dumps(out,indent=2,allow_nan=False))
    with open("benchmark-evidence.json","w") as f:json.dump(out,f,indent=2,allow_nan=False)
if __name__=="__main__":main()
