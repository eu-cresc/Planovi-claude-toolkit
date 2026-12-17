# Referință graphify: transcrierea materialelor video și audio

Încarcă această referință numai atunci când `detect` a raportat unul sau mai multe fișiere `video`. Un corpus fără material video nu citește niciodată acest fișier.

### Pasul 2.5 — Transcrie fișierele video/audio (numai dacă au fost detectate fișiere video)

Omite integral acest pas dacă `detect` a returnat zero fișiere `video`.

Fișierele video și audio nu pot fi citite direct. Transcrie-le mai întâi în text, apoi tratează transcrierile ca fișiere document în pasul 3.

**Strategie:** citește nodurile centrale din `graphify-out/.graphify_detect.json` (sau din fișierul de analiză, dacă există de la o rulare anterioară). Ești deja un model de limbaj — scrie tu însuți, pornind de la etichetele respective, un indiciu de domeniu într-o singură propoziție. Apoi transmite-l către Whisper ca prompt inițial. Nu este necesar niciun apel API separat.

**Totuși**, dacă corpusul are *numai* fișiere video și nu conține alte documente/cod, utilizează promptul generic de rezervă: `"Use proper punctuation and paragraph breaks."`

**Pasul 1 — Scrie tu însuți promptul Whisper.**

Citește etichetele principalelor noduri centrale din rezultatul detectării sau analizei, apoi compune o propoziție scurtă care indică domeniul, de exemplu:

- Etichete: `transformer, attention, encoder, decoder` → `"Machine learning research on transformer architectures and attention mechanisms. Use proper punctuation and paragraph breaks."`
- Etichete: `kubernetes, deployment, pod, helm` → `"DevOps discussion about Kubernetes deployments and Helm charts. Use proper punctuation and paragraph breaks."`

**Export-o** ca `GRAPHIFY_WHISPER_PROMPT` (denumirea exactă citită de instrumentul de transcriere — și trebuie executat `export` asupra ei, astfel încât procesul Python copil să o vadă) pentru comanda următoare.

**Pasul 2 — Transcrie:**

```bash
export GRAPHIFY_WHISPER_MODEL=base  # or whatever --whisper-model the user passed (must be exported)
export GRAPHIFY_WHISPER_PROMPT="<the one-sentence domain hint you composed in Step 1>"
$(cat graphify-out/.graphify_python) -c "
import json, os, sys
from pathlib import Path
from graphify.transcribe import transcribe_all

detect = json.loads(Path('graphify-out/.graphify_detect.json').read_text(encoding=\"utf-8\"))
video_files = detect.get('files', {}).get('video', [])
prompt = os.environ.get('GRAPHIFY_WHISPER_PROMPT', 'Use proper punctuation and paragraph breaks.')

transcript_paths = transcribe_all(video_files, initial_prompt=prompt)
# Write the JSON from Python (NOT a shell '>' redirect): transcribe_all/Whisper
# print progress to stdout, which would otherwise corrupt the JSON file (#1392).
Path('graphify-out/.graphify_transcripts.json').write_text(json.dumps(transcript_paths, ensure_ascii=False), encoding=\"utf-8\")
print(f'Transcribed {len(transcript_paths)} file(s)', file=sys.stderr)
"
```

După transcriere:
- Citește căile transcrierilor din `graphify-out/.graphify_transcripts.json`.
- Adaugă-le la lista documentelor înainte de delegarea către subagenții semantici în pasul 3B.
- Afișează câte transcrieri au fost create: `Transcribed N video file(s) -> treating as docs`.
- Dacă transcrierea unui fișier eșuează, afișează un avertisment și continuă cu restul.

**Model Whisper:** valoarea implicită este `base`. Dacă utilizatorul a transmis `--whisper-model <name>`, execută `export GRAPHIFY_WHISPER_MODEL=<name>` (trebuie exportată, nu doar atribuită) înainte de executarea comenzii de mai sus.
