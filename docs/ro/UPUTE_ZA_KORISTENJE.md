---
title: "PGH toolkit — ghid de utilizare"
subtitle: "Competențe și agenți pentru elaborarea, revizuirea și analiza planurilor de încălzire și răcire"
author: "REGEA — Departamentul SRE"
date: "Decembrie 2026, versiunea 1.1.2"
lang: ro
toc-title: "Cuprins"
---

*Traducere a ghidului original în limba croată, [UPUTE_ZA_KORISTENJE.md](../UPUTE_ZA_KORISTENJE.md). Fluxul descrie Claude, nu o versiune deja validată pentru ChatGPT.*

# Scopul acestui pachet

PGH toolkit este un ansamblu de **competențe (skills)** (instrucțiuni scrise pe care Claude le încarcă pentru anumite sarcini) și **agenți** (asistenți specializați care realizează o parte a planului), destinat elaborării planurilor de încălzire și răcire conform articolului 25 din Directiva (UE) 2023/1791, metodologiei ESCALATE și șablonului REGEA.

Pachetul a fost dezvoltat pe baza **Planului de încălzire și răcire al municipiului Karlovac** (primul de acest fel în Croația). Acesta transferă *metoda de lucru*, nu valorile numerice: fiecare oraș are propriul registru Master și propriile date.

Pachetul nu înlocuiește discernământul expertului. Claude pregătește, calculează, redactează și controlează; dumneavoastră decideți la trei etape de aprobare (K1, K2, K3) și aprobați fiecare înscriere în registrul Master.

## Conținutul pachetului

**Competențe** (directorul `.claude/skills/`):

| Competență | Scop |
|---|---|
| `hc-plan-creator` | Elaborare (DRAFT), revizuire (REVISE), audit (AUDIT); structură de referință; listă de verificare EED |
| `hc-scenario-analysis` | Scenarii A/B/C, potențial tehnic, LCOH, optimizare cu cost minim, KPI și statutul sistemului eficient de încălzire centralizată; modelul Python `lcoh_model.py` |
| `pgh-protokol` | Reguli comune ale lanțului de agenți: director de lucru, schema artefactelor, marcaje [M]/[P]/[O], etape de aprobare, reguli de înscriere în Master |
| `revizija-dokumenata` | Verificare aprofundată a valorilor, calculelor, ipotezelor și surselor |
| `formatiranje-studije` | Șablon Word REGEA (Calibri, titluri numerotate, legende) și script de verificare a formatării |
| `pgh-scenarijski-dashboard` | Legătură cu tabloul de bord al scenariilor planului, menținut într-un repository separat (capitolul *Tabloul de bord pentru scenariile planului*) |
| `pgh-power-bi` | Raport Power BI al planului (proiect .pbip), care citește Master-ul orașului: reguli, procedura pentru oraș nou, diagnostic; exemplu pe SharePoint |

Opțional (`skills-opcionalno/`): `project-graph` și `graphify` — graf de cunoștințe pentru directorul proiectului (*din ce document provine această valoare?*).

**Agenți** (directorul `.claude/agents/`):

| Agent | Domeniu | Capitolele planului de referință |
|---|---|---|
| `pgh-podaci` | Date de intrare, lacune, instantaneu al datelor și **singurul agent autorizat să înscrie în Master** | Baza tuturor capitolelor |
| `pgh-tehnicki` | Necesar, potențial SRE și căldură reziduală, fișe de măsuri, scenarii, bilanț SACET, rețea electrică | 3, 4, 5 |
| `pgh-financijski` | CAPEX/OPEX, LCOH la nivel de sistem, tarif, sprijin, modele de finanțare, analiză cost-beneficiu | 6 |
| `pgh-pravnik` | Legislație UE și națională, statutul SACET eficient, fezabilitate juridică | 1.3, 1.4, 2 |
| `pgh-prostorni` | GIS: straturi, zone, trasee și optimizarea rețelei, restricții, hărți | 3.2, 4.4 |
| `pgh-pisac` | Redactarea planului DOCX, versiunea sintetică, exemplarul de predare | Întregul plan |
| `pgh-kontrolor` | Etapa K3: verificare independentă a fiecărei valori, verdict | Întregul plan |

