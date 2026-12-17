# PGH toolkit — Planuri de încălzire și răcire (competențe și agenți Claude)

[Hrvatski](README.md) | [English](README.en.md) | Română

Competențe și agenți pentru **elaborarea, revizuirea și analiza planurilor de încălzire și răcire (PGH)**, în conformitate cu articolul 25 și anexa X la Directiva (UE) 2023/1791, metodologia proiectului ESCALATE și șablonul REGEA. Dezvoltat pe baza Planului de încălzire și răcire al municipiului Karlovac.

**Ghid de utilizare (document independent):** [versiunea în limba română, Markdown](docs/ro/UPUTE_ZA_KORISTENJE.md) · [Ghid Word în română](docs/ro/UPUTE_ZA_KORISTENJE.docx) · [documentul Word original în croată](docs/UPUTE_ZA_KORISTENJE.docx) · [Markdown original](docs/UPUTE_ZA_KORISTENJE.md).

## Pornire rapidă (Claude Code)

```bash
git clone https://github.com/ivanprzulj-max/Planovi-claude-toolkit.git
cd Planovi-claude-toolkit
claude
```

În Claude Code, comanda `/agents` trebuie să afișeze șapte agenți `pgh-*`. Detaliile și variantele alternative (Claude Desktop, claude.ai) sunt descrise în ghid.

## Tabloul de bord pentru scenarii (repository separat)

Tabloul de bord interactiv al planului — cursoare → recalculare în registrul Master al orașului → grafice, investiții și harta extinderii sistemului centralizat de alimentare cu energie termică; aplicație web locală și replică publicabilă — **nu este inclus în acest repository**. Codul, instrucțiunile și comanda `/pgh-dashboard` sunt menținute într-un singur loc: **[ivanprzulj-max/Plan_G-H_Dashboard](https://github.com/ivanprzulj-max/Plan_G-H_Dashboard)**.

```powershell
git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard
```

Apoi faceți dublu clic pe `Postavi.cmd` și, în Claude Code deschis în acest director, introduceți `/pgh-dashboard <grad>`. Momentul utilizării în flux (după K2) și regulile aplicabile sunt descrise în competența `pgh-scenarijski-dashboard` și capitolul *Tabloul de bord pentru scenariile planului* din ghid.

## Conținut

| Director | Rol |
|---|---|
| `CLAUDE.md` | Instrucțiuni pentru sesiunea principală: lanțul de agenți, etapele decizionale K1–K3, regulile obligatorii |
| `.claude/skills/` | `hc-plan-creator`, `hc-scenario-analysis`, `pgh-protokol`, `revizija-dokumenata`, `formatiranje-studije`, `pgh-scenarijski-dashboard` (legătură cu repository-ul dashboardului), `pgh-power-bi` (raport Power BI pe baza registrului Master; exemplu pe SharePoint) |
| `.claude/agents/` | `pgh-podaci`, `pgh-tehnicki`, `pgh-financijski`, `pgh-pravnik`, `pgh-prostorni` (GIS), `pgh-pisac`, `pgh-kontrolor` |
| `skills-opcionalno/` | `project-graph`, `graphify` (graf de cunoștințe pentru directorul proiectului) |
| `reference/` | Locațiile documentelor de referință oficiale pe SharePoint; lecții din planul Karlovac |
| `predlosci/gradovi/_PREDLOZAK/` | Șablonul directorului de lucru al unui oraș nou |
| `skripte/` | Instalare (Windows/macOS/Linux), împachetare a competențelor în ZIP, generare ghid DOCX |
| `docs/` | Instrucțiuni de utilizare |
| `LICENCE` | Licența EUPL-1.2 (textul oficial în engleză) |

## Documente de referință oficiale (SharePoint, site-ul EUProjekti)

`LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/1_Karlovac/`

- `5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx` — versiune extinsă (logica și structura planului).
- `6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx` — versiune sintetică (baza documentului pentru oraș).
- `5_Plan_G&H/MasterSheet_Karlovac.xlsx` — registrul Master (fiecare plan trebuie să aibă propriul registru).

Datele orașelor, planurile, registrele Master și proiectele Power BI ale orașelor **nu se includ în acest repository**; versiunile oficiale se păstrează pe SharePoint.

## Trei reguli obligatorii

1. Registrul Master este sursa unică a datelor numerice: corecția se face mai întâi în Master, apoi în plan.
2. Numai `pgh-podaci` poate modifica Master-ul, exclusiv cu aprobare explicită și niciodată prin salvare cu `openpyxl`.
3. Orașele sunt strict separate; Karlovac este un model de abordare, nu o sursă de date numerice.

## Licența

```
Copyright © 2026 REGEA — Regionalna energetsko-klimatska agencija Sjeverozapadne Hrvatske
Licensed under the EUPL
```

Competențele, agenții, șabloanele, scripturile și documentația din acest repository sunt disponibile sub **Licența publică a Uniunii Europene, versiunea 1.2 (EUPL-1.2)**. Textul integral în engleză se află în [LICENCE](LICENCE). Textele cu aceeași valoare în croată și în celelalte limbi oficiale ale UE se găsesc în anexa la Decizia de punere în aplicare (UE) 2017/863 a Comisiei: <https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=CELEX:32017D0863>.

Pe scurt: pachetul poate fi utilizat, modificat și distribuit. Distribuirea unei versiuni originale sau modificate se face sub aceeași licență (sau una desemnată compatibilă de EUPL), împreună cu codul sursă și menținerea notificărilor privind drepturile de autor și licența. Pachetul este oferit „ca atare”, fără garanții. Textul licenței prevalează asupra acestui rezumat.

Licența se aplică acestui repository. Datele orașelor, planurile, registrele Master și proiectele Power BI ale orașelor nu sunt incluse.

Competența opțională `skills-opcionalno/graphify/` aparține unor terți și este disponibilă sub licența Apache-2.0 (a se vedea `LICENSE` și `NOTICE` din directorul respectiv).

*Traducere în limba română a documentului original în croată; identificatorii tehnici și denumirile fișierelor sunt păstrate.*


[Stadiul localizării și limite](LOCALIZATION.md) · [RO–EN–HR glossary](docs/GLOSSARY.md).

**Documentație tehnică v0.2:** [Index RO](docs/ro/technical/INDEX.md) · [Localizare / Localisation](LOCALIZATION.md)
