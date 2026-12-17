---
name: revizija-dokumenata
description: Audit de tip forensic al datelor numerice și faptelor dintr-un document — verifică dacă fiecare număr, calcul, ipoteză, sursă și fapt afirmat este coerent intern, corect aritmetic, justificabil logic și verificabil extern. Utilizează ÎNTOTDEAUNA acest skill atunci când utilizatorul solicită verificarea, revizuirea, confirmarea, auditarea, corectura, validarea, „provjeri” (verifică), „revidiraj” (revizuiește), „pregledaj brojke” (verifică cifrele), „je li ovo točno” (este corect acest lucru) sau întreabă dacă valorile/calculul/ipotezele dintr-un document sunt sustenabile — inclusiv planuri de afaceri, studii de fezabilitate, cereri de finanțare UE, modele financiare, rapoarte tehnice, foi de calcul, oferte, contracte cu condiții financiare sau orice document care conține numere. Utilizează-l și când utilizatorul încarcă sau face referire la un document într-un proiect (Project) și solicită controlul calității înainte de depunerea la o bancă, un minister, o agenție a UE sau un client. Declanșează-l chiar dacă utilizatorul spune doar „pogledaj ovo prije nego pošaljem” (verifică acest lucru înainte să îl trimit) sau „je li spremno za slanje” (este pregătit pentru trimitere).
---

# Revizuirea documentelor — verificare forensică a cifrelor, calculelor, ipotezelor și surselor

Acest skill realizează o revizuire sistematică și demonstrabilă a documentului. Scopul nu este o „impresie”, ci o **constatare verificabilă**: fiecare afirmație din raport trebuie asociată cu localizarea exactă în document (capitol, tabel, pagină, celulă) și, după caz, cu recalcularea.

Limba de lucru a constatărilor = limba documentului (croată pentru documente HR/UE-HR, engleză pentru documente UE/internaționale).

---

## 0. Înainte de a începe — stabilește domeniul revizuirii

Dacă utilizatorul nu a precizat, stabilește succint:
- **Destinația documentului** (HBOR/bancă, minister, apel UE, client, uz intern) — determină rigurozitatea și cerințele formale
- **Versiunea/termenul** — este versiunea finală înainte de trimitere?
- **Prioritatea** — revizuire completă sau numai partea financiară

Nu adresa mai mult de o întrebare dacă destinația rezultă clar din context. Dacă este clară — începe imediat.

## 1. Extragere — construiește registrul cifrelor

**Nu citi documentul doar „în minte”. Extrage datele într-o structură.**

1. Citește documentul (`view`, sau, pentru .docx/.xlsx/.pdf, utilizează skill-urile corespunzătoare: `docx`, `xlsx`, `pdf-reading`)
2. Pentru fiecare cifră din document, înregistrează în tabelul de lucru:

| ID | Localizare | Descriere | Valoare | Unitate | Sursă/derivare | Tip |
|----|----------|------|-----------|----------|-------------|-----|

- **Localizare**: capitol + tabel + rând/celulă (de ex. „6.2, Tablica 12, redak 4” — 6.2, tabelul 12, rândul 4)
- **Tip**: `ULAZ` (ipoteză/date externe), `IZRAČUN` (calcul derivat din altele), `NAVOD` (fapt/sursă citată), `REZULTAT` (rezultat-cheie)
- **Sursă/derivare**: formulă sau trimitere la sursă

Salvează registrul în format CSV/XLSX în directorul de lucru — acesta constituie dovada revizuirii și anexa la constatări.

Dacă documentul este mare (>40 pag.), lucrează pe capitole și completează registrul în mod incremental.

## 2. Cinci axe de verificare

Parcurge **toate** axele. Nu omite o axă pentru că „pare în ordine”.

### Axa A — Coerența internă
- Aceeași mărime menționată în mai multe locuri → trebuie să fie identică (de ex. investiția totală în rezumat, în tabelul surselor de finanțare și în proiecția fluxului de numerar)
- Rezumatul/Executive summary față de corpul documentului
- Text față de tabel față de grafic (graficele rămân adesea neactualizate după revizuirea tabelelor)
- Totalurile rândurilor și coloanelor (`suma dijelova = navedeni ukupan iznos`, adică suma părților = valoarea totală declarată)
- Procente: însumează 100 %? Baza de calcul a procentului este consecventă?
- Unități și scări: EUR vs. HRK, mii vs. mil., kWh vs. MWh, m² vs. m³, net vs. brut, cu TVA vs. fără TVA — **aceasta este cea mai frecventă sursă de erori**
- Bază temporală: lunar vs. anual, an calendaristic vs. fiscal, nominal vs. real

