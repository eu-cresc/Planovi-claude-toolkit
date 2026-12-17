# Change log

## 1.1.2 — 2026-12-14

- Agents (all seven in `.claude/agents/`): added the `skills:` field to the header, so the complete content of the listed skills is placed in the agent's context at launch. Previously the agent text stated “Before working, load skill …”, but there was no `Skill` tool in the `tools:` line, so the agents worked without the protocol. The `tools:` line was not changed.
  - `pgh-podaci`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-tehnicki`: `pgh-protokol`, `hc-scenario-analysis`, `hc-plan-creator`
  - `pgh-financijski`: `pgh-protokol`, `hc-scenario-analysis`
  - `pgh-pravnik`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-prostorni`: `pgh-protokol`
  - `pgh-pisac`: `pgh-protokol`, `hc-plan-creator`, `formatiranje-studije`
  - `pgh-kontrolor`: `pgh-protokol`, `revizija-dokumenata`, `hc-plan-creator`
- The opening paragraph of each agent: “Before working, load skill(s) …” was replaced by “The following skills have already been loaded …” (or “The following skill has already been loaded …”), together with a safeguard: if the skill content is not in context, the agent must use Read to read its `SKILL.md` before starting work (in the project's `.claude/skills/<naziv>/` or the user's directory), which is also where the `references/` and `scripts/` referenced by the skill are located.
- Skill `revizija-dokumenata`: removed the “Detailed references” section that pointed to three files never present in the repository (`references/financijski-pokazatelji.md`, `references/eu-i-hbor-provjere.md`, `references/kontrolna-lista.md`). Their content was not replaced.
- Skill `pgh-protokol`: supplemented with rules previously available only in the author's working version.
  - §1: the `gis/` directory (`ulazni/` and `izlazni/`) in the working-directory structure — already referenced by agent `pgh-prostorni`; existing project folder structure takes precedence over the `gradovi/<grad>/` schema.
  - §3: network extent and routes are also approved at approval gate K2.
  - New §8, “Rules from corrections”: Master workbook and plan changes by groups subject to approval; writing to .xlsx/.docx only through COM; Office processes are not terminated; check DOCX files with tracked changes against `word/document.xml`; assign an owner and deadline to open issues; one authoritative Master workbook; GIS layers at a shared project location.
- User guide (`docs/UPUTE_ZA_KORISTENJE.md` and `.docx`): version identifier 1.1.2; its contents were not changed.

## 1.1.1 — 2026-12-07

- Corrected the `pgh-power-bi` skill (added on 2 November 2026 after version 1.0, without an entry in this log): it referred to a template under `power-bi/karlovac/` “in this repository”, but that directory had never been present. It now points to the sample project on SharePoint (`1_Karlovac/4_Power_BI/`) and states that it exemplifies the structure and working method, rather than being a ready-made template.
- `pgh-power-bi`: new rule — the city's Power BI project does not enter the repository; the `cache.abf` cache (loaded data) and local settings must not be copied or shared. The new-city procedure was supplemented: copy without cache, specify the Master workbook path in the `MasterSheetPath` parameter, remove values hard-coded in queries, create `UPUTE.txt` anew. Two city-specific notes were generalised.
- Added the skill to `README.md`, `CLAUDE.md` and the user guide (`docs/UPUTE_ZA_KORISTENJE.md` and `.docx`, version 1.1.1); added a Power BI project row to `reference/sharepoint-lokacije.md`.
- `.gitignore`: `**/.pbi/` and `*.pbix`.
- Licence: **EUPL-1.2**, rights holder REGEA — file `LICENCE` (official English text) and “Licence” section in `README.md`. Optional skill `graphify` is third-party work and remains under its own licence (Apache-2.0).
- `reference/sharepoint-lokacije.md`: the site is identified by name, without web address (the repository is public); added how to find files by name.

## 1.1 — 2026-12-07

- Link to the heating and cooling plan **scenario dashboard**. The dashboard (engine in the Master workbook, local web application, district heating expansion map, publishable replica, `/pgh-dashboard` command) is maintained in a separate repository [`ivanprzulj-max/Plan_G-H_Dashboard`](https://github.com/ivanprzulj-max/Plan_G-H_Dashboard); its code **is not copied** into this repository.
- New skill `pgh-scenarijski-dashboard`: points to that repository, states when the dashboard is created in the workflow (after K2), which inputs are needed from agents and which rules apply (city data outside the repository; engine written to the Master workbook only with approval and an entry in `LOG_IZMJENA`).
- `README.md`, `CLAUDE.md` and user guide (`docs/UPUTE_ZA_KORISTENJE.md` and `.docx`, version 1.1): new section or chapter *Plan scenario dashboard*.

## 1.0 — 2026-11-02

- First repository release.
- Skills taken from I. Pržulj's personal database (claude.ai): `hc-plan-creator`, `hc-scenario-analysis`, `pgh-protokol`, `revizija-dokumenata`, `formatiranje-studije`; optionally `project-graph`, `graphify`.
- `pgh-protokol`: added agent `pgh-prostorni` (folder `radni/prostorni/`, prefix `P-PRO-`, participation at K2) — aligned with Karlovac practice.
- Agents `pgh-*` (7): **reconstructed** from the protocol and working agent artifacts on SharePoint (`1_Karlovac/8_Radno/`, `7_Prostorna_analiza/`, `5_Plan_G&H/Radno/VERZIJA.md`), as the original definitions were not found in either the skills database or SharePoint. They should be reviewed and replaced with originals if needed.
- Added `CLAUDE.md`, references, working directory template, scripts and instructions.

*English reference translation of the original Croatian CHANGELOG.md; these are upstream changes only, not claims about the localisation release.*
