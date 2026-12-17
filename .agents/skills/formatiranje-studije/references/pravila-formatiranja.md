# Study formatting rules — complete reference

These rules are derived from the REGEA template (`assets/Studija_predlozak.docx`). The goal is for every study to look consistent and professional, ready for double-sided printing and delivery to the client. Each rule also specifies *why* it exists, so that edge cases can be handled correctly.

## 1. Text styles

All styles exist ONLY in the template. Technical details (as defined in styles.xml):

| Style | Font | Size | Other |
|---|---|---|---|
| Normal | Calibri | 11 pt | line spacing 1,0 (`line=240`), `spacing after=0`, justified alignment (justify) |
| Heading 1 | Calibri | 14 pt | bold, numbered (level 0, numId 13), `spacing after=240` (space before the text), keepNext |
| Heading 2 | Calibri | 12 pt | bold, numbered (level 1 → e.g. 4.2), `before=200 after=240` |
| Heading 3 | Calibri | 11 pt | bold, numbered (level 2 → e.g. 4.2.1), `after=240` |
| Caption | Calibri | 11 pt | bold (only the "Slika X.Y" part remains bold — the title is written in a non-bold run) |
| Small | Calibri | 10 pt | for data sources below tables and figures |
| Naslov studije | Arial | 24 pt | for the cover page only (publisher, address) |
| List Paragraph | Calibri | 11 pt | for bullets and numbered lists |

Never apply direct formatting (manual bold/size) where a style exists — styles enable TOC, STYLEREF and consistent changes.

## 2. Headings and chapter numbering

- Heading 1–3 are automatically numbered through the template's multilevel list (numId 13). Do NOT enter chapter numbers manually in the heading text ("4. Analiza" is wrong — just "Analiza" with the Heading 1 style).
- Every Heading 1 must begin on an **odd-numbered page** (for double-sided printing). Technique: an *Odd Page* section break before the heading (`w:sectPr` with `w:type w:val="oddPage"`), or retain the template's existing blank pages. The helper `h1_na_neparnoj()` does this automatically.
- Each heading is followed by space before the text — this is managed by `spacing after` in the style, not by an empty paragraph. Do not insert empty Normal paragraphs after headings.

## 3. Figures and captions

- The caption goes **BELOW** the figure (Word's *Below selected item* option).
- Format: `Slika X.Y Naziv slike` — "Slika X.Y" **bold**, title **not bold**, all in Calibri 11.
- X = chapter number (Heading 1), Y = sequential number of the figure in that chapter. For example, the fourth figure in chapter 2 = *Slika 2.4*.
- Technical implementation using fields (identical to Insert Caption with "Include chapter number"):
  - `{ STYLEREF 1 \s }` — retrieves the current Heading 1 number
  - `.`
  - `{ SEQ Slika \* ARABIC \s 1 }` — counter that resets at every Heading 1
- The figure must be centered; the caption is also centered or left-aligned — follow the template (Caption is based on Normal → justified; for the caption, set left alignment).
- Below the caption (or below the figure if the source is not in the caption), add the source in **Small** style: `Izvor: …`.

## 4. Tables and table captions

- The caption goes **ABOVE** the table (*Above selected item*); otherwise the same rules as for figures apply; the SEQ counter is `Tablica`.
- Table font: **Calibri 10**. For large tables that do not fit, 9 or 8 pt is permitted — never allow a table to extend beyond the margins.
- Cell alignment: **numbers centered**, **descriptive text left-aligned**. Automatic-detection heuristic: if a cell's contents (after removing spaces, %, €, kn) match the Croatian number format → center; otherwise align left. Table header: bold, centered.
- Below the table: source in **Small** style.
- Mark the header row as "repeat as header row" if the table spans multiple pages.

## 5. Numbers

- Croatian business format **without periods as thousands separators**: a space as thousands separator, comma as decimal separator.
  - Correct: `1 586 278,85` · `12 500` · `3,14`
  - Incorrect: `1.586.278,85` · `1,586,278.85` · `1586278.85`
- Ideally use a non-breaking space (U+00A0) between thousands groups so that the number does not break at the end of a line.
- The rule applies to text, tables and captions. Percentages: `25 %` or `25%` — follow the document's existing practice and be consistent.

## 6. Quotation marks and emphasis

- Quotation marks („primjer", "primjer", »primjer«) are **not used**. Names of programs, documents, projects, and quoted terms → *Italic*.
- Exceptions: quotation marks within verbatim quotations from regulations/laws may remain if it is a legal quotation — if in doubt, ask the user.

## 7. Bullets and lists

- All bullet/numbering levels must be **aligned** (consistent indentation throughout the document — use the List Paragraph style, not manual indentation).
- Use bullets only if the list has **3 or more** items; for 1–2 items, rephrase as a sentence.
- A list must not break awkwardly across pages: use `keep with next` on list items as needed.

## 8. Document structure and page numbering

Order: **Cover page → (blank page for double-sided printing) → Table of contents → [List of tables, List of figures, List of abbreviations as needed] → SECTION BREAK → Summary → Introduction → chapters…**

- Page numbering **starts at the Introduction** (i.e. the first section after the section break; the template only has a footer with a page number in later sections). The Cover page and Table of contents have no page numbers.
- A **Section break** is mandatory after the Table of contents — without it, numbering cannot start at the Introduction.
- **Studies > 100 pages**: add a *List of tables* and *List of figures* after the Table of contents (generated by TOC fields over SEQ Tablica / SEQ Slika: `{ TOC \h \z \c "Tablica" }` or `\c "Slika"`).
- **Larger number of abbreviations**: add a *List of abbreviations* after the Table of contents (two-column table without borders: abbreviation | full name, alphabetically).
- The user must update the table of contents (TOC) and all fields in Word: Ctrl+A → F9, or right-click the Table of contents → *Update Field → Update entire table*. ALWAYS mention this at delivery.

## 9. Cover page

Retain the template elements: Client (Republic of Croatia / County / City / Municipality), Reference (contract number and date), STUDY TITLE, publisher block (REGEA, Andrije Žaje 10, 10 000 Zagreb, http://www.regea.org, style *Naslov studije*), place and date ("Zagreb, mjesec godina."). Fill in the actual data for the task; if data is missing, leave the template placeholders and alert the user.

## 10. Quality control before delivery

Run `scripts/provjeri_studiju.py`. Critical findings (must be 0):
- style used outside the template / manually numbered heading
- quotation marks in the text
- number with a period as thousands separator
- table caption below the table or figure caption above the figure
- missing section break after the Table of contents
- table font > 10 pt

Warnings (consider them; they are not blocking): lists with < 3 items, long headings, tables without sources, H1 that may not be on an odd-numbered page.