### Axa B — Corectitudinea aritmetică
**Recalculează independent fiecare `IZRAČUN`.** Nu te baza pe rezultatul menționat.

Utilizează Python (`bash_tool`) pentru toate calculele netriviale — nu calcula din memorie:

```python
# primjer: provjera anuiteta i DSCR
from numpy_financial import pmt   # ili ručna formula
```

Recalculează obligatoriu (unde există):
- Sumele, subtotalurile, totalurile
- Variațiile procentuale și ponderile
- CAGR, mediile (aritmetică vs. ponderată — verifică dacă este utilizată cea adecvată)
- Anuitățile, graficele de rambursare, dobânzile (verifică metoda de calcul conformă vs. relativă)
- NPV, IRR, perioada de recuperare simplă și actualizată
- DSCR, EBITDA, indicatorii de îndatorare și lichiditate
- Amortizarea (metodă, cote, bază)
- TVA, baza impozabilă, impozitul pe profit
- Calculele energetice (consum specific, economii, factor de utilizare, LCOE)

Toleranță: diferența >0,5 % sau >1.000 EUR (oricare este mai mică) = **CONSTATARE**. Diferențele mai mici se menționează drept „rotunjire” numai dacă sunt într-adevăr rezultatul rotunjirii.

### Axa C — Logica ipotezelor
Pentru fiecare `ULAZ`, pune următoarele întrebări:
- **Este justificată?** Există o propoziție care explică de unde provine valoarea?
- **Este plauzibilă?** Compară cu o valoare de referință de piață, cu anii anteriori și cu proiecte similare
- **Este coerentă cu celelalte ipoteze?** De ex. creșterea prețurilor cu 5 % de la un an la altul, la o inflație de 2 % — de ce?
- **Circularitate ascunsă**: un rezultat care alimentează propria dată de intrare
- **Curbe nerealiste**: grad de ocupare de 85 % din primul an, cost de întreținere zero, 0 % restanțe la încasare, venituri în creștere și costuri constante
- **Lipsa analizei de sensibilitate**: există o analiză a scenariilor pentru 2–3 variabile-cheie? Dacă nu — este o constatare
- **Optimism implicit**: dacă toate ipotezele sunt orientate favorabil, există o distorsiune sistematică și trebuie numită ca atare

Pentru fiecare ipoteză îndoielnică, prezintă un **efect cuantificat**: „dacă gradul de ocupare scade de la 65 % la 55 %, DSCR scade de la 1,32 la 1,08 — sub pragul băncii.”

### Axa D — Surse și referințe
- Fiecare afirmație/cifră externă este atribuită unei surse?
- Sursa este **relevantă** (domeniu, arie geografică și nivel adecvate — național vs. local)?
- Sursa este **actuală**? Semnalează fiecare sursă mai veche de 3 ani; fiecare sursă mai veche de 5 ani constituie o constatare, exceptând datele istorice
- Sursa este **primară**? DZS, Eurostat, HNB, HBOR, minister, situații financiare auditate > agregatoare, bloguri, „industry reports” (rapoarte sectoriale)
- **Sursa juridică** este citată corect din punct de vedere ierarhic: lege → regulament → opinia Administrației Fiscale → jurisprudență; cu numărul NN și versiunea în vigoare
- **Verifică dacă actele normative menționate sunt încă în vigoare** — utilizează `web_search` pentru legi, regulamente, apeluri UE, cote și plafoane
- Există o afirmație fără sursă care ar trebui să aibă una? Este o constatare („afirmație nesusținută”)

### Axa E — Verificabilitatea externă a faptelor
Pentru elementele `NAVOD` care pot fi verificate (statistici, acte normative, parametri tehnici, date de piață, denumiri ale instituțiilor, valori ale ajutoarelor, termene-limită ale apelurilor):
- Verifică prin `web_search` / `web_fetch`
- Înregistrează: valoarea menționată | valoarea verificată | sursa verificării (URL/denumire) | statut
- Statut: `POTVRĐENO` (confirmat) / `ODSTUPANJE` (abatere) / `ZASTARJELO` (depășit) / `NIJE PROVJERLJIVO` (nu poate fi verificat)

