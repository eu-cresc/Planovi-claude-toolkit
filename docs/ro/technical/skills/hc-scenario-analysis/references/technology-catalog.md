# Catalogul tehnologiilor — parametri tehnico-economici impliciți, durate de realizare, constrângeri spațiale

Utilizați NUMAI atunci când documentul-sursă nu furnizează un parametru. Fiecare valoare preluată de aici reprezintă o înregistrare în registrul ipotezelor. Valorile sunt intervale orientative la nivel de plan pentru UE/Croația (EUR în termeni reali, aferenți perioadei ~2024–2026), coerente cu documentul Agenției Daneze pentru Energie "Technology Data for Generation of Electricity and District Heating" și cu experiența recentă a proiectelor UE. Pentru studii bancabile, înlocuiți valorile cu oferte ale furnizorilor/estimări FEED și, acolo unde cifrele sunt critice pentru decizie, verificați valorile actuale prin căutare pe web.

## 1. Producerea căldurii

| Tehnologie | CAPEX specific | O&M fix | O&M variabil | Eficiență / SPF | Durată de viață | Rol tipic |
|---|---|---|---|---|---|---|
| Pompă de căldură de mare capacitate — aer ambiental/apă de râu/apă de mare | 0.7–1.3 M€/MW_th (excl. racordarea la rețeaua electrică) | 2–3 €/MWh + 1.5%/an CAPEX | 1–2 €/MWh | SPF 2.8–3.6 (receptor termic 70/40°C) | 25 ani | Sarcină de bază/medie |
| Pompă de căldură de mare capacitate — ape uzate/efluent al stației de epurare | 0.8–1.4 M€/MW_th | ca mai sus | ca mai sus | SPF 3.0–4.0 | 25 ani | Sarcină de bază |
| Dublet geotermal de adâncime (bazinul Panonic din HR) | 1.8–4.5 M€/MW_th incl. puțurile; risc semnificativ al puțurilor | 2–4%/an CAPEX | redus | putere termică = f(debit l/s, ΔT); consum electric parazit 5–10% | 30 ani (puțuri 25–50) | Sarcină de bază |
| Câmp solar termic (colectoare plane de mari dimensiuni) | 250–450 €/m² instalat (câmp+conducte) | ~0.5%/an | ~0 | Producție specifică 400–550 kWh/m²/an (HR continentală) | 25–30 ani | Vară/ACM; sezonier cu TES în bazin |
| Cazan de apă caldă pe biomasă (5–20 MW) | 0.5–0.9 M€/MW | 2–3%/an | 3–5 €/MWh | 85–92% (108%+ cu condensarea gazelor de ardere) | 25 ani | Sarcină de bază/medie |
| CHP pe biomasă (ORC/abur) | 3–6 M€/MW_e | 3–4%/an | 4–8 €/MWh | η_th 60–70%, η_e 15–25% | 25 ani | Sarcină de bază + venit din energie electrică |
| Preluarea căldurii din recuperarea energiei din deșeuri | foarte specifică amplasamentului; conducta de preluare predomină | — | — | — | 25–30 ani | Sarcină de bază; dependentă de contract |
| Recuperarea căldurii reziduale industriale/de la centre de date | 0.3–1.0 M€/MW (schimbător de căldură — HX, pompe, sisteme de comandă) + conductă + adesea pompă de căldură booster | 2%/an | redus | pompă de căldură booster SPF 4–6 (salt termic mic) | 20–25 ani | Sarcină de bază; risc de contraparte |
| Cazan electric | 0.10–0.25 M€/MW + racordare la rețeaua electrică | 1%/an | ~1 €/MWh | 99% | 20 ani | Vârf, flexibilitate, P2H |
| Cazan pe gaze (existent/numai pentru vârf-rezervă) | 0.08–0.15 M€/MW | 2%/an | 1–2 €/MWh | 92–104% | 25 ani | NUMAI vârf/rezervă — EED interzice capacitatea fosilă nouă în sistemele eficiente de încălzire centralizată; verificați statutul înainte de propunere |

Valori implicite ale prețurilor combustibililor/energiei (reale, înregistrați-le + testați sensibilitatea): tocătură de biomasă 25–45 €/MWh_fuel; gaze naturale 30–50 €/MWh incl. tarife de rețea; energie electrică pentru consumatori mari 80–140 €/MWh incl. tarife de rețea (economia pompelor de căldură este dominată de aceasta — testați întotdeauna); traiectoria centrală ETS CO₂ 80–100 €/t până în 2030, în creștere spre 120–160 €/t până în 2040 (verificați curba forward actuală); ETS2 așteptat inițial semnificativ mai redus (mecanismul plafonului flexibil de 45 €/t) — verificați statutul actual.

## 2. Stocare termică

| Tip | CAPEX | Eficiența pe întregul ciclu | Rol |
|---|---|---|---|
| TES în rezervor de oțel (zilnică) | 100–250 €/m³ (~1.5–4 €/kWh) | 90–98% | Reducerea vârfurilor, optimizarea pompelor de căldură/CHP |
| TES în bazin (sezonieră, >50,000 m³) | 20–40 €/m³ | 60–80% sezonier | Sezonalitatea energiei solare termice; sisteme mari |

