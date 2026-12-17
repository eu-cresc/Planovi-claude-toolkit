# Date de intrare, protocolul solicitărilor obligatorii și registrul ipotezelor

## 1. Inventarul datelor de intrare — ce se extrage din document și anexe

Citiți integral studiul și toate anexele înainte de a solicita orice clarificări. Construiți acest inventar (un tabel simplu în notele de lucru):

### A. Partea de cerere
| Element | Nivel de criticitate |
|---|---|
| Căldura livrată în anul de bază (MWh/an) pe zonă/sector, și dacă este normalizată climatic | CRITIC |
| Sarcina de vârf (MW_th) sau profilul de sarcină orar/lunar, sau orele de funcționare la sarcină nominală | CRITIC |
| Numărul racordărilor, suprafața racordată (m²), consumul specific (kWh/m²) | Ridicat |
| Extinderea/densificarea planificată a rețelei (necesar nou, MWh/an pe perioadă) | Ridicat |
| Programul de renovare: rată (%/an sau m²/an), profunzime (superficială/medie/aprofundată), economiile specifice | CRITIC dacă economiile EE constituie un KPI |
| Necesarul de răcire intră în domeniul de aplicare? | Ridicat |
| Ponderea apei calde menajere (determină sarcina de bază de vară → valoarea energiei solare termice/căldurii reziduale) | Ridicat |

### B. Furnizarea și rețeaua existente
| Element | Nivel de criticitate |
|---|---|
| Unitățile existente: combustibil, capacitate, eficiență, vechime, anul preconizat al retragerii din exploatare | CRITIC |
| Rețea: lungime, regim de temperatură (tur/retur °C), pierderi (% sau MWh), zone de presiune | CRITIC |
| Potențialul de reducere a temperaturii (regimurile mai joase permit utilizarea pompelor de căldură/energiei solare/căldurii reziduale) | Ridicat |
| Punctele centrale de racordare pentru surse noi; constrângeri hidraulice | Ridicat |

### C. Măsurile candidate și potențialele
| Element | Nivel de criticitate |
|---|---|
| Lista surselor candidate, cu capacitatea și potențialul anual (geotermal, pompe de căldură + sursa de căldură, biomasă, solar termic, căldură reziduală, recuperarea energiei din deșeuri — EfW, stocarea energiei termice — TES, cazane electrice, cogenerare — CHP) | CRITIC |
| Plafoanele resurselor: aprovizionarea durabilă cu biomasă (t/an → MWh/an), productivitatea puțului geotermal (l/s, °C), profilul de disponibilitate al căldurii reziduale și contrapartea | CRITIC |
| Statutul urbanistic pentru fiecare amplasament (prostorni plan namjena — destinația din planul de amenajare a teritoriului, autorizații obținute/în așteptare) | CRITIC |
| Distanța de la fiecare sursă nouă la punctul de racordare la rețea (→ km și cost de conductă) | CRITIC |
| Capacitatea de racordare la rețeaua electrică pentru pompele de căldură mari/cazanele electrice (constrângeri HEP-ODS/OPS) | Ridicat |

### D. Parametrii financiari și de piață
| Element | Nivel de criticitate |
|---|---|
| Rata de actualizare/WACC (reală sau nominală și pentru cine — operatorul de utilități, municipalitate, societate) | CRITIC |
| CAPEX/OPEX pe măsură (dacă sunt indicate în document, acestea prevalează asupra valorilor implicite din catalog) | CRITIC |
| Ipotezele și traiectoriile prețurilor combustibililor și energiei electrice | CRITIC |
| Traiectoria prețului CO₂ (EU ETS; ETS2 din 2027 pentru clădiri/ardere la scară mică) | Ridicat |
| Granturile/subvențiile presupuse (NPOO, Fondul pentru modernizare, fonduri UE, HBOR) și tratamentul acestora | Ridicat |
| Contextul tarifului de căldură (metodologia HERA), dacă impactul tarifar trebuie prezentat | Mediu |