Nu inventa confirmări. Dacă verificarea nu este posibilă, scrie `NIJE PROVJERLJIVO` și explică de ce.

## 3. Clasificarea constatărilor

Fiecărei constatări i se atribuie un nivel de severitate:

| Nivel | Criteriu | Acțiune |
|--------|----------|------------|
| **K — Critic** | Modifică concluzia, periclitează aprobarea/eligibilitatea, eroare aritmetică într-un indicator-cheie, referință juridică incorectă, cost neeligibil | Trebuie corectat înainte de trimitere |
| **V — Ridicat** | Incoerență semnificativă, ipoteză-cheie nesusținută, sursă depășită într-un argument-cheie | Corectează înainte de trimitere |
| **S — Mediu** | Incoerență minoră, justificare absentă, sursă slabă dar nu eronată | Corectează dacă timpul permite |
| **N — Scăzut** | Rotunjire, formatarea cifrelor, notație inconsecventă, aspecte stilistice minore | De preferat |

## 4. Formatul constatărilor

Pentru **fiecare** constatare, fără excepție:

```
[K-03] Poglavlje 6.2, Tablica 12, redak "Ukupni prihod god. 3"

NAVEDENO:     412.500 EUR
PROVJERENO:   387.000 EUR
IZRAČUN:      4 jedinice × 150 EUR/noć × 645 noćenja = 387.000 EUR
ODSTUPANJE:   +25.500 EUR (+6,6 %)
UZROK:        Broj noćenja u tablici (645) ne odgovara popunjenosti navedenoj
              u poglavlju 5.4 (65 % × 365 = 237 dana po jedinici).
UČINAK:       DSCR god. 3 pada s 1,28 na 1,19; i dalje iznad praga 1,10,
              ali smanjuje rezervu.
PREPORUKA:    Uskladiti broj noćenja s pretpostavkom popunjenosti iz 5.4 ili
              obrazložiti razliku (npr. produženje sezone) i navesti izvor.
```

Dacă se constată că „nu există nicio eroare, dar lipsește fundamentarea”, utilizează în continuare aceeași structură, cu câmpul PROVJERENO gol și cu UZROK/PREPORUKA clare.

## 5. Structura raportului

1. **Rezumatul constatărilor** — tabel: totalul cifrelor verificate, numărul de constatări pe niveluri, evaluarea într-o propoziție a gradului de pregătire a documentului
2. **Constatări critice** — format complet, în ordine
3. **Constatări cu severitate ridicată**
4. **Constatări cu severitate medie și scăzută** — pot fi într-un tabel compact
5. **Evaluarea ipotezelor** — tabel: ipoteză | valoare | justificată? | valoare de referință | evaluare
6. **Evaluarea surselor** — tabel: afirmație | sursă | an | primară? | statutul verificării
7. **Ce nu a fost verificat și de ce** — capitol obligatoriu; transparență privind limitele revizuirii
8. **Anexă: registrul cifrelor** (CSV/XLSX)

## 6. Livrare

- **Document scurt / verificare rapidă** → constatări în chat
- **Revizuire formală / document înainte de trimitere** → raport `.docx` (utilizează skill-ul `docx`) + registru al cifrelor `.xlsx` (utilizează skill-ul `xlsx`), ambele în `/mnt/user-data/outputs`, apoi `present_files`
- **Dacă utilizatorul solicită corecturi** → nu modifica documentul original fără instrucțiune explicită; oferă o versiune corectată ca fișier separat, cu modificările marcate vizibil

---

## Reguli de conduită în timpul revizuirii

- **Nu corecta în tăcere.** Orice eroare observată devine o constatare, apoi eventual o corectură.
- **Nu inventa cifre.** Dacă o dată lipsește, constatarea este „date lipsă”, nu o estimare.
- **Nu accepta autoritatea documentului.** Faptul că ceva a fost deja trimis, aprobat sau scris de specialiști nu dovedește corectitudinea.
- **Nu minimaliza constatările critice.** Dacă documentul nu ar trece evaluarea băncii sau a unui evaluator UE, spune-o direct și explică de ce.
- **Nu raporta fără localizare.** O constatare fără referință exactă în document este inutilizabilă.
- **Când documentul este bun, spune și acest lucru** — însă cu dovezi („sumele din toate cele 14 tabele au fost verificate, nu există abateri”).
