---
name: pgh-power-bi
description: Crearea și întreținerea rapoartelor Power BI (proiect .pbip — model semantic în TMDL + raport în JSON) pentru planul de încălzire și răcire, cu date preluate prin Power Query direct din registrul Master al orașului. Se utilizează când utilizatorul solicită "Power BI", "PBI", "dashboard u Power BI-ju" (tablou de bord în Power BI), "izvještaj iz Master tablice" (raport din registrul Master), "vizualizacija plana" (vizualizarea planului), "prilagodi Power BI za [grad]" (adaptarea Power BI pentru [oraș]), sau când raportul Power BI nu se deschide / semnalează o eroare. Proiectul exemplu (Plan G&H Karlovac) nu este în acest repository, ci în SharePoint, în directorul 4_Power_BI al orașului.
---

# Raport Power BI pentru planul de încălzire și răcire (format .pbip)

**Proiectul exemplu nu este în acest repository.** Repository-ul este public, iar proiectul Power BI al orașului conține datele acestuia. Proiectul exemplu (Plan G&H Karlovac) se află în SharePoint, în directorul
`2_Planovi/1_Karlovac/4_Power_BI/` (lista locațiilor: `reference/sharepoint-lokacije.md`); se deschide prin conectorul Microsoft 365 sau dintr-un director sincronizat local. A fost realizat la 11 august 2026 pe baza registrului Master din acel moment (`MasterSheet_Karlovac.xlsx`); instrucțiunile originale se află în fișierul `UPUTE.txt` din acel director — se citesc înainte de începerea activității.

- Este **un exemplu de structură și metodă de lucru, nu un șablon finalizat**: interogările sale citesc anumite rânduri precise ale registrului Master din orașul respectiv, în starea din august 2026. Pentru un oraș nou, fiecare interogare se verifică și se rescrie dacă este necesar.
- Dacă nu există acces la director, **se precizează acest lucru și se oprește activitatea** — proiectul nu se reconstruiește din memorie.

## De ce .pbip, nu .pbix
`.pbip` este un format text (TMDL pentru model, JSON pentru raport): poate fi inspectat, modificat și gestionat pe versiuni în Git, iar Claude îl poate genera și corecta. `.pbix` este binar — din Power BI Desktop se poate salva opțional prin *File → Save As → .pbix* pentru distribuție.

## Structura proiectului
```
Plan_GH_<Grad>.pbip                      # ulazna datoteka — otvara se u Power BI Desktopu
Plan_GH_<Grad>.SemanticModel/
  definition/
    model.tmdl, database.tmdl
    expressions.tmdl                     # parametar MasterSheetPath (putanja do Mastera)
    tables/<Tablica>.tmdl                # po jedna tablica: stupci + Power Query (M) particija
  .pbi/                                  # LOKALNA predmemorija — ne ide u Git
Plan_GH_<Grad>.Report/
  definition/report.json, version.json, pages/...   # stranice i vizuali
Test_minimalni.pbip / .Report            # dijagnostika: isti model, jedan vizual
```

