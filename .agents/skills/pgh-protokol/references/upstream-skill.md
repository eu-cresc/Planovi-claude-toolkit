---
name: pgh-protokol
description: Shared exchange protocol for the agent chain developing a heating and cooling plan (PGH) — working directory structure, working artefact schema, assumptions register, data-quality labels, approval gates, rules for writing to the Master Sheet and SharePoint, and Croatian formatting conventions. Loaded into every PGH agent. Used when developing a heating and cooling plan within the agent chain.
---

# PGH exchange protocol

This protocol is shared by all agents in the PGH development chain. It does not describe *what* each agent analyses — that is defined for each agent — but **how results are passed onward**.

**Reason for the protocol:** subagents do not share context. Each begins with an empty context and returns only a summary to the main session. If the next agent worked on the basis of a retold summary, the figures would silently mutate. Therefore, **the only exchange channel is a file on disk**, using the schema prescribed here.

---

## 1. Working directory

```
gradovi/<grad>/
├── ulazi/                    # upitnici i sirovi ulazi grada (read-only za sve agente)
├── master-sheet/             # snapshot Master Sheeta + zapis verzije
├── radni/                    # artefakti agenata (jedini kanal razmjene)
│   ├── podaci/
│   ├── tehnicki/
│   ├── financijski/
│   ├── pravni/
│   └── prostorni/
├── gis/                      # ulazni/ (izvoz iz gradskog GIS-a) i izlazni/ (novi slojevi, karte)
├── plan/                     # radna verzija .docx
├── revizija/                 # nalazi kontrolora, registri brojki
└── ODLUKE.md                 # dnevnik kapija i odluka korisnika
```

> **The existing directory structure takes precedence** (rule OP-01, §8): the `gradovi/<grad>/` schema applies only when the project does not have a directory structure of its own.
> If it does, the main session specifies the mapping (plan, Master, inputs, GIS, directory for findings) in the instructions to the agent, and the agent works exclusively within that structure; new directories according to this schema are not created. The paths used in the rest of the protocol (`radni/…`, `master-sheet/…`, `ODLUKE.md`) are then read through that mapping.

The final Plan and Master Sheet reside at a **shared SharePoint location (Project ESCALATE)**. The local directory is a workspace, never the canonical source.

### Master Sheet snapshot
The Master Sheet is retrieved from SharePoint **once per cycle** and saved as
`master-sheet/MS_<grad>_<YYYY-MM-DD>_v<n>.xlsx`, alongside `master-sheet/VERZIJA.md`
(the retrieval date, the source file name, and the person who last modified it).
All analysts work using **the same snapshot**. Nobody modifies it.
If the snapshot is missing — stop; this is not an opportunity to make assumptions.

---

## 2. Working artefact schema

Each agent writes to `radni/<agent>/<poglavlje>.md` using this schema. No exceptions.

```markdown
# <naziv poglavlja iz predloška>
AGENT:     pgh-tehnicki
GRAD:      <grad>
SNAPSHOT:  MS_<grad>_2026-08-25_v14.xlsx
STATUS:    nacrt | za kapiju | odobreno
DATUM:     2026-08-25

## TEKST
<gotov hrvatski tekst za plan — proza koju pisac preuzima gotovo doslovno>

## TABLICE
### T1 — <naziv>
| ... |
Izvor: <MS!List!raspon ili vanjski izvor s godinom>   Kvaliteta: [M] / [P] / [O]

## PRETPOSTAVKE
| ID | Veličina | Vrijednost | Jedinica | Izvor / metoda | Osjetljivost |
|----|----------|-----------|----------|----------------|--------------|
| P-TEH-07 | ... | ... | ... | ... | ±x % → učinak |

## IZVORI
- <naziv, izdavač, godina, poveznica ili MS referenca>

## OTVORENE STAVKE
- <što nedostaje> | tražiti od: <grad / HEP / HERA> | polje u upitniku: <točan naziv>

## PREDAJA
- <agentu> potrebno: <što točno i gdje se nalazi>
```

The original schema labels and placeholders are retained above. Its sections respectively contain the text for the plan (`TEKST`), tables (`TABLICE`), assumptions (`PRETPOSTAVKE`), sources (`IZVORI`), open issues (`OTVORENE STAVKE`) and handover (`PREDAJA`).

### Inviolable rules of the schema
- **No figure without provenance.** Every figure in `TEKST` and `TABLICE` must be traceable to a Master Sheet cell (`MS!List!ćelija`), the assumption ID (`P-XXX-nn`), or a cited external source and year. A figure without such provenance is an *orphan number*, and the writer refuses to incorporate it.
- **An assumption ID is permanent.** Once assigned, an ID is not changed or reused. Prefixes: `P-POD-` (data), `P-TEH-` (technical), `P-FIN-` (financial), `P-PRA-` (legal), `P-PRO-` (spatial).
- **Quality label for each table and each figure that is not measured:** `[M]` measured data · `[P]` modelled estimate (with reference to the method) `[O]` open issue (missing, not filled in). A modelled value displayed without a label is an error, not a stylistic omission.
- **An open issue is never filled with a persuasive-looking value.** Either it is labelled `[P]` with the compensation method, or it remains `[O]`.
- **Never overwrite another agent's artefact.** If a change to another agent's chapter is required, record it in your own artefact under `PREDAJA` and name the agent.