**Alte fișiere:** `CLAUDE.md` (instrucțiuni pentru sesiunea principală), `reference/sharepoint-lokacije.md` (locația documentelor oficiale), `reference/lekcije-karlovac.md` (reguli rezultate din erorile identificate la Karlovac), `predlosci/gradovi/_PREDLOZAK/` (director de lucru al orașului nou), `skripte/` (instalare și împachetare).

# Trei documente de referință indispensabile pe SharePoint

Echipa originală lucrează pe același SharePoint (site-ul **EUProjekti**, directorul `LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/`). Înainte de orice activitate asupra unui plan, Claude trebuie să aibă acces la:

1. **Planul de încălzire și răcire Karlovac — versiunea extinsă**  
   `1_Karlovac/5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx`  
   Esențial pentru înțelegerea logicii planului și a structurii de referință a capitolelor.
2. **Planul de încălzire și răcire Karlovac — versiunea sintetică**  
   `1_Karlovac/6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx`  
   Bază pentru documentul destinat orașului.
3. **Registrul Master**  
   `1_Karlovac/5_Plan_G&H/MasterSheet_Karlovac.xlsx`  
   Baza tuturor analizelor. **Fiecare plan trebuie să aibă propriul registru Master**, construit după structura Karlovac, dar cu datele orașului respectiv.

> Dacă Claude nu poate găsi unul dintre aceste documente, trebuie să semnaleze problema și să se oprească. Dacă în schimb presupune conținutul, întrerupeți activitatea și remediați accesul.

# Cerințe prealabile

| Cerință | De ce | Observație |
|---|---|---|
| Licență Claude (Team/Enterprise sau Pro/Max) | Claude Code și competențe | Verificați cu responsabilul AI ce licență v-a fost alocată |
| **Claude Code** (recomandat) sau Claude Desktop | Lanțul complet funcționează în Claude Code | Instalare: documentația oficială Anthropic (code.claude.com) |
| Acces SharePoint EUProjekti | Documente de referință | Același acces ca pentru lucrul manual |
| Conector Microsoft 365 în Claude | Citire SharePoint de către Claude | Activare în setările conectorilor |
| Python 3.11+ cu biblioteci | Calcule, citire XLSX/DOCX | A se vedea mai jos |
| Windows + Microsoft Excel | **Înscriere** în Master (Excel COM) | Numai pentru cei care scriu în Master |

Biblioteci Python (o singură dată, în linia de comandă):

```bash
pip install openpyxl python-docx pandas numpy scipy pywin32
```

Pentru GIS (numai când realizați analiză spațială):

```bash
pip install geopandas shapely networkx pyogrio
```

> Anthropic modifică periodic pașii de instalare și denumirile meniurilor din aplicațiile Claude. Dacă ghidul nu corespunde cu ceea ce vedeți, urmați documentația oficială actuală și semnalați diferența pentru actualizarea ghidului.

# Descărcarea pachetului

**Varianta A — Git (recomandat, ușor de actualizat):**

```bash
git clone https://github.com/ivanprzulj-max/Planovi-claude-toolkit.git
```

Actualizarea ulterioară: rulați `git pull` în directorul repository-ului.

**Varianta B — fără Git:** pe pagina GitHub a repository-ului, *Code → Download ZIP*, apoi dezarhivați, de exemplu în `C:\Users\<ime>\Planovi-claude-toolkit`.

# Încărcarea competențelor și agenților

Există trei metode. Alegeți una.

## Metoda 1 — Claude Code, din directorul repository-ului (recomandată)

Cea mai simplă și fiabilă metodă: nu se instalează nimic, totul se încarcă din director.

1. Deschideți linia de comandă (PowerShell) în directorul repository-ului.
2. Porniți `claude`.
3. Claude Code încarcă automat `CLAUDE.md`, competențele din `.claude/skills/` și agenții din `.claude/agents/`.
4. Verificați: introduceți `/agents`; trebuie să vedeți șapte agenți `pgh-*`. Întrebați: *Ce competențe ai pentru planurile de încălzire și răcire?* Claude trebuie să enumere competențele din tabelul inițial.

## Metoda 2 — Claude Code, instalare la nivel de utilizator

Dacă doriți ca agenții și competențele să fie disponibile în **orice** director de lucru:

```bash
powershell -ExecutionPolicy Bypass -File skripte\instaliraj.ps1
```

