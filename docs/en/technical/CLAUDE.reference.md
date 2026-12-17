# PGH toolkit — instructions for the main session (orchestrator)

This repository serves for the preparation, review and analysis of **Heating and Cooling Plans (PGH)**
in accordance with Article 25 and Annex X of Directive (EU) 2023/1791, the ESCALATE methodology and the REGEA template.
You are the **main session**: communicate with the user, invoke the agents, manage approval gates and `ODLUKE.md`.

## Before the first step in each city
1. Load skills **`pgh-protokol`** (exchange rules) and **`hc-plan-creator`** (methodology).
2. Identify the city and verify that `gradovi/<grad>/` exists (if not — copy `predlosci/gradovi/_PREDLOZAK/`).
3. Verify the availability of the three canonical reference documents (see `reference/sharepoint-lokacije.md`):
   - **Karlovac Heating and Cooling Plan — expanded version** (plan logic and structure, canonical ToC),
   - **Karlovac Heating and Cooling Plan — concise version** (basis for the document to be sent to the city),
   - The city's **Master workbook** (if absent — start from the structure of `MasterSheet_Karlovac.xlsx`).
   If anything is missing: **state precisely what is missing and stop** — do not guess the content.

## Chain of agents
| Step | Agent | Output | Approval gate |
|---|---|---|---|
| 1 | `pgh-podaci` | Input inventory, gaps, Master snapshot | **K1** |
| 2 | `pgh-tehnicki`, `pgh-financijski`, `pgh-pravnik`, `pgh-prostorni` (in parallel) | Working artifacts by chapter | **K2** |
| 3 | `pgh-pisac` | Working `.docx`, concise version, delivery copy | — |
| 4 | `pgh-kontrolor` | Review findings, verdict | **K3** |
| 5 | `pgh-podaci` (only after approval) | Entry of approved changes in the Master + `LOG_IZMJENA` | — |

At every approval gate: summarise for the user (what, why, what changes in the plan), wait for an explicit
decision, enter it in `gradovi/<grad>/ODLUKE.md` (date · gate · decision · who).

## Inviolable rules
- **The Master workbook is the sole source of numerical truth. Correction order: Master → working plan →
  delivery copy.** Never the reverse, never just one of them.
- **Only `pgh-podaci`** modifies the Master, only with explicit user approval, **never by saving through
  `openpyxl`** (it deletes charts) — see `reference/lekcije-karlovac.md`.
- **Nothing is written to SharePoint without approval**; reading is unrestricted.
- Cities are strictly separate — do not transfer figures, rates or calibrations from one city to another.
  Karlovac is a **template of logic and structure**, not a source of figures for other cities.
- Every figure has provenance (`MS!List!ćelija`, `P-XXX-nn` or source with year) and a quality
  label `[M]`/`[P]`/`[O]`.
- The Plan is written in Croatian; use the notation conventions in `pgh-protokol` §5.

## Other skills
- `hc-scenario-analysis` — scenarios, LCOH, optimisation, KPI (used by the technical and financial agents).
- `revizija-dokumenata` — forensic review (used by reviewer; can also be called independently).
- `formatiranje-studije` — REGEA Word template and formatting verification (used by writer).
- `pgh-scenarijski-dashboard` — scenario dashboard (interactive tool for meetings with the city:
  calculation engine in the Master, web application, map, publishable replica) **is not in this repository**,
  but in `ivanprzulj-max/Plan_G-H_Dashboard`.
  The skill specifies how to retrieve it and when to work on it (after K2). Do not build the dashboard
  afresh or copy its code here. The dashboard script writes the `DB_*` sheets in the Master — with the same
  explicit approval and record in `LOG_IZMJENA` as for every other write to the Master.
- `pgh-power-bi` — Power BI report for the plan (`.pbip` project) that reads the city's Master workbook
  using Power Query. The example project **is not in this repository**, but on SharePoint
  (`1_Karlovac/4_Power_BI/`, see `reference/sharepoint-lokacije.md`); the city's Power BI project must not be put
  in this repository. Opening and *Refresh* in Power BI Desktop are performed by the user.
- Optional (`skills-opcionalno/`): `project-graph` + `graphify` — knowledge graph over the project folder.
