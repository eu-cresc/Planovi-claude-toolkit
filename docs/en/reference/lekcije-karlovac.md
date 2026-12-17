# Lessons from preparing the Karlovac heating and cooling plan

Summary of rules arising from actual control findings (five K3 passes) and revisions of the authoritative documents (August–October 2026). Sources: `1_Karlovac/5_Plan_G&H/Radno/VERZIJA.md` and `1_Karlovac/8_Radno/nalaz-kontrole-*.md` on SharePoint.

## Master workbook
1. **Never save the Master with `openpyxl`.** Saving deletes charts, drawings, images, pivot tables and VML without warning. Reading is allowed (`read_only=True`), not writing.
2. Write using **Excel COM (pywin32)** in one session, `CalculateFullRebuild()` before the single save, or direct XML editing of the XLSX archive. Before and after: count archive components (charts must remain unchanged) and verify 0 cells with `#NAME?/#VALUE!/#REF!`.
3. **One version identifier per batch of writes** (`MS_<grad>_<datum>_v<n>`). The identifier in the Plan must match Master status.
4. OneDrive/SharePoint synchronisation changes bytes without changing content; MD5 is not proof.
5. Do not open or cite duplicates (`_fresh`, `_patch`, `_to_delete`, old copies).

## Plan (DOCX)
6. **Working document ≠ delivery copy.** Working document has tracked changes and comments (audit trail); delivery copy is a clean export (all changes accepted, comments removed), never edited directly.
7. Before dispatch, count in XML: 0 comments, 0 `w:ins`/`w:del`. Deleted tracked text reveals withdrawn figures.
8. **Most frequent error type: a paragraph with no tracked changes** between two corrected paragraphs retains a withdrawn value. After every change, search the entire document (prose, tables, measure sheets, assumptions register, summary, conclusion, appendices).
9. Do not mix **technology LCOH** (reference conditions) and **measure LCOH** (measure sheet); reference values always include CO₂ cost.
10. Captions: one `STYLEREF` field per caption (two produce *Slika 44.6*, not fixed by F9).
11. The same replacement applied twice destroys a sentence; check whether the inserted run already exists.
12. Comments must not include internal paths, agent names or error descriptions when the document leaves REGEA.

## GIS
13. Raster maps from spatial plans are display backgrounds, not analytical layers.
14. A missing layer is a finding; request the specifically named plan sheet in GeoPackage format, EPSG:3765 (original Croatian CRS).

## Process
15. Gates K1–K3 and user approval before every Master write are mandatory, without exception.
16. The English version, concise version and presentation must be aligned **after every** revision of the main plan.

*Translation of the original reference/lekcije-karlovac.md.*
