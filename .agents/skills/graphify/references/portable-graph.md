# Portable evidence graph — offline fallback
This optional index is not the graphifyy package or its graph format. Extract entities and relationships only from authorized source files; manually verify references before adding. No content is sent remotely. The script does not read the cited documents; it checks structure, indexes the provided evidence and supports case-insensitive literal search plus 0–3 relationship hops.
Example synthetic input (not city data):
```json
{"nodes":[{"id":"a","label":"Example measure","source":"demo.md","location":"section 1"},{"id":"b","label":"Example assumption","source":"demo.md","location":"section 2"}],"edges":[{"from":"a","to":"b","relation":"uses assumption","source":"demo.md","location":"section 1","status":"extracted"}]}
```
Save the reviewed JSON to a private, authorized directory. From the skill directory:
```bash
python scripts/evidence_graph.py build reviewed.json graph-v1.json
python scripts/evidence_graph.py query graph-v1.json "Example measure" --depth 1
```
Keys: node id, label, source and location; edge from/to, relation, source, location, status extracted or inferred. An inferred edge needs an explicit basis and must never be treated as verified fact. Refuses duplicates and missing endpoints, and refuses to overwrite an existing output. Keep graph and manifest private; create a new filename on refresh and validate before replacing a previous graph. Search results are pointers, not factual citations.
