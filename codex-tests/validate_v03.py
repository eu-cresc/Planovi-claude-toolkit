"""Validate v0.3 project configuration and safe synthetic helpers (Python 3.11+)."""
import importlib.util, json, math, re, sys, tempfile, tomllib, zipfile
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/".agents"/"skills"
EXPECTED=['formatiranje-studije', 'graphify', 'hc-plan-creator', 'hc-scenario-analysis', 'pgh-power-bi', 'pgh-protokol', 'pgh-scenarijski-dashboard', 'project-graph', 'revizija-dokumenata']
ROLES=['pgh-financijski', 'pgh-kontrolor', 'pgh-pisac', 'pgh-podaci', 'pgh-pravnik', 'pgh-prostorni', 'pgh-tehnicki']
def req(ok,msg):
    if not ok: raise AssertionError(msg)
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
def main():
    req((ROOT/"AGENTS.md").is_file(),"AGENTS.md missing")
    for n in EXPECTED:
        p=SKILLS/n/"SKILL.md";req(p.is_file(),str(p));t=p.read_text(encoding="utf-8")
        req(t.startswith("---\n") and re.search(r"(?m)^name: "+re.escape(n)+r"$",t),"invalid skill name "+n)
        req(re.search(r"(?m)^description:\s+\S",t),"description missing "+n)
        req((p.parent/"references"/"SOURCE.md").is_file(),"source notice missing")
        for link in re.findall(r"\]\(([^)]+)\)",t.split("---",2)[2]):
            if "://" not in link and not link.startswith("#"):req((p.parent/link.split("#")[0]).is_file(),n+" missing link "+link)
        req((p.parent/"agents"/"openai.yaml").is_file(),"skill metadata missing")
    for n in ROLES:
        p=ROOT/".codex"/"agents"/(n+".toml")
        with p.open("rb") as f:a=tomllib.load(f)
        req(a.get("name")==n and all(isinstance(a.get(k),str) and a[k] for k in ("description","developer_instructions")),"invalid agent "+n)
        req(set(a)=={"name","description","developer_instructions"},"unexpected agent capabilities "+n)
    print(f"PASS: {len(EXPECTED)} skill directories, {len(ROLES)} agent TOML files and active relative links.")
    if "hc-scenario-analysis" in EXPECTED:
        m=load("v03_lcoh",SKILLS/"hc-scenario-analysis"/"scripts"/"lcoh_model.py")
        req(math.isclose(m.annuity(0,20),0.05),"zero-rate annuity")
        req(math.isclose(m.annuity(.05,20),.0802425871906913),"CRF reference")
        tech=m.Technology("Synthetic heat",10,0,1000,2,fuel_eur_mwh_fuel=30,efficiency=1,availability=1)
        ldc=m.make_ldc(annual_mwh=10000,peak_mw=5,n=876)
        energy=sum(ldc)*8760/len(ldc)
        req(math.isclose(energy,10000,rel_tol=1e-6),"load duration energy")
        dispatch=m.dispatch_ldc([tech],ldc)
        metrics=m.system_metrics([tech],dispatch,.05,.1)
        req(abs(metrics["unserved_mwh"])<1e-6,"synthetic adequacy")
        req(math.isclose(metrics["delivered_mwh"],9000,rel_tol=1e-6),"synthetic losses")
        req(math.isclose(metrics["system_lcoh_eur_mwh"],(1000+32*10000)/9000,rel_tol=1e-6),"synthetic LCOH")
        print("PASS: synthetic CRF, annual energy, dispatch, losses and LCOH (not real city validation).")
        g=load("v03_graph",SKILLS/"graphify"/"scripts"/"evidence_graph.py")
        with tempfile.TemporaryDirectory() as td:
            a=Path(td)/"input.json";b=Path(td)/"graph.json"
            data={"nodes":[{"id":"a","label":"Test measure","source":"synthetic.md","location":"1"},{"id":"b","label":"Test assumption","source":"synthetic.md","location":"2"}],"edges":[{"from":"a","to":"b","relation":"uses","source":"synthetic.md","location":"1","status":"inferred"}]}
            a.write_text(json.dumps(data),encoding="utf-8")
            req(g.build(a,b)["nodes"]==2,"graph build")
            q=g.query(b,"Test measure")
            req(q["matches"][0]["id"]=="a" and q["related"][0]["id"]=="b" and q["edges"][0]["status"]=="inferred","graph query")
            original=b.read_bytes()
            try:g.build(a,b);raise AssertionError("overwrite allowed")
            except FileExistsError:pass
            req(b.read_bytes()==original,"graph overwritten")
            bad=json.loads(json.dumps(data));bad["edges"][0]["to"]="missing"
            try:g.validate(bad);raise AssertionError("missing endpoint accepted")
            except ValueError:pass
            bad=json.loads(json.dumps(data));bad["nodes"].append(bad["nodes"][0])
            try:g.validate(bad);raise AssertionError("duplicate node accepted")
            except ValueError:pass
            print("PASS: portable graph build/query, inferred label, duplicate/missing-endpoint guards, no overwrite.")
        template=SKILLS/"formatiranje-studije"/"assets"/"Studija_predlozak.docx"
        with zipfile.ZipFile(template) as z:req(z.testzip() is None and "word/document.xml" in z.namelist(),"DOCX template corrupted")
        print("PASS: upstream Word template ZIP integrity; Word layout/field refresh NOT tested.")
    else:
        print("SKIP: Windows Excel COM, city engine, Power BI, GIS and browser parity. Requires local Windows and the approved demo/test inputs.")
    print("PASS: structural/synthetic checks only. Native agent model execution and real city data are not certified.")
if __name__=="__main__":main()
