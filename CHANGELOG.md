# Evidencija izmjena

## 1.1.2 — 2026-12-14
- Agenti (`.claude/agents/`, svih sedam): u zaglavlje dodano polje `skills:`, koje pri pokretanju agenta ubacuje
  cijeli sadržaj navedenih skillova u njegov kontekst. Dosad je u tekstu agenta stajalo „Prije rada učitaj skill …”,
  a u retku `tools:` nije bilo alata `Skill`, pa su agenti radili bez protokola. Redak `tools:` nije mijenjan.
  - `pgh-podaci`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-tehnicki`: `pgh-protokol`, `hc-scenario-analysis`, `hc-plan-creator`
  - `pgh-financijski`: `pgh-protokol`, `hc-scenario-analysis`
  - `pgh-pravnik`: `pgh-protokol`, `hc-plan-creator`
  - `pgh-prostorni`: `pgh-protokol`
  - `pgh-pisac`: `pgh-protokol`, `hc-plan-creator`, `formatiranje-studije`
  - `pgh-kontrolor`: `pgh-protokol`, `revizija-dokumenata`, `hc-plan-creator`
- Uvodni odlomak svakog agenta: „Prije rada učitaj skill(ove) …” zamijenjeno s „Već su ti učitani skillovi …”
  (odnosno „Već ti je učitan skill …”), uz zaštitnu uputu — ako sadržaj skilla nije u kontekstu, agent prije rada
  alatom Read čita njegov `SKILL.md` (`.claude/skills/<naziv>/` u projektu ili u korisničkoj mapi), gdje su i
  `references/` i `scripts/` na koje skill upućuje.
- Skill `revizija-dokumenata`: uklonjen odjeljak „Detaljne reference”, koji je upućivao na tri datoteke kojih u
  repozitoriju nikad nije bilo (`references/financijski-pokazatelji.md`, `references/eu-i-hbor-provjere.md`,
  `references/kontrolna-lista.md`). Sadržaj tih datoteka nije nadomješten.
- Skill `pgh-protokol`: dopunjen pravilima koja su dosad postojala samo u radnoj inačici autora.
  - §1: mapa `gis/` (`ulazni/` i `izlazni/`) u shemi radnog direktorija — na nju se već pozivao agent `pgh-prostorni`;
    pravilo da zatečena struktura mapa projekta ima prednost pred shemom `gradovi/<grad>/`.
  - §3: na kapiji K2 odobravaju se i obuhvat mreže i trase.
  - Novi §8 „Pravila iz korekcija”: izmjene Mastera i plana po skupinama uz odobrenje, upis u .xlsx/.docx samo preko
    COM-a, Office procesi se ne gase, provjera .docx s praćenim izmjenama nad `word/document.xml`, nositelj i rok
    uz otvorene stavke, jedan kanonski Master, GIS slojevi na zajedničkoj lokaciji projekta.
- Upute (`docs/UPUTE_ZA_KORISTENJE.md` i `.docx`): oznaka verzije 1.1.2; sadržaj uputa nije mijenjan.

## 1.1.1 — 2026-12-07
- Ispravak skilla `pgh-power-bi` (dodan 2. 11. 2026., nakon verzije 1.0, bez zapisa u ovoj evidenciji): upućivao je
  na predložak u mapi `power-bi/karlovac/` „u ovom repozitoriju”, a te mape u repozitoriju nikad nije bilo. Sada
  upućuje na ogledni projekt na SharePointu (`1_Karlovac/4_Power_BI/`) i kaže da je to primjer strukture i načina
  rada, a ne gotov predložak.
- `pgh-power-bi`: novo pravilo — Power BI projekt grada ne ulazi u repozitorij, a predmemorija `cache.abf` (učitani
  podaci) i lokalne postavke ne kopiraju se ni dijele. Postupak za novi grad dopunjen: kopiranje bez predmemorije,
  putanja Mastera u parametru `MasterSheetPath`, uklanjanje vrijednosti upisanih izravno u upit, `UPUTE.txt` iznova.
  Dvije napomene vezane uz jedan grad poopćene.
- Skill upisan u `README.md`, `CLAUDE.md` i upute (`docs/UPUTE_ZA_KORISTENJE.md` i `.docx`, verzija 1.1.1);
  `reference/sharepoint-lokacije.md`: redak za Power BI projekt.
- `.gitignore`: `**/.pbi/` i `*.pbix`.
- Licencija: **EUPL-1.2**, nositelj prava REGEA — datoteka `LICENCE` (službeni engleski tekst) i odjeljak „Licencija”
  u `README.md`. Opcionalni skill `graphify` djelo je trećih osoba i ostaje pod vlastitom licencijom (Apache-2.0).
- `reference/sharepoint-lokacije.md`: site se navodi nazivom, bez web-adrese (repozitorij je javan); dodano kako do
  datoteka doći po nazivu.

## 1.1 — 2026-12-07
- Veza sa **scenarijskim dashboardom** Plana grijanja i hlađenja. Dashboard (motor u Master tablici, lokalna
  web-aplikacija, karta širenja CTS-a, objavljiva preslika, naredba `/pgh-dashboard`) održava se u zasebnom
  repozitoriju [`ivanprzulj-max/Plan_G-H_Dashboard`](https://github.com/ivanprzulj-max/Plan_G-H_Dashboard);
  u ovaj repozitorij njegov se kod **ne kopira**.
- Novi skill `pgh-scenarijski-dashboard`: upućuje na taj repozitorij, kaže kada se dashboard radi u lancu (nakon
  K2), koje ulaze treba od agenata i koja pravila vrijede (podaci grada izvan repozitorija, upis motora u Master
  samo uz odobrenje i zapis u `LOG_IZMJENA`).
- `README.md`, `CLAUDE.md` i upute (`docs/UPUTE_ZA_KORISTENJE.md` i `.docx`, verzija 1.1): novi odjeljak odnosno
  poglavlje *Scenarijski dashboard plana*.

## 1.0 — 2026-11-02
- Prva verzija repozitorija.
- Skillovi preuzeti iz osobne baze I. Pržulja (claude.ai): `hc-plan-creator`, `hc-scenario-analysis`,
  `pgh-protokol`, `revizija-dokumenata`, `formatiranje-studije`; opcionalno `project-graph`, `graphify`.
- `pgh-protokol`: dodan agent `pgh-prostorni` (mapa `radni/prostorni/`, prefiks `P-PRO-`, sudjelovanje u K2) —
  usklađeno s praksom na Karlovcu.
- Agenti `pgh-*` (7): **rekonstruirani** iz protokola i radnih artefakata agenata na SharePointu
  (`1_Karlovac/8_Radno/`, `7_Prostorna_analiza/`, `5_Plan_G&H/Radno/VERZIJA.md`), jer izvorne definicije nisu
  pronađene ni u bazi skillova ni na SharePointu. Treba ih pregledati i po potrebi zamijeniti izvornicima.
- Dodani `CLAUDE.md`, reference, predložak radnog direktorija, skripte i upute.
