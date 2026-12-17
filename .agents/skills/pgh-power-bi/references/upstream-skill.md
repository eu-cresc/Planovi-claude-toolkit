---
name: pgh-power-bi
description: Creation and maintenance of Power BI reports (.pbip project — semantic model in TMDL + report in JSON) for the heating and cooling plan, with data retrieved via Power Query directly from the city's Master workbook. Use when the user requests "Power BI", "PBI", "dashboard u Power BI-ju" (Power BI dashboard), "izvještaj iz Master tablice" (report from the Master workbook), "vizualizacija plana" (plan visualisation), "prilagodi Power BI za [grad]" (adapt Power BI to [city]), or when a Power BI report does not open / reports an error. The sample project (Plan G&H Karlovac) is not in this repository, but on SharePoint in the city's 4_Power_BI directory.
---

# Heating and cooling plan — Power BI report (.pbip format)

**The sample project is not in this repository.** The repository is public and the city's Power BI project contains data for that city. The sample project (Plan G&H Karlovac) is located on SharePoint in the directory
`2_Planovi/1_Karlovac/4_Power_BI/` (list of locations: `reference/sharepoint-lokacije.md`); it is opened via the Microsoft 365 connector or in a locally synchronised directory. It was created on 11 August 2026 using the Master workbook as it then existed (`MasterSheet_Karlovac.xlsx`); the original instructions are in `UPUTE.txt` in that directory — read them before starting work.

- It is **an example of the structure and working method, not a finished template**: its queries read specific rows of that city's Master workbook as it existed in August 2026. For a new city, each query is checked and rewritten where necessary.
- If you do not have access to the directory, **say so and stop** — do not reconstruct the project from memory.

## Why .pbip rather than .pbix
`.pbip` is a text format (TMDL for the model, JSON for the report): it can be inspected, modified and version-controlled in Git, and Claude can generate and correct it. `.pbix` is binary — from Power BI Desktop, it can optionally be saved using *File → Save As → .pbix* for distribution.

## Project structure
```
Plan_GH_<Grad>.pbip                      # ulazna datoteka — otvara se u Power BI Desktopu
Plan_GH_<Grad>.SemanticModel/
  definition/
    model.tmdl, database.tmdl
    expressions.tmdl                     # parametar MasterSheetPath (putanja do Mastera)
    tables/<Tablica>.tmdl                # po jedna tablica: stupci + Power Query (M) particija
  .pbi/                                  # LOKALNA predmemorija — ne ide u Git
Plan_GH_<Grad>.Report/
  definition/report.json, version.json, pages/...   # stranice i vizuali
Test_minimalni.pbip / .Report            # dijagnostika: isti model, jedan vizual
```

## Rules (from the development for Karlovac)
1. **The Master is the sole source of data.** Queries read the Master directly (Power Query → Excel); no figures are entered manually into the model. An exception must be recorded in `UPUTE.txt` (typical case: a value in the Master exists only as a textual note, so it was entered in the query as a fixed value — this is a debt to be resolved, not a pattern to copy).
2. **The path is a parameter** `MasterSheetPath` (in `expressions.tmdl`). Each user changes it in *Transform data → Manage parameters* to their own OneDrive path. Never embed a personal path in queries.
3. **Positional dependence.** If the query reads specific rows of a sheet, inserting or deleting rows in the Master breaks the query. Wherever possible, read **named ranges** or Excel tables, or find rows using the label in column A rather than the row number. Record the list of sheets on which the report depends in `UPUTE.txt`.
4. **The report definition must contain a `themeCollection` block.** Without it, Power BI Desktop reports *Došlo je do pogreške prilikom prikaza izvješća* (an error occurred while displaying the report; `Cannot read properties of undefined (reading 'customTheme')`) when opening. The model may still be correct.
5. **Diagnostics:** deliver `Test_minimalni` with the main report (same model, one page, one table visual). The test opens but the main report does not → the error is in the visual; if the test does not open either → the error is in the report format or the model.
6. **Verification before delivery:** compare every KPI card and key value with the Master and record the number of checks (performed / successfully completed) in `UPUTE.txt`.
7. Do not sum data series that have been replicated for a chart (e.g. cooling copied across scenarios) — explicitly state this in `UPUTE.txt`.
8. Always extract/copy into a **new, empty directory** (an old `.pbi/` cache confuses Desktop).
9. Measure labels, scenarios and names in the report must follow the **current** version of the Plan and the Master (e.g. renaming scenarios or measures requires updating the report).
10. **The city's Power BI project must not be included in this repository** (it is public): neither the semantic model, nor the report, nor `UPUTE.txt` with the city's figures. It resides in the city's directory on SharePoint (`<n>_<Grad>/4_Power_BI/`). In the `.pbi/` directory, `cache.abf` is the model's local cache **with loaded data**, and `localSettings.json` contains settings applicable to only one user and computer: these are not copied, shared or version-controlled (Desktop can open the project without the cache).

## Procedure for a new city
1. Copy the sample project from SharePoint into a new, empty directory **outside Git** — e.g. `gradovi/<grad>/power-bi/` in the city's working directory (the `gradovi/` directory is not sent to GitHub) — **without the cache and local settings** (`.pbi/cache.abf`, `.pbi/localSettings.json`; rule 10). Rename `Plan_GH_Karlovac.*` to `Plan_GH_<Grad>.*` and correct the references in `.pbip`, in `definition.pbir` (main report and `Test_minimalni`), and the name (`displayName`) in the `.platform` files.
2. Compare the structure of the new city's Master with Karlovac's (sheet names, row layout) — for each entry in `tables/*.tmdl`, verify that the sheet and range exist. Resolve discrepancies in the M queries.
3. Set the default value of `MasterSheetPath` to the new city's Master (the sample project carries the path of the computer on which it was created).
4. Adapt page texts and names in the model (city name, scenarios, measures). **Do not carry over Karlovac's figures** — KPI cards must read the new city's Master. Remove the values entered directly into queries in the sample project (listed in its `UPUTE.txt`) or replace them with reads from the new city's Master.
5. Open in Power BI Desktop (version 2024.+), *Refresh*, check every page.
6. Perform control checks against the Master (rule 6), and write the new city's `UPUTE.txt` — from scratch, following the sections of the sample; the sample contains Karlovac's figures and is not modified.
7. The completed project goes into the city's directory on SharePoint (`<n>_<Grad>/4_Power_BI/`) with user approval, like any other write to SharePoint. It does not go into this repository.

## Limitations
- Claude cannot run Power BI Desktop: it can generate and check files (JSON validity, references to Master sheets), but opening and *Refresh* are performed by the user.
- Microsoft is developing the PBIP/PBIR format; if Desktop reports a schema error, consult Microsoft's current documentation (*Power BI Desktop projects*) — do not guess property names.
