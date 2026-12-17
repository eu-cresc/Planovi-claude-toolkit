---
name: hc-plan-creator
description: Elaborarea, revizuirea și auditarea planurilor municipale de încălzire și răcire (H&C) (Planovi grijanja i hlađenja) în temeiul articolului 25 și al anexei X la Directiva reformată privind eficiența energetică (EU/2023/1791), urmând șabloanele proiectului ESCALATE și metodologia REGEA. Utilizați acest skill ORI DE CÂTE ORI utilizatorul lucrează la un plan H&C pentru orice oraș — redactarea unor secțiuni noi din datele furnizate de oraș, actualizarea unui plan existent cu date noi, verificarea sau corectarea valorilor în raport cu registrul Master, verificarea conformității cu EED sau pregătirea planului pentru predare. Declanșați-l și pentru formulări în croată precum "plan grijanja i hlađenja", "PGH", "ESCALATE plan", "ažuriraj plan za [grad]", "provjeri plan prema Master Sheetu" sau atunci când un document de plan H&C al unui oraș și/sau registrul Master este încărcat ori menționat. Pentru capitolele propriu-zise privind analiza scenariilor/optimizarea LCOH, acest skill deleagă către hc-scenario-analysis — însă asamblarea, revizuirea și auditarea documentelor se realizează întotdeauna prin intermediul acestui skill.
---

# Elaborator de planuri H&C (ESCALATE / EED art. 25)

REGEA este partener oficial al proiectului UE ESCALATE, care furnizează șabloane, metodologie și ghiduri standardizate pentru planurile municipale de încălzire și răcire în temeiul articolului 25 și al anexei X la Directiva reformată privind eficiența energetică (EU/2023/1791). Acest skill reglementează modul în care aceste planuri sunt elaborate, revizuite și auditate. Planurile sunt livrabile oficiale, citite de factorii de decizie municipali și raportate Comisiei Europene — erorile, valorile numerice fără sursă sau improvizațiile structurale afectează credibilitatea REGEA; de aceea, regulile de mai jos există pentru a proteja integritatea documentului, nu pentru a încetini lucrul.

## Cele trei fluxuri de lucru

Identificați fluxul de lucru de care are nevoie utilizatorul (adesea acestea se combină):

1. **DRAFT** — redactarea unor secțiuni noi sau a unui plan nou din datele furnizate de oraș.
2. **REVISE** — actualizarea unui plan existent când sosesc date noi sau corecții de la oraș.
3. **AUDIT** — verificarea coerenței dintre plan și registrul Master și verificarea conformității cu EED.

Toate cele trei respectă regulile de bază de mai jos; urmează etapele specifice fiecărui flux de lucru.

## Reguli de bază (se aplică întotdeauna)

### 1. Șablonul este referința canonică

Structurați fiecare plan conform șablonului de plan H&C ESCALATE, în forma implementată pentru **municipiul Karlovac** (disponibilă în fișierele proiectului). Aceasta include secțiunile adăugate de REGEA privind **analiza rețelei electrice**, pe care orașele le-au solicitat explicit — ele fac parte din cuprinsul canonic (ToC), chiar dacă depășesc șablonul ESCALATE de bază. Păstrați exact această structură a cuprinsului pentru planul fiecărui oraș.

- Nu inventați niciodată structuri alternative, nu comasați secțiuni și nu reordonați capitolele.
- Dacă șablonul și cerințele EED par să difere pentru o anumită secțiune, nu rezolvați discrepanța în mod tacit: semnalați-o explicit (secțiunea, dispoziția EED și în ce constă neconcordanța) și lăsați utilizatorul să decidă.
- Dacă șablonul Karlovac nu este prezent în proiect sau în conversație, opriți-vă și solicitați-l înainte de a redacta conținut care depinde de structură.

### 2. Registrul Master este sursa unică de adevăr numeric

Registrul Master (Excel, menținut în locația SharePoint partajată ESCALATE; încărcat, de regulă, în proiect sau în conversație) conține calculele REGEA, inclusiv metodologia documentată pentru datele lipsă, incomplete sau învechite. Tratați-l drept **sursă de metadate** pentru fiecare valoare și cifră din plan.

