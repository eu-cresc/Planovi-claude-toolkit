# Evidența modificărilor

## 1.1.2 — 2026-12-14

- Agenți (toți cei șapte din `.claude/agents/`): în antet s-a adăugat câmpul `skills:`, care introduce conținutul complet al competențelor enumerate în contextul agentului la pornire. Anterior, textul agentului preciza „Înainte de lucru, încarcă skill-ul …”, dar în rândul `tools:` nu exista instrumentul `Skill`, astfel că agenții lucrau fără protocol. Rândul `tools:` nu a fost modificat.
  - `pgh-podaci`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-tehnicki`: `pgh-protokol`, `hc-scenario-analysis`, `hc-plan-creator`
  - `pgh-financijski`: `pgh-protokol`, `hc-scenario-analysis`
  - `pgh-pravnik`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-prostorni`: `pgh-protokol`
  - `pgh-pisac`: `pgh-protokol`, `hc-plan-creator`, `formatiranje-studije`
  - `pgh-kontrolor`: `pgh-protokol`, `revizija-dokumenata`, `hc-plan-creator`
- Paragraful introductiv al fiecărui agent: „Înainte de lucru, încarcă skill-ul/skill-urile …” a fost înlocuit cu „Competențele … sunt deja încărcate” (respectiv „Competența … este deja încărcată”), împreună cu o instrucțiune de protecție — dacă textul competenței nu se află în context, agentul citește înainte de a lucra, cu instrumentul Read, fișierul `SKILL.md` (în `.claude/skills/<naziv>/` din proiect sau în directorul utilizatorului), unde se află și directoarele `references/` și `scripts/` la care competența face trimitere.
- Competența `revizija-dokumenata`: a fost eliminată secțiunea „Referințe detaliate”, care făcea trimitere la trei fișiere inexistente în repository (`references/financijski-pokazatelji.md`, `references/eu-i-hbor-provjere.md`, `references/kontrolna-lista.md`). Conținutul acestor fișiere nu a fost înlocuit.
- Competența `pgh-protokol`: completată cu reguli care până atunci existau numai în versiunea de lucru a autorului.
  - §1: directorul `gis/` (`ulazni/` și `izlazni/`) în structura directorului de lucru — acesta era deja indicat de agentul `pgh-prostorni`; structura existentă a directoarelor proiectului are prioritate față de schema `gradovi/<grad>/`.
  - §3: la etapa de aprobare K2 se aprobă atât aria de acoperire a rețelei, cât și traseele.
  - §8 nou, „Reguli rezultate din corecții”: modificarea registrului Master și a planului pe grupuri, cu aprobare; scrierea în .xlsx/.docx numai prin COM; procesele Office nu se opresc; verificarea fișierului .docx cu modificări urmărite pe baza `word/document.xml`; responsabil și termen pentru aspectele nerezolvate; un singur registru Master oficial; straturi GIS într-o locație comună a proiectului.
- Ghidurile (`docs/UPUTE_ZA_KORISTENJE.md` și `.docx`): identificatorul versiunii 1.1.2; conținutul ghidului nu a fost modificat.

## 1.1.1 — 2026-12-07

- Corectarea competenței `pgh-power-bi` (adăugată la 2 noiembrie 2026, după versiunea 1.0, fără înregistrare în această evidență): făcea trimitere la un șablon din directorul `power-bi/karlovac/` „în acest repository”, deși directorul respectiv nu existase niciodată. Acum face trimitere la proiectul demonstrativ de pe SharePoint (`1_Karlovac/4_Power_BI/`) și precizează că este un exemplu de structură și metodă de lucru, nu un șablon gata de utilizare.
- `pgh-power-bi`: regulă nouă — proiectul Power BI al orașului nu se introduce în repository, iar cache-ul `cache.abf` (datele încărcate) și setările locale nu se copiază și nu se distribuie. Procedura pentru un oraș nou a fost completată: copiere fără cache, calea către registrul Master în parametrul `MasterSheetPath`, eliminarea valorilor introduse direct în interogare, refacerea `UPUTE.txt`. Două observații legate de un singur oraș au fost generalizate.
- Competența a fost introdusă în `README.md`, `CLAUDE.md` și ghiduri (`docs/UPUTE_ZA_KORISTENJE.md` și `.docx`, versiunea 1.1.1); în `reference/sharepoint-lokacije.md` s-a introdus un rând pentru proiectul Power BI.
- `.gitignore`: `**/.pbi/` și `*.pbix`.
- Licență: **EUPL-1.2**, titularul drepturilor REGEA — fișierul `LICENCE` (text oficial în engleză) și secțiunea „Licență” din `README.md`. Competența opțională `graphify` este lucrarea unor terți și rămâne sub propria licență (Apache-2.0).
- `reference/sharepoint-lokacije.md`: site-ul este menționat după denumire, fără adresă web (repository-ul este public); s-au adăugat indicații privind localizarea fișierelor după nume.

## 1.1 — 2026-12-07

- Legătura cu **tabloul de bord al scenariilor** planului de încălzire și răcire. Tabloul de bord (motorul în registrul Master, aplicația web locală, harta extinderii SACET, replica publicabilă, comanda `/pgh-dashboard`) se menține într-un repository separat [`ivanprzulj-max/Plan_G-H_Dashboard`](https://github.com/ivanprzulj-max/Plan_G-H_Dashboard); codul acestuia **nu se copiază** în acest repository.
- Competență nouă `pgh-scenarijski-dashboard`: indică repository-ul respectiv, momentul realizării tabloului în flux (după K2), datele necesare de la agenți și regulile aplicabile (datele orașului în afara repository-ului, înscrierea motorului în registrul Master numai cu aprobare și înregistrare în `LOG_IZMJENA`).
- `README.md`, `CLAUDE.md` și ghidurile (`docs/UPUTE_ZA_KORISTENJE.md` și `.docx`, versiunea 1.1): secțiune, respectiv capitol nou, *Tabloul de bord pentru scenariile planului*.

## 1.0 — 2026-11-02

- Prima versiune a repository-ului.
- Competențe preluate din baza personală a lui I. Pržulj (claude.ai): `hc-plan-creator`, `hc-scenario-analysis`, `pgh-protokol`, `revizija-dokumenata`, `formatiranje-studije`; opțional `project-graph` și `graphify`.
- `pgh-protokol`: adăugarea agentului `pgh-prostorni` (director `radni/prostorni/`, prefix `P-PRO-`, participare la K2) — aliniere la practica Karlovac.
- Agenții `pgh-*` (7): **reconstruiți** din protocol și artefactele de lucru ale agenților de pe SharePoint (`1_Karlovac/8_Radno/`, `7_Prostorna_analiza/`, `5_Plan_G&H/Radno/VERZIJA.md`), deoarece definițiile originale nu au fost găsite nici în baza de competențe, nici pe SharePoint. Aceștia trebuie analizați și, dacă este necesar, înlocuiți cu originalele.
- Adăugarea `CLAUDE.md`, a referințelor, șablonului directorului de lucru, scripturilor și ghidurilor.

*Traducere de referință a documentului original în croată CHANGELOG.md; înregistrările descriu modificările upstream, nu versiunea de localizare.*
