# PGH toolkit — Heating and cooling plans (Claude skills and agents)

[Hrvatski](README.md) | [Română](README.ro.md) | English

Skills and agents for the **preparation, revision and analysis of heating and cooling plans (PGH)** in accordance with Article 25 and Annex X of Directive (EU) 2023/1791, the ESCALATE project methodology and the REGEA template. Developed from the Heating and Cooling Plan of the City of Karlovac.

**User guide (standalone document):** [English Markdown version](docs/en/UPUTE_ZA_KORISTENJE.md) · [English Word guide](docs/en/UPUTE_ZA_KORISTENJE.docx) · [original Croatian Word document](docs/UPUTE_ZA_KORISTENJE.docx) · [original Croatian Markdown](docs/UPUTE_ZA_KORISTENJE.md).

## Quick start (Claude Code)
```bash
git clone https://github.com/ivanprzulj-max/Planovi-claude-toolkit.git
cd Planovi-claude-toolkit
claude
```
In Claude Code, `/agents` must display seven `pgh-*` agents. Details and alternatives (Claude Desktop, claude.ai) are described in the user guide.

## Scenario dashboard (separate repository)

The interactive plan dashboard — sliders → recalculation in the city's Master workbook → charts, investments and district heating expansion map; local web application and publishable replica — **is not included in this repository**. Code, instructions and the `/pgh-dashboard` command are maintained in one place: **[ivanprzulj-max/Plan_G-H_Dashboard](https://github.com/ivanprzulj-max/Plan_G-H_Dashboard)**.

```powershell
git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard
```
Then double-click `Postavi.cmd` and, with Claude Code open in that folder, enter `/pgh-dashboard <grad>`. When to use it in the workflow (after K2) and which rules apply: see the `pgh-scenarijski-dashboard` skill and the *Plan scenario dashboard* chapter of the guide.

## Contents

| Folder | Purpose |
|---|---|
| `CLAUDE.md` | Main session instructions: agent chain, K1–K3 decision gates, non-negotiable rules |
| `.claude/skills/` | `hc-plan-creator`, `hc-scenario-analysis`, `pgh-protokol`, `revizija-dokumenata`, `formatiranje-studije`, `pgh-scenarijski-dashboard` (link to dashboard repository), `pgh-power-bi` (Power BI report from the Master workbook; sample project on SharePoint) |
| `.claude/agents/` | `pgh-podaci`, `pgh-tehnicki`, `pgh-financijski`, `pgh-pravnik`, `pgh-prostorni` (GIS), `pgh-pisac`, `pgh-kontrolor` |
| `skills-opcionalno/` | `project-graph`, `graphify` (knowledge graph over the project folder) |
| `reference/` | SharePoint locations of authoritative source documents; lessons from the Karlovac plan |
| `predlosci/gradovi/_PREDLOZAK/` | Working directory template for a new city |
| `skripte/` | Installation (Windows/macOS/Linux), packaging skills as ZIP files, producing the DOCX guide |
| `docs/` | User instructions |
| `LICENCE` | EUPL-1.2 licence (official English text) |

## Authoritative source documents (SharePoint, EUProjekti site)

`LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/1_Karlovac/`

- `5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx` — extended version (plan logic and structure).
- `6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx` — concise version (basis for the city document).
- `5_Plan_G&H/MasterSheet_Karlovac.xlsx` — Master workbook (every plan must have its own).

City data, plans, Master workbooks and city Power BI projects **do not belong in this repository**. The authoritative copies are on SharePoint.

## Three non-negotiable rules

1. The Master workbook is the single source of numerical truth: correct the Master first, then the plan.
2. Only `pgh-podaci` may modify the Master, only with explicit approval, and never by saving with `openpyxl`.
3. Cities are strictly separated; Karlovac is a template for the approach, not a source of numerical data.

## Licence

```
Copyright © 2026 REGEA — Regionalna energetsko-klimatska agencija Sjeverozapadne Hrvatske
Licensed under the EUPL
```

The skills, agents, templates, scripts and documentation in this repository are available under the **European Union Public Licence, version 1.2 (EUPL-1.2)**. The full English text is in [LICENCE](LICENCE). Equally authentic Croatian and other EU official-language texts are in the annex to Commission Implementing Decision (EU) 2017/863: <https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017D0863>.

In brief: you may use, modify and share this package. Anyone distributing an original or modified version must distribute it under the same licence (or a licence designated as compatible by the EUPL), with source code and retention of copyright and licence notices. The package is provided as is, without warranties. The licence text, not this summary, governs.

The licence covers the contents of this repository. City data, plans, Master workbooks and city Power BI projects are not included.

The optional skill in `skills-opcionalno/graphify/` is third-party work under Apache-2.0 (see `LICENSE` and `NOTICE` there).

*English translation of the original Croatian README; technical identifiers and filenames are retained.*


[Localisation status and limitations](LOCALIZATION.md) · [RO–EN–HR glossary](docs/GLOSSARY.md).

**Technical documentation v0.2:** [English index](docs/en/technical/INDEX.md) · [Localizare / Localisation](LOCALIZATION.md)
