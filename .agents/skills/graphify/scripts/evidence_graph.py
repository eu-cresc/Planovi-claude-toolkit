"""Offline evidence index for curated nodes/edges. Not the Graphify CLI."""
import argparse, json, hashlib, re
from collections import deque
from pathlib import Path
FORMAT="tala-evidence-graph-v1"
def required_text(d,k):
    v=d.get(k)
    if not isinstance(v,str) or not v.strip(): raise ValueError(f"nonempty string required: {k}")
    return v
def validate(data):
    if not isinstance(data,dict): raise ValueError("input must be JSON object")
    if not isinstance(data.get("nodes"),list) or not isinstance(data.get("edges"),list): raise ValueError("nodes and edges must be arrays")
    if not data["nodes"]: raise ValueError("empty graph; refusing replacement")
    seen=set()
    for n in data["nodes"]:
        if not isinstance(n,dict): raise ValueError("node must be object")
        nid=required_text(n,"id")
        for k in ("label","source","location"): required_text(n,k)
        if nid in seen: raise ValueError(f"duplicate node {nid}")
        seen.add(nid)
    es=set()
    for e in data["edges"]:
        if not isinstance(e,dict): raise ValueError("edge must be object")
        for k in ("from","to","relation","source","location"): required_text(e,k)
        if e["from"] not in seen or e["to"] not in seen: raise ValueError("edge endpoint missing")
        if e.get("status") not in ("extracted","inferred"): raise ValueError("status extracted or inferred required")
        key=(e["from"],e["to"],e["relation"],e["source"],e["location"])
        if key in es: raise ValueError("duplicate edge")
        es.add(key)
    return data
def build(src,dst):
    raw=Path(src).read_bytes()
    d=validate(json.loads(raw))
    out={"format":FORMAT,"input_sha256":hashlib.sha256(raw).hexdigest(),"nodes":d["nodes"],"edges":d["edges"]}
    # Never overwrite: an existing graph needs a separate reviewed update.
    with Path(dst).open("x", encoding="utf-8") as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write("\n")
    return {"nodes":len(out["nodes"]),"edges":len(out["edges"]),"output":str(dst)}
def query(path,term,depth=1):
    d=json.loads(Path(path).read_text(encoding="utf-8"))
    if d.get("format")!=FORMAT:raise ValueError("not a TALA evidence index; use Graphify CLI for its graphs")
    validate(d)
    terms=term.casefold().split()
    if not terms:raise ValueError("nonempty query required")
    if not 0<=depth<=3:raise ValueError("depth must be 0..3")
    ns={n["id"]:n for n in d["nodes"]}
    q=deque((n["id"],0) for n in ns.values() if all(t in (" ".join(n[k] for k in ("id","label","source","location")).casefold()) for t in terms))
    hops={i:0 for i,_ in q}
    while q:
        i,h=q.popleft()
        if h>=depth:continue
        for e in d["edges"]:
            other=e["to"] if e["from"]==i else e["from"] if e["to"]==i else None
            if other and other not in hops: hops[other]=h+1;q.append((other,h+1))
    return {"matches":[ns[i] for i,h in hops.items() if h==0],"related":[ns[i] for i,h in hops.items() if h>0],"edges":[e for e in d["edges"] if e["from"] in hops and e["to"] in hops],"notice":"Index only. Open the cited original source to verify. No match is not proof of absence."}
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    b=s.add_parser("build");b.add_argument("input");b.add_argument("output")
    q=s.add_parser("query");q.add_argument("graph");q.add_argument("term");q.add_argument("--depth",type=int,default=1)
    a=p.parse_args()
    try:
        o=build(a.input,a.output) if a.cmd=="build" else query(a.graph,a.term,a.depth)
    except (ValueError,OSError) as exc:p.error(str(exc))
    print(json.dumps(o,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
