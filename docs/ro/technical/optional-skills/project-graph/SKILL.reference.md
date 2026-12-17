---
name: project-graph
description: "Menține și consultă un graf de cunoștințe persistent al unui director de proiect (REGEA, Novera, proiecte UE, studii, planuri de încălzire și răcire). Utilizează-l la ÎNCEPUTUL lucrului în orice director de proiect care are sau ar trebui să aibă un director graphify-out/ — consultă graful înainte de a căuta prin grep sau de a citi fișiere, astfel încât răspunsurile să se bazeze pe întregul corpus, nu doar pe fișierul deschis întâmplător. Activează competența ori de câte ori utilizatorul întreabă despre conținutul unui proiect, relațiile dintre documente, proveniența unei valori sau ipoteze, impactul unei modificări ori cere construirea, actualizarea sau înregistrarea grafului unui proiect. Activează și pentru formulările croate 'što imamo o', 'gdje smo ovo pisali', 'iz kojeg dokumenta je ovaj broj', 'poveži dokumente', 'napravi graf projekta', 'osvježi graf'. Se aplică atât colecțiilor de documente (.docx/.xlsx/.pdf/.md), cât și codului."
---

# project-graph

Integrează instrumentul `graphify` într-un ciclu de viață pentru fiecare proiect: se construiește o dată, se consultă constant, se actualizează când nu mai reflectă situația curentă.

Această competență **nu reimplementează** fluxul de extragere graphify. Pentru o construire nouă, transferă operațiunea către competența `graphify`. Ea gestionează toate activitățile conexe: decide când să consulte sau să reconstruiască graful, îl menține actualizat, îl înregistrează pentru căutări între proiecte și aplică reguli adecvate colecțiilor de documente, nu bazelor de cod.

## Obiceiul fundamental

Citirea fișierelor unul câte unul duce la pierderea contextului. Un studiu citează o valoare, aceasta provine dintr-un fișier de calcul aflat la trei directoare distanță, iar nimeni nu-și mai amintește care. Graful există pentru a răspunde la acest tip de întrebare într-un singur pas.

Prin urmare, **dacă directorul proiectului are un graf, interoghează-l înainte de a accesa sistemul de fișiere**. Nu în locul citirii documentelor, ci înainte, pentru a ști ce fișiere trebuie citite.

## Pasul 1 — Orientare

La începutul unei activități semnificative într-un director de proiect, verifică starea:

```bash
ls graphify-out/graph.json 2>/dev/null && graphify check-update . 2>&1 | tail -5
```

Trei rezultate posibile:

| Stare | Ce înseamnă | Continuă la |
|---|---|---|
| `graph.json` există, nicio actualizare în așteptare | Graful este actual | Pasul 2 (consultare) |
| `graph.json` există, actualizare în așteptare | Corpusul s-a modificat de la ultima construire | Pasul 3 (actualizare), apoi pasul 2 |
| Nu există `graph.json` | Nu a fost construit aici | Pasul 4 (inițializare) |

Efectuează verificarea o dată pe sesiune, nu pentru fiecare mesaj. După ce afli starea, continuă lucrul pe baza acesteia.

## Pasul 2 — Consultare înaintea citirii

Alege forma de interogare potrivită întrebării. Nu utiliza implicit `query` pentru orice situație — celelalte comenzi sunt mai economice și mai precise.

| Tipul întrebării | Comandă |
|---|---|
| „Ce avem despre X?” / întrebare deschisă | `graphify query "X" --budget 2000` |
| „De unde provine această valoare?” | `graphify query "X" --dfs` — urmărește o cale, în loc de explorarea ramificațiilor |
| „Cum se leagă A și B?” | `graphify path "A" "B"` |
| „Ce este X, în termeni simpli?” | `graphify explain "X"` |
| „Dacă modific X, ce se poate afecta?” | `graphify affected "X" --depth 2` |
| „Care sunt documentele centrale?” | `graphify god-nodes --top 10` |

Citește apoi fișierele specifice indicate de graf. Graful îți arată *unde să cauți*; fișierele rămân sursa de referință pentru cifre și formulări exacte. Nu cita o valoare din rezultatele grafului ca și cum ar proveni direct din document — deschide documentul.

### Reintroducerea rezultatelor

Atunci când o interogare a rezolvat efectiv o problemă, înregistrează rezultatul pentru ca graful să identifice nodurile esențiale:

```bash
graphify save-result --question "..." --answer "..." --nodes "Node A" "Node B" --outcome useful
```

Folosește `--outcome dead_end` când graful te-a îndrumat într-o direcție inutilă și `--outcome corrected --correction "..."` când a fost în mod concret eronat. Aceasta necesită o singură comandă și face utilă rularea ulterioară a `graphify reflect`. Omite înregistrarea pentru căutări triviale — consemnarea tuturor detaliilor adaugă doar zgomot.

## Pasul 3 — Actualizarea unui graf învechit

Pentru modificări de cod și Markdown, calea incrementală nu necesită un LLM și durează câteva secunde:

```bash
graphify update .
```

În colecțiile de documente (`.docx`, `.xlsx`, `.pdf`), `update` nu va reconstitui singur relațiile semantice — acestea provin dintr-o etapă de raționament, nu din analiza unui AST. Dacă documentele s-au modificat substanțial, rulează din nou extragerea din competența graphify pentru fișierele modificate, în loc de a te baza pe `update`.