### E. Ținte și constrângeri
| Element | Nivel de criticitate |
|---|---|
| Valorile minime ale KPI pentru fiecare an de etapă (ponderea SRE, economii %, CO₂, statutul de sistem eficient de încălzire centralizată) — așa cum sunt precizate în document sau derivate din EED/NECP | CRITIC |
| Anii de etapă (implicit 2030, 2035, 2040, 2045, 2050 dacă nu sunt precizați) | Ridicat |
| Cerințele de siguranță în alimentare (capacitatea de rezervă, n-1) | Ridicat |
| Eventualele constrângeri politice/contractuale (de ex., datele eliminării treptate a cărbunelui/gazelor, angajamente PPA) | Mediu |

## 2. Protocolul solicitărilor obligatorii

Solicitați clarificări utilizatorului (în limba acestuia, concis, grupate într-un singur mesaj) atunci când ORICE element marcat CRITIC lipsește, este ambiguu sau este contrazis în alt loc din document. Bune practici privind solicitările:

- Grupați întrebările pe teme; numerotați-le; pentru fiecare, oferiți valoarea implicită pe care ați presupune-o în caz contrar, astfel încât utilizatorul să poată răspunde printr-o simplă confirmare. Exemplu: *„3. Documentul nu indică WACC. Propun WACC real de 5% (operator municipal de utilități, finanțare pe termen lung). Confirmați sau doriți o altă valoare?”*
- Distingeți întrebările „blocante” (analiza nu poate continua în mod semnificativ) de întrebările pentru care se poate adopta o valoare implicită (veți continua cu o ipoteză înregistrată dacă nu este corectată).
- Dacă utilizatorul spune explicit „continuați cu ipoteze”, continuați — dar semnalați în rezumatul executiv al livrabilului faptul că rezultatele sunt condiționate de registrul ipotezelor.
- Inconsecvențele interne din document (de ex., tabelul necesarului ≠ suma tabelelor zonelor) sunt tratate precum datele de intrare lipsă: solicitați clarificări sau reconciliați transparent și documentați valoarea adoptată și motivul.

## 3. Registrul ipotezelor — format obligatoriu

Fiecare dată de intrare care nu este preluată textual din document primește un rând. Acest registru este o anexă a livrabilului și este menționat în text sub forma (A-xx).

| ID | Parametru | Valoare adoptată | Fundament/sursă | Tip | Testat prin analiza sensibilității? |
|---|---|---|---|---|---|
| A-01 | WACC real | 5.0% | Valoare implicită de consultant pentru operatorul municipal de SACET; confirmată de utilizator | Financiar | Da (3–8%) |
| A-02 | Conductă nouă de transport DN400, amplasament geotermal → nod CTS, 10 km | Pusă în funcțiune în 2031 | 2 ani autorizare/proiectare + 3 ani de construcție la ~3 km/an în mediul urban; tabelul duratelor de realizare din catalog | Fezabilitate | Da (±2 ani) |
| A-03 | Prețul combustibilului din biomasă | 38 EUR/MWh_fuel real 2026, +0.5%/an | Mijlocul intervalului din catalog; niciun studiu privind aprovizionarea locală disponibil | Piață | Da |

Tipuri: Financiar, Tehnic, Piață, Fezabilitate, Reglementare, Cerere.

Reguli:
- O ipoteză care influențează semnificativ rezultatul (modifică ordinea măsurilor sau îndeplinirea/neîndeplinirea KPI) TREBUIE testată prin analiza sensibilității și evidențiată explicit în rezumatul executiv.
- Nu combinați niciodată date din document și date presupuse într-o singură valoare fără o notă de subsol care să le separe.
- Dacă utilizatorul furnizează ulterior o valoare reală, actualizați registrul (nu ștergeți istoricul — marcați valoarea înlocuită).
