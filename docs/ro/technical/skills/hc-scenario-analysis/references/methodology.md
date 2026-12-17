# Metodologie: LCOH, dispecerizare, optimizare, sensibilitate

## 1. Baza de preț și actualizarea

- Lucrați în **termeni reali** (EUR constanți ai unui an de bază precizat), cu o **rată de actualizare reală**, SAU exclusiv în termeni nominali, cu o rată nominală — nu le amestecați niciodată. Implicit: real.
- Valori implicite ale ratei de actualizare (înregistrați-le ca ipoteze dacă nu sunt furnizate):
  - Analiza financiară pentru un operator municipal/reglementat de SACET: **WACC real 4–6%**.
  - Dezvoltator privat: WACC real 6–9%.
  - Analiza societală/economică (în contextul CBA UE): rată socială de actualizare ~3% reală (verificați ghidul actual EC Economic Appraisal Vademecum înainte de a o cita).
- Precizați dacă prețurile includ TVA (în mod normal: fără TVA pentru analiza operatorului de utilități).

## 2. Costul nivelat al căldurii (LCOH) — nivelul tehnologiei

Pentru o singură măsură/instalație pe durata de viață T:

LCOH = [ Σ_{t=0..T} (I_t + M_t + F_t + E_t + C_t − R_t) / (1+r)^t ] / [ Σ_{t=1..T} Q_t / (1+r)^t ]

unde pentru fiecare an t: I = investiții (inclusiv infrastructura dedicată: conductă de racordare, punct termic, racordare la rețeaua electrică, teren, costuri de dezvoltare, rezervă pentru cheltuieli neprevăzute), M = O&M fix + variabil, F = costul combustibilului, E = costul energiei electrice (pompe de căldură, cazane electrice, pompe), C = costul CO₂ (expunerea la certificatele de emisii), R = venituri/produse secundare creditate (de ex., energie electrică din cogenerare, vânzări de răcire), Q = **căldură utilă livrată în rețea** (MWh).

Convenții:
- Numitorul utilizează căldura **introdusă în rețea la punctul de predare** pentru LCOH al tehnologiei (în concordanță cu punctul de măsurare conform art. 26 al EED). Pierderile sunt apoi imputate la nivelul sistemului.
- Includeți **reinvestiția** pentru componentele cu durata de viață < orizontul de analiză și **valoarea reziduală** (liniară) pentru durata de viață > orizont.
- Pompe de căldură: energia electrică anuală = Q_th / SPF (sezonier, nu COP de pe plăcuța de identificare). SPF depinde de temperaturile sursei și receptorului termic — documentați ipoteza regimului de temperatură.
- Cogenerare (CHP): fie (a) creditați venitul din energia electrică la numărător (recomandat, transparent), fie (b) alocați costurile după energie/exergie — precizați metoda; niciodată ambele.
- Granturi: calculați **LCOH_ungranted** (pentru clasificarea economică a măsurilor) și **LCOH_granted** (grant dedus din I_0; pentru realism tarifar). Clasificați măsurile după LCOH fără granturi, cu excepția cazului în care contextul decizional al utilizatorului este explicit condus de tarif.

## 3. LCOH al sistemului — ceea ce se minimizează de fapt

LCOH al sistemului pentru un scenariu în fereastra de analiză [t0, T]:

