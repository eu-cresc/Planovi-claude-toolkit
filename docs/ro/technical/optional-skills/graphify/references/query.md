# Referință graphify: interogare, cale, explicație

Încarcă această referință atunci când utilizatorul formulează o întrebare pentru un graf existent sau rulează `/graphify path` ori `/graphify explain`. Instrucțiunile de bază pentru interogare fac trimitere aici pentru fluxul complet de traversare. Aceste fluxuri utilizează interfața de linie de comandă `graphify query` când este disponibilă și, în caz contrar, recurg la o traversare NetworkX în linie.

Două moduri de traversare — alege în funcție de întrebare:

| Mod | Opțiune | Utilizare recomandată |
|------|------|----------|
| BFS (implicit) | _(niciuna)_ | „Cu ce se conectează X?” — context larg, mai întâi vecinii cei mai apropiați |
| DFS | `--dfs` | „Cum ajunge X la Y?” — urmărirea unui lanț specific sau a unei căi de dependență |

Verifică mai întâi dacă graful există:

```bash
$(cat graphify-out/.graphify_python) -c "
from pathlib import Path
if not Path('graphify-out/graph.json').exists():
    print('ERROR: No graph found. Run /graphify <path> first to build the graph.')
    raise SystemExit(1)
"
```

Dacă verificarea eșuează, oprește-te și spune-i utilizatorului să ruleze mai întâi `/graphify <path>`.

### Pasul 0 — Extindere controlată a interogării (OBLIGATORIE înainte de traversare)

Interfața CLI `query` din graphify potrivește nodurile pe baza subșirurilor fără diferențiere de majuscule, cu IDF — în implementarea binară **nu există reducere a cuvintelor la rădăcină (stemming), sinonime sau potrivire între limbi**, iar alternativa în linie de mai jos efectuează aceeași potrivire. Dacă întrebarea utilizatorului folosește o altă limbă sau alt vocabular de domeniu decât etichetele grafului (utilizatorul spune „обработчик”, graful „handler”; utilizatorul spune „authentication”, graful „Guardian”), potrivirea literală returnează 0 rezultate, iar răspunsul devine zgomot.

Remediază acest lucru **fără a inventa termeni** prin extinderea interogării în raport cu vocabularul real al grafului:

1. Extrage vocabularul termenilor din etichetele nodurilor:

```bash
$(cat graphify-out/.graphify_python) -c "
import json, re
from pathlib import Path
data = json.loads(Path('graphify-out/graph.json').read_text(encoding='utf-8'))
vocab = set()
for n in data['nodes']:
    for c in re.findall(r'[^\W\d_]+', n.get('label','') or '', re.UNICODE):
        parts = re.findall(r'[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+', c) or [c]
        for p in parts:
            t = p.lower()
            if 3 <= len(t) <= 30:
                vocab.add(t)
Path('graphify-out/.vocab.txt').write_text('\n'.join(sorted(vocab)), encoding='utf-8')
print(f'vocab: {len(vocab)} tokens')
"
```

2. Citește `graphify-out/.vocab.txt`. Apoi selectează pentru întrebarea utilizatorului **maximum 12 termeni din această listă exactă** care corespund semantic intenției interogării. Constrângeri stricte:
   - TREBUIE să alegi numai termeni prezenți în fișierul vocabularului. NU inventa termeni.
   - Dacă un concept al interogării nu are un termen plauzibil în vocabular, omite-l — nu substitui un sinonim aproximativ din memoria de antrenare.
   - Dacă **niciun** termen din vocabular nu corespunde interogării, afișează o listă goală și spune-i utilizatorului că acest corpus nu dispune de vocabular relevant pentru întrebarea respectivă. Nu fabrica o căutare.
   - Tradu între limbi: din rusa „аутентификация” → caută `auth`, `credential`, `token`, `security` dacă și numai dacă acestea există în vocabular.
   - Morfologie: „handlers” devine `handler` dacă și numai dacă este prezent; „todos” devine `todo` dacă și numai dacă este prezent.

