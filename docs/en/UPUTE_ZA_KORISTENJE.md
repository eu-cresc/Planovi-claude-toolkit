---
title: "PGH toolkit — user guide"
subtitle: "Skills and agents for the preparation, revision and analysis of heating and cooling plans"
author: "REGEA — RES Department"
date: "December 2026, version 1.1.2"
lang: en
toc-title: "Contents"
---

*English translation of the original Croatian guide, [UPUTE_ZA_KORISTENJE.md](../UPUTE_ZA_KORISTENJE.md). The workflow describes Claude, not an already validated ChatGPT port.*

# Purpose of the package

PGH toolkit is a collection of **skills** (written instructions that Claude loads for specific work) and **agents** (specialised assistants working on one part of a plan) for preparing heating and cooling plans under Article 25 of Directive (EU) 2023/1791, the ESCALATE project methodology and the REGEA template.

The package was developed from the **Heating and Cooling Plan of the City of Karlovac** (the first of its kind in Croatia). It transfers the *working method*, not the figures: each city has its own Master workbook and data.

It does not replace professional judgement. Claude prepares, calculates, writes and checks; you decide at three approval gates (K1, K2, K3) and authorise every change to the Master workbook.

## What the package contains

**Skills** (folder `.claude/skills/`):

| Skill | Purpose |
|---|---|
| `hc-plan-creator` | Drafting (DRAFT), revision (REVISE), audit (AUDIT); authoritative structure; EED checklist |
| `hc-scenario-analysis` | A/B/C scenarios, technical potential, LCOH, least-cost optimisation, KPIs and efficient district heating status; Python model `lcoh_model.py` |
| `pgh-protokol` | Common rules for the agent chain: working directory, artifact schema, [M]/[P]/[O] labels, approval gates, Master write rules |
| `revizija-dokumenata` | Forensic checks of figures, calculations, assumptions and sources |
| `formatiranje-studije` | REGEA Word template (Calibri, numbered headings and captions) and formatting check script |
| `pgh-scenarijski-dashboard` | Link to plan scenario dashboard maintained in a separate repository (chapter *Plan scenario dashboard*) |
| `pgh-power-bi` | Power BI plan report (.pbip project) reading the city's Master workbook: rules, new-city procedure, diagnostics; sample project on SharePoint |

Optional (`skills-opcionalno/`): `project-graph` and `graphify` — knowledge graph across the project directory (*which document did this number come from?*).

**Agents** (folder `.claude/agents/`):

| Agent | Area | Chapters of reference plan |
|---|---|---|
| `pgh-podaci` | Inputs, data gaps, snapshot, and **sole authorised writer to Master** | Basis for all |
| `pgh-tehnicki` | Demand, renewable energy and waste heat potentials, measure sheets, scenarios, district heating balance, electricity grid | 3, 4, 5 |
| `pgh-financijski` | CAPEX/OPEX, system LCOH, tariff, support, financing models, CBA | 6 |
| `pgh-pravnik` | EU and national legislation, efficient district heating status, legal feasibility | 1.3, 1.4, 2 |
| `pgh-prostorni` | GIS: layers, zones, routes and network optimisation, constraints, maps | 3.2, 4.4 |
| `pgh-pisac` | Assembly of DOCX plan, concise version and delivery copy | Entire plan |
| `pgh-kontrolor` | Gate K3: independent check of every figure and verdict | Entire plan |

**Other files:** `CLAUDE.md` (main session instructions), `reference/sharepoint-lokacije.md` (location of authoritative sources), `reference/lekcije-karlovac.md` (rules derived from errors in Karlovac), `predlosci/gradovi/_PREDLOZAK/` (new city working directory), `skripte/` (installation and packaging).

# Three essential sources on SharePoint

The original team works on the same SharePoint site **EUProjekti**, folder `LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/`. Before work on any plan, Claude must have access to three sources:

1. **Karlovac heating and cooling plan — extended version**  
   `1_Karlovac/5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx`  
   Essential to understanding plan logic and the authoritative chapter structure.
2. **Karlovac heating and cooling plan — concise version**  
   `1_Karlovac/6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx`  
   Basis for the document intended for the city.
