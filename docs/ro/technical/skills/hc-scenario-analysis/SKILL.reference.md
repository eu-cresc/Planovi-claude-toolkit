---
name: hc-scenario-analysis
description: Analiza tehnico-financiară a scenariilor și optimizarea cu cost minim (LCOE/LCOH) a surselor regenerabile de energie (RES/OIE) și a măsurilor de eficiență energetică pentru planurile de încălzire și răcire (Planovi grijanja i hlađenja) și foile de parcurs privind decarbonizarea sistemelor centralizate de alimentare cu energie termică (CTS). Utilizați acest skill ORI DE CÂTE ORI utilizatorul solicită analiza potențialului tehnic al SRE/căldurii reziduale/măsurilor de eficiență energetică (EE), construirea unor scenarii de ofertă-cerere pentru anii de etapă (2030/2035/2040/2045/2050), identificarea combinației optime de măsuri cu cost minim care satisface valorile minime ale KPI (ponderea SRE, procentul economiilor, statutul de sistem eficient de încălzire centralizată conform art. 26 din EED), calcularea sau compararea LCOE/LCOH al opțiunilor de furnizare a căldurii ori verificarea fezabilității unui calendar de investiții într-un studiu de încălzire/răcire. Declanșați-l și pentru formulări în croată precum "scenarijska analiza", "tehnički potencijal OIE", "optimalna kombinacija mjera", "LCOE toplinske energije", "dekarbonizacija CTS-a", "udio OIE" și ori de câte ori este furnizat un studiu cu valori ale cererii/ofertei de energie și se dorește o analiză de optimizare sau conformitate.
---

# Analiza scenariilor pentru planurile de încălzire și răcire și optimizarea cu cost minim

Scop: pornind de la un studiu-sursă (document + anexe), elaborați o analiză tehnico-financiară riguroasă, auditabilă, care să identifice **combinația optimă de măsuri pe partea de ofertă (SRE, căldură reziduală, stocare, rețele) și de măsuri pe partea de cerere (EE/renovare)** care, în fiecare an de etapă (de regulă 2030, 2035, 2040, 2045, 2050):

1. **acoperă necesarul proiectat de energie termică (și de răcire)** cu o capacitate și o energie adecvate (constrângerea principală),
2. **satisface sau depășește cumulativ toate valorile minime ale KPI** (ponderea SRE, ponderea căldurii reziduale, procentul economiilor, statutul de „sistem eficient de încălzire centralizată” conform art. 26 din EED, intensitatea CO₂, țintele naționale/NECP),
3. **este fezabilă din punct de vedere tehnic și administrativ** în intervalul specificat (durate de realizare, amenajarea teritoriului, plafoane ale resurselor, ritmuri de implementare),
4. **la cel mai mic cost al căldurii realizabil la nivel de sistem (LCOH / „LCOE termic”)**.

Analiza este credibilă doar în măsura în care datele sale de intrare sunt credibile — prin urmare, acest skill se bazează pe disciplina strictă **auditul datelor de intrare → solicitarea de clarificări → registrul ipotezelor** înainte de a produce orice valoare.

## Fișiere de referință — a se citi înaintea fazei relevante

| Fișier | Când se citește |
|---|---|
| `references/inputs-and-assumptions.md` | ÎNTOTDEAUNA PRIMUL. Lista de verificare a intrărilor, protocolul solicitărilor obligatorii, formatul registrului ipotezelor. |
| `references/methodology.md` | Înaintea oricărui calcul. Formulele LCOH, dispecerizarea/ordinea de merit, algoritmul de optimizare, metoda de analiză a sensibilității. |
| `references/technology-catalog.md` | La caracterizarea măsurilor candidate sau atunci când documentul nu conține parametrii tehnico-economici/duratele de realizare. |
| `references/kpi-compliance.md` | La definirea constrângerilor KPI (traiectoria conform art. 26 EED, regulile RED de contabilizare, cadrul național HR — Croația). |
| `references/report-template.md` | Înainte de redactarea livrabilului. |
| `scripts/lcoh_model.py` | Pentru orice calcul numeric — utilizați-l în locul calculelor aritmetice manuale. |

