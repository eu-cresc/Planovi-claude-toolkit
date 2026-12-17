---
name: pgh-scenarijski-dashboard
description: Tablou de bord pentru scenariile planului de încălzire și răcire — instrument interactiv pentru întâlniri cu orașul și părțile interesate (cursoare pentru renovare, extinderea SACET și măsuri → recalculare în registrul Master al orașului → grafice, investiții și harta extinderii rețelei termice; aplicație web locală și replică publicabilă). Se utilizează când utilizatorul solicită "dashboard", "scenarijski dashboard" (tablou de bord pentru scenarii), "interaktivni prikaz scenarija" (afișare interactivă a scenariilor), "kalkulator scenarija" (calculator de scenarii), "alat za sastanak s gradom" (instrument pentru întâlnirea cu orașul), "karta širenja CTS-a u pregledniku" (harta extinderii SACET în browser), "preslika plana" (replică a planului), "artefakt plana" (artefact al planului) sau "dashboard za [grad]" (tablou de bord pentru [oraș]). Tabloul de bord nu se rescrie de la zero și nu este în acest repository — codul, instrucțiunile și comanda /pgh-dashboard se află în repository-ul separat ivanprzulj-max/Plan_G-H_Dashboard; acest skill explică cum se preia, când se utilizează în lanț și ce reguli se aplică. Pentru raportul Power BI se folosește pgh-power-bi.
---

# Tabloul de bord pentru scenarii PGH — legătura cu repository-ul tabloului de bord

**Codul tabloului de bord nu este în acest repository.** Șablonul neutru, identic pentru toate orașele, se întreține într-un singur loc:

**<https://github.com/ivanprzulj-max/Plan_G-H_Dashboard>** (licența EUPL-1.2)

Acolo se află motorul de calcul (`skripte/build_engine.py`, `skripte/test_engine.py`), aplicația locală (`app/`), construirea replicii publicabile (`prototip/build_artifact.py`), lanțul de procesare a hărții (`skripte/karta_osnovna.py`, `skripte/karta_pp/`), formularele pentru oraș (`predlozak/`), un oraș demonstrativ fictiv (`demo/`), regulile de lucru (`CLAUDE.md`), procedura pas cu pas (`UPUTA.md`) și skill-ul de proiect cu comanda `/pgh-dashboard <grad>`.

Nu se copiază codul tabloului de bord în acest repository și nu se rescrie tabloul de bord de la zero: astfel se creează două versiuni ale acelorași reguli de calcul, dar numai una este verificată.

## Ce este și ce nu este tabloul de bord

- Trei componente: (1) **motorul în registrul Master al orașului** — foi `DB_*` cu formule care doar citesc foile existente;
  (2) **aplicație web locală** care controlează Excel în fundal; (3) **replică publicabilă** (de exemplu, artefact Claude) cu o replică JS a motorului, demonstrată ca fiind echivalentă cu Excel.
- Motorul este un bilanț anual cu selecția surselor în funcție de LCOH: un instrument pentru compararea scenariilor și discuțiile cu părțile interesate, **nu un înlocuitor al calculelor din Plan** și nici al unui model orar al sistemului. Comparația cu scenariul țintă al Planului este permanent vizibilă în interfață.
- Nu este un raport Power BI — pentru acesta se utilizează skill-ul `pgh-power-bi`.

## Momentul în lanț

După etapa de aprobare **K2**: tabloul de bord citește ceea ce a fost decis în registrul Master — măsurile, potențialele, costurile și scenariul țintă. Înainte de aceasta nu are ce afișa.

| Date de intrare pentru tabloul de bord | Sursa |
|---|---|
| Registrul Master al orașului, cu măsuri, costuri și scenariul țintă | `pgh-podaci`, `pgh-tehnicki`, `pgh-financijski`; decizia la K2 |
| Straturi GIS: rețeaua termică, amplasamentele și traseele măsurilor, zone de extindere | `pgh-prostorni` (rezultatul analizei spațiale a Planului) |
| PDF-uri ale planurilor de amenajare a teritoriului cu straturile păstrate; niveluri de restricție | `pgh-prostorni`, `pgh-pravnik` |
| Decizii: ce măsuri se afișează, rolurile acestora, ipotezele tabloului de bord | utilizatorul (coordonator al planului) |

Dacă lipsește o intrare, se indică ce anume lipsește. Nu se desenează zone sau trasee aproximative și nu se împrumută valori, rate sau măsuri din alt oraș.

## Cum se instalează (o singură dată pe calculator)

Necesar: Windows, Microsoft Excel (desktop), Python 3.12 sau o versiune ulterioară, Git și Claude Code.

1. Se clonează repository-ul **în afara OneDrive**:

   ```powershell
   git clone https://github.com/ivanprzulj-max/Plan_G-H_Dashboard.git C:\repos\Plan_G-H_Dashboard
   ```

2. Se rulează `Postavi.cmd` (dublu clic). Creează mediul Python, instalează pachetele și parcurge întreaga procedură pentru un oraș fictiv; trebuie să se încheie cu șase bife și mesajul „Sve radi” (Totul funcționează).
3. Se deschide directorul `C:\repos\Plan_G-H_Dashboard` în Claude Code și se introduce `/pgh-dashboard <grad>`. În continuare ghidează skill-ul acelui repository: decizii, definirea orașului, construirea motorului pe o copie a registrului Master, harta și publicarea replicii.

Activitatea la tabloul de bord se desfășoară în Claude Code deschis **în directorul repository-ului tabloului de bord**, nu în acesta: acolo se aplică `CLAUDE.md` și `UPUTA.md` din acel repository. Dacă utilizatorul solicită tabloul de bord în timp ce activitatea are loc în acest repository, se explică acești pași și se verifică premisele; clonarea și `Postavi.cmd` (descarcă pachete Python) se rulează numai cu acordul utilizatorului.

## Reguli care se aplică și tabloului de bord

- **Datele orașului nu se includ în niciunul dintre repository-uri.** Definiția orașului, parametrii, harta și replica se află în directorul de date al orașului pe SharePoint (de exemplu, `<grad>/8_Radno/Dashboard_podaci`), iar registrul Master rămâne acolo unde este.
- **Înscrierea motorului în registrul Master canonic este o modificare a registrului Master:** listă numerotată a modificărilor → aprobare expresă a utilizatorului → copie de siguranță → înscriere → înregistrare în `LOG_IZMJENA`. Motorul adaugă numai foi și intervale denumite `DB_*`; nu modifică foile existente. Construirea și toate verificările se fac pe **o copie a registrului Master în afara OneDrive**; înscrierea este realizată de scriptul tabloului de bord (`build_engine.py --log`), niciodată cu `openpyxl`.
- **După fiecare revizuire a registrului Master**, motorul se reconstruiește — un rând inserat deplasează referințele citite de motor — iar replica se republică.
- **Publicarea replicii** se face numai după ce utilizatorul confirmă că pagina nu conține nimic confidențial: oricine are linkul vede tot.
- Parolele și cheile (de exemplu, pentru serverul GIS) nu se introduc în cod, fișiere sau conversație; autentificarea este inițiată numai de utilizator.
- Nu se inventează valori: fiecare parametru al motorului este o formulă care referă o celulă din registrul Master sau o ipoteză etichetată `[P]`, cu sursă și decizia utilizatorului.

## Actualizarea

Tabloul de bord se actualizează în directorul propriu (`git pull`); dacă versiunea motorului s-a schimbat, se repetă construirea și verificările (`UPUTA.md` al acelui repository, partea F). Îmbunătățirile nucleului — regulile de calcul și interfața — se propun acolo, nu aici.
