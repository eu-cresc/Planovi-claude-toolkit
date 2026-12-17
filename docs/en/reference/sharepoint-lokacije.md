# SharePoint locations — authoritative sources

Site: **EUProjekti** (REGEA SharePoint; web address omitted because repository is public).  
Library: *Shared Documents* → `LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/`.

Colleagues with access can find the site by name on the SharePoint home page or work in the locally synchronised folder. Claude finds files via the Microsoft 365 connector by filename (verified by source authors on 7 December 2026); before reading, check that the result is on the EUProjekti site and the path in the table, because similar filenames exist elsewhere.

> Status as of 2 November 2026. Update this file if files are moved or renamed and record in `CHANGELOG.md`.

## Karlovac — reference (pilot) plan

| What | Path (inside `2_Planovi/`) | Purpose |
|---|---|---|
| **Plan — extended** | `1_Karlovac/5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx` (+ `.pdf`, `_EN.docx`) | Key to understanding **plan preparation logic**; authoritative table of contents and chapters |
| **Plan — concise** | `1_Karlovac/6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx` (+ `.pdf`) | **Basis for document going to city** (≤ approx. 50 pages, without appendices) |
| **Master workbook** | `1_Karlovac/5_Plan_G&H/MasterSheet_Karlovac.xlsx` | Authoritative numerical data; **each plan needs its own Master workbook** |
| Version log | `1_Karlovac/5_Plan_G&H/Radno/VERZIJA.md` | History, duplicates not to open, Master specifics |
| Working group comments | `1_Karlovac/5_Plan_G&H/Komentari_radne_skupine/` | Example comment template for the city |
| Spatial analysis | `1_Karlovac/7_Prostorna_analiza/` and `1_Karlovac/3_GIS&PP/` | Example work of `pgh-prostorni` |
| Power BI project | `1_Karlovac/4_Power_BI/` | Sample report (`.pbip`) on Master, August 2026 status (location verified 7 December 2026); example for `pgh-power-bi` — do not copy to repository |
| Agents' working artifacts | `1_Karlovac/8_Radno/` | Examples following protocol schema (control findings, writes, blocks) |
| Presentation | `1_Karlovac/6_Plan_G&H_komprimirano/Prezentacija_Plan_GH_Karlovac.pptx` | Example presentation for city |

## Recommended folder structure for new city (based on Karlovac)

```
2_Planovi/<n>_<Grad>/
├── 1_Ulazni_podaci/
├── 2_Excelice_za_Master/
├── 3_GIS&PP/
├── 4_Power_BI/
├── 5_Plan_G&H/                 ← authoritative: Plan_G&H_<Grad>.docx + MasterSheet_<Grad>.xlsx
│   ├── Komentari_radne_skupine/
│   └── Radno/                  ← VERZIJA.md
├── 6_Plan_G&H_komprimirano/    ← concise version + presentation
├── 7_Prostorna_analiza/
└── 8_Radno/                    ← agent working artifacts
```

## Other useful locations

- `2_Planovi/RADNO/Guidelines_template/` — ESCALATE guidelines (Guidelines V4).
- `2_Planovi/HEP_ODS_Plan_ulaganja_Prijedlog_2026-09-30.pdf` — basis for electricity grid chapter.
- Other cities in preparation: `2_Slavonski_Brod/`, `3_Rijeka/`, `4_Velika_Gorica/`.

*Translation of reference/sharepoint-lokacije.md. These are source-author locations, not confirmed access credentials.*
