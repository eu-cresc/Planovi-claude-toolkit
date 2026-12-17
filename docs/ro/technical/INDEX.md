# Indexul documentației tehnice — RO

Română | [English](../../en/technical/INDEX.md)

**Versiune de localizare:** v0.2 (17.12.2026)

Aceste fișiere sunt traduceri de referință, nu definiții active de agenți sau Skills. Nu copiați fișierele `*.reference.md` în directoarele active fără validare. Identificatorii, comenzile și căile din exemple se referă la structura originală (rădăcina repository-ului sau directorul original al skill-ului). Referințele la legislația și datele croate sunt păstrate, nu adaptate.

## Documentație pentru utilizatori
- [PGH toolkit — Planuri de încălzire și răcire (competențe și agenți Claude)](../../../README.ro.md) — `README.md`
- [Ghid de utilizare (Word)](../UPUTE_ZA_KORISTENJE.docx) — `docs/UPUTE_ZA_KORISTENJE.docx`
- [Scopul acestui pachet](../UPUTE_ZA_KORISTENJE.md) — `docs/UPUTE_ZA_KORISTENJE.md`
- [Lecții din elaborarea planului de încălzire și răcire Karlovac](../reference/lekcije-karlovac.md) — `reference/lekcije-karlovac.md`
- [Locații SharePoint — documente de referință oficiale](../reference/sharepoint-lokacije.md) — `reference/sharepoint-lokacije.md`

## Orchestrare Claude
- [CLAUDE.md](CLAUDE.reference.md) — PGH toolkit — instrucțiuni pentru sesiunea principală (orchestrator)

## Agenți specializați
- [agents/pgh-financijski.md](agents/pgh-financijski.reference.md) — pgh-financijski — costuri, tarif, finanțare
- [agents/pgh-kontrolor.md](agents/pgh-kontrolor.reference.md) — pgh-kontrolor — etapa de aprobare K3
- [agents/pgh-pisac.md](agents/pgh-pisac.reference.md) — pgh-pisac — redactarea Planului
- [agents/pgh-podaci.md](agents/pgh-podaci.reference.md) — pgh-podaci — date de intrare, registru Master, versiuni
- [agents/pgh-pravnik.md](agents/pgh-pravnik.reference.md) — pgh-pravnik — legislație și fezabilitate juridică
- [agents/pgh-prostorni.md](agents/pgh-prostorni.reference.md) — pgh-prostorni — GIS, trasee, hărți
- [agents/pgh-tehnicki.md](agents/pgh-tehnicki.reference.md) — pgh-tehnicki — necesar, potențiale, scenarii

## Skills și referințe tehnice
- [skills/formatiranje-studije/SKILL.md](skills/formatiranje-studije/SKILL.reference.md) — Formatarea studiului (șablonul REGEA)
- [skills/formatiranje-studije/references/pravila-formatiranja.md](skills/formatiranje-studije/references/pravila-formatiranja.md) — Reguli de formatare a studiului — referință completă
- [skills/hc-plan-creator/SKILL.md](skills/hc-plan-creator/SKILL.reference.md) — Elaborator de planuri H&C (ESCALATE / EED art. 25)
- [skills/hc-plan-creator/references/eed-compliance-checklist.md](skills/hc-plan-creator/references/eed-compliance-checklist.md) — Lista de verificare a conformității cu EED pentru planurile locale H&C
- [skills/hc-scenario-analysis/SKILL.md](skills/hc-scenario-analysis/SKILL.reference.md) — Analiza scenariilor pentru planurile de încălzire și răcire și optimizarea cu cost minim
- [skills/hc-scenario-analysis/references/inputs-and-assumptions.md](skills/hc-scenario-analysis/references/inputs-and-assumptions.md) — Date de intrare, protocolul solicitărilor obligatorii și registrul ipotezelor
- [skills/hc-scenario-analysis/references/kpi-compliance.md](skills/hc-scenario-analysis/references/kpi-compliance.md) — Definițiile KPI și cadrul de conformitate cu reglementările
- [skills/hc-scenario-analysis/references/methodology.md](skills/hc-scenario-analysis/references/methodology.md) — Metodologie: LCOH, dispecerizare, optimizare, sensibilitate
- [skills/hc-scenario-analysis/references/report-template.md](skills/hc-scenario-analysis/references/report-template.md) — Structura livrabilului și standardele de prezentare
- [skills/hc-scenario-analysis/references/technology-catalog.md](skills/hc-scenario-analysis/references/technology-catalog.md) — Catalogul tehnologiilor — parametri tehnico-economici impliciți, durate de realizare, constrângeri spațiale
- [skills/pgh-power-bi/SKILL.md](skills/pgh-power-bi/SKILL.reference.md) — Raport Power BI pentru planul de încălzire și răcire (format .pbip)
- [skills/pgh-protokol/SKILL.md](skills/pgh-protokol/SKILL.reference.md) — Protocolul de schimb PGH
- [skills/pgh-scenarijski-dashboard/SKILL.md](skills/pgh-scenarijski-dashboard/SKILL.reference.md) — Tabloul de bord pentru scenarii PGH — legătura cu repository-ul tabloului de bord
- [skills/revizija-dokumenata/SKILL.md](skills/revizija-dokumenata/SKILL.reference.md) — Revizuirea documentelor — verificare forensică a cifrelor, calculelor, ipotezelor și surselor

