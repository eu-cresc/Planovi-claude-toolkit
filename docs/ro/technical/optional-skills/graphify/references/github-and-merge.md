# Referință graphify: clonare GitHub și îmbinare între repository-uri

Încarcă această referință când utilizatorul a transmis unul sau mai multe URL-uri `https://github.com/...`, ori a indicat mai multe subdirectoare locale de îmbinat într-un singur graf.

### Pasul 0 — Clonează repository-urile GitHub (numai dacă s-a indicat un URL GitHub)

**Un singur repository:**

```bash
LOCAL_PATH=$(graphify clone <github-url> [--branch <branch>])
# Use LOCAL_PATH as the target for all subsequent steps
```

**Mai multe repository-uri (graf între repository-uri):**

```bash
# Clone each repo, run the full pipeline on each, then merge
graphify clone <url1>   # → ~/.graphify/repos/<owner1>/<repo1>
graphify clone <url2>   # → ~/.graphify/repos/<owner2>/<repo2>
# Run /graphify on each local path to produce their graph.json files
# Then merge:
graphify merge-graphs \
  ~/.graphify/repos/<owner1>/<repo1>/graphify-out/graph.json \
  ~/.graphify/repos/<owner2>/<repo2>/graphify-out/graph.json \
  --out graphify-out/cross-repo-graph.json
```

Graphify clonează în `~/.graphify/repos/<owner>/<repo>` și reutilizează clonele existente la rulări repetate. Fiecare nod din graful îmbinat conține un atribut `repo`, astfel încât să poată fi filtrat după origine.

**Mai multe subdirectoare locale (monorepo sau structură cu mai multe servicii):**

Fluxul skill-ului scrie toate rezultatele intermediare și finale în `graphify-out/` din directorul de lucru curent. Rularea skill-ului separat pe fiecare subdirector va suprascrie același director de rezultate. În schimb, utilizează CLI direct pentru fiecare subdirector — aceasta plasează `graphify-out/` *în interiorul* căii scanate:

```bash
graphify extract ./core/     # → ./core/graphify-out/graph.json
graphify extract ./service/  # → ./service/graphify-out/graph.json
graphify extract ./platform/ # → ./platform/graphify-out/graph.json
# Add --backend gemini|kimi|openai|deepseek|claude-cli depending on which API key you have set

# Then merge at the project root:
graphify merge-graphs \
  ./core/graphify-out/graph.json \
  ./service/graphify-out/graph.json \
  ./platform/graphify-out/graph.json \
  --out graphify-out/graph.json
```

Odată ce există `graphify-out/graph.json`, este utilizată calea rapidă de mai sus: orice întrebare despre baza de cod execută `graphify query` direct pe graful îmbinat — fără o nouă extragere și fără verificarea dimensiunii.