3. Afișează utilizatorului explicit selecția înainte de rularea interogării, pentru ca extinderea să poată fi auditată:

```
Query expanded to (from graph vocab, N tokens): [token1, token2, ...]
```

Dacă lista este goală, precizează clar acest lucru și oprește-te — nu continua cu traversarea.

### Pasul 1 — Traversare

Construiește **șirul interogării extinse** unind termenii selectați prin spații. Folosește acest șir drept `QUESTION` mai jos, NU întrebarea originală a utilizatorului. (Întrebarea originală este păstrată doar pentru `save-result` la final.)

Preferă CLI dacă este instalată:

```bash
graphify query "QUESTION"
# or: graphify query "QUESTION" --dfs --budget 3000
```

Dacă CLI nu este disponibilă, încarcă `graphify-out/graph.json` și rulează traversarea în linie:

1. Găsește 1-3 noduri ale căror etichete corespund cel mai bine termenilor extinși.
2. Rulează traversarea adecvată pornind din fiecare nod inițial.
3. Citește subgraful — etichete ale nodurilor, relații ale muchiilor, marcaje de încredere, locații ale surselor.
4. Răspunde folosind **exclusiv** conținutul grafului. Citează `source_location` atunci când invoci un fapt specific.
5. Dacă graful nu conține suficiente informații, spune acest lucru — nu inventa muchii.

```bash
$(cat graphify-out/.graphify_python) -c "
import sys, json
from networkx.readwrite import json_graph
import networkx as nx
from pathlib import Path

data = json.loads(Path('graphify-out/graph.json').read_text(encoding='utf-8'))
G = json_graph.node_link_graph(data, edges='links')

question = 'QUESTION'
mode = 'MODE'  # 'bfs' or 'dfs'
terms = [t.lower() for t in question.split() if len(t) >= 3]  # match the vocab threshold; keeps api/jwt/ios (#1392)

# Find best-matching start nodes
scored = []
for nid, ndata in G.nodes(data=True):
    label = ndata.get('label', '').lower()
    score = sum(1 for t in terms if t in label)
    if score > 0:
        scored.append((score, nid))
scored.sort(reverse=True)
start_nodes = [nid for _, nid in scored[:3]]

if not start_nodes:
    print('No matching nodes found for query terms:', terms)
    sys.exit(0)

subgraph_nodes = set()
subgraph_edges = []

if mode == 'dfs':
    # DFS: follow one path as deep as possible before backtracking.
    # Depth-limited to 6 to avoid traversing the whole graph.
    visited = set()
    stack = [(n, 0) for n in reversed(start_nodes)]
    while stack:
        node, depth = stack.pop()
        if node in visited or depth > 6:
            continue
        visited.add(node)
        subgraph_nodes.add(node)
        for neighbor in G.neighbors(node):
            if neighbor not in visited:
                stack.append((neighbor, depth + 1))
                subgraph_edges.append((node, neighbor))
else:
    # BFS: explore all neighbors layer by layer up to depth 3.
    frontier = set(start_nodes)
    subgraph_nodes = set(start_nodes)
    for _ in range(3):
        next_frontier = set()
        for n in frontier:
            for neighbor in G.neighbors(n):
                if neighbor not in subgraph_nodes:
                    next_frontier.add(neighbor)
                    subgraph_edges.append((n, neighbor))
        subgraph_nodes.update(next_frontier)
        frontier = next_frontier

# Token-budget aware output: rank by relevance, cut at budget (~4 chars/token)
token_budget = BUDGET  # default 2000
char_budget = token_budget * 4

# Score each node by term overlap for ranked output
def relevance(nid):
    label = G.nodes[nid].get('label', '').lower()
    return sum(1 for t in terms if t in label)

ranked_nodes = sorted(subgraph_nodes, key=relevance, reverse=True)

lines = [f'Traversal: {mode.upper()} | Start: {[G.nodes[n].get(\"label\",n) for n in start_nodes]} | {len(subgraph_nodes)} nodes']
for nid in ranked_nodes:
    d = G.nodes[nid]
    lines.append(f'  NODE {d.get(\"label\", nid)} [src={d.get(\"source_file\",\"\")} loc={d.get(\"source_location\",\"\")}]')
for u, v in subgraph_edges:
    if u in subgraph_nodes and v in subgraph_nodes:
        _raw = G[u][v]; d = next(iter(_raw.values()), {}) if isinstance(G, nx.MultiGraph) else _raw
        lines.append(f'  EDGE {G.nodes[u].get(\"label\",u)} --{d.get(\"relation\",\"\")} [{d.get(\"confidence\",\"\")}]--> {G.nodes[v].get(\"label\",v)}')

output = '\n'.join(lines)
if len(output) > char_budget:
    output = output[:char_budget] + f'\n... (truncated at ~{token_budget} token budget - use --budget N for more)'
print(output)
"
```