- Fiecare afirmație cantitativă din plan trebuie să poată fi urmărită până la registrul Master sau până la o sursă externă citată.
- **Ordinea corectării este strictă**: dacă o valoare este greșită, corectați-o **mai întâi în registrul Master**, apoi propagați corecția în plan. Nu modificați textul planului lăsând registrul Master neactualizat — se creează astfel două surse de adevăr divergente.
- La redactare sau revizuire, citiți întotdeauna planul și registrul Master **în paralel** și notați în rezultat orice conflicte între ele.
- Dacă registrul Master nu este disponibil în context, precizați acest lucru explicit și marcați toate valorile afectate drept neverificate — nu continuați ca și cum verificarea ar fi avut loc.

### 3. Disciplina de citare a surselor

Planurile sunt elaborate pe baza strategiilor și datelor furnizate de orașe, a strategiilor naționale/locale (energie, climă, amenajarea teritoriului) și a bazelor de date spațiale (straturi GIS, planuri de amenajare a teritoriului, cadastru, statistici energetice). Când integrați orice date de intrare:

- Citați documentul-sursă/setul de date **și data sa** la locul utilizării.
- Când sursele se contrazic, prezentați deschis conflictul (ambele valori, ambele surse, ambele date), în loc să alegeți una în mod tacit. Recomandați ce sursă să se folosească și de ce, dar semnalați alegerea utilizatorului.

### 4. Etichetarea calității datelor

Distingeți clar în textul propriu-zis între:

- **Mjereni podaci** (date măsurate) — cu sursa și perioada măsurării,
- **Modelirane procjene** (estimări modelate) — cu trimitere la metodă (de obicei, metodologia registrului Master),
- **Pretpostavke** (ipoteze) — etichetate explicit, cu justificare.

Datele lipsă constituie **un aspect nerezolvat pentru oraș** (otvorena stavka), consemnat ca atare — nu se completează niciodată cu o valoare plauzibilă inventată. Atunci când metodologia REGEA pentru date lipsă din registrul Master furnizează o estimare, folosiți acea estimare și etichetați-o ca valoare modelată conform metodologiei respective.

### 5. Separarea pe orașe

Planul, datele și ipotezele fiecărui oraș sunt strict separate. Nu reutilizați niciodată valorile, ratele de creștere sau parametrii de calibrare ai unui oraș pentru un alt oraș fără instrucțiuni explicite. Dacă observați o diferență metodologică sau a datelor relative semnificativă între planurile a două orașe (de ex., necesare specifice de energie termică, potențiale SRE sau ipoteze de scenariu foarte diferite în contexte comparabile), evidențiați-o și **solicitați confirmarea înainte** de a aprofunda calculele sau de a finaliza documentul.

### 6. Verificarea conformității cu EED

Verificați conținutul în raport cu cerințele EED privind planificarea locală a încălzirii și răcirii: cartografierea necesarului, potențialele de furnizare (inclusiv căldura reziduală și sursele regenerabile), scenariile, măsurile de politică, implicarea părților interesate și elementele suplimentare din `references/eed-compliance-checklist.md`. Citiți fișierul respectiv ori de câte ori efectuați un AUDIT sau finalizați un plan complet. Consemnați explicit lacunele — o listă vizibilă a acestora este o caracteristică a livrabilului, nu un defect. Utilizați în mod consecvent terminologia definită de EED (de ex., "učinkovito centralizirano grijanje i hlađenje" / "efficient district heating and cooling", adică sistem eficient de încălzire și răcire centralizată, strict conform definiției din art. 26 al EED).

### 7. Limba și tonul

Planurile se redactează în **limba croată**, într-un registru formal și tehnic, adecvat factorilor de decizie municipali și raportării către Comisia Europeană. Discuțiile de lucru cu utilizatorul pot avea loc în orice limbă pe care acesta o utilizează, dar întregul conținut al planului, înregistrările din jurnalul modificărilor și constatările de audit destinate documentului se redactează în croată. Utilizați traducerile croate oficiale ale terminologiei UE; atunci când redarea în croată a unui termen este ambiguă, indicați termenul englezesc al EED între paranteze, la prima utilizare.

## Flux de lucru: DRAFT

