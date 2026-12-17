# Lecții din elaborarea planului de încălzire și răcire Karlovac

Sinteza regulilor rezultate din constatările reale ale controlului (cinci verificări K3) și revizuirile documentelor oficiale (august–octombrie 2026). Surse: `1_Karlovac/5_Plan_G&H/Radno/VERZIJA.md` și `1_Karlovac/8_Radno/nalaz-kontrole-*.md` pe SharePoint.

## Registrul Master
1. **Nu salvați niciodată Master-ul cu `openpyxl`.** La salvare, acesta șterge fără avertisment grafice, desene, imagini, tabele pivot și VML. Citirea este permisă (`read_only=True`), scrierea nu.
2. Înscrierea: **Excel COM (pywin32)** într-o singură sesiune, `CalculateFullRebuild()` înainte de singura salvare, sau tehnica de editare directă XML a arhivei XLSX. Înainte și după: numărarea componentelor arhivei (graficele trebuie să rămână identice) și 0 celule cu `#NAME?/#VALUE!/#REF!`.
3. **Un identificator de versiune pentru fiecare serie de înscrieri** (`MS_<grad>_<datum>_v<n>`). Identificatorul din plan trebuie să corespundă situației Master-ului.
4. Sincronizarea OneDrive/SharePoint schimbă octeții fără a schimba conținutul; MD5 nu reprezintă o dovadă.
5. Duplicatele (`_fresh`, `_patch`, `_to_delete`, copiile vechi) nu se deschid și nu se citează.

## Planul (DOCX)
6. **Document de lucru ≠ exemplar de predare.** Documentul de lucru conține modificările urmărite și comentariile (trasabilitate); exemplarul de predare este un export curat (toate modificările acceptate, comentariile eliminate), care nu se editează direct.
7. Înainte de transmitere, verificați prin numărare în XML: 0 comentarii, 0 `w:ins`/`w:del`. Textul eliminat din modificările urmărite dezvăluie valorile retrase.
8. **Cea mai frecventă clasă de erori: un paragraf fără nicio modificare urmărită**, aflat între două corectate, păstrează o valoare retrasă. După fiecare schimbare căutați în tot documentul (text, tabele, fișe de măsuri, registrul ipotezelor, sinteză, concluzii, anexe).
9. Nu confundați **LCOH al tehnologiei** (condiții de referință) cu **LCOH al măsurii** (fișa măsurii); valorile de referință includ întotdeauna costul CO₂.
10. Legende: un singur câmp `STYLEREF` pe legendă (dublarea produce *Slika 44.6*, care nu se remediază cu F9).
11. Aplicarea aceleiași înlocuiri de două ori distruge propoziția; verificați dacă segmentul inserat există deja.
12. Comentariile nu trebuie să conțină căi interne, nume de agenți sau descrieri ale erorilor dacă documentul părăsește REGEA.

## GIS
13. Cartogramele raster ale planurilor urbanistice sunt fundaluri de afișare, nu straturi analitice.
14. Absența unui strat este o constatare; solicitați planșa identificată exact, în GeoPackage, EPSG:3765 (sistemul de referință croat original).

## Proces
15. Etapele K1–K3 și aprobarea utilizatorului înainte de orice înscriere în Master sunt obligatorii, fără excepție.
16. Versiunea EN, versiunea sintetică și prezentarea se armonizează **după fiecare** revizuire a planului principal.

*Traducere a documentului original reference/lekcije-karlovac.md.*