## 3. Infrastructura rețelei

| Element | CAPEX | Observații |
|---|---|---|
| Pereche de conducte de distribuție, urban (DN80–DN200) | 0.6–1.5 M€/km | Dependent de suprafață și de gradul de congestie |
| Pereche de conducte de transport (DN300–DN600) | 1.2–3.0 M€/km urban; 0.7–1.5 M€/km pe teren neamenajat | Conductele de racordare sursă-rețea |
| Punct termic al clientului | 15–60 k€ per racordare (în funcție de dimensiune) | |
| Program de reabilitare a rețelei/reducere a temperaturii | specific amplasamentului | Permite pierderi ↓ (țintă ≤10–12%) și surse la temperatură joasă |
| Racordare la rețeaua electrică pentru pompă de căldură mare/cazan electric | ofertă HEP-ODS/OPS; poate impune limite de calendar și cost | SOLICITAȚI CLARIFICĂRI dacă >5 MW_e |

Valori implicite ale pierderilor de rețea: sisteme HR existente mai vechi 12–18%; reabilitate 8–12%; noi la temperatură joasă 5–8%.

## 4. Măsuri pe partea de cerere (EE)

| Profunzimea renovării | Economii specifice de încălzire | Cost orientativ (lucrări complete) | Pondere atribuibilă încălzirii |
|---|---|---|---|
| Superficială (măsuri individuale) | 10–25% | 50–150 €/m² | 60–80% |
| Medie (integrală, standard) | 30–45% | 200–400 €/m² | 50–70% |
| Aprofundată (nivel nZEB) | 50–70% | 400–700 €/m² | 40–60% |

Rate realiste de renovare: 1–1.5%/an din fondul de clădiri în scenariul BAU; 2–3%/an cu programe solide (în concordanță cu Dugoročna strategija obnove — strategia de renovare pe termen lung); nu presupuneți >3%/an fără justificare explicită.

## 5. Durate de realizare — testul fezabilității (dezvoltare + autorizare + construcție, de la luarea deciziei)

| Măsură | Durata totală tipică (HR/UE) | Observații |
|---|---|---|
| Cazan electric/TES în rezervor | 1–2 ani | Racordarea la rețeaua electrică poate prelungi calendarul |
| Instalație cu cazan pe biomasă | 2–4 ani | Contractarea aprovizionării cu combustibil în paralel |
| Pompă de căldură mare cu sursă ambientală/ape uzate | 2–4 ani | Drepturi privind utilizarea apei (vodopravni uvjeti) pentru sursele de apă |
| Câmp solar termic | 2–3 ani | Asigurarea terenului + prostorni plan sunt factorii determinanți |
| Preluarea căldurii reziduale, incl. conductă | 3–5 ani | Negocierea contractului constituie adesea drumul critic |
| Geotermal de adâncime (explorare → producție) | 4–7 ani | Autorizație de explorare, risc de foraj; etapizați analiza (resursă P50/P90) |
| CHP pe biomasă/EfW | 5–8 ani | EIA (procjena utjecaja na okoliš — evaluarea impactului asupra mediului) probabilă |
| Conductă de transport pentru SACET | ~1.5–2 ani autorizare/proiectare + construcție la ~2–4 km/an per front în teren urban (mai rapid pe teren neamenajat) | de ex., 10 km în mediul urban ≈ 4–6 ani în total de la decizie |
| Extinderea rețelei într-un cartier nou | 2–4 ani pe etapă | Coordonați cu lucrările rutiere |
| TES sezonieră în bazin | 3–5 ani | Teren + geotehnică |

Regulă: cea mai timpurie punere în funcțiune = anul deciziei (presupuneți anul analizei + 1, cu excepția cazului în care documentul precizează că proiectul este deja în dezvoltare) + durata de realizare. Dacă un scenariu necesită activul mai devreme, scenariul trebuie să precizeze ce accelerează realizarea acestuia (autorizații deja obținute, proiectare finalizată) — în caz contrar, ajustați calendarul și înregistrați ipoteza.

## 6. Plafoane spațiale și de resurse — listă de verificare pentru fiecare candidat

- Prostorni plan: amplasamentul este destinat utilizării energetice/infrastructurii? Dacă nu, adăugați timpul de modificare a planului (1–3 ani) la durata de realizare.
- Teren pentru solar termic: suprafața brută a terenului ≈ 2.5–3.5 × suprafața de apertură a colectoarelor.
- Geotermal: plafonați producția anuală la productivitatea durabilă a rezervorului; tratați riscul explorării ca ramificație de scenariu (succes/eșec), nu ca medie.
- Biomasă: plafonați la nivelul aprovizionării regionale durabile demonstrabile (solicitați declararea razei de aprovizionare, de ex., ≤ 50–80 km); criteriile de durabilitate RED III se aplică peste praguri.
- Căldură reziduală: plafonați la profilul contractat/contractabil; aplicați o reducere de disponibilitate (de ex., 80–90%) și modelați retragerea contrapărții ca scenariu de risc.
- Pompe de căldură cu sursă de apă: limite de deversare termică și drepturi de utilizare a apei; zonele de protecție a apelor restricționează unele amplasamente.