## Flux de lucru

### Faza 0 — Auditul datelor de intrare (ETAPĂ DE APROBARE — nu omiteți)

Citiți integral documentul-sursă și fiecare anexă. Extrageți într-un inventar structurat: date despre necesar, date despre rețea, instalațiile existente, măsurile candidate, potențialele resurselor, constrângerile, parametrii financiari, țintele KPI. Urmați `references/inputs-and-assumptions.md`.

**Regula solicitării obligatorii:** dacă orice dată de intrare *critică* (definită în lista de verificare) lipsește, este ambiguă sau prezintă inconsecvențe interne, SOLICITAȚI CLARIFICĂRI UTILIZATORULUI înainte de finalizarea analizei. Nu inventați niciodată tacit o dată de intrare critică. Dacă utilizatorul nu o poate furniza, adoptați o valoare implicită justificabilă din `references/technology-catalog.md`, înregistrați-o în **registrul ipotezelor** (ID, valoare, justificare, sursă, marcaj de sensibilitate) și precizați-o explicit în livrabil — de ex., *„Ipoteza A-07: 10 km de conductă nouă de transport DN400 de la amplasamentul geotermal până la punctul de racordare la CTS pot fi puși în funcțiune în mod realist până în 2031 (2 ani autorizare/proiectare + 3 ani de construcție, la ~3 km/an în teren urban).”* Lacunele necritice pot fi completate cu valorile implicite din catalog fără a solicita clarificări, dar trebuie înscrise și acestea în registru.

### Faza 1 — Proiecția necesarului

- Stabiliți baza de referință: căldură utilă vs. finală vs. livrată; normalizați climatic (HDD) anul de bază.
- Proiectați necesarul pentru fiecare an de etapă după formula: referință − economii EE (rata renovării × economiile specifice în funcție de profunzime) + racordări noi/densificare + răcire, acolo unde intră în domeniul de aplicare.
- Deduceți sarcina de vârf și curba clasată a sarcinii (orele tipice de funcționare la sarcină nominală pentru CTS sunt de 1.800–2.400 h/an în Croația continentală; verificați în raport cu documentul).
- Pierderile rețelei: modelați explicit căldura livrată comparativ cu cea produsă (de regulă 8–18% pentru sistemele HR existente).

### Faza 2 — Caracterizarea opțiunilor de furnizare

Pentru fiecare măsură candidată consemnați: capacitatea, potențialul anual de producție, eficiența/COP/SPF, disponibilitatea, CAPEX specific (inclusiv infrastructura de racordare — conducte, puncte termice, consolidarea rețelei electrice), OPEX fix și variabil, expunerea la prețul combustibilului/energiei electrice, expunerea la costul CO₂ (ETS1/ETS2), durata de viață, **durata de dezvoltare (autorizare + proiectare + construcție)**, cel mai devreme an realist de punere în funcțiune, amprenta spațială și statutul urbanistic (conformitatea cu prostorni plan) și plafonul de resurse (aprovizionarea durabilă cu biomasă, productivitatea rezervorului geotermal, disponibilitatea căldurii reziduale și riscul de contraparte, terenul pentru solar termic). Utilizați `references/technology-catalog.md` pentru orice parametru pe care documentul nu îl furnizează — și înregistrați-l ca ipoteză.

### Faza 3 — Construirea scenariilor

Construiți cel puțin trei scenarii, cu excepția cazului în care documentul impune altceva: **Referință/BAU**, **Moderat**, **Ambițios/Condus de cerințele de conformitate**. Aplicați mai întâi filtrul de fezabilitate: cel mai devreme an de punere în funcțiune al unei măsuri = anul deciziei + durata de realizare; plafonați ritmurile anuale de implementare (km de rețea/an, MW/an, m² renovați/an). Un scenariu care satisface KPI numai printr-un calendar nefezabil este invalid — semnalați-l, nu îl prezentați ca viabil.

### Faza 4 — Optimizarea cu cost minim