3. **Master workbook**  
   `1_Karlovac/5_Plan_G&H/MasterSheet_Karlovac.xlsx`  
   Basis for all analysis. **Every plan needs its own Master workbook**; for a new city, use Karlovac's structure, with that city's data.

> If Claude cannot locate a source, it must say so and stop. If it instead assumes the content, interrupt the work and resolve access.

# Prerequisites

| Requirement | Purpose | Note |
|---|---|---|
| Claude licence (Team/Enterprise or Pro/Max) | Claude Code and skills | Check assigned licence with the AI ambassador |
| **Claude Code** (recommended) or Claude Desktop | Full agent chain works in Claude Code | Installation: official Anthropic documentation (code.claude.com) |
| Access to EUProjekti SharePoint | Authoritative sources | Same access as for manual work |
| Microsoft 365 connector in Claude | Claude reads SharePoint | Enable in connector settings |
| Python 3.11+ with libraries | Calculations, reading XLSX/DOCX | See below |
| Windows + Microsoft Excel | **Writing** to Master (Excel COM) | Only for people writing to Master |

Python libraries (once, at the command line):

```bash
pip install openpyxl python-docx pandas numpy scipy pywin32
```

For GIS (only when doing spatial analysis):

```bash
pip install geopandas shapely networkx pyogrio
```

> Anthropic occasionally changes installation steps and menu names in Claude applications. If the guide differs from what you see, follow current official documentation and report the change so the guide can be updated.

# Downloading the package

**Option A — Git (recommended, easy updates):**

```bash
git clone https://github.com/ivanprzulj-max/Planovi-claude-toolkit.git
```

Later, run `git pull` in the repository directory to update.

**Option B — without Git:** on the repository GitHub page, use *Code → Download ZIP* and extract it, e.g. to `C:\Users\<ime>\Planovi-claude-toolkit`.

# Loading skills and agents

There are three methods. Choose one.

## Method 1 — Claude Code, working from the repository folder (recommended)

The simplest and most reliable approach: nothing needs installation; everything loads from the folder.

1. Open a command line (PowerShell) in the repository folder.
2. Run `claude`.
3. Claude Code automatically loads `CLAUDE.md`, skills from `.claude/skills/` and agents from `.claude/agents/`.
4. Check: enter `/agents` and look for the seven `pgh-*` agents. Ask: *Which skills do you have for heating and cooling plans?* Claude must list those in the opening table.

## Method 2 — Claude Code, user-level installation

To make skills and agents available in **every** working folder:

```bash
powershell -ExecutionPolicy Bypass -File skripte\instaliraj.ps1
```

(macOS/Linux: `bash skripte/instaliraj.sh`; add `-Opcionalno` / `--opcionalno` for project-graph and graphify.) The script copies files to `%USERPROFILE%\.claude\agents` and `%USERPROFILE%\.claude\skills`. Run again after every `git pull`.

## Method 3 — Claude Desktop / claude.ai (skills only)

If not using Claude Code:

1. Package the skills: `python skripte/zapakiraj_skillove.py` — creates one ZIP per skill in `dist/`.
2. In Claude, open skills settings (*Settings → Capabilities → Skills* or equivalent in your version) and upload each ZIP.
3. Create a **Project** per city. Add to Project knowledge the concise and extended Karlovac plans (or links through SharePoint connector), the city Master workbook and the content of `CLAUDE.md` and `reference/lekcije-karlovac.md` as project instructions.

> **Limitation of method 3:** agent definitions (`.claude/agents/`) are designed for Claude Code. The agent chain does not run automatically in Claude Desktop / claude.ai. Manage K1–K3 manually, one conversation per stage, saving artifacts as files. Check current documentation to determine whether your Claude Desktop (Cowork) version can load agents.

# Connecting to SharePoint

1. Enable the **Microsoft 365** connector in Claude and sign in with the REGEA account.
2. Test: *Find MasterSheet_Karlovac.xlsx on SharePoint and tell me the number of worksheets.*
3. If you synchronise `2_Planovi` with OneDrive, Claude Code can work on the local synchronised copy. Synchronisation can change files without your edits, however, and **neither Claude nor agents may write to SharePoint without approval**.