Înlocuiește `QUESTION` cu șirul **extins** al interogării, `MODE` cu `bfs` sau `dfs`, iar `BUDGET` cu bugetul de tokeni (implicit `2000` sau valoarea specificată de `--budget N`). Apoi răspunde pe baza subgrafului afișat mai sus, folosind numai ceea ce conține graful.

După redactarea răspunsului, salvează-l înapoi în graf pentru a îmbunătăți interogările viitoare. Include termenii extinși în textul `--answer` (de exemplu `"Expanded from original query via vocab: [tokens]. Then traversed..."`) astfel încât următorul `--update` să extragă istoricul extinderii ca nod al grafului:

```bash
$(cat graphify-out/.graphify_python) -m graphify save-result --question "ORIGINAL_QUESTION" --answer "ANSWER" --type query --nodes NODE1 NODE2
```

Înlocuiește `ORIGINAL_QUESTION` cu întrebarea utilizatorului, redată textual, `ANSWER` cu textul răspunsului integral (inclusiv traseul termenilor extinși), iar `NODE1 NODE2` cu lista etichetelor nodurilor citate. Aceasta închide bucla de feedback: următorul `--update` va extrage această întrebare și acest răspuns ca nod în graf.

**Memorie de lucru (buclă de autoîmbunătățire).** Adaugă un `--outcome` pentru ca sesiunile viitoare să învețe din aceasta — atașează `--outcome useful|dead_end|corrected` comenzii `save-result` (și `--correction "the right answer"` când corectezi):

- `useful` — nodurile citate au răspuns bine întrebării (devin *surse preferate*);
- `dead_end` — întrebarea/calea nu a condus la un rezultat; nu o reconstrui data viitoare;
- `corrected` — răspunsul salvat era greșit; `--correction` înregistrează informația corectă.

La **începutul** lucrului cu graful, actualizează și citește lecțiile: rulează `graphify reflect --if-stale` (economic, determinist, fără LLM; `--if-stale` evită efectuarea operațiunii atunci când `LESSONS.md` este deja mai recent decât toate intrările, de exemplu când hook-ul Git tocmai l-a actualizat), apoi citește `graphify-out/reflections/LESSONS.md`. Acesta enumeră **sursele preferate** (începe acolo), **căile fără rezultat cunoscute** (omite-le) și **corecțiile** anterioare. Rularea proprie a `reflect` menține lecțiile actuale chiar și fără hook Git; dacă hook-ul post-commit este instalat, `--if-stale` face ca rularea de la începutul sesiunii să aibă un cost aproape nul.

---

## Pentru /graphify path

Găsește calea cea mai scurtă între două concepte denumite în graf. Preferă CLI când este instalată:

```bash
graphify path "NODE_A" "NODE_B"
```

Dacă CLI nu este disponibilă, rulează în linie:

