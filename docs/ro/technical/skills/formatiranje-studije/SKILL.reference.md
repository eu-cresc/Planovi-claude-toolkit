---
name: formatiranje-studije
description: Elaborarea și formatarea studiilor, documentațiilor tehnice și rapoartelor de specialitate în format Word (.docx), conform șablonului REGEA și regulilor de formatare (Calibri, Heading 1–3 numerotate, legende de figuri și tabele legate de capitole, Section break după Cuprins, numerotarea paginilor de la Introducere). Se utilizează OBLIGATORIU când utilizatorul solicită elaborarea unui studiu nou, formatarea sau reformatarea unui document de studiu existent, verificarea conformității cu șablonul sau menționează "studija" (studiu), "elaborat" (documentație tehnică), "REGEA predložak" (șablonul REGEA), "formatiraj prema predlošku" (formatează conform șablonului), "prebaci u naš format" (transformă în formatul nostru), "sredi dokument za predaju" (pregătește documentul pentru predare), "captioni slika/tablica" (legende de figuri/tabele) și altele asemenea — chiar dacă nu spune explicit "formatare". Se aplică atât documentelor noi, cât și revizuirii fișierelor .docx existente.
---

# Formatarea studiului (șablonul REGEA)

Acest skill asigură că fiecare studiu/documentație tehnică este creat(ă) **în interiorul șablonului** `assets/Studija_predlozak.docx` și respectă toate regulile de formatare. Stilurile (Heading 1–3, Normal, Small, Caption, Naslov studije), numerotarea pe mai multe niveluri a titlurilor și structura secțiunilor sunt definite **numai în acel șablon** — elaborarea studiului într-un document Word nou/gol NU VA păstra stilurile. De aceea prima regulă este:

> **Se copiază întotdeauna șablonul și se lucrează în copie. Nu se creează niciodată `Document()` de la zero.**

## Fluxul de lucru

### A) Studiu nou pornind de la conținut

1. Se citește `references/pravila-formatiranja.md` (regulile complete, cu explicații).
2. Se copiază `assets/Studija_predlozak.docx` în directorul de lucru, sub denumirea dorită.
3. Se deschide copia cu python-docx și se utilizează funcțiile auxiliare din `scripts/studija_helpers.py` (import sau copierea funcțiilor). Acestea rezolvă legendele cu câmpuri STYLEREF/SEQ, formatul croat al numerelor, formatarea tabelelor, sursele (stil Small), section break și H1 pe pagină impară.
4. Se completează coperta (beneficiar, titlul studiului, data), se păstrează structura secțiunilor șablonului (copertă → Cuprins → section break → Sinteză → partea principală).
5. Se elimină textul de instrucțiuni al șablonului ("Upute kako formatirati studiju", instrucțiuni pentru formatarea studiului, și punctele aferente) — sunt instrucțiuni pentru autor, nu conținut al studiului.
6. Se adaugă conținutul utilizând EXCLUSIV stilurile șablonului: `Heading 1/2/3`, `Normal`, `Small`, `Caption`, `List Paragraph`.
7. Se rulează `python scripts/provjeri_studiju.py <datoteka.docx>` și se corectează toate constatările înaintea predării.

### B) Reformatarea unui document existent

Documentul existent aproape sigur NU ARE stilurile corecte, de aceea transformarea „în locul său” nu funcționează. În schimb:

1. Se citește `references/pravila-formatiranja.md`.
2. Se extrage conținutul documentului original (text, ierarhia titlurilor, tabele, imagini din `word/media/`).
3. Se copiază șablonul și **se transferă conținutul în copia șablonului**, stabilind corespondența: titlurile capitolelor → Heading 1, subtitluri → Heading 2/3, text → Normal, surse → Small.
4. În timpul transferului se aplică transformări: se elimină ghilimelele → Italic, se formatează numerele, se centrează numerele în tabele, se adaugă/corectează legendele.
5. Se rulează verificarea (`provjeri_studiju.py`) și se corectează constatările.

### C) Verificarea conformității (fără modificări)

Se rulează `scripts/provjeri_studiju.py` asupra documentului și se prezintă utilizatorului raportul pe categorii (critic / avertisment), cu numărul paginii/paragrafului unde se află problema.

## Sinteza regulilor (versiunea completă în references/)