LCOH_sys = [ Σ_t PV(all supply costs + network CAPEX/OPEX + storage + losses' cost is implicit) ] / [ Σ_t PV(Q_delivered_to_customers) ]

Expresia de la numărător reprezintă valoarea actuală a tuturor costurilor de furnizare + CAPEX/OPEX al rețelei + stocare + costul pierderilor, care este implicit.

- Numitorul = căldura **livrată clienților** (după pierderile din rețea). Aceasta penalizează automat configurațiile cu pierderi mari și favorizează reabilitarea rețelei și reducerea temperaturii.
- Măsurile pe partea de cerere (EE/renovare) sunt integrate în două moduri coerente — alegeți UNUL și precizați-l:
  1. **Abordarea bazată pe vectorul cererii (implicită):** renovarea reduce Q la numitor și evită costurile de furnizare la numărător; costurile de renovare însele NU sunt incluse în LCOH_sys, ci sunt raportate separat ca cost al energiei economisite (CCE, EUR/MWh economisit) și comparate cu LCOH marginal al furnizării. O măsură de renovare este „în optim” atunci când CCE < LCOH marginal al furnizării pe care o înlocuiește.
  2. **Abordarea bazată pe costul total al sistemului:** includeți costurile renovării la numărător și utilizați necesarul anterior renovării ca numitor — folosiți-o atunci când utilizatorul dorește o singură metrică de cost total.
- CCE = (CAPEX anualizat al renovării × ponderea atribuită încălzirii) / MWh economisiți anual. Atribuiți numai ponderea din costul renovării integrale aferentă încălzirii atunci când renovarea are scopuri multiple (ponderea tipică atribuibilă încălzirii 40–70%; înregistrați ipoteza).

## 4. Constrângerile de adecvare (trebuie îndeplinite înainte să conteze costul)

Pentru fiecare an de etapă y și scenariu s:
- **Energie:** Σ producția anuală fezabilă a unităților puse în funcțiune ≥ necesarul de căldură produsă = necesarul livrat / (1 − ponderea pierderilor).
- **Capacitate:** Σ capacitatea fermă ≥ sarcina de vârf × (1 + marja de rezervă). Sursele neferme (solar termic) se contabilizează la contribuția lor coincidentă cu vârful (≈0 pentru sistemele cu vârf de iarnă, cu excepția cazului în care există TES sezonier). Dacă documentul impune n-1: vârful trebuie acoperit cu cea mai mare unitate indisponibilă.
- **Verificare de plauzibilitate a variațiilor/sezonalității:** bilanț lunar dacă sunt disponibile profiluri; verificați cel puțin funcționarea pe timpul verii (numai apă caldă menajeră, DHW) — cine funcționează vara și la ce cost marginal (în această situație, de regulă, câștigă solarul termic/căldura reziduală/pompele de căldură).

## 5. Modelul de dispecerizare (nivel operațional)

- Construiți/preluați curba clasată a sarcinii (LDC). Dacă se cunosc numai energia anuală + vârful, aproximați LDC cu o formă cu doi parametri, calibrată pe orele de funcționare la sarcină nominală; înregistrați aproximația.
- Ordinea de merit după **costul marginal pe termen scurt** (combustibil/energie electrică ajustată prin SPF + O&M variabil + CO₂), sub rezerva disponibilității, a funcționării obligatorii (contracte de căldură reziduală, obligațiile CHP determinate de cererea de căldură) și a limitelor de capacitate.
- Producția anuală a unității i = aria de sub LDC alocată unității i în ordinea de merit. Stocarea transferă energia din orele cu merit redus către cele cu merit ridicat; modelați cel puțin TES sezonier astfel: încărcare de la cea mai ieftină sursă de vară, descărcare care înlocuiește unitatea marginală de iarnă, cu o eficiență pe întregul ciclu de 60–80% (bazin, sezonier) / 90–98% (rezervor pe termen scurt).

## 6. Algoritmul de optimizare a investițiilor (extinderea capacității)

Algoritm de tip greedy, cu cost minim și constrângeri — transparent și justificabil pentru studii la nivel de plan:

1. Pentru fiecare an de etapă, calculați **deficitul**: insuficiența de energie și capacitate după retragerile din exploatare și modificarea cererii, plus **deficitul KPI** (de ex., MWh suplimentari de SRE necesari pentru atingerea ponderii minime).
2. Enumerați candidații fezabili pentru acel an (cea mai timpurie punere în funcțiune ≤ y; plafonul de resurse neepuizat; ritmul de implementare respectat).
3. Clasificați candidații după contribuția marginală la LCOH al sistemului = ΔPV(cost)/ΔPV(delivered heat), calculată **în raport cu dispecerizarea pe care ar obține-o efectiv** (o unitate geotermală de bază și un cazan electric de vârf nu trebuie comparate la același număr de ore de funcționare la sarcină nominală).
4. Adăugați candidatul cel mai ieftin; efectuați din nou dispecerizarea; repetați până când sunt satisfăcute cerințele de energie, capacitate ȘI toate minimele KPI.
5. Dacă un minim KPI nu poate fi atins prin candidați fezabili → scenariul este nefezabil pentru acel an de etapă; raportați cel mai devreme an fezabil al conformității și constrângerea determinantă (aceasta este o constatare-cheie a livrabilului, nu un eșec al analizei).
6. **Costul marginal al conformității** = LCOH_sys(cu constrângerile KPI) − LCOH_sys(numai adecvare). Raportați-l — factorii de decizie trebuie să vadă cât costă KPI.

Pentru ansambluri mari de candidați sau interacțiuni puternice (stocare + surse variabile), verificați rezultatul greedy cu un LP/MILP (Python `pulp` sau `scipy.optimize.linprog`; ori menționați că modelarea energyPRO/EnergyPLAN este recomandată pentru faza proiectării detaliate). Algoritmul greedy la nivel de plan + verificarea încrucișată LP reprezintă nivelul potrivit de rigoare; nu exagerați precizia modelului orar.

## 7. Coerența între perioade

- Deciziile sunt cumulative: capacitatea pusă în funcțiune pentru 2030 rămâne disponibilă în 2035+ (până la retragerea din exploatare). Optimizați **traiectoria**, nu instantanee izolate — o alegere puțin mai costisitoare pentru 2030 poate fi optimă dacă evită activele blocate până în 2040 (de ex., nu adăugați un nou cazan pe gaze în 2029, care, conform logicii art. 26 EED, ar deveni activ blocat până în 2035; țineți cont de interdicția EED privind capacitățile noi de producere pe bază de combustibili fosili în sistemele eficiente de încălzire centralizată).
- Efectuați o **verificare a riscului de active blocate:** orice activ a cărui durată de viață rămasă se extinde după un an de etapă în care nu mai poate contribui la mixul KPI trebuie fie (a) justificat drept capacitate de vârf/rezervă, fie (b) să aibă costul retragerii anticipate din exploatare inclus.

## 8. Analiza sensibilității

- **Tornado:** variații ±X% pe rând ale WACC (±2 pp), prețului energiei electrice (±30%), prețurilor combustibililor (±30%), prețului CO₂ (traiectorie joasă/centrală/ridicată), CAPEX (±20%, ±30% pentru geotermal/tehnologii noi), necesarului (±10%), SPF (±0.3), atât în raport cu LCOH_sys, cât și cu matricea KPI îndeplinit/neîndeplinit.
- **Valori de comutare:** raportați valoarea parametrului la care ordinea primelor două măsuri se inversează și la care un KPI nu mai este îndeplinit.
- **Robustețea scenariului:** identificați măsurile fără regrete (în optim în toate rulările analizei sensibilității) comparativ cu măsurile condiționate. Structurați recomandarea în jurul acestei distincții.

## 9. Particularități financiare ale contextului croat

- ETS1 se aplică instalațiilor de ardere cu putere termică nominală de intrare > 20 MW_th; ETS2 (din 2027) acoperă combustibilii pentru clădiri/ardere la scară mică — crește costul **scenariului contrafactual al încălzirii individuale** și al cazanelor exclusiv de căldură, cu combustibili fosili, sub prag; includeți-l în comparația contrafactuală și în costul variabil al cazanului pe gaze.
- Tarifele la căldură sunt reglementate conform metodologiei HERA — dacă utilizatorul are nevoie de impactul tarifar, transpuneți costurile anualizate în EUR/kWh livrat și comparați cu tariful curent; nu promiteți rezultate tarifare (decizie de reglementare).
- Structura tipică a finanțării: NPOO/fonduri de coeziune UE, Fondul pentru modernizare, HBOR; ipotezele privind intensitatea granturilor trebuie înregistrate și nu trebuie niciodată considerate certe în scenariul de bază, dacă nu sunt contractate.