# Working on a new plan — step by step

## Step 0 — preparation

1. On SharePoint create the city folder following Karlovac's structure (`1_Ulazni_podaci`, …, `8_Radno`; see `reference/sharepoint-lokacije.md`).
2. Locally, copy `predlosci/gradovi/_PREDLOZAK` to `gradovi/<grad>` (e.g. `gradovi/rijeka`). Do not push `gradovi/` to GitHub: authoritative copies remain on SharePoint.
3. Launch `claude` in the repository folder.

Example first message:

> We are preparing the Heating and Cooling Plan for Rijeka. Working directory: `gradovi/rijeka`. The SharePoint folder is `2_Planovi/3_Rijeka`. Load pgh-protokol and hc-plan-creator, check availability of the three authoritative sources and tell me what is missing.

## Step 1 — inputs (gate K1)

> Run agent pgh-podaci: inventory all inputs for Rijeka, list gaps with proposed methods for addressing them and prepare a draft data request to the city. Stop at K1.

Review the inventory. Decide which gap-filling methods are acceptable and what to request from the city. State the decision explicitly; the main session records it in `ODLUKE.md`.

## Step 2 — analysis (gate K2)

> Based on K1, run pgh-tehnicki, pgh-financijski, pgh-pravnik and pgh-prostorni in parallel for chapters 1–6. Give me the K2 summary: scenarios, source mixes by milestone year, compliance matrix for efficient district heating criteria, support threshold and legal feasibility.

At K2, select the target scenario and package of measures. Do not write to the plan before this decision.

## Step 3 — drafting

> Run pgh-pisac: assemble the working Plan using the extended Karlovac plan structure from the approved artifacts. Then prepare the concise version following Plan_G&H_Karlovac_sazeto.

## Step 4 — checking (gate K3)

> Run pgh-kontrolor on the working Plan and Master workbook — full K3 review.

The plan may be sent to the city only when the review finds **0 blocking items** and a clean delivery copy has been produced (no comments or tracked changes, verified by counting).

## Step 5 — correcting the Master workbook

When an agent identifies an error in the Master, it **proposes** a change (`radni/podaci/master-sheet-prijedlozi.md`). The main session summarises what changes, why, and what shifts in the plan. Only after explicit *Yes, write it* does `pgh-podaci` write (Excel COM, with a record in `LOG_IZMJENA`). The sequence is always **Master → working plan → delivery copy**.

# Other typical tasks

**Revision following city comments:**

> The city sent comments (file …). Apply hc-plan-creator, REVISE workflow: first identify comments requiring Master changes, propose the changes and, following approval, update the working plan, concise version and presentation. Record every change in the change log.

**Audit only:**

> Apply hc-plan-creator, AUDIT workflow, to Plan … and Master workbook … Give a structured finding: plan/Master discrepancies, internal inconsistencies, EED gaps, deviations from template.

**Analysis only:**

> Apply hc-scenario-analysis: for the city's district heating system … calculate LCOH for options (biomass, wastewater heat pump, geothermal) with and without support, and check efficient district heating status during 2028–2050.

**Formatting:**

> Apply formatiranje-studije to `plan/Plan_G&H_<grad>.docx` and run the check.

**Power BI report** (requires Power BI Desktop; you open it and perform *Refresh*):

> Apply pgh-power-bi: create a Power BI report for the city's plan … based on the sample project on SharePoint (`1_Karlovac/4_Power_BI`), then compare key values against the Master.

# Plan scenario dashboard

A **scenario dashboard** can accompany the plan as an interactive tool for city and stakeholder meetings. Sliders adjust energy renovation rate, district heating system expansion and measure deployment. The dashboard immediately displays renewable coverage of demand, investments by responsible entity, heat costs and a heat network expansion map. The city's Master workbook calculates figures in additional `DB_*` sheets that only read existing sheets.

The dashboard **is not part of this package**. Code, instructions and Claude Code command are maintained in a separate repository so there is only one verified version of calculation rules: <https://github.com/ivanprzulj-max/Plan_G-H_Dashboard>.

