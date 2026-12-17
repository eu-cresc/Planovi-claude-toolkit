# Locații SharePoint — documente de referință oficiale

Site: **EUProjekti** (SharePoint REGEA; adresa web nu este indicată deoarece repository-ul este public).  
Bibliotecă: *Shared Documents* → `LIFE 2021-2027/LIFE 2023-CET-LOCAL-ESCALATE/2_Planovi/`.

Colegii autorizați găsesc site-ul după denumire pe pagina principală SharePoint sau lucrează în directorul local sincronizat. Claude găsește fișierele prin conectorul Microsoft 365 după numele fișierului (verificat de autorii sursă la 7 decembrie 2026); înainte de citire, verificați că rezultatul se află pe site-ul EUProjekti și pe calea indicată în tabel, deoarece există denumiri similare și în alte locații.

> Situația constatată la 2 noiembrie 2026. Dacă fișierele sunt mutate sau redenumite, actualizați această referință și consemnați în `CHANGELOG.md`.

## Karlovac — planul de referință (pilot)

| Ce | Cale (în `2_Planovi/`) | Scop |
|---|---|---|
| **Plan — versiune extinsă** | `1_Karlovac/5_Plan_G&H/Plan_G&H_Karlovac_finalno_v3.0.docx` (+ `.pdf`, `_EN.docx`) | Cheia înțelegerii **logicii elaborării** planului; cuprins și structură de referință |
| **Plan — versiune sintetică** | `1_Karlovac/6_Plan_G&H_komprimirano/Plan_G&H_Karlovac_sazeto.docx` (+ `.pdf`) | **Baza documentului destinat municipalității** (≤ circa 50 pagini, fără anexe) |
| **Registru Master** | `1_Karlovac/5_Plan_G&H/MasterSheet_Karlovac.xlsx` | Sursă numerică oficială; **fiecare plan trebuie să aibă propriul Master** |
| Jurnalul versiunilor | `1_Karlovac/5_Plan_G&H/Radno/VERZIJA.md` | Istoric, duplicate care nu se deschid, particularități Master |
| Observații ale grupului de lucru | `1_Karlovac/5_Plan_G&H/Komentari_radne_skupine/` | Exemplu de formular pentru comentariile municipalității |
| Analiză spațială | `1_Karlovac/7_Prostorna_analiza/` și `1_Karlovac/3_GIS&PP/` | Exemplu de activitate `pgh-prostorni` |
| Proiect Power BI | `1_Karlovac/4_Power_BI/` | Raport demonstrativ (`.pbip`) pe baza Master, situația din august 2026 (locație verificată la 7 decembrie 2026); exemplu pentru `pgh-power-bi` — a nu se copia în repository |
| Artefactele de lucru ale agenților | `1_Karlovac/8_Radno/` | Exemple conforme schemei protocolului (constatări, înscrieri, blocuri) |
| Prezentare | `1_Karlovac/6_Plan_G&H_komprimirano/Prezentacija_Plan_GH_Karlovac.pptx` | Exemplu pentru municipalitate |

## Structura recomandată a directorului unui oraș nou (după Karlovac)

```
2_Planovi/<n>_<Grad>/
├── 1_Ulazni_podaci/
├── 2_Excelice_za_Master/
├── 3_GIS&PP/
├── 4_Power_BI/
├── 5_Plan_G&H/                 ← documente oficiale: Plan_G&H_<Grad>.docx + MasterSheet_<Grad>.xlsx
│   ├── Komentari_radne_skupine/
│   └── Radno/                  ← VERZIJA.md
├── 6_Plan_G&H_komprimirano/    ← versiune sintetică + prezentare
├── 7_Prostorna_analiza/
└── 8_Radno/                    ← artefactele de lucru ale agenților
```

## Alte locații utile

- `2_Planovi/RADNO/Guidelines_template/` — ghidurile ESCALATE (Guidelines V4).
- `2_Planovi/HEP_ODS_Plan_ulaganja_Prijedlog_2026-09-30.pdf` — bază pentru capitolul rețelei electrice.
- Alte orașe în pregătire: `2_Slavonski_Brod/`, `3_Rijeka/`, `4_Velika_Gorica/`.

*Traducere a reference/sharepoint-lokacije.md. Acestea sunt locațiile indicate de autorii sursă; accesul nu este confirmat.*