(macOS/Linux: `bash skripte/instaliraj.sh`; adăugați `-Opcionalno` / `--opcionalno` pentru project-graph și graphify.) Scriptul copiază fișierele în `%USERPROFILE%\.claude\agents` și `%USERPROFILE%\.claude\skills`. Reluați după fiecare `git pull`.

## Metoda 3 — Claude Desktop / claude.ai (numai competențe)

Dacă nu utilizați Claude Code:

1. Împachetați competențele: `python skripte/zapakiraj_skillove.py` — în `dist/` se creează câte un ZIP pentru fiecare competență.
2. În aplicația Claude, deschideți setările competențelor (*Settings → Capabilities → Skills* sau echivalentul versiunii dvs.) și încărcați fiecare ZIP.
3. Creați un **Project** pentru fiecare oraș. În Project knowledge includeți: versiunile sintetică și extinsă ale planului Karlovac (sau linkuri prin conectorul SharePoint), registrul Master al orașului și conținutul `CLAUDE.md` și `reference/lekcije-karlovac.md`, ca instrucțiuni de proiect.

> **Limitarea metodei 3:** definițiile agenților (`.claude/agents/`) sunt destinate Claude Code. În Claude Desktop / claude.ai, lanțul de agenți nu funcționează automat; coordonați manual K1–K3, câte o conversație pe etapă, salvând artefactele ca fișiere. Verificați în documentația actuală dacă versiunea Claude Desktop (Cowork) acceptă încărcarea agenților.

# Conectarea la SharePoint

1. Activați în Claude conectorul **Microsoft 365** și autentificați-vă cu contul REGEA.
2. Verificare: *Găsește pe SharePoint MasterSheet_Karlovac.xlsx și spune-mi numărul de foi.*
3. Dacă utilizați sincronizarea OneDrive a directorului `2_Planovi`, Claude Code poate lucra pe copia locală sincronizată; atenție: sincronizarea poate schimba fișierele și fără intervenția dumneavoastră. **Scrierea pe SharePoint fără aprobare este interzisă** atât pentru Claude, cât și pentru agenți.

# Elaborarea unui plan nou — pas cu pas

## Pasul 0 — pregătire

1. Creați pe SharePoint directorul orașului după modelul Karlovac (`1_Ulazni_podaci`, …, `8_Radno`; vezi `reference/sharepoint-lokacije.md`).
2. Local, copiați `predlosci/gradovi/_PREDLOZAK` în `gradovi/<grad>` (ex. `gradovi/rijeka`). Directorul `gradovi/` nu se trimite în GitHub; versiunea oficială rămâne pe SharePoint.
3. Porniți `claude` în directorul repository-ului.

Exemplu de mesaj inițial:

> Elaborăm Planul de încălzire și răcire pentru municipiul Rijeka. Directorul de lucru este `gradovi/rijeka`. Directorul SharePoint este `2_Planovi/3_Rijeka`. Încarcă pgh-protokol și hc-plan-creator, verifică disponibilitatea celor trei documente de referință și spune-mi ce lipsește.

## Pasul 1 — date de intrare (etapa K1)

> Pornește agentul pgh-podaci: inventarul tuturor datelor de intrare pentru Rijeka, lista lacunelor cu metode propuse de compensare și proiectul solicitării către municipalitate. Oprește-te la K1.

Analizați inventarul. Decideți ce metode de completare a lacunelor acceptați și ce solicitați municipalității. Formulați explicit decizia; sesiunea principală o înscrie în `ODLUKE.md`.

## Pasul 2 — analiza (etapa K2)

> Conform deciziei K1, pornește în paralel pgh-tehnicki, pgh-financijski, pgh-pravnik și pgh-prostorni pentru capitolele 1–6. La final, prezintă sinteza pentru K2: scenarii, mixul de surse în anii de referință, matricea de conformitate cu criteriile SACET eficient, pragul de sprijin și fezabilitatea juridică.

La K2 selectați scenariul țintă și combinația de măsuri. Nimic nu se înscrie în plan înaintea acestei decizii.

## Pasul 3 — redactarea

> Pornește pgh-pisac: redactează planul de lucru după structura planului extins Karlovac, din artefactele aprobate. Apoi întocmește versiunea sintetică după modelul Plan_G&H_Karlovac_sazeto.

## Pasul 4 — controlul (etapa K3)

