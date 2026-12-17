# Reguli de formatare a studiului — referință completă

Aceste reguli provin din șablonul REGEA (`assets/Studija_predlozak.docx`). Scopul este ca fiecare studiu să aibă un aspect coerent și profesional, pregătit pentru imprimare față-verso și predare către beneficiar. Pentru fiecare regulă se precizează și *de ce* există, pentru a putea proceda corect și în situații-limită.

## 1. Stiluri de text

Toate stilurile există NUMAI în șablon. Detalii tehnice (așa cum sunt definite în styles.xml):

| Stil | Font | Dimensiune | Altele |
|---|---|---|---|
| Normal | Calibri | 11 pt | interliniere 1,0 (`line=240`), `spacing after=0`, aliniere justificată (justify) |
| Heading 1 | Calibri | 14 pt | aldin, numerotat (nivel 0, numId 13), `spacing after=240` (spațiu până la text), keepNext |
| Heading 2 | Calibri | 12 pt | aldin, numerotat (nivel 1 → de ex. 4.2), `before=200 after=240` |
| Heading 3 | Calibri | 11 pt | aldin, numerotat (nivel 2 → de ex. 4.2.1), `after=240` |
| Caption | Calibri | 11 pt | aldin (numai partea „Slika X.Y” rămâne aldină — denumirea este scrisă într-un segment de text fără aldin) |
| Small | Calibri | 10 pt | pentru sursele datelor de sub tabele și figuri |
| Naslov studije | Arial | 24 pt | numai pentru copertă (editor, adresă) |
| List Paragraph | Calibri | 11 pt | pentru liste cu marcatori și liste numerotate |

Nu aplica niciodată formatare directă (aldin/dimensiune manuală) acolo unde există un stil — stilurile permit utilizarea TOC, STYLEREF și modificări coerente.

## 2. Titluri și numerotarea capitolelor

- Heading 1–3 sunt numerotate automat prin lista multinivel a șablonului (numId 13). NU introduce manual numărul capitolului în textul titlului („4. Analiza” este greșit — doar „Analiza” cu stilul Heading 1).
- Fiecare Heading 1 trebuie să înceapă pe o **pagină impară** (pentru imprimarea față-verso). Tehnică: întrerupere de secțiune de tip *Odd Page* înaintea titlului (`w:sectPr` cu `w:type w:val="oddPage"`) sau păstrarea paginilor goale existente în șablon. Funcția auxiliară `h1_na_neparnoj()` face aceasta automat.
- După fiecare titlu există un spațiu până la text — acesta este gestionat prin `spacing after` din stil, nu printr-un paragraf gol. Nu introduce paragrafe goale cu stilul Normal după titluri.

## 3. Figuri și legende

- Legenda se plasează **SUB** figură (opțiunea Word *Below selected item*).
- Format: `Slika X.Y Naziv slike` — „Slika X.Y” **aldin**, denumirea **fără aldin**, totul în Calibri 11.
- X = numărul capitolului (Heading 1), Y = numărul de ordine al figurii din capitol. De ex., a patra figură în capitolul 2 = *Slika 2.4*.
- Implementare tehnică prin câmpuri (identică funcției Insert Caption cu opțiunea „Include chapter number”):
  - `{ STYLEREF 1 \s }` — preia numărul Heading 1 curent
  - `.`
  - `{ SEQ Slika \* ARABIC \s 1 }` — contorul se resetează la fiecare Heading 1
- Figura trebuie centrată; legenda este, de asemenea, centrată sau aliniată la stânga — urmează șablonul (Caption se bazează pe Normal → aliniere justificată; pentru legendă setează alinierea la stânga).
- Sub legendă (sau sub figură dacă în legendă nu apare sursa) se introduce sursa, în stilul **Small**: `Izvor: …`.

## 4. Tabele și legende ale tabelelor

- Legenda se plasează **DEASUPRA** tabelului (*Above selected item*); în rest, se respectă aceleași reguli ca pentru figuri; contorul SEQ este `Tablica`.
- Fontul din tabel: **Calibri 10**. Pentru tabelele mari care nu încap, se permit 9 sau 8 pt — nu permite niciodată ca tabelul să depășească marginile.
- Alinierea celulelor: **numerele centrate**, **textul descriptiv la stânga**. Euristică de detectare automată: dacă conținutul celulei (după eliminarea spațiilor, %, €, kn) corespunde formatului numeric croat → centrează; restul la stânga. Antetul tabelului: aldin, centrat.
- Sub tabel: sursa în stilul **Small**.
- Marchează rândul de antet ca „repeat as header row” dacă tabelul se întinde pe mai multe pagini.