| Step | What to do |
|---|---|
| 1 | Clone the repository **outside OneDrive**: `git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard` |
| 2 | Double-click `Postavi.cmd`: creates a Python environment and runs the full procedure on a fictional city; must finish with six check marks and *Sve radi* (Everything works) |
| 3 | Open that folder in Claude Code and enter `/pgh-dashboard <grad>`: Claude guides decisions, engine build on a Master copy, mapping and publication |

Requirements: Windows, Microsoft Excel (desktop), Python 3.12 or later, Git, Claude Code.

**When:** after K2, when the Master contains measures, costs and the target scenario. Mapping requires GIS layers from spatial analysis (`pgh-prostorni`): heat network, measure locations and routes, expansion zones.

**The same rules apply as for the plan:**

- City data do not enter either repository: city definition, parameters, map and replica live in the city's SharePoint folder.
- Writing the engine to the authoritative Master is a Master change: list of changes, explicit approval, backup and `LOG_IZMJENA` entry. Building and verification take place on a copy outside OneDrive.
- After every Master revision, rebuild the engine and republish the replica.
- The dashboard supports comparison of scenarios and stakeholder dialogue, not replacement of plan calculations.

In this package, `pgh-scenarijski-dashboard` only points Claude to that repository and these rules.

# Golden rules

1. **The Master workbook is the single source of numerical truth.** Every plan figure must be traceable to a Master cell, assumption ID or cited source with year.
2. **Master first, then plan.** Never the reverse; never only one.
3. **Only `pgh-podaci` modifies the Master, only with explicit approval** — and never by saving through `openpyxl` (charts may be lost).
4. **Cities are strictly separated.** Karlovac is a template for logic and structure, not data.
5. Quality labels: [M] measured; [P] modelled (with method); [O] open issue. Never fill an open issue with a plausible-looking value.
6. **Approval gates are mandatory.** An agent reaching a gate stops and awaits your decision.
7. **No writing to SharePoint without approval.**
8. **Working document ≠ delivery copy.** Only a clean export goes to the city.
9. Always check legal statements, thresholds and prices against a **dated primary source** — regulations change.

# Common problems

| Problem | Cause / solution |
|---|---|
| `/agents` does not display pgh agents | Claude Code was not launched in the repository folder, or installation script (method 2) was not run. Restart Claude Code. |
| Claude cannot find files on SharePoint | Microsoft 365 connector is not enabled or folder access is missing. |
| Charts disappeared after Master write | File saved using openpyxl. Restore backup; repeat writing using Excel COM. |
| Agent invents a number | Stop. A figure without provenance is an error; request label `[O]` and a data request for the city. |
| Plan and Master disagree | Determine which is correct; correct the Master first, then the plan. |
| `pywin32` / Excel COM does not work | Requires Windows with Excel installed. Assign Master writing to someone who has them. |
| Figure captions display *Slika 44.6* | Duplicate STYLEREF field — remove the second field (F9 does not help). |

# Maintaining the package

- The package is maintained on GitHub. To propose skill or agent changes, create a new branch and pull request with a brief explanation of what and why (e.g. a lesson from reviewing a plan).
- Add new lessons to `reference/lekcije-karlovac.md` (or a new file per city).
- Do not put city data, Master workbooks, plans or city Power BI projects in the repository; they live on SharePoint.
- Record every change in `CHANGELOG.md`.

# Appendix — quick reminder

```
claude            launch from repository folder
/agents           agent list

K1  pgh-podaci    input inventory, gaps
    -> YOUR DECISION
K2  technical / financial / legal / spatial
    -> scenarios, measures -> YOUR DECISION
    pgh-pisac     working plan + concise version
K3  pgh-kontrolor verdict (0 blocking items)
    -> YOUR DECISION
    pgh-podaci    write to Master + LOG_IZMJENA
                  (only with approval)

Correction: Master -> working plan -> delivery copy

Dashboard: separate Plan_G-H_Dashboard repository
           Postavi.cmd -> /pgh-dashboard <grad>
```
