# Referință graphify: hook de commit și integrarea nativă CLAUDE.md

Încarcă această referință când utilizatorul a cerut instalarea hook-ului post-commit sau integrarea graphify în CLAUDE.md al unui proiect.

## Pentru hook-ul git commit

Instalează un hook post-commit care reconstruiește automat graful după fiecare commit. Nu necesită niciun proces în fundal — se declanșează o singură dată pentru fiecare commit și funcționează cu orice editor.

```bash
graphify hook install    # install
graphify hook uninstall  # remove
graphify hook status     # check
```

După fiecare `git commit`, hook-ul detectează fișierele de cod care s-au modificat (prin `git diff HEAD~1`), reexecută extragerea AST pe acele fișiere și reconstruiește `graph.json` și `GRAPH_REPORT.md`. Modificările de documente/imagini sunt ignorate de hook — execută manual `/graphify --update` pentru acestea.

Dacă există deja un hook post-commit, graphify adaugă instrucțiuni la acesta, în loc să îl înlocuiască.

---

## Pentru integrarea nativă CLAUDE.md

Execută o singură dată pentru fiecare proiect pentru ca graphify să fie permanent disponibil în sesiunile Claude Code:

```bash
graphify claude install
```

Aceasta scrie o secțiune `## graphify` în fișierul local `CLAUDE.md`, care instruiește Claude să verifice graful înainte de a răspunde la întrebări despre baza de cod și să îl reconstruiască după modificările codului. În sesiunile viitoare nu este necesară nicio invocare manuală `/graphify`.

```bash
graphify claude uninstall  # remove the section
```