## Reguli (din elaborarea pentru Karlovac)
1. **Registrul Master este unica sursă de date.** Interogările citesc registrul Master direct (Power Query → Excel); nicio valoare nu se introduce manual în model. O excepție trebuie înregistrată în `UPUTE.txt` (caz tipic: o valoare în Master există numai ca notă textuală, deci a fost introdusă în interogare ca valoare fixă — aceasta este o problemă nerezolvată, nu un model de urmat).
2. **Calea constituie un parametru** `MasterSheetPath` (în `expressions.tmdl`). Fiecare utilizator îl schimbă în *Transform data → Manage parameters* cu propria cale OneDrive. Nu se integrează niciodată o cale personală în interogări.
3. **Dependența de poziție.** Dacă o interogare citește rânduri specifice dintr-o foaie, inserarea/ștergerea rândurilor din registrul Master o face nefuncțională. Când este posibil, se citesc **intervale denumite** sau tabele Excel, ori se caută rândurile după eticheta din coloana A, nu după numărul rândului. Lista foilor de care depinde raportul se înscrie în `UPUTE.txt`.
4. **Definiția raportului trebuie să conțină blocul `themeCollection`.** Fără acesta, Power BI Desktop la deschidere semnalează *Došlo je do pogreške prilikom prikaza izvješća* (eroare la afișarea raportului; `Cannot read properties of undefined (reading 'customTheme')`). Modelul poate fi totuși corect.
5. **Diagnosticare:** împreună cu raportul principal se livrează `Test_minimalni` (același model, o pagină, un element vizual de tip tabel). Dacă se deschide testul, dar nu raportul principal → eroarea este în elementul vizual; dacă nu se deschide nici testul → eroarea este în formatul raportului sau în model.
6. **Verificare înainte de predare:** fiecare card KPI și fiecare valoare-cheie se compară cu registrul Master, iar numărul verificărilor (efectuate / reușite) se înscrie în `UPUTE.txt`.
7. Nu se însumează seriile replicate pentru grafice (de exemplu, răcirea copiată pe scenarii) — acest lucru se precizează explicit în `UPUTE.txt`.
8. Dezarhivarea/copierea se efectuează întotdeauna într-un **director nou, gol** (cache-ul vechi `.pbi/` derutează Desktop).
9. Etichetele măsurilor, scenariilor și denumirile din raport trebuie să urmeze versiunea **actuală** a Planului și a registrului Master (de exemplu, redenumirea unui scenariu sau a unei măsuri implică modificarea raportului).
10. **Proiectul Power BI al orașului nu se include în acest repository** (este public): nici modelul semantic, nici raportul, nici `UPUTE.txt` cu valorile orașului. Se află în directorul orașului pe SharePoint (`<n>_<Grad>/4_Power_BI/`). În directorul `.pbi/`, fișierul `cache.abf` este memoria cache locală a modelului **cu datele încărcate**, iar `localSettings.json` conține setări valabile numai pentru un utilizator și un calculator: nu se copiază, nu se partajează și nu se gestionează pe versiuni (Desktop deschide proiectul și fără cache).

## Procedura pentru un oraș nou
1. Se copiază proiectul exemplu din SharePoint într-un director nou, gol, **în afara Git** — de exemplu, `gradovi/<grad>/power-bi/` în directorul de lucru al orașului (directorul `gradovi/` nu se trimite în GitHub) — **fără memoria cache și setările locale** (`.pbi/cache.abf`, `.pbi/localSettings.json`; regula 10). Se redenumește `Plan_GH_Karlovac.*` în `Plan_GH_<Grad>.*` și se corectează referințele din `.pbip`, din `definition.pbir` (raportul principal și `Test_minimalni`), precum și denumirea (`displayName`) în fișierele `.platform`.
2. Se compară structura registrului Master al noului oraș cu cea a Karlovacului (denumirile foilor, dispunerea rândurilor) — pentru fiecare înregistrare în `tables/*.tmdl` se verifică dacă foaia și intervalul există. Diferențele se rezolvă în interogările M.
3. Se setează valoarea implicită `MasterSheetPath` la registrul Master al noului oraș (proiectul exemplu conține calea calculatorului pe care a fost creat).
4. Se adaptează textele paginilor și denumirile din model (numele orașului, scenariile, măsurile). **Nu se preiau valorile Karlovacului** — cardurile KPI trebuie să citească registrul Master al noului oraș. Valorile introduse direct în interogare în proiectul exemplu (enumerate în `UPUTE.txt` al acestuia) se elimină sau se înlocuiesc prin citirea din registrul Master al noului oraș.
5. Se deschide în Power BI Desktop (versiunea 2024.+), se aplică *Refresh* și se verifică fiecare pagină.
6. Se efectuează verificări de control în raport cu registrul Master (regula 6) și se redactează `UPUTE.txt` pentru noul oraș — de la zero, conform secțiunilor din exemplu; exemplul conține valorile Karlovacului și nu se modifică.
7. Proiectul finalizat se depune în directorul orașului pe SharePoint (`<n>_<Grad>/4_Power_BI/`) cu aprobarea utilizatorului, ca orice altă înscriere pe SharePoint. Nu se include în acest repository.

## Limitări
- Claude nu poate porni Power BI Desktop: poate genera și verifica fișierele (validitatea JSON, referințele către foile registrului Master), dar deschiderea și *Refresh* sunt efectuate de utilizator.
- Formatul PBIP/PBIR este dezvoltat de Microsoft; dacă Desktop semnalează o eroare de schemă, se consultă documentația Microsoft actuală (*Power BI Desktop projects*) — nu se ghicesc denumirile proprietăților.
