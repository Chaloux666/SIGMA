"""Targeted mutation campaign, not exhaustive mutation testing."""
import pathlib,tempfile,shutil,subprocess,sys,json,os
root=pathlib.Path(__file__).resolve().parent
original=(root/"src/adaptive.py").read_text()
mutants={
 "budget_off_by_one":("b<fixed+64","b<fixed+63"),
 "drop_carry":("target[0]+=out[start]","target[0]+=0"),
 "accept_boolean":("if isinstance(x,(bool,np.bool_)):","if False:"),
 "allow_missing_seed":("if seed is None:","if False:"),
}
def run():
    rows=[]
    for name,(before,after) in mutants.items():
        if original.count(before)!=1:raise RuntimeError("mutation target drift: "+name)
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d);shutil.copytree(root/"src",p/"src")
            shutil.copy2(root/"test_adaptive.py",p/"test_adaptive.py")
            (p/"src/adaptive.py").write_text(original.replace(before,after))
            env=dict(os.environ);env.pop("PYTHONPATH",None)
            result=subprocess.run([sys.executable,"-m","unittest","test_adaptive"],cwd=p,env=env,capture_output=True,text=True,timeout=60)
            # Require actual unittest failure, not interpreter/collection errors.
            killed=result.returncode==1 and "FAILED (" in result.stderr and "Ran 4 tests" in result.stderr
            rows.append({"mutant":name,"killed":killed})
    print(json.dumps(rows,indent=2))
    pathlib.Path("mutation-evidence.json").write_text(json.dumps(rows,indent=2))
    if not all(x["killed"] for x in rows):raise SystemExit(1)
if __name__=="__main__":run()
