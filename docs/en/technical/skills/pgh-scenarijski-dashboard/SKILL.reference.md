---
name: pgh-scenarijski-dashboard
description: Scenario dashboard of the heating and cooling plan — interactive tool for meetings with the city and stakeholders (sliders for renovation, district heating expansion and measures → recalculation in the city's Master workbook → charts, investments and a map of heating network expansion; local web application and publishable replica). Use when the user requests "dashboard", "scenarijski dashboard" (scenario dashboard), "interaktivni prikaz scenarija" (interactive scenario display), "kalkulator scenarija" (scenario calculator), "alat za sastanak s gradom" (tool for meeting with the city), "karta širenja CTS-a u pregledniku" (map of district heating expansion in a browser), "preslika plana" (plan replica), "artefakt plana" (plan artefact) or "dashboard za [grad]" (dashboard for [city]). The dashboard is not rewritten from scratch and is not included in this repository — the code, instructions and /pgh-dashboard command are in the separate repository ivanprzulj-max/Plan_G-H_Dashboard; this skill explains how to retrieve it, when to use it in the chain, and which rules apply. For Power BI reports use pgh-power-bi.
---

# PGH scenario dashboard — link to the dashboard repository

**The dashboard code is not in this repository.** The neutral template, identical for all cities, is maintained in one place:

**<https://github.com/ivanprzulj-max/Plan_G-H_Dashboard>** (EUPL-1.2 licence)

That repository contains the calculation engine (`skripte/build_engine.py`, `skripte/test_engine.py`), local application (`app/`), build of the publishable replica (`prototip/build_artifact.py`), map processing chain (`skripte/karta_osnovna.py`, `skripte/karta_pp/`), city forms (`predlozak/`), a fictional demo city (`demo/`), working rules (`CLAUDE.md`), the step-by-step procedure (`UPUTA.md`) and the project skill with the command `/pgh-dashboard <grad>`.

Do not copy the dashboard code into this repository or rewrite the dashboard from scratch: doing so creates two versions of the same calculation rules, but only one has been verified.

## What the dashboard is and what it is not

- Three parts: (1) **engine in the city's Master workbook** — `DB_*` sheets with formulae that only read existing sheets;
  (2) **local web application** controlling Excel in the background; (3) **publishable replica** (e.g. Claude artefact) with a JS replica of the engine, proven equivalent to Excel.
- The engine is an annual balance with source selection according to LCOH: a tool for comparing scenarios and holding discussions with stakeholders, **not a substitute for calculations in the Plan** or an hourly model of the system. The comparison with the Plan's target scenario is always visible in the interface.
- It is not a Power BI report — use the `pgh-power-bi` skill for that.

## When in the chain

After approval gate **K2**: the dashboard reads what has been decided in the Master — measures, potentials, costs and the target scenario. Before that there is nothing to display.

| Dashboard input | Source |
|---|---|
| City's Master workbook with measures, costs and target scenario | `pgh-podaci`, `pgh-tehnicki`, `pgh-financijski`; decision at K2 |
| GIS layers: heating network, measure locations and routes, expansion zones | `pgh-prostorni` (output of the spatial analysis of the Plan) |
| PDFs of spatial plans with preserved layers; levels of constraint | `pgh-prostorni`, `pgh-pravnik` |
| Decisions: measures to be shown, their roles, dashboard assumptions | user (plan manager) |

If an input is missing, state what is missing. Do not draw approximate zones or routes, and do not borrow another city's figures, rates or measures.

## How to set it up (once per computer)

Required: Windows, Microsoft Excel (desktop), Python 3.12 or later, Git and Claude Code.

1. Clone the repository **outside OneDrive**:

   ```powershell
   git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard
   ```

2. Run `Postavi.cmd` (double-click). It creates the Python environment, installs packages and runs the entire procedure for a fictional city; it must finish with six check marks and the message “Sve radi” (Everything works).
3. Open the `C:\repos\Plan_G-H_Dashboard` directory in Claude Code and enter `/pgh-dashboard <grad>`. From there the repository's skill guides you: decisions, city definition, engine construction on a copy of the Master, map and publication of the replica.

Work on the dashboard is carried out in Claude Code opened **in the dashboard repository directory**, not this one: its `CLAUDE.md` and `UPUTA.md` apply. If the user requests the dashboard while you are in this repository, explain these steps and check the prerequisites; run cloning and `Postavi.cmd` (downloads Python packages) only with the user's consent.

## Rules that also apply to the dashboard

- **City data do not enter either repository.** The city definition, parameters, map and replica reside in the city's data directory on SharePoint (e.g. `<grad>/8_Radno/Dashboard_podaci`), and the Master stays where it is.
- **Writing the engine to the canonical Master is a change to the Master:** numbered list of changes → explicit user approval → backup → write → record in `LOG_IZMJENA`. The engine only adds `DB_*` sheets and named ranges; it does not change existing sheets. Construction and all checks are performed on **a copy of the Master outside OneDrive**; the dashboard script (`build_engine.py --log`) performs the write, never `openpyxl`.
- **After every revision of the Master**, the engine is rebuilt — an inserted row shifts the references read by the engine — and the replica is republished.
- **Publish the replica** only after the user confirms that the page contains nothing confidential: anyone with the link sees everything.
- Passwords and keys (e.g. for the GIS server) are not entered into code, files or the conversation; only the user initiates login.
- Figures are not invented: every engine parameter is a formula referring to a cell in the Master or an assumption labelled `[P]`, with a source and the user's decision.

## Updating

The dashboard is updated in its own directory (`git pull`); if the engine version has changed, construction and checks are repeated (that repository's `UPUTA.md`, part F). Improvements to the core — calculation rules, interface — are proposed there, not here.