## Skills opționale
- [graphify/SKILL.md](optional-skills/graphify/SKILL.reference.md) — /graphify
- [graphify/references/add-watch.md](optional-skills/graphify/references/add-watch.md) — Referință graphify: adăugarea unui URL și monitorizarea unui director
- [graphify/references/exports.md](optional-skills/graphify/references/exports.md) — Referință graphify: exporturi suplimentare și test comparativ
- [graphify/references/extraction-spec.md](optional-skills/graphify/references/extraction-spec.md) — Referință graphify: promptul subagentului de extragere
- [graphify/references/github-and-merge.md](optional-skills/graphify/references/github-and-merge.md) — Referință graphify: clonare GitHub și îmbinare între repository-uri
- [graphify/references/hooks.md](optional-skills/graphify/references/hooks.md) — Referință graphify: hook de commit și integrarea nativă CLAUDE.md
- [graphify/references/query.md](optional-skills/graphify/references/query.md) — Referință graphify: interogare, cale, explicație
- [graphify/references/transcribe.md](optional-skills/graphify/references/transcribe.md) — Referință graphify: transcrierea materialelor video și audio
- [graphify/references/update.md](optional-skills/graphify/references/update.md) — Referință graphify: actualizare incrementală și numai grupare
- [project-graph/SKILL.md](optional-skills/project-graph/SKILL.reference.md) — project-graph
- [project-graph/references/document-corpora.md](optional-skills/project-graph/references/document-corpora.md) — Colecții de documente: reguli pentru proiectele REGEA / Novera

## Șabloane Markdown
- [predlosci/gradovi/_PREDLOZAK/ODLUKE.md](predlosci/gradovi/_PREDLOZAK/ODLUKE.md) — ODLUKE — &lt;Grad&gt;
- [predlosci/gradovi/_PREDLOZAK/README.md](predlosci/gradovi/_PREDLOZAK/README.md) — Directorul de lucru al orașului (șablon)
- [predlosci/gradovi/_PREDLOZAK/master-sheet/VERZIJA.md](predlosci/gradovi/_PREDLOZAK/master-sheet/VERZIJA.md) — VERZIJA — copie de referință a registrului Master &lt;Grad&gt;

## Documentație tehnică și istoric
- [CHANGELOG.md](CHANGELOG.md) — Evidența modificărilor

## Control și licențe
- [Localizare / Localisation](../../../LOCALIZATION.md)
- [Glosar / Glossary](../../GLOSSARY.md)
- [Inventar / Inventory (CSV)](../../LOCALIZATION_INVENTORY.csv)
- [Verificări / QA](../../LOCALIZATION_QA.md)
- [LICENCE (original)](../../../LICENCE)
- Graphify: [LICENSE](../../../skills-opcionalno/graphify/LICENSE) · [NOTICE](../../../skills-opcionalno/graphify/NOTICE)
