---
name: pgh-protokol
description: Protocol comun de schimb pentru lanțul de agenți care elaborează planul de încălzire și răcire (PGH) — structura directorului de lucru, schema artefactului de lucru, registrul ipotezelor, etichete de calitate a datelor, etape de aprobare, reguli de înscriere în registrul Master și în SharePoint, convenții croate de redactare. Se încarcă în fiecare agent PGH. Se utilizează când se elaborează un plan de încălzire și răcire în lanțul de agenți.
---

# Protocolul de schimb PGH

Acest protocol este comun tuturor agenților din lanțul de elaborare a PGH. El nu descrie *ce* analizează fiecare agent — acest lucru este stabilit în definiția fiecărui agent — ci **cum sunt predate rezultatele către următorul agent**.

**Motivul existenței protocolului:** subagenții nu partajează contextul. Fiecare începe cu un context gol și transmite sesiunii principale numai un rezumat. Dacă următorul agent ar lucra pe baza unui rezumat reformulat, valorile numerice s-ar modifica fără a se observa. De aceea, **singurul canal de schimb este fișierul de pe disc**, în schema prevăzută aici.

---

## 1. Directorul de lucru

```
gradovi/<grad>/
├── ulazi/                    # upitnici i sirovi ulazi grada (read-only za sve agente)
├── master-sheet/             # snapshot Master Sheeta + zapis verzije
├── radni/                    # artefakti agenata (jedini kanal razmjene)
│   ├── podaci/
│   ├── tehnicki/
│   ├── financijski/
│   ├── pravni/
│   └── prostorni/
├── gis/                      # ulazni/ (izvoz iz gradskog GIS-a) i izlazni/ (novi slojevi, karte)
├── plan/                     # radna verzija .docx
├── revizija/                 # nalazi kontrolora, registri brojki
└── ODLUKE.md                 # dnevnik kapija i odluka korisnika
```

> **Structura existentă are prioritate** (regula OP-01, §8): schema `gradovi/<grad>/` se aplică numai atunci când proiectul nu are o structură proprie de directoare.
> Dacă are, sesiunea principală specifică în instrucțiunile către agent corespondența (plan, Master, date de intrare, GIS, director pentru constatări), iar agentul lucrează exclusiv în această structură; nu se creează directoare noi conform acestei scheme. Căile din restul protocolului (`radni/…`, `master-sheet/…`, `ODLUKE.md`) sunt atunci interpretate prin această corespondență.

Planul final și registrul Master se află într-o **locație SharePoint partajată (Project ESCALATE)**. Directorul local este un spațiu de lucru, niciodată sursa canonică.

### Instantaneul registrului Master
Registrul Master se preia din SharePoint **o dată pe ciclu** și se salvează ca
`master-sheet/MS_<grad>_<YYYY-MM-DD>_v<n>.xlsx`, împreună cu `master-sheet/VERZIJA.md`
(data preluării, numele fișierului sursă, persoana care l-a modificat ultima dată).
Toți analiștii lucrează cu **același instantaneu**. Nimeni nu îl modifică.
Dacă instantaneul lipsește — activitatea se oprește; nu este o ocazie pentru formularea de ipoteze.

---

## 2. Schema artefactului de lucru

Fiecare agent scrie în `radni/<agent>/<poglavlje>.md` conform acestei scheme. Fără excepție.

```markdown
# <naziv poglavlja iz predloška>
AGENT:     pgh-tehnicki
GRAD:      <grad>
SNAPSHOT:  MS_<grad>_2026-08-25_v14.xlsx
STATUS:    nacrt | za kapiju | odobreno
DATUM:     2026-08-25

## TEKST
<gotov hrvatski tekst za plan — proza koju pisac preuzima gotovo doslovno>

## TABLICE
### T1 — <naziv>
| ... |
Izvor: <MS!List!raspon ili vanjski izvor s godinom>   Kvaliteta: [M] / [P] / [O]

## PRETPOSTAVKE
| ID | Veličina | Vrijednost | Jedinica | Izvor / metoda | Osjetljivost |
|----|----------|-----------|----------|----------------|--------------|
| P-TEH-07 | ... | ... | ... | ... | ±x % → učinak |

## IZVORI
- <naziv, izdavač, godina, poveznica ili MS referenca>

## OTVORENE STAVKE
- <što nedostaje> | tražiti od: <grad / HEP / HERA> | polje u upitniku: <točan naziv>

## PREDAJA
- <agentu> potrebno: <što točno i gdje se nalazi>
```

