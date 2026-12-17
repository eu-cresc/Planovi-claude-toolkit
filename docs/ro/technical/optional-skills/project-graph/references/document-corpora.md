# Colecții de documente: reguli pentru proiectele REGEA / Novera

Setările implicite ale graphify presupun o bază de cod. Un director care conține studii croate, foi de calcul și proiecte de cereri de finanțare UE se comportă diferit, iar diferențele sunt suficient de importante pentru a fi documentate.

## Cuprins

- [Ce trebuie exclus](#ce-trebuie-exclus)
- [Ce reprezintă un nod](#ce-reprezintă-un-nod)
- [Relații care merită înregistrate](#relații-care-merită-înregistrate)
- [Dificultăți legate de limba croată](#dificultăți-legate-de-limba-croată)
- [Frecvența actualizării](#frecvența-actualizării)
- [Reguli pentru etichetele proiectelor](#reguli-pentru-etichetele-proiectelor)

## Ce trebuie exclus

Creează un `.graphifyignore` înainte de prima construire a grafului. Directoarele cu documente acumulează materiale care măresc graful fără a adăuga informație utilă:

```
# Versions and drafts
*_v[0-9]*.docx
*_stara*.docx
*_backup*
~$*
arhiva/
stare_verzije/

# Received, not authored
primljeno/
inbox/

# Binary and generated
*.zip
*.exe
graphify-out/converted/
```

Două decizii care merită luate deliberat:

**Versiunile preliminare.** Zece versiuni ale aceluiași studiu generează zece grupuri aproape identice de noduri, care estompează restul informației. Păstrează versiunea curentă; exclude-le pe celelalte. Dacă istoricul versiunilor este important, folosește Git sau sistemul de fișiere.

**Documente primite.** Ghiduri ministeriale, texte ale apelurilor UE, materiale transmise de parteneri — sunt utile ca informații de context, dar diferite de materialele proprii. Exclude-le sau păstrează-le într-un subdirector clar separat, pentru ca graful să nu confunde „ce am scris” cu „ce am primit”. Confundarea acestora poate duce la citarea unei afirmații dintr-un text de apel drept rezultat al propriei analize.

## Ce reprezintă un nod

Pentru cod, nodurile sunt funcții și clase. Pentru acest tip de material, nodurile utile sunt:

- **Documente** — fiecare studiu, plan, cerere de finanțare, contract;
- **Proiecte și programe** — ESCALATE, LIFE-2026-CET-PDA, BETTERRENO, Interreg;
- **Organizații** — REGEA, HEP Toplinarstvo, Kraš, HBOR, municipalități partenere;
- **Locuri** — orașul sau municipalitatea vizată de plan;
- **Instrumente de reglementare** — EED art. 25, anexa X, NECP, ZOEU, linii de credit HBOR;
- **Repere cantitative** — scenarii denumite, ani de referință, praguri KPI.

Ultima categorie este cea pe care oamenii o omit și apoi regretă. Un nod pentru „Scenarij 2030 — udio OIE 45%” (Scenariul 2030 — pondere SRE 45%) permite ulterior identificarea documentelor care utilizează această ipoteză și a celor trei documente care presupun, fără să precizeze, altceva.

## Relații care merită înregistrate

- **cites / references** — un document face trimitere la altul;
- **derives-from** — o valoare dintr-un document a fost calculată din datele altui document;
- **supersedes** — o versiune mai recentă înlocuiește o analiză anterioară;
- **applies-to** — un instrument de reglementare se aplică unui document sau proiect;
- **prepared-for** — clientul, ministerul sau organismul finanțator.

`derives-from` este muchia cu cea mai mare valoare în întregul corpus și cea mai ușor de pierdut. Când o cifră dintr-un studiu provine dintr-o foaie de calcul, legătura respectivă nu există decât în memoria cuiva. Înregistreaz-o dacă sursa poate fi identificată; marcheaz-o drept inferată dacă este doar o presupunere rezonabilă.

## Dificultăți legate de limba croată

**Diacriticele se păstrează la conversie.** Verificat: č, ć, ž, š, đ sunt păstrate la conversia `.docx` → Markdown. Nu este necesară transliterarea.

**Nivelurile titlurilor Word nu sunt păstrate.** Convertorul transformă Heading 1/2/3 în paragrafe simple. Ierarhia documentului reprezentată numai de stilurile titlurilor se pierde. Dacă structura studiului contează, verifică `graphify-out/converted/` înainte de a avea încredere în ierarhia grafului.

**Cazul gramatical și flexiunea împiedică potrivirea exactă.** Declinarea croată face ca aceeași entitate să apară ca „Grad Karlovac”, „Grada Karlovca”, „u Karlovcu”. Interoghează mai întâi forma de nominativ; dacă rezultatele sunt puține, încearcă un subșir distinctiv, în loc de a presupune absența. Aceasta este cea mai frecventă cauză a unui fals rezultat „fără rezultate” în acest corpus.

**Colecțiile multilingve sunt normale.** Un director de proiect conține frecvent studii în croată alături de cereri de finanțare UE în engleză privind aceeași activitate. Același concept există atunci sub două etichete — „plan grijanja i hlađenja” și „heating and cooling plan”. Interoghează-le pe ambele când căutarea produce puține rezultate.

## Frecvența actualizării

- **După adăugarea sau revizuirea substanțială a unui document** — reconstruiește porțiunea respectivă.
- **Înainte de transmiterea oricărui document** unei bănci, unui minister sau unei agenții UE — un graf învechit în timpul verificării finale a coerenței este mai problematic decât lipsa grafului, deoarece pare o sursă autorizată.
- **Nu după fiecare mică modificare** — zgomotul suplimentar nu justifică efortul.

`graphify check-update .` indică dacă o reextragere semantică este în așteptare, oferind un semnal mai bun decât estimarea în funcție de marcajele temporale.

## Reguli pentru etichetele proiectelor

Utilizează formatul `<organisation>-<project>`, cu litere mici, cratime și etichete stabile în timp:

```
regea-escalate
regea-hc-planovi
regea-kras-zapresic
novera-krk
hep-life-pda
```

Stabilitatea este mai importantă decât eleganța. Reînregistrarea sub o etichetă modificată lasă vechea intrare fără legătură în graful global, iar `graphify global list` devine o listă de elemente care pot exista sau nu în prezent.