---

## 3. Approval gates

The chain stops at three points. An agent reaching a gate **does not proceed further**, but returns a summary to the main session and stops. The main session records the user's decision in `ODLUKE.md`.

| Gate | When | Who has worked up to that point | What is approved |
|---|---|---|---|
| **K1 — Inputs** | before modelling | pgh-podaci | data inventory, list of gaps, proposed compensation methods, request to the city |
| **K2 — Scenarios** | before writing | pgh-tehnicki, pgh-prostorni, pgh-financijski, pgh-pravnik | selection of scenario, source mix, implementation schedule, network coverage and routing, legal feasibility |
| **K3 — Delivery** | before sending to the city | pgh-pisac, pgh-kontrolor | auditor's findings with no blocking issues |

---

## 4. Writing to the Master Sheet and SharePoint

The Master Sheet is **the only source of numerical truth**, so the order of corrections is strict:
**first the Master Sheet, then the plan.** Never the reverse; never only one of them.

However, no agent modifies the Master Sheet on its own authority:

1. The agent identifying the need for a change **does not write** it, but proposes it in its own artefact under `PREDAJA` and in the consolidated file `radni/podaci/master-sheet-prijedlozi.md` (one line: sheet · cell · old value · new value · source · reason).
2. The main session checks proposals and summarises them for the user — **briefly: what changes, why, and what consequently changes in the plan.**
3. Only after explicit user approval does **`pgh-podaci` exclusively** carry out the write.
4. Every write gets a record in the separate sheet `LOG_IZMJENA`:
   `datum · agent · list · ćelija · stara → nova · izvor · odobrio`.
   The sheet is created if it does not exist. Records are appended, never overwritten.
5. A substantial change in the plan (.docx) is marked with a **Word comment** at the location of the change (author: agent name), not by an untracked text edit.

**Nothing is written to SharePoint without approval.** Retrieval (reading) is unrestricted.

---

## 5. Croatian conventions

- Numbers: `1 586 278,85` — space for thousands, comma for decimals. Never a point as the thousands separator.
- Units always accompany figures; use MWh or GWh consistently for energy throughout the plan, MW for power.
- Distinguish and always identify: **delivered** vs **generated** heat; **primary** vs **final** energy; **thermal MW** vs **electrical MW**.
- The working language for all artefacts and the plan is **Croatian**. Translation is a separate task, not a subsidiary one.
- Quotation marks are not used — use italics instead.

---

## 6. Memory (for agents that have it)

Remember **rules and patterns**, never **figures**.

- Remember: compensation methods that passed the audit, sources that proved useful, recurring errors, false positives, where templates and reference files are located.
- Do not remember: any value from a city document, any regulatory or KPI threshold, any price, any personal name. Remember *where it is written*, never *what is written*.
- A remembered figure becomes outdated and then starts being used as a reference instead of the canonical source — the most direct route to false findings and an incorrect chapter.
- No more than 3 new items per cycle. Keep `MEMORY.md` below 200 lines; move details into subdirectories.

---

## 7. Python environment

Perform non-trivial calculations in Python, not mentally. **Before calling a library, check that it is installed** and do not invent function names:

```bash
python3 -c "import openpyxl, docx, pandas, numpy, scipy; print('OK')"
```

- Read `.xlsx` twice: `openpyxl.load_workbook(..., data_only=False)` for formulae and `data_only=True` for values. The difference between them is a frequent source of findings.
- If `numpy_financial` or `pulp` are missing: implement the annuity, NPV and IRR directly, and use a greedy optimisation procedure or `scipy.optimize.linprog`.

---

## 8. Rules arising from corrections

Rules derived from user corrections take precedence over this protocol. At REGEA they are maintained in an internal knowledge base (`REGEA_KB\lekcije\pravila.md`), which is the source of the following identifiers; anyone without that base applies them as written here. Particularly important for the chain are:
- **OP-01** the existing project structure (§1).
- **OP-02** Master and plan changes: numbered list in groups, group-by-group approval, backup and `LOG_IZMJENA` (supplements §4).
- **PO-01, OP-04** writing to .xlsx with charts and .docx with fields only through COM (`DispatchEx`); openpyxl for reading only (`read_only=True`, explicit `max_row`) (§7); never terminate Office processes.
- **OP-05** .docx with tracked changes is checked against `word/document.xml` (accepted / rejected).
- **EN-03** `OTVORENE STAVKE` (§2): in addition to the party to whom the request is addressed, specify the responsible party and the deadline linked to the gate, without inventing dates.
- **EN-07, PO-02** tools and dashboards calculate in one canonical Master.
- **EN-10** GIS layers: first the shared project location and Master, then a new export.