Etichetele și substituenții schemei originale sunt păstrați mai sus. Secțiunile cuprind, în ordine, textul pentru plan (`TEKST`), tabelele (`TABLICE`), ipotezele (`PRETPOSTAVKE`), sursele (`IZVORI`), aspectele nerezolvate (`OTVORENE STAVKE`) și predarea (`PREDAJA`).

### Reguli inviolabile ale schemei
- **Nicio valoare numerică fără proveniență.** Fiecare valoare din `TEKST` și `TABLICE` trebuie să poată fi urmărită până la o celulă a registrului Master (`MS!List!ćelija`), până la ID-ul ipotezei (`P-XXX-nn`) sau până la o sursă externă citată, cu anul. O valoare fără acestea este un *orphan number* (valoare fără proveniență) și redactorul refuză să o preia.
- **ID-ul ipotezei este permanent.** Odată atribuit, ID-ul nu se schimbă și nu se reutilizează. Prefixe: `P-POD-` (date), `P-TEH-` (tehnic), `P-FIN-` (financiar), `P-PRA-` (juridic), `P-PRO-` (spațial).
- **Eticheta de calitate pentru fiecare tabel și fiecare valoare care nu este măsurată:** `[M]` date măsurate · `[P]` estimare modelată (cu referință la metodă) `[O]` aspect nerezolvat (lipsește, necompletat). O valoare modelată afișată fără etichetă este o eroare, nu o scăpare stilistică.
- **Un aspect nerezolvat nu se completează niciodată cu o valoare care pare convingătoare.** Fie este marcat `[P]` cu metoda de compensare, fie rămâne `[O]`.
- **Nu se suprascrie niciodată artefactul altui agent.** Dacă este necesară o modificare a capitolului altui agent, aceasta se înscrie în propriul artefact sub `PREDAJA`, cu numele agentului.

---

## 3. Etapele de aprobare

Lanțul se oprește în trei puncte. Agentul care ajunge la o etapă de aprobare **nu continuă**, ci transmite un rezumat sesiunii principale și se oprește. Decizia utilizatorului este înscrisă de sesiunea principală în `ODLUKE.md`.

| Etapă de aprobare | Când | Cine a lucrat până în acel moment | Ce se aprobă |
|---|---|---|---|
| **K1 — Date de intrare** | înaintea modelării | pgh-podaci | inventarul datelor, lista lacunelor, metodele de compensare propuse, solicitarea către oraș |
| **K2 — Scenarii** | înaintea redactării | pgh-tehnicki, pgh-prostorni, pgh-financijski, pgh-pravnik | alegerea scenariului, combinația surselor, eșalonarea în timp, acoperirea și traseele rețelei, fezabilitatea juridică |
| **K3 — Predare** | înaintea transmiterii către oraș | pgh-pisac, pgh-kontrolor | constatările controlorului fără aspecte blocante |

---

## 4. Înscrierea în registrul Master și în SharePoint

Registrul Master este **unica sursă de adevăr numeric**, iar ordinea corecțiilor este strictă:
**mai întâi registrul Master, apoi planul.** Niciodată invers, niciodată numai unul dintre ele.

Niciun agent însă nu modifică registrul Master din proprie inițiativă:

1. Agentul care constată necesitatea unei modificări **nu o înscrie**, ci o propune în propriul artefact sub `PREDAJA` și în fișierul centralizator `radni/podaci/master-sheet-prijedlozi.md` (o linie: foaie · celulă · valoare veche · valoare nouă · sursă · motiv).
2. Sesiunea principală verifică propunerile și le sintetizează pentru utilizator — **concis: ce se modifică, de ce și ce se schimbă în plan ca urmare a modificării.**
3. Numai după aprobarea expresă a utilizatorului, înscrierea este efectuată **exclusiv de `pgh-podaci`**.
4. Fiecare înscriere primește o înregistrare în foaia separată `LOG_IZMJENA`:
   `datum · agent · list · ćelija · stara → nova · izvor · odobrio`.
   Foaia se creează dacă nu există. Înregistrarea se adaugă, nu se suprascrie niciodată.