| Element | Regulă |
|---|---|
| Text de bază | stil **Normal** — Calibri 11, spațiere între rânduri 1,0, aliniere pe ambele margini |
| Titlu principal | stil **Heading 1** — aldin, Calibri 14, numerotat, spațiu după titlu; fiecare H1 pe o **pagină impară** |
| Subtitlu | stil **Heading 2** — aldin, Calibri 12, numerotare subordonată H1 (de exemplu 4.2) |
| Subtitlu suplimentar | stil **Heading 3** — aldin, Calibri 11, numerotare subordonată H2 (de exemplu 4.2.1) |
| Legenda figurii | **SUB** figură; "Slika X.Y" aldin + denumire fără aldin, Calibri 11; X = numărul capitolului (STYLEREF), Y = SEQ |
| Legenda tabelului | **DEASUPRA** tabelului; aceleași reguli ca pentru figuri, SEQ "Tablica" |
| Sursa datelor | întotdeauna sub tabel/figură, stil **Small** (Calibri 10), de exemplu *Izvor: DZS, 2025.* |
| Tabele | font Calibri 10 (mai mic dacă nu încape); numere **centrate**, text descriptiv **aliniat la stânga** |
| Numere | fără punct pentru mii, spațiu ca separator, virgulă pentru zecimale: `1 586 278,85` |
| Ghilimele | nu se utilizează — în loc de „primjer" se scrie *primjer* (Italic) |
| Marcatori | aliniați, se evită dacă nu sunt ≥ 3 puncte; lista nu se fragmentează între pagini |
| Numerotarea paginilor | începe de la **Introducere**; după Cuprins este obligatoriu un **Section break** |
| Volum > 100 pagini | după Cuprins se adaugă Lista tabelelor și Lista figurilor (cu numărul paginii) |
| Multe abrevieri | după Cuprins se adaugă Lista abrevierilor |

## Scripturi auxiliare

`scripts/studija_helpers.py` — funcții pentru lucrul cu python-docx în interiorul șablonului:

- `kopiraj_predlozak(odrediste)` — copiază șablonul (singurul început corect)
- `hr_broj(x, decimale=2)` — `1586278.85` → `"1 586 278,85"`
- `dodaj_caption_slike(doc_ili_parent, naziv)` / `dodaj_caption_tablice(...)` — inserează un paragraf cu stilul Caption, cu câmpurile `STYLEREF 1 \s` + `SEQ Slika/Tablica \* ARABIC \s 1` (identic cu Insert Caption din Word legat de capitol); "Slika X.Y" aldin, denumirea fără aldin
- `dodaj_izvor(parent, tekst)` — paragraf cu stilul Small ("Izvor: …")
- `formatiraj_tablicu(table)` — Calibri 10, numere centrate / text la stânga (autodetectare pe celule), antet aldin
- `h1_na_neparnoj(doc)` — inserează section break (odd page) înaintea fiecărui Heading 1
- `italic_umjesto_navodnika(paragraph)` — înlocuiește „…"/"…" cu caractere cursive

După fiecare elaborare/modificare:

```bash
python scripts/provjeri_studiju.py izlaz.docx
```

Scriptul verifică utilizarea stilurilor șablonului, fonturile și mărimile, ghilimelele din text, formatul numerelor (punct ca separator al miilor), poziția legendei (sub figură / deasupra tabelului), existența unui section break după Cuprins, H1 pe pagini impare (aproximativ prin section break-uri) și alinierea tabelelor. Afișează constatările împreună cu locația. **Nu se predă niciun document cu constatări critice.**

## Observații importante

- Câmpurile (TOC, STYLEREF, SEQ) nu sunt calculate de python-docx — sunt corecte în document, dar numerele se afișează numai după ce utilizatorul efectuează *Update Field / Update entire table* în Word (Ctrl+A → F9). Se semnalează întotdeauna acest lucru utilizatorului la predare, inclusiv "Update entire table" pentru Cuprins.
- Paginile goale din șablon ("Ova prazna stranica dodana je…", această pagină goală a fost adăugată…) servesc imprimării pe ambele fețe — se păstrează logica paginilor impare, dar se elimină textul de instrucțiuni.
- Dacă utilizatorul oferă conținut fără o ierarhie clară, se propune structura capitolelor înaintea generării în loc să se ghicească.
- Pentru tabele mari se reduce fontul (9 sau 8 pt) în loc de a permite tabelului să depășească marginile.
- Toate revizuirile se fac pe o copie a șablonului sau pe un studiu deja conform — nu se „repară stilurile” altui document, deoarece numerotarea titlurilor (numId 13) există numai în șablon.
