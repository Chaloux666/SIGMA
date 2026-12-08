"""Cross-platform replay with independent integer lattice oracle and raw timings."""
import json,platform,statistics,time,hashlib,os
import numpy as np
from src.adaptive import walk
def main():
    rows=[]
    for n in (10000,100000,1000000):
      for seed in (42,666111,20261208):
        directions=np.random.default_rng(seed).integers(0,3,size=n)
        x2=np.r_[0,np.cumsum(np.where(directions==0,2,1),dtype=np.int64)]
        yi=np.r_[0,np.cumsum(np.where(directions==1,1,np.where(directions==2,-1,0)),dtype=np.int64)]
        identity=hashlib.sha256(np.asarray(directions,dtype=np.uint8).tobytes()).hexdigest()
        def baseline():
            a=np.random.default_rng(seed).choice([0,np.pi/3,-np.pi/3],size=n)
            return np.r_[0.,np.cumsum(np.cos(a))],np.r_[0.,np.cumsum(np.sin(a))]
        fs={"numpy":baseline,"segmented":lambda:walk(n,seed=seed,max_block=4096)[:2],"adaptive":lambda:walk(n,seed=seed,max_block=n)[:2]}
        samples={k:[] for k in fs}
        for rep in range(7):
            for k in list(fs)[rep%3:]+list(fs)[:rep%3]:
                t=time.perf_counter_ns();x,y=fs[k]();samples[k].append((time.perf_counter_ns()-t)/1e6)
                np.testing.assert_allclose(2*x,x2,rtol=0,atol=1e-9)
                np.testing.assert_allclose(y,yi*np.sqrt(3)/2,rtol=0,atol=1e-8)
        rows.append({"steps":n,"seed":seed,"direction_sha256":identity,"samples_ms":samples,"median_ms":{k:statistics.median(v) for k,v in samples.items()}})
    result={"platform":platform.platform(),"machine":platform.machine(),"processor":platform.processor(),"python":platform.python_version(),"numpy":np.__version__,"commit":os.environ.get("GITHUB_SHA"),"rows":rows}
    with open("cross-platform.json","w") as f:json.dump(result,f,indent=2,allow_nan=False)
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