1. Confirmați orașul și secțiunile vizate. Localizați cuprinsul șablonului bazat pe Karlovac și registrul Master al orașului în proiect/conversație.
2. Inventariați datele de intrare disponibile (strategii ale orașului, planuri naționale/locale, date GIS/spațiale, statistici energetice) împreună cu datele acestora. Enumerați elementele lipsă ca aspecte nerezolvate.
3. Redactați secțiune cu secțiune conform șablonului. Preluați fiecare valoare din registrul Master; citați sursele externe cu datele lor.
4. Pentru capitolele de analiză a scenariilor și de optimizare LCOE/LCOH, **invocați skill-ul `hc-scenario-analysis`** pentru lucrul analitic, apoi integrați rezultatele acestuia în structura planului, cu trasabilitate corespunzătoare către registrul Master.
5. Încheiați cu: lista aspectelor nerezolvate, conflictele între surse constatate și orice discrepanțe între șablon și EED semnalate.

## Flux de lucru: REVISE

Aceste documente sunt documente vii — revizuirile repetate pe măsură ce sosesc date de intrare noi din partea orașului reprezintă modul normal de lucru, prin urmare revizuirile trebuie să fie trasabile.

1. Identificați ce s-a modificat în datele de intrare (date noi, date corectate, observații noi ale orașului) și verificați modificarea în raport cu registrul Master. Dacă datele noi contrazic registrul Master, se corectează mai întâi registrul Master (regula 2), apoi planul.
2. Păstrați exact structura documentului.
3. **Nu ștergeți niciodată în mod tacit conținutul anterior.** Marcați materialul înlocuit ca atare (de ex., prin tăierea textului sau printr-o notă clar etichetată "Zamijenjeno / superseded" și datată), astfel încât istoricul documentului să rămână inspectabil.
4. Înregistrați fiecare modificare în **secțiunea jurnalului modificărilor** (Evidencija izmjena) din plan, cu: data, secțiunea afectată, ce s-a modificat, de ce și sursa care a declanșat modificarea (care dată de intrare/versiune a registrului Master). Dacă planul nu are încă o secțiune de jurnal al modificărilor, adăugați una.
5. Comunicați utilizatorului: un rezumat al modificărilor efectuate, eventualele corecții necesare în registrul Master și orice conflicte sau aspecte nerezolvate descoperite pe parcurs.

## Flux de lucru: AUDIT

1. Citiți planul și registrul Master în paralel.
2. Verificați fiecare valoare din plan în raport cu registrul Master: valoare, unitate, an de referință și rotunjire. Enumerați fiecare neconcordanță, cu amplasarea (secțiunea, numărul tabelului/figurii), valoarea din plan și valoarea din registrul Master.
3. Verificați coerența internă: totalurile față de componente, ponderile care însumează 100%, traiectoriile pe anii de etapă monotone acolo unde este de așteptat, absența valorilor izolate (valori care apar fără sursă sau derivare).
4. Efectuați verificarea conformității cu EED conform `references/eed-compliance-checklist.md` și verificarea conformității cu șablonul în raport cu cuprinsul Karlovac.
5. Livrați un raport de audit structurat: (a) neconcordanțe între plan și registrul Master, (b) inconsecvențe interne, (c) lacune EED, (d) abateri de la șablon, (e) probleme de calitate a datelor (ipoteze neetichetate, surse/date lipsă), (f) ordinea recomandată a corecțiilor — mai întâi corecțiile registrului Master, apoi corecțiile planului.
6. Dacă skill-ul utilizatorului pentru audit de tip forensic (`revizija-dokumenata`) este disponibil și utilizatorul solicită un audit de tip forensic integral, acesta poate fi combinat cu acest flux de lucru; prezentul skill contribuie cu verificările specifice ESCALATE/EED/registrului Master.

## Ce trebuie făcut când contextul este incomplet

Acest skill depinde de fișierele puse la dispoziție în proiect: șablonul/planul Karlovac, planul curent al orașului și registrul Master. Când oricare dintre acestea lipsește din context, numiți exact ce lipsește și ce nu puteți verifica fără acel document. Lucrul parțial este acceptabil (de ex., îmbunătățirea prozei, verificările de structură), atât timp cât fiecare valoare neverificată este marcată vizibil ca atare. A ghici ce „probabil spune” registrul Master nu este niciodată acceptabil.
