---
name: formatiranje-studije
description: Creation and formatting of studies, technical study documents and expert reports in Word (.docx) format according to the REGEA template and formatting rules (Calibri, numbered Heading 1–3, figure and table captions linked to chapters, Section break after the Table of Contents, page numbering from the Introduction). ALWAYS use when the user requests creation of a new study, formatting or reformatting of an existing study document, verification of template compliance, or mentions "studija" (study), "elaborat" (technical study document), "REGEA predložak" (REGEA template), "formatiraj prema predlošku" (format according to the template), "prebaci u naš format" (convert to our format), "sredi dokument za predaju" (prepare the document for delivery), "captioni slika/tablica" (figure/table captions), and similar — even if they do not explicitly say "formatting". Applies to both new documents and revisions to existing .docx files.
---

# Study formatting (REGEA template)

This skill ensures that each study/technical study document is created **within the template** `assets/Studija_predlozak.docx` and follows all formatting rules. Styles (Heading 1–3, Normal, Small, Caption, Naslov studije), multilevel heading numbering and the section structure are defined **only in that template** — creating a study in a new/blank Word document WILL NOT retain the styles. Therefore the first rule is:

> **Always copy the template and work in the copy. Never create `Document()` from scratch.**

## Workflow

### A) New study from content

1. Read `references/pravila-formatiranja.md` (complete rules with explanations).
2. Copy `assets/Studija_predlozak.docx` into the working directory under the intended name.
3. Open the copy with python-docx and use the helper functions from `scripts/studija_helpers.py` (import or copy-paste the functions). They handle captions with STYLEREF/SEQ fields, Croatian numerical format, table formatting, sources (style Small), section breaks and H1 on odd-numbered pages.
4. Complete the cover page (client, study name, date), retain the template's section structure (cover → Table of Contents → section break → Summary → main body).
5. Remove the template's instructional text ("Upute kako formatirati studiju", instructions on formatting the study, and associated bullets) — these are instructions for the author, not the study content.
6. Add content using ONLY the template styles: `Heading 1/2/3`, `Normal`, `Small`, `Caption`, `List Paragraph`.
7. Run `python scripts/provjeri_studiju.py <datoteka.docx>` and correct all findings before delivery.

### B) Reformatting an existing document

The existing document will almost certainly NOT have the correct styles, so converting "in place" does not work. Instead:

1. Read `references/pravila-formatiranja.md`.
2. Extract the original document's content (text, heading hierarchy, tables, images from `word/media/`).
3. Copy the template and **transfer the content into the copy of the template**, mapping: chapter headings → Heading 1, subheadings → Heading 2/3, text → Normal, sources → Small.
4. During the transfer apply transformations: remove quotation marks → Italic, format numbers, centre numbers in tables, add/correct captions.
5. Run the check (`provjeri_studiju.py`) and correct the findings.

### C) Compliance check (without modifications)

Run `scripts/provjeri_studiju.py` on the document and present the user with the report by category (critical / warning), with the page/paragraph number where the issue appears.

## Summary of the rules (complete version in references/)

| Element | Rule |
|---|---|
| Body text | style **Normal** — Calibri 11, line spacing 1,0, justified |
| Main heading | style **Heading 1** — bold, Calibri 14, numbered, space after the heading; every H1 on an **odd-numbered page** |
| Subheading | style **Heading 2** — bold, Calibri 12, numbering subordinate to H1 (e.g. 4.2) |
| Additional subheading | style **Heading 3** — bold, Calibri 11, numbering subordinate to H2 (e.g. 4.2.1) |
| Figure caption | **BELOW** the figure; "Slika X.Y" bold + title not bold, Calibri 11; X = chapter number (STYLEREF), Y = SEQ |
| Table caption | **ABOVE** the table; same rules as figures, SEQ "Tablica" |
| Data source | always below a table/figure, style **Small** (Calibri 10), e.g. *Izvor: DZS, 2025.* |
| Tables | font Calibri 10 (smaller if it does not fit); numbers **centred**, descriptive text **left-aligned** |
| Numbers | no point for thousands, space as separator, comma for decimals: `1 586 278,85` |
| Quotation marks | not used — instead of „primjer" write *primjer* (Italic) |
| Bullets | aligned, avoid unless ≥ 3 items; do not break a list across pages |
| Page numbering | starts from the **Introduction**; a **Section break** after the Table of Contents is mandatory |
| Length > 100 pages | add List of Tables and List of Figures (with page numbers) after the Table of Contents |
| Many abbreviations | add List of Abbreviations after the Table of Contents |

## Helper scripts

`scripts/studija_helpers.py` — functions for working with python-docx within the template:

- `kopiraj_predlozak(odrediste)` — copies the template (the only correct starting point)
- `hr_broj(x, decimale=2)` — `1586278.85` → `"1 586 278,85"`
- `dodaj_caption_slike(doc_ili_parent, naziv)` / `dodaj_caption_tablice(...)` — inserts a Caption-style paragraph with fields `STYLEREF 1 \s` + `SEQ Slika/Tablica \* ARABIC \s 1` (identical to Word's chapter-linked Insert Caption); "Slika X.Y" bold, title not bold
- `dodaj_izvor(parent, tekst)` — Small style paragraph ("Izvor: …")
- `formatiraj_tablicu(table)` — Calibri 10, numbers centred / text left-aligned (automatic detection by cell), header bold
- `h1_na_neparnoj(doc)` — inserts a section break (odd page) before each Heading 1
- `italic_umjesto_navodnika(paragraph)` — replaces „…"/"…" with italics

After every creation/modification:

```bash
python scripts/provjeri_studiju.py izlaz.docx
```

The script checks use of template styles, fonts and sizes, quotation marks in the text, number format (point as thousands separator), caption position (figure below / table above), the existence of a section break after the Table of Contents, H1 on odd pages (approximately via section breaks) and table alignment. It reports findings with their locations. **Do not deliver any document with critical findings.**

## Important notes

- python-docx does not calculate fields (TOC, STYLEREF, SEQ) — they are correct in the document, but numbers are displayed only after the user runs *Update Field / Update entire table* in Word (Ctrl+A → F9). Always mention this to the user on delivery, including "Update entire table" for the Table of Contents.
- Blank pages in the template ("Ova prazna stranica dodana je…", this blank page has been added…) are for double-sided printing — retain the odd-page logic but remove the instructional text.
- If the user supplies content without a clear hierarchy, propose a chapter structure before generating instead of guessing.
- For large tables, reduce the font (9 or 8 pt) instead of letting the table extend past the margins.
- All revisions are made in a copy of the template or in a study that already complies — never "repair the styles" of somebody else's document, because heading numbering (numId 13) exists only in the template.