```bash
$(cat graphify-out/.graphify_python) -c "
import json, sys
import networkx as nx
from networkx.readwrite import json_graph
from pathlib import Path

data = json.loads(Path('graphify-out/graph.json').read_text(encoding='utf-8'))
G = json_graph.node_link_graph(data, edges='links')

a_term = 'NODE_A'
b_term = 'NODE_B'

def find_node(term):
    term = term.lower()
    scored = sorted(
        [(sum(1 for w in term.split() if w in G.nodes[n].get('label','').lower()), n)
         for n in G.nodes()],
        reverse=True
    )
    return scored[0][1] if scored and scored[0][0] > 0 else None

src = find_node(a_term)
tgt = find_node(b_term)

if not src or not tgt:
    print(f'Could not find nodes matching: {a_term!r} or {b_term!r}')
    sys.exit(0)

try:
    path = nx.shortest_path(G, src, tgt)
    print(f'Shortest path ({len(path)-1} hops):')
    for i, nid in enumerate(path):
        label = G.nodes[nid].get('label', nid)
        if i < len(path) - 1:
            _raw = G[nid][path[i+1]]; edge = next(iter(_raw.values()), {}) if isinstance(G, nx.MultiGraph) else _raw
            rel = edge.get('relation', '')
            conf = edge.get('confidence', '')
            print(f'  {label} --{rel}--> [{conf}]')
        else:
            print(f'  {label}')
except nx.NetworkXNoPath:
    print(f'No path found between {a_term!r} and {b_term!r}')
except nx.NodeNotFound as e:
    print(f'Node not found: {e}')
"
```

Înlocuiește `NODE_A` și `NODE_B` cu denumirile conceptelor indicate de utilizator. Explică apoi calea în limbaj accesibil — ce înseamnă fiecare pas și de ce este important.

După redactarea explicației, salveaz-o înapoi:

```bash
$(cat graphify-out/.graphify_python) -m graphify save-result --question "Path from NODE_A to NODE_B" --answer "ANSWER" --type path_query --nodes NODE_A NODE_B
```

---

## Pentru /graphify explain

Oferă o explicație în limbaj accesibil pentru un singur nod — tot ceea ce este conectat la acesta. Preferă CLI când este instalată:

```bash
graphify explain "NODE_NAME"
```

Dacă CLI nu este disponibilă, rulează în linie:

```bash
$(cat graphify-out/.graphify_python) -c "
import json, sys
import networkx as nx
from networkx.readwrite import json_graph
from pathlib import Path

data = json.loads(Path('graphify-out/graph.json').read_text(encoding='utf-8'))
G = json_graph.node_link_graph(data, edges='links')

term = 'NODE_NAME'
term_lower = term.lower()

# Find best matching node
scored = sorted(
    [(sum(1 for w in term_lower.split() if w in G.nodes[n].get('label','').lower()), n)
     for n in G.nodes()],
    reverse=True
)
if not scored or scored[0][0] == 0:
    print(f'No node matching {term!r}')
    sys.exit(0)

nid = scored[0][1]
data_n = G.nodes[nid]
print(f'NODE: {data_n.get(\"label\", nid)}')
print(f'  source: {data_n.get(\"source_file\",\"unknown\")}')
print(f'  type: {data_n.get(\"file_type\",\"unknown\")}')
print(f'  degree: {G.degree(nid)}')
print()
print('CONNECTIONS:')
for neighbor in G.neighbors(nid):
    _raw = G[nid][neighbor]; edge = next(iter(_raw.values()), {}) if isinstance(G, nx.MultiGraph) else _raw
    nlabel = G.nodes[neighbor].get('label', neighbor)
    rel = edge.get('relation', '')
    conf = edge.get('confidence', '')
    src_file = G.nodes[neighbor].get('source_file', '')
    print(f'  --{rel}--> {nlabel} [{conf}] ({src_file})')
"
```

Înlocuiește `NODE_NAME` cu conceptul despre care a întrebat utilizatorul. Redactează apoi o explicație de 3-5 propoziții despre ce reprezintă acest nod, la ce se conectează și de ce contează acele conexiuni. Folosește locațiile surselor drept citări.

După redactarea explicației, salveaz-o înapoi:

```bash
$(cat graphify-out/.graphify_python) -m graphify save-result --question "Explain NODE_NAME" --answer "ANSWER" --type explain --nodes NODE_NAME
```