> Pornește pgh-kontrolor pentru planul de lucru și registrul Master — verificare K3 integrală.

Planul poate fi transmis municipalității numai dacă rezultatul controlului are **0 neconformități blocante** și este pregătit un exemplar curat pentru predare (fără comentarii și modificări urmărite; verificat prin numărare).

## Pasul 5 — corecții în registrul Master

Când agentul constată o eroare în Master, **propune** corecția (`radni/podaci/master-sheet-prijedlozi.md`). Sesiunea principală sintetizează ce se modifică, de ce și ce se schimbă în plan. Numai după aprobarea explicită *Da, înscrie* agentul `pgh-podaci` face înscrierea (Excel COM, cu evidență în foaia `LOG_IZMJENA`). Ordinea este întotdeauna **Master → plan de lucru → exemplar pentru predare**.

# Alte sarcini tipice

**Revizuire după observațiile municipalității:**

> Municipalitatea a transmis observații (fișierul …). Aplică hc-plan-creator, fluxul REVISE: stabilește mai întâi ce observații necesită modificarea Master-ului, propune-mi modificările și, după aprobare, actualizează planul de lucru, versiunea sintetică și prezentarea. Înregistrează fiecare modificare în evidența modificărilor.

**Numai audit:**

> Aplică hc-plan-creator, fluxul AUDIT, pentru planul … și registrul Master … Prezintă rezultatele structurat: neconcordanțe plan–Master, inconsistențe interne, lacune față de EED, abateri de la șablon.

**Numai analiză:**

> Aplică hc-scenario-analysis: pentru SACET al orașului … calculează LCOH pentru opțiuni (biomasă, pompă de căldură pe ape uzate, geotermie), cu și fără sprijin, și verifică statutul sistemului eficient în perioada 2028–2050.

**Formatare:**

> Aplică formatiranje-studije pentru `plan/Plan_G&H_<grad>.docx` și pornește verificarea.

**Raport Power BI** (necesită Power BI Desktop; dumneavoastră deschideți și executați *Refresh*):

> Aplică pgh-power-bi: realizează raportul Power BI al planului pentru orașul … după proiectul demonstrativ de pe SharePoint (`1_Karlovac/4_Power_BI`), apoi compară valorile-cheie cu Master.

# Tabloul de bord pentru scenariile planului

Planul poate fi însoțit de un **tablou de bord al scenariilor**: instrument interactiv pentru întâlnirile cu municipalitatea și părțile interesate. Cursoarele modifică rata renovării energetice, extinderea SACET și implementarea măsurilor; tabloul oferă imediat acoperirea necesarului din SRE, investițiile pe responsabili, costul căldurii și harta extinderii rețelei termice. Calculele sunt realizate în Master-ul orașului, în foile suplimentare `DB_*` care doar citesc foile existente.

Tabloul **nu este inclus în acest pachet**. Codul, instrucțiunile și comanda Claude Code sunt menținute într-un repository separat, astfel încât să existe o singură versiune verificată a regulilor de calcul: <https://github.com/ivanprzulj-max/Plan_G-H_Dashboard>.

| Pas | Ce trebuie făcut |
|---|---|
| 1 | Clonați repository-ul **în afara OneDrive**: `git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard` |
| 2 | Dublu clic pe `Postavi.cmd`: creează mediul Python și execută întregul flux pe un oraș fictiv; trebuie să se încheie cu șase bife și mesajul *Sve radi* (Totul funcționează) |
| 3 | Deschideți directorul în Claude Code și introduceți `/pgh-dashboard <grad>`: Claude ghidează deciziile, construirea motorului pe o copie a Master-ului, cartografierea și publicarea |

Necesare: Windows, Microsoft Excel (desktop), Python 3.12 sau ulterior, Git și Claude Code.

**Când:** după etapa K2, când Master-ul conține măsurile, costurile și scenariul țintă. Harta necesită straturile GIS din analiza spațială (`pgh-prostorni`): rețea termică, locațiile și traseele măsurilor, zone de extindere.

**Regulile sunt aceleași ca pentru plan:**