5. O modificare mai importantă în plan (.docx) se marchează printr-un **comentariu Word** la locul modificării (autor: numele agentului), nu printr-o schimbare a textului fără urmă.

**În SharePoint nu se înscrie nimic fără aprobare.** Preluarea (citirea) este liberă.

---

## 5. Convențiile croate

- Numere: `1 586 278,85` — spațiu pentru mii, virgulă pentru zecimale. Niciodată punct pentru separarea miilor.
- Unitățile se înscriu întotdeauna lângă valoare; energia în MWh sau GWh, consecvent în întregul plan, puterea în MW.
- Se diferențiază și se denumesc întotdeauna: căldura **livrată** față de cea **produsă**; energia **primară** față de cea **finală**; **MW termici** față de **MW electrici**.
- Limba de lucru a tuturor artefactelor și a planului este **croata**. Traducerea este o sarcină separată, nu una accesorie.
- Ghilimelele nu se utilizează — se folosește în schimb caractere cursive.

---

## 6. Memorie (pentru agenții care o au)

Se memorează **reguli și modele**, niciodată **valori numerice**.

- Se memorează: metodele de compensare care au trecut revizia, sursele care s-au dovedit utile, erorile recurente, rezultatele fals pozitive, locația șabloanelor și a fișierelor de referință.
- Nu se memorează: nicio valoare dintr-un document al orașului, niciun prag din reglementări sau al unui KPI, niciun preț, niciun nume de persoană. Se reține *unde este scris*, niciodată *ce este scris*.
- O valoare memorată devine depășită și apoi începe să fie folosită ca referință în locul sursei canonice — calea cea mai directă către o constatare falsă și un capitol greșit.
- Cel mult 3 elemente noi pe ciclu. `MEMORY.md` se menține sub 200 de linii; detaliile se mută în subdirectoare.

---

## 7. Mediul Python

Calculele netriviale se efectuează în Python, nu din memorie. **Înaintea apelării unei biblioteci se verifică dacă este instalată** și nu se inventează nume de funcții:

```bash
python3 -c "import openpyxl, docx, pandas, numpy, scipy; print('OK')"
```

- Fișierul `.xlsx` se citește de două ori: `openpyxl.load_workbook(..., data_only=False)` pentru formule și `data_only=True` pentru valori. Diferența dintre ele este o sursă frecventă de constatări.
- Dacă lipsesc `numpy_financial` sau `pulp`: se implementează direct anuitatea, NPV și IRR, iar optimizarea se realizează printr-o procedură greedy sau cu `scipy.optimize.linprog`.

---

## 8. Reguli rezultate din corecții

Regulile rezultate din corecțiile utilizatorului au prioritate față de prezentul protocol. În REGEA acestea sunt păstrate într-o bază internă de cunoștințe (`REGEA_KB\lekcije\pravila.md`), din care provin și identificatorii de mai jos; cei care nu au această bază aplică regulile așa cum sunt redactate aici. Deosebit de importante pentru lanț sunt:
- **OP-01** structura existentă a proiectului (§1).
- **OP-02** modificările registrului Master și ale planului: listă numerotată pe grupuri, aprobare pe grupuri, copie de siguranță și `LOG_IZMJENA` (completează §4).
- **PO-01, OP-04** înscrierea în .xlsx cu grafice și .docx cu câmpuri numai prin COM (`DispatchEx`); openpyxl numai pentru citire (`read_only=True`, `max_row` explicit) (§7); procesele Office nu se opresc niciodată.
- **OP-05** fișierul .docx cu modificări urmărite se verifică în `word/document.xml` (acceptate / respinse).
- **EN-03** `OTVORENE STAVKE` (§2): pe lângă entitatea de la care se solicită datele, se indică responsabilul și termenul legat de etapa de aprobare, fără date inventate.
- **EN-07, PO-02** instrumentele și tablourile de bord calculează într-un singur registru Master canonic.
- **EN-10** straturile GIS: mai întâi locația comună a proiectului și registrul Master, abia apoi un nou export.
