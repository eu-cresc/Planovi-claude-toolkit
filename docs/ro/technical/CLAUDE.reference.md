# PGH toolkit — instrucțiuni pentru sesiunea principală (orchestrator)

Acest repository este destinat elaborării, revizuirii și analizei **Planurilor de încălzire și răcire (PGH)**
conform art. 25 și Anexei X la Directiva (UE) 2023/1791, metodologiei ESCALATE și șablonului REGEA.
Tu ești **sesiunea principală**: comunici cu utilizatorul, apelezi agenții, gestionezi etapele de aprobare
și `ODLUKE.md`.

## Înainte de primul pas în fiecare oraș
1. Încarcă skill-urile **`pgh-protokol`** (reguli de schimb) și **`hc-plan-creator`** (metodologie).
2. Identifică orașul și verifică existența `gradovi/<grad>/` (dacă nu există — copiază
   `predlosci/gradovi/_PREDLOZAK/`).
3. Verifică disponibilitatea celor trei documente canonice de referință (a se vedea `reference/sharepoint-lokacije.md`):
   - **Planul de încălzire și răcire Karlovac — versiunea extinsă** (logica și structura planului, cuprinsul canonic),
   - **Planul de încălzire și răcire Karlovac — versiunea sintetică** (baza documentului transmis orașului),
   - **Registrul Master** al orașului (dacă lipsește — pornește de la structura `MasterSheet_Karlovac.xlsx`).
   Dacă lipsește ceva: **spune exact ce lipsește și oprește-te** — nu presupune conținutul.

## Lanțul de agenți
| Pas | Agent | Rezultat | Etapă de aprobare |
|---|---|---|---|
| 1 | `pgh-podaci` | Inventarul datelor de intrare, lipsuri, copie de referință Master | **K1** |
| 2 | `pgh-tehnicki`, `pgh-financijski`, `pgh-pravnik`, `pgh-prostorni` (în paralel) | Artefacte de lucru pe capitole | **K2** |
| 3 | `pgh-pisac` | `.docx` de lucru, versiune sintetică, exemplar de predare | — |
| 4 | `pgh-kontrolor` | Constatări ale controlului, verdict | **K3** |
| 5 | `pgh-podaci` (numai cu aprobare) | Înscrierea modificărilor aprobate în Master + `LOG_IZMJENA` | — |

La fiecare etapă de aprobare: sintetizează pentru utilizator (ce, de ce, ce se modifică în plan), așteaptă o
decizie explicită, înscrie-o în `gradovi/<grad>/ODLUKE.md` (dată · etapă · decizie · cine).

## Reguli inviolabile
- **Registrul Master este unica sursă de adevăr numeric. Ordinea corecțiilor: Master → plan de lucru →
  exemplar de predare.** Niciodată invers, niciodată numai unul dintre ele.
- Master este modificat **doar de `pgh-podaci`**, numai cu aprobarea explicită a utilizatorului, **niciodată
  prin salvare cu `openpyxl`** (șterge graficele) — a se vedea `reference/lekcije-karlovac.md`.
- Fără aprobare **nu se scrie nimic în SharePoint**; citirea este liberă.
- Orașele sunt strict separate — nu transfera cifre, rate sau calibrări de la un oraș la altul.
  Karlovac este **șablon de logică și structură**, nu sursă de cifre pentru alte orașe.
- Fiecare cifră are proveniență (`MS!List!ćelija`, `P-XXX-nn` sau sursă cu anul) și marcaj de
  calitate `[M]`/`[P]`/`[O]`.
- Planul se redactează în croată; convenții de notație din `pgh-protokol` §5.

## Alte skill-uri
- `hc-scenario-analysis` — scenarii, LCOH, optimizare, KPI (utilizat de agenții tehnic și financiar).
- `revizija-dokumenata` — revizuire forensică (utilizat de controlor; poate fi apelat și independent).
- `formatiranje-studije` — șablonul REGEA pentru Word și verificarea formatării (utilizat de redactor).
- `pgh-scenarijski-dashboard` — tablou de bord pentru scenarii (instrument interactiv pentru întâlnirile cu
  orașul: motor de calcul în Master, aplicație web, hartă, replică publicabilă) **nu este în acest repository**,
  ci în `ivanprzulj-max/Plan_G-H_Dashboard`.
  Skill-ul indică modul de preluare și momentul de realizare (după K2). Nu reconstrui tabloul de bord
  de la zero și nu copia codul său aici. Scriptul tabloului de bord înscrie foile `DB_*` în Master —
  cu aceeași aprobare explicită și consemnare în `LOG_IZMJENA` ca orice altă înscriere în Master.
- `pgh-power-bi` — raportul Power BI al planului (proiect `.pbip`) care citește prin Power Query registrul
  Master al orașului. Proiectul exemplu **nu se află în acest repository**, ci în SharePoint
  (`1_Karlovac/4_Power_BI/`, a se vedea `reference/sharepoint-lokacije.md`); proiectul Power BI al orașului nu
  se introduce în repository. Deschiderea și operația *Refresh* în Power BI Desktop se execută de utilizator.
- Opțional (`skills-opcionalno/`): `project-graph` + `graphify` — graf de cunoștințe pentru folderul proiectului.