- Datele orașului nu intră în niciunul dintre repository-uri: definiția, parametrii, harta și replica se păstrează în directorul orașului pe SharePoint.
- Înscrierea motorului în Master-ul oficial constituie o modificare a acestuia: listă de modificări, aprobare explicită, copie de siguranță, înregistrare în `LOG_IZMJENA`. Construirea și verificările se efectuează pe o copie din afara OneDrive.
- După fiecare revizuire a Master-ului, motorul se reconstruiește, iar replica se republică.
- Tabloul este destinat comparației scenariilor și dialogului cu părțile interesate, nu înlocuirii calculelor din plan.

În acest pachet, competența `pgh-scenarijski-dashboard` doar direcționează Claude către repository-ul respectiv și aceste reguli.

# Regulile de aur

1. **Registrul Master este sursa unică a datelor numerice.** Fiecare valoare din plan trebuie urmărită până la o celulă Master, ID-ul unei ipoteze sau o sursă citată cu anul.
2. **Întâi Master, apoi plan.** Niciodată invers, niciodată numai unul.
3. **Numai `pgh-podaci` modifică Master, exclusiv cu aprobare explicită**, și niciodată prin salvare cu `openpyxl` (graficele pot fi pierdute).
4. **Orașele sunt strict separate.** Karlovac este model de logică și structură, nu sursă de date.
5. Marcaje de calitate: [M] măsurat; [P] modelat (cu metoda); [O] aspect nerezolvat. Un aspect nerezolvat nu se completează niciodată cu o valoare aparent convingătoare.
6. **Etapele de aprobare sunt obligatorii.** Agentul se oprește și așteaptă decizia dumneavoastră.
7. **Fără aprobare nu se scrie nimic pe SharePoint.**
8. **Document de lucru ≠ exemplar de predare.** Municipalității i se transmite numai o versiune curată.
9. Verificați întotdeauna afirmațiile juridice, pragurile și prețurile într-o **sursă primară datată** — reglementările se schimbă.

# Probleme frecvente

| Problemă | Cauză / soluție |
|---|---|
| `/agents` nu afișează agenții pgh | Claude Code nu a fost pornit din directorul repository-ului sau nu ați executat scriptul de instalare (metoda 2). Reporniți Claude Code. |
| Claude nu găsește fișierele de pe SharePoint | Conectorul Microsoft 365 nu este activat sau nu aveți acces la director. |
| După înscrierea în Master au dispărut graficele | Fișierul a fost salvat cu openpyxl. Restaurați copia de siguranță; repetați înscrierea cu Excel COM. |
| Agentul inventează o valoare | Opriți. Valoarea fără proveniență este o eroare; cereți marcajul `[O]` și o solicitare de date către municipalitate. |
| Planul și Master-ul nu concordă | Stabiliți care este corect; corectați mai întâi Master-ul, apoi planul. |
| `pywin32` / Excel COM nu funcționează | Necesită Windows cu Excel instalat. Înscrierea în Master trebuie realizată de un coleg care dispune de acestea. |
| Legendele figurilor afișează *Slika 44.6* | Câmp STYLEREF dublu — eliminați al doilea câmp (F9 nu rezolvă). |

# Întreținerea pachetului

- Pachetul se menține pe GitHub. Pentru propunerea unei modificări a unui skill sau agent: ramură nouă și pull request, cu descriere scurtă a modificării și justificării (ex. lecție nouă din controlul unui plan).
- Adăugați lecțiile noi în `reference/lekcije-karlovac.md` (sau fișier separat pentru fiecare oraș).
- Nu includeți în repository datele orașelor, registrele Master, planurile sau proiectele Power BI ale orașelor; acestea rămân pe SharePoint.
- Înregistrați fiecare modificare în `CHANGELOG.md`.

# Anexă — sinteză rapidă

```
claude            pornire din directorul repository-ului
/agents           lista agenților

K1  pgh-podaci    inventar date de intrare, lacune
    -> DECIZIA DUMNEAVOASTRĂ
K2  tehnic / financiar / juridic / spațial
    -> scenarii, măsuri -> DECIZIA DUMNEAVOASTRĂ
    pgh-pisac     plan de lucru + versiune sintetică
K3  pgh-kontrolor verdict (0 neconformități blocante)
    -> DECIZIA DUMNEAVOASTRĂ
    pgh-podaci    înscriere în Master + LOG_IZMJENA
                  (numai cu aprobare)

Corecție: Master -> plan de lucru -> exemplar de predare

Dashboard: repository separat Plan_G-H_Dashboard
           Postavi.cmd -> /pgh-dashboard <grad>
```