Problemă pe două niveluri conform `references/methodology.md`:
- **Dispecerizarea** (operațională): ordinea de merit după costul marginal pe termen scurt în raport cu curba clasată a sarcinii, respectând disponibilitatea și constrângerile de funcționare obligatorie.
- **Investițiile** (extinderea capacității): selecție iterativă de tip greedy, cu cost minim — adăugați iterativ măsura fezabilă cu cea mai mică contribuție marginală la LCOH al sistemului până când (a) adecvarea energetică/a capacității și (b) toate valorile minime KPI sunt satisfăcute în fiecare an de etapă. Opțional, verificați cu o formulare LP/MILP (scipy/pulp) pentru sistemele mai mari.
- Raportați **LCOH la nivel de tehnologie** și **LCOH la nivel de sistem** pentru fiecare an de etapă, precum și **costul marginal al conformității cu KPI** (LCOH al sistemului cu și fără constrângerea KPI determinantă).
- Calculați LCOH atât **cu, cât și fără granturi** — ajustat pentru granturi pentru un realism tarifar, fără granturi pentru clasificarea economică.

### Faza 5 — Verificarea KPI

Bilanț energetic cumulativ pentru fiecare an de etapă; ponderea SRE, cu contabilizarea corectă (fracția regenerabilă a pompei de căldură conform anexei VII la RED: E_RES = Q_usable × (1 − 1/SPF), pragul de eligibilitate SPF); ponderea căldurii reziduale; statutul de sistem eficient de încălzire centralizată conform art. 26(1) din EED pentru fiecare perioadă (a se vedea `references/kpi-compliance.md` — pragurile se înăspresc în 2028, 2035, 2040, 2045, 2050) și/sau calea alternativă bazată pe intensitatea GHG; economiile % față de referință. Prezentați o matrice de conformitate îndeplinit/neîndeplinit (scenariu × an de etapă × KPI).

### Faza 6 — Sensibilitate și risc

Analiză tornado pentru: WACC/rata de actualizare, prețurile energiei electrice și combustibililor, prețul CO₂ (ETS2 din 2027 contează pentru scenariul contrafactual al încălzirii individuale și instalațiile sub prag), CAPEX (±30% pentru opțiunile imature), traiectoria necesarului, SPF/COP. Identificați valorile de comutare (valoarea parametrului la care mixul optim se schimbă). Registru calitativ al riscurilor pentru riscurile necuantificabile (riscul explorării geotermale, longevitatea contrapărții furnizoare de căldură reziduală, întârzierile autorizării).

### Faza 7 — Livrabilul

Urmați `references/report-template.md`. Redactați în limba documentului-sursă (de regulă croată), dacă nu se precizează altfel; păstrați formulele și denumirile tehnologiilor bilingve atunci când este util. Fiecare valoare trebuie să fie trasabilă la o citare a documentului sau la un ID din registrul ipotezelor — fără valori izolate. Includeți matricea de conformitate, graficul cascadă/comparația LCOH, calendarul investiției (în stil Gantt pe măsuri) și registrul integral al ipotezelor ca anexă.

## Reguli de calitate nenegociabile

- **Adecvarea înaintea costului:** nu prezentați niciodată un mix care nu satisface bilanțul energetic sau capacitatea de vârf (inclusiv raționamentul n-1 pentru cea mai mare unitate, acolo unde documentul solicită siguranța în alimentare).
- **Fezabilitatea înaintea ambiției:** afirmațiile privind calendarul trebuie să treacă testul duratelor de realizare. Precizați logica punerii în funcțiune pentru fiecare activ nou.
- **Fără ipoteze tacite:** fiecare dată de intrare care nu provine din document are o înregistrare în registru și apare în raport.
- **Valori monetare coerente:** o singură bază de preț (reală, an de bază precizat, EUR), o singură convenție privind rata de actualizare (WACC real cu prețuri reale), declarată pe tot parcursul documentului.
- **Disciplina unităților:** MWh vs. GWh, căldură utilă vs. livrată vs. produsă, MW_th vs. MW_e — etichetați totul; reconciliați totalurile cu documentul.
- **Reproductibilitatea:** efectuați calculele prin `scripts/lcoh_model.py` (sau printr-un registru de calcul transparent echivalent) și păstrați fișierul datelor de intrare, astfel încât clientul să poată audita.