Dacă reconstrucția produce mai puține noduri decât anterior, graphify refuză în mod implicit suprascrierea. Mecanismul de protecție este justificat — investighează înainte de a-l suprascrie. Folosește `--force` numai dacă știi de ce s-a redus corpusul (documente șterse sau consolidate efectiv). Dispariția neanunțată a unor noduri indică de obicei o extragere întreruptă, nu o reducere a proiectului.

După orice reconstrucție, reînregistrează graful (pasul 5).

## Pasul 4 — Inițializarea grafului unui proiect nou

Confirmă mai întâi existența instrumentului. **Pachetul PyPI este `graphifyy`, nu `graphify`** — `pip install graphify` eșuează cu mesajul „no matching distribution”, ceea ce poate crea confuzie:

```bash
graphify --version || pip install graphifyy --break-system-packages
```

Transferă apoi operațiunea către competența graphify pentru a rula fluxul complet asupra directorului. În prealabil, aplică regulile din `references/document-corpora.md` — pentru materialele REGEA/Novera, setările implicite optimizate pentru cod sursă vor introduce zgomot și vor rata relațiile care contează.

Două aspecte de cunoscut înaintea construirii unui graf cu multe documente:

- **`graphify extract` în mod headless necesită o cheie API LLM** pentru orice fișier `.docx`/`.pdf`/`.xlsx`/`.md`. Fără cheie, comanda se oprește cu eroare. Calea bazată pe competență nu necesită cheia — etapa de raționament *reprezintă* extragerea. Pentru colecții de documente, folosește abordarea bazată pe competență.
- **Fișierele Office sunt convertite mai întâi în fișiere Markdown auxiliare**, în `graphify-out/converted/`. Diacriticele croate sunt păstrate, dar nivelurile titlurilor Word devin paragrafe simple; structura reprezentată exclusiv prin ierarhia titlurilor se pierde. Dacă structura documentului contează, verifică fișierul auxiliar înainte de a avea încredere în ierarhia identificată de graf.

## Pasul 5 — Înregistrarea pentru căutări între proiecte

Fiecare proiect păstrează propriul graf. Înregistrarea în graful global îl face accesibil ulterior fără comasarea colecțiilor:

```bash
graphify global add graphify-out/graph.json --as <project-tag>
graphify global list
```

Folosește o etichetă stabilă și evidentă — de regulă, denumirea directorului proiectului (`regea-escalate`, `novera-krk`, `hep-life-pda`). Reînregistrează după fiecare reconstrucție; intrarea este înlocuită, nu duplicată.

Pentru a interoga toate proiectele înregistrate, indică graful global:

```bash
graphify query "..." --graph "$(graphify global path)"
```

## Pasul 6 — Configurarea consultării automate

Descrierile competențelor declanșează activarea probabilistic. Instrucțiunile proiectului sunt întotdeauna în context. Pentru a automatiza fiabil procesul, include regula în instrucțiunile proiectului, nu te baza numai pe declanșarea acestei competențe.

La configurarea proiectului, generează un bloc pe care utilizatorul îl poate introduce în instrucțiunile proiectului Cowork:

```
This project has a graphify knowledge graph at graphify-out/graph.json.
Before answering questions about the contents of this project, or before
searching or reading files to find something, run a graphify query first
and use the result to decide which files to open. Do not answer from a
single file when the graph shows related material elsewhere.
Refresh the graph with `graphify update .` if it looks stale.
```

Echivalentul în limba română: proiectul dispune de un graf de cunoștințe graphify la `graphify-out/graph.json`. Înainte de a răspunde la întrebări privind conținutul său sau de a căuta și citi fișiere, rulează o interogare graphify și folosește rezultatul pentru a decide ce fișiere să deschizi. Nu răspunde dintr-un singur fișier dacă graful indică materiale conexe în altă parte. Actualizează graful cu `graphify update .` dacă pare învechit.

Adaptează formularea la proiect, dar păstrează cele două părți esențiale: *interogare înainte de citirea fișierelor* și *graful stabilește ce fișiere trebuie citite*. Explică-i utilizatorului că introducerea acestor instrucțiuni asigură automatizarea — competența singură nu o garantează.

Pentru proiectele gestionate prin Git, `graphify hook install` adaugă hook-uri post-commit și post-checkout pentru menținerea grafului actual fără intervenție manuală. Oferă opțiunea; nu o instala fără solicitare, deoarece efectuează înscrieri în `.git/hooks`.

## Reguli de onestitate

Graful este o hartă, nu teritoriul, și este construit parțial prin inferență.

- Distinge între ceea ce graful a *extras* și ceea ce a *dedus*. Muchiile deduse sunt plauzibile, nu verificate. Dacă un răspuns se bazează pe una dintre ele, precizează acest lucru.
- Dacă graful nu identifică o cale între două elemente, înseamnă că nu a găsit o legătură — nu că nu există nicio legătură. Formulează prima afirmație.
- Nu prezenta o valoare, dată sau citat din rezultatul grafului ca informație cu sursă confirmată. Deschide fișierul și verifică. Este important tocmai pentru documentele în care tentația de a omite verificarea este mare: modele financiare, cereri de finanțare UE, documente destinate unei bănci sau unui minister.
- Dacă graful este învechit și nu a existat timp pentru reconstrucție, precizează care graf este învechit și răspunde totuși — un răspuns marcat ca bazat pe informații neactualizate este preferabil unui răspuns întârziat.

## Fișiere de referință

- `references/document-corpora.md` — reguli pentru proiectele documentare REGEA/Novera: excluderi, tipuri de noduri, frecvența actualizării și dificultățile specifice limbii croate.
