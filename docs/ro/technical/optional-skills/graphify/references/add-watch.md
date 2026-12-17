# Referință graphify: adăugarea unui URL și monitorizarea unui director

Încarcă această referință când utilizatorul a executat `/graphify add <url>` sau a transmis `--watch`. Niciuna dintre acestea nu face parte din construcția implicită.

## Pentru /graphify add

Preia un URL și adaugă-l la corpus, apoi actualizează graful.

```bash
$(cat graphify-out/.graphify_python) -c "
import sys
from graphify.ingest import ingest
from pathlib import Path

try:
    out = ingest('URL', Path('./raw'), author='AUTHOR', contributor='CONTRIBUTOR')
    print(f'Saved to {out}')
except ValueError as e:
    print(f'error: {e}', file=sys.stderr)
    sys.exit(1)
except RuntimeError as e:
    print(f'error: {e}', file=sys.stderr)
    sys.exit(1)
"
```

Înlocuiește `URL` cu URL-ul efectiv, `AUTHOR` cu numele utilizatorului, dacă este furnizat, și procedează la fel pentru `CONTRIBUTOR`. Dacă comanda se încheie cu o eroare, spune-i utilizatorului ce nu a funcționat — nu continua în tăcere. După o salvare reușită, execută automat fluxul `--update` pe `./raw` pentru a integra noul fișier în graful existent.

Tipuri de URL acceptate (detectate automat):
- YouTube / orice URL video → fișierul audio este descărcat prin yt-dlp și transcris în `.txt` la următoarea rulare (necesită `pip install 'graphifyy[video]'`)
- Twitter/X → preluat prin oEmbed, salvat ca `.md` cu textul postării și autorul
- arXiv → rezumatul + metadatele sunt salvate ca `.md`
- PDF → descărcat ca `.pdf`
- Imagini (.png/.jpg/.webp) → descărcate, Claude le analizează vizual la următoarea rulare
- Orice pagină web → convertită în Markdown prin html2text

---

## Pentru --watch

Pornește în fundal un proces de monitorizare a unui director care actualizează automat graful la modificarea fișierelor.

```bash
$(cat graphify-out/.graphify_python) -m graphify.watch INPUT_PATH --debounce 3
```

Înlocuiește INPUT_PATH cu directorul de monitorizat. Comportamentul depinde de ce s-a modificat:

- **Numai fișiere de cod (.py, .ts, .go etc.):** reexecută imediat extragerea AST + reconstrucția + gruparea în clustere, fără a necesita LLM. `graph.json` și `GRAPH_REPORT.md` sunt actualizate automat.
- **Documente, lucrări științifice sau imagini:** scrie indicatorul `graphify-out/needs_update` și afișează o notificare de executare a `/graphify --update` (este necesară o nouă extragere semantică LLM).

Temporizarea evenimentului (implicit 3 s): așteaptă încetarea activității fișierelor înaintea declanșării, astfel încât o serie de scrieri paralele realizate de agenți să nu declanșeze câte o reconstrucție pentru fiecare fișier.

Apasă Ctrl+C pentru oprire.

Pentru fluxuri de lucru bazate pe agenți: rulează `--watch` într-un terminal în fundal. Modificările de cod realizate de agenți în serii sunt detectate automat între serii. Dacă agenții scriu și documente sau note, va fi necesară o rulare manuală `/graphify --update` după seriile respective.