## 5. Numere

- Formatul de afaceri croat **fără punct la mii**: spațiu ca separator al miilor, virgulă pentru zecimale.
  - Corect: `1 586 278,85` · `12 500` · `3,14`
  - Greșit: `1.586.278,85` · `1,586,278.85` · `1586278.85`
- În mod ideal, utilizează un spațiu inseparabil (U+00A0) între mii, pentru a evita despărțirea numărului la capătul rândului.
- Regula se aplică în text, tabele și legende. Procente: `25 %` sau `25%` — urmează practica existentă a documentului și păstrează consecvența.

## 6. Ghilimele și evidențiere

- Ghilimelele („primjer", "primjer", »primjer«) **nu se utilizează**. Denumirile programelor, documentelor, proiectelor și termenii citați → *Italic*.
- Excepții: ghilimelele din citatele exacte ale actelor normative/legilor pot rămâne dacă este vorba de un citat juridic — în caz de îndoială, întreabă utilizatorul.

## 7. Marcatori și liste

- Toate nivelurile marcatorilor/numerotărilor trebuie să fie **aliniate** (indentări coerente în întregul document — utilizează stilul List Paragraph, nu indentări manuale).
- Utilizează marcatori numai dacă lista conține **3 sau mai multe** puncte; pentru 1–2 puncte, reformulează într-o propoziție.
- Lista nu trebuie să se rupă inestetic între pagini: utilizează la nevoie `keep with next` pentru elementele listei.

## 8. Structura documentului și numerotarea paginilor

Ordinea: **Copertă → (pagină goală pentru imprimare față-verso) → Cuprins → [Lista tabelelor, Lista figurilor, Lista abrevierilor, după caz] → SECTION BREAK → Rezumat → Introducere → capitole…**

- Numerotarea paginilor **începe de la Introducere** (respectiv de la prima secțiune după întreruperea de secțiune; în șablon subsolul cu numărul de pagină apare numai în secțiunile ulterioare). Coperta și Cuprinsul nu au numere de pagină.
- După Cuprins este obligatoriu un **Section break** — fără el, numerotarea nu poate începe de la Introducere.
- **Studii > 100 de pagini**: după Cuprins, adaugă *Lista tabelelor* și *Lista figurilor* (se generează prin câmpuri TOC pe baza SEQ Tablica / SEQ Slika: `{ TOC \h \z \c "Tablica" }` sau `\c "Slika"`).
- **Număr mai mare de abrevieri**: după Cuprins, adaugă *Lista abrevierilor* (tabel cu două coloane, fără borduri: abreviere | denumire completă, în ordine alfabetică).
- Cuprinsul (TOC) și toate câmpurile trebuie actualizate de utilizator în Word: Ctrl+A → F9, respectiv clic dreapta pe Cuprins → *Update Field → Update entire table*. Menționează ÎNTOTDEAUNA acest lucru la predare.

## 9. Coperta

Păstrează elementele șablonului: Beneficiar (Republica Croația / Județ / Oraș / Comună), Referință (numărul și data contractului), DENUMIREA STUDIULUI, blocul editorului (REGEA, Andrije Žaje 10, 10 000 Zagreb, http://www.regea.org, stilul *Naslov studije*), locul și data („Zagreb, mjesec godina.”). Completează datele reale aferente sarcinii; dacă lipsesc date, lasă marcajele șablonului și avertizează utilizatorul.

## 10. Controlul calității înainte de predare

Rulează `scripts/provjeri_studiju.py`. Constatări critice (trebuie să fie 0):
- utilizarea unui stil din afara șablonului / titlu numerotat manual
- ghilimele în text
- număr cu punct ca separator de mii
- legenda tabelului sub tabel sau legenda figurii deasupra figurii
- lipsa întreruperii de secțiune după Cuprins
- tabel cu font > 10 pt

Avertismente (analizează-le, nu blochează): liste cu < 3 puncte, titluri lungi, tabele fără surse, H1 care este posibil să nu se afle pe o pagină impară.
