# Referință graphify: exporturi suplimentare și test comparativ

Încarcă această referință când utilizatorul a transmis una dintre opțiunile de export (`--wiki`, `--neo4j`, `--neo4j-push`, `--falkordb`, `--falkordb-push`, `--svg`, `--graphml`, `--mcp`) sau când corpusul este suficient de mare pentru testul comparativ de reducere a tokenilor. Fiecare pas rulează numai pentru opțiunea proprie.

### Pasul 6b — Wiki (numai cu opțiunea --wiki)

**Execută acest pas numai dacă `--wiki` a fost specificat explicit în comanda inițială.**

Execută-l înainte de pasul 9 (curățare), astfel încât `.graphify_labels.json` să fie încă disponibil.

```bash
graphify export wiki
```

### Pasul 7 — Export Neo4j (numai cu opțiunea --neo4j sau --neo4j-push)

**Dacă `--neo4j`** — generează un fișier Cypher pentru import manual:

```bash
graphify export neo4j
```

**Dacă `--neo4j-push <uri>`** — trimite direct la o instanță Neo4j aflată în funcțiune. Cere utilizatorului datele de autentificare dacă nu sunt furnizate:

```bash
graphify export neo4j --push bolt://localhost:7687 --user neo4j --password PASSWORD
```

URI-ul implicit este `bolt://localhost:7687`, utilizatorul implicit este `neo4j`. Utilizează MERGE — poate fi rulat din nou fără să creeze duplicate.

### Pasul 7a — Export FalkorDB (numai cu opțiunea --falkordb sau --falkordb-push)

**Dacă `--falkordb`** — generează un fișier Cypher. Instrucțiunile sunt OpenCypher, dar `GRAPH.QUERY` din FalkorDB execută câte o instrucțiune (nu există import în bloc al unui script precum în `cypher-shell` de la Neo4j), așadar preferă `--falkordb-push` pentru încărcarea unui graf. Folosește această opțiune numai dacă dorești artefactul portabil `cypher.txt`:

```bash
graphify export falkordb
```

**Dacă `--falkordb-push <uri>`** — trimite direct la o instanță FalkorDB aflată în funcțiune. Datele de autentificare sunt opționale; cere-le utilizatorului numai dacă instanța necesită autentificare:

```bash
graphify export falkordb --push falkordb://localhost:6379
```

URI-ul implicit este `falkordb://localhost:6379` (schema este informativă — funcționează și `redis://` sau un simplu `host:port`), autentificarea este opțională, iar graful țintă implicit este `graphify`. Utilizează MERGE — poate fi rulat din nou fără să creeze duplicate.

### Pasul 7b — Export SVG (numai cu opțiunea --svg)

```bash
graphify export svg
```

### Pasul 7c — Export GraphML (numai cu opțiunea --graphml)

```bash
graphify export graphml
```

### Pasul 7d — Server MCP (numai cu opțiunea --mcp)

```bash
$(cat graphify-out/.graphify_python) -m graphify.serve graphify-out/graph.json
```

Acesta pornește un server MCP prin stdio care expune instrumentele: `query_graph`, `get_node`, `get_neighbors`, `get_community`, `god_nodes`, `graph_stats`, `shortest_path`. Adaugă-l la Claude Desktop sau la orice orchestrator de agenți compatibil cu MCP, astfel încât alți agenți să poată interoga graful în timp real.

Pentru configurarea în Claude Desktop, adaugă în `claude_desktop_config.json`. Claude Desktop nu poate executa `$(...)`, iar în cazul `uv tool install`, `python3` de sistem nu poate importa graphify — așadar setează `command` la **calea absolută a interpretorului** afișată de `cat graphify-out/.graphify_python`:

```json
{
  "mcpServers": {
    "graphify": {
      "command": "<absolute path from: cat graphify-out/.graphify_python>",
      "args": ["-m", "graphify.serve", "/absolute/path/to/graphify-out/graph.json"]
    }
  }
}
```

### Pasul 8 — Test comparativ privind reducerea tokenilor (numai dacă total_words > 5000)

Dacă `total_words` din `graphify-out/.graphify_detect.json` este mai mare de 5.000, execută:

```bash
graphify benchmark
```

Afișează rezultatul direct în conversație. Dacă `total_words <= 5000`, omite fără notificare — pentru corpusuri mici, valoarea grafului constă în claritatea structurală, nu în comprimarea tokenilor.
