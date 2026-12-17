# Technical documentation index — EN

[Română](../../ro/technical/INDEX.md) | English

**Localisation version:** v0.2 (17 December 2026)

These files are reference translations, not active agent or skill definitions. Do not copy `*.reference.md` files into active directories without validation. Identifiers, commands and paths in examples refer to the original structure (repository root or original skill directory). Croatian legal and data references are preserved, not adapted.

## User documentation
- [PGH toolkit — Heating and cooling plans (Claude skills and agents)](../../../README.en.md) — `README.md`
- [User guide (Word)](../UPUTE_ZA_KORISTENJE.docx) — `docs/UPUTE_ZA_KORISTENJE.docx`
- [Purpose of the package](../UPUTE_ZA_KORISTENJE.md) — `docs/UPUTE_ZA_KORISTENJE.md`
- [Lessons from preparing the Karlovac heating and cooling plan](../reference/lekcije-karlovac.md) — `reference/lekcije-karlovac.md`
- [SharePoint locations — authoritative sources](../reference/sharepoint-lokacije.md) — `reference/sharepoint-lokacije.md`

## Claude orchestration
- [CLAUDE.md](CLAUDE.reference.md) — PGH toolkit — instructions for the main session (orchestrator)

## Specialist agents
- [agents/pgh-financijski.md](agents/pgh-financijski.reference.md) — pgh-financijski — costs, tariff, financing
- [agents/pgh-kontrolor.md](agents/pgh-kontrolor.reference.md) — pgh-kontrolor — approval gate K3
- [agents/pgh-pisac.md](agents/pgh-pisac.reference.md) — pgh-pisac — compiling the Plan
- [agents/pgh-podaci.md](agents/pgh-podaci.reference.md) — pgh-podaci — inputs, Master workbook, versions
- [agents/pgh-pravnik.md](agents/pgh-pravnik.reference.md) — pgh-pravnik — legislation and legal feasibility
- [agents/pgh-prostorni.md](agents/pgh-prostorni.reference.md) — pgh-prostorni — GIS, routes, maps
- [agents/pgh-tehnicki.md](agents/pgh-tehnicki.reference.md) — pgh-tehnicki — demand, potentials, scenarios

## Skills and technical references
- [skills/formatiranje-studije/SKILL.md](skills/formatiranje-studije/SKILL.reference.md) — Study formatting (REGEA template)
- [skills/formatiranje-studije/references/pravila-formatiranja.md](skills/formatiranje-studije/references/pravila-formatiranja.md) — Study formatting rules — complete reference
- [skills/hc-plan-creator/SKILL.md](skills/hc-plan-creator/SKILL.reference.md) — H&C Plan Creator (ESCALATE / EED Art. 25)
- [skills/hc-plan-creator/references/eed-compliance-checklist.md](skills/hc-plan-creator/references/eed-compliance-checklist.md) — EED compliance checklist for local H&C plans
- [skills/hc-scenario-analysis/SKILL.md](skills/hc-scenario-analysis/SKILL.reference.md) — Heating & Cooling Plan Scenario Analysis & Least-Cost Optimization
- [skills/hc-scenario-analysis/references/inputs-and-assumptions.md](skills/hc-scenario-analysis/references/inputs-and-assumptions.md) — Inputs, Mandatory-Ask Protocol, and the Assumption Register
- [skills/hc-scenario-analysis/references/kpi-compliance.md](skills/hc-scenario-analysis/references/kpi-compliance.md) — KPI Definitions and Regulatory Compliance Framework
- [skills/hc-scenario-analysis/references/methodology.md](skills/hc-scenario-analysis/references/methodology.md) — Methodology: LCOH, Dispatch, Optimization, Sensitivity
- [skills/hc-scenario-analysis/references/report-template.md](skills/hc-scenario-analysis/references/report-template.md) — Deliverable Structure and Presentation Standards
- [skills/hc-scenario-analysis/references/technology-catalog.md](skills/hc-scenario-analysis/references/technology-catalog.md) — Technology Catalog — Default Technoeconomic Parameters, Lead Times, Spatial Constraints
- [skills/pgh-power-bi/SKILL.md](skills/pgh-power-bi/SKILL.reference.md) — Heating and cooling plan — Power BI report (.pbip format)
- [skills/pgh-protokol/SKILL.md](skills/pgh-protokol/SKILL.reference.md) — PGH exchange protocol
- [skills/pgh-scenarijski-dashboard/SKILL.md](skills/pgh-scenarijski-dashboard/SKILL.reference.md) — PGH scenario dashboard — link to the dashboard repository
- [skills/revizija-dokumenata/SKILL.md](skills/revizija-dokumenata/SKILL.reference.md) — Document audit — forensic verification of figures, calculations, assumptions and sources

## Optional skills
- [graphify/SKILL.md](optional-skills/graphify/SKILL.reference.md) — /graphify
- [graphify/references/add-watch.md](optional-skills/graphify/references/add-watch.md) — graphify reference: add a URL and watch a folder
- [graphify/references/exports.md](optional-skills/graphify/references/exports.md) — graphify reference: extra exports and benchmark
- [graphify/references/extraction-spec.md](optional-skills/graphify/references/extraction-spec.md) — graphify reference: extraction subagent prompt
- [graphify/references/github-and-merge.md](optional-skills/graphify/references/github-and-merge.md) — graphify reference: GitHub clone and cross-repo merge
- [graphify/references/hooks.md](optional-skills/graphify/references/hooks.md) — graphify reference: commit hook and native CLAUDE.md integration
- [graphify/references/query.md](optional-skills/graphify/references/query.md) — graphify reference: query, path, explain
- [graphify/references/transcribe.md](optional-skills/graphify/references/transcribe.md) — graphify reference: transcribe video and audio
- [graphify/references/update.md](optional-skills/graphify/references/update.md) — graphify reference: incremental update and cluster-only
- [project-graph/SKILL.md](optional-skills/project-graph/SKILL.reference.md) — project-graph
- [project-graph/references/document-corpora.md](optional-skills/project-graph/references/document-corpora.md) — Document corpora: conventions for REGEA / Novera projects

## Markdown templates
- [predlosci/gradovi/_PREDLOZAK/ODLUKE.md](predlosci/gradovi/_PREDLOZAK/ODLUKE.md) — ODLUKE — &lt;Grad&gt;
- [predlosci/gradovi/_PREDLOZAK/README.md](predlosci/gradovi/_PREDLOZAK/README.md) — City working directory (template)
- [predlosci/gradovi/_PREDLOZAK/master-sheet/VERZIJA.md](predlosci/gradovi/_PREDLOZAK/master-sheet/VERZIJA.md) — VERZIJA — Master workbook snapshot &lt;Grad&gt;

## Technical documentation and history
- [CHANGELOG.md](CHANGELOG.md) — Change log

## Quality control and licences
- [Localizare / Localisation](../../../LOCALIZATION.md)
- [Glosar / Glossary](../../GLOSSARY.md)
- [Inventar / Inventory (CSV)](../../LOCALIZATION_INVENTORY.csv)
- [Verificări / QA](../../LOCALIZATION_QA.md)
- [LICENCE (original)](../../../LICENCE)
- Graphify: [LICENSE](../../../skills-opcionalno/graphify/LICENSE) · [NOTICE](../../../skills-opcionalno/graphify/NOTICE)
