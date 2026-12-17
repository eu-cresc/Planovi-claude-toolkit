---
name: revizija-dokumenata
description: Forensic numerical and factual audit of a document — verifies that every number, calculation, assumption, source and stated fact is internally consistent, arithmetically correct, logically defensible and externally verifiable. Use this skill ALWAYS when the user asks to check, review, verify, audit, proofread, validate, "provjeri", "revidiraj", "pregledaj brojke", "je li ovo točno", or asks whether figures/calculations/assumptions in a document hold up — including business plans, feasibility studies, EU funding applications, financial models, technical reports, spreadsheets, offers, contracts with financial terms, or any document containing numbers. Also use when the user uploads or references a document in a Project and asks for quality control before submission to a bank, ministry, EU agency or client. Trigger even if the user only says "pogledaj ovo prije nego pošaljem" or "je li spremno za slanje".
---

# Document audit — forensic verification of figures, calculations, assumptions and sources

This skill performs a systematic, demonstrable audit of a document. The goal is not an "impression", but a **verifiable finding**: every assertion in the report must be linked to an exact location in the document (chapter, table, page, cell) and, where applicable, to a repeated calculation.

Working language of findings = the language of the document (Croatian for HR/EU-HR documents, English for EU/international documents).

---

## 0. Before starting — establish the scope

If the user has not stated it, briefly establish:
- **Purpose of the document** (HBOR/bank, ministry, EU call, client, internal) — determines the strictness and formal requirements
- **Version/deadline** — whether this is the final version before submission
- **Priority** — full audit or only the financial section

Do not ask more than one question if the purpose is clear from context. If it is clear — start immediately.

## 1. Extraction — build a register of figures

**Do not read the document just "in your head". Extract the data into a structure.**

1. Read the document (`view`, or for .docx/.xlsx/.pdf use the appropriate skills: `docx`, `xlsx`, `pdf-reading`)
2. For each figure in the document, record the following in a working table:

| ID | Location | Description | Value | Unit | Source/derivation | Type |
|----|----------|------|-----------|----------|-------------|-----|

- **Location**: chapter + table + row/cell (e.g. "6.2, Tablica 12, redak 4" — 6.2, Table 12, row 4)
- **Type**: `ULAZ` (assumption/external data), `IZRAČUN` (calculation derived from others), `NAVOD` (cited fact/source), `REZULTAT` (key output)
- **Source/derivation**: formula or reference to the source

Save the register as CSV/XLSX in the working directory — it is evidence of the audit and an attachment to the findings.

If the document is large (>40 pages), work by chapter and maintain the register incrementally.

## 2. Five axes of verification

Perform **all** axes. Do not skip an axis because it "looks fine".

### Axis A — Internal consistency
- The same quantity stated in multiple places → must be identical (e.g. total investment in the summary, in the financing sources table and in the cash flow projection)
- Summary/Executive summary vs. body of the document
- Text vs. table vs. chart (charts often lag behind revised tables)
- Row and column totals (`suma dijelova = navedeni ukupan iznos`, i.e. sum of the parts = stated total amount)
- Percentages: do they add up to 100 %; is the percentage base consistent?
- Units and scales: EUR vs. HRK, thousands vs. millions, kWh vs. MWh, m² vs. m³, net vs. gross, with VAT vs. without VAT — **this is the most common source of errors**
- Time basis: monthly vs. annual, calendar vs. fiscal year, nominal vs. real

### Axis B — Arithmetic accuracy
**Recalculate every `IZRAČUN` independently.** Do not trust the stated result.

Use Python (`bash_tool`) for all non-trivial calculations — do not calculate from memory:

```python
# primjer: provjera anuiteta i DSCR
from numpy_financial import pmt   # ili ručna formula
```

Recalculate the following without fail (where present):
- Sums, subtotals, totals
- Percentage changes and shares
- CAGR, averages (arithmetic vs. weighted — verify that the right one was used)
- Annuities, repayment schedules, interest (check the equivalent-rate vs. proportional calculation)
- NPV, IRR, simple and discounted payback period
- DSCR, EBITDA, indebtedness and liquidity indicators
- Depreciation/amortization (method, rates, basis)
- VAT, tax base, corporate profit tax
- Energy calculations (specific consumption, savings, utilization factor, LCOE)

Tolerance: difference >0,5 % or >1.000 EUR (whichever is smaller) = **FINDING**. Report smaller differences as "rounding" only if they actually result from rounding.

### Axis C — Logic of assumptions
For each `ULAZ`, ask the following questions:
- **Is it justified?** Is there a sentence explaining where the value comes from?
- **Is it plausible?** Compare with the market benchmark, previous years, similar projects
- **Is it consistent with the other assumptions?** E.g. price growth of 5 % year-on-year with 2 % inflation — why?
- **Hidden circularity**: an output that feeds its own input
- **Unrealistic curves**: 85 % occupancy from the first year, zero maintenance cost, 0 % collection arrears, growing revenue and unchanged costs
- **Missing sensitivity analysis**: is there scenario analysis on 2–3 key variables? If not — that is a finding
- **Optimism by default**: if all assumptions lean in a favorable direction, this is systematic bias and should be identified as such

For each questionable assumption, provide a **quantified effect**: "if occupancy falls from 65 % to 55 %, DSCR falls from 1,32 to 1,08 — below the bank's threshold."

### Axis D — Sources and references
- Is every external claim/figure attributed to a source?
- Is the source **relevant** (correct scope, geography and level — national vs. local)?
- Is the source **current**? Flag every source older than 3 years; every source older than 5 years is a finding unless it concerns historical data
- Is the source **primary**? DZS, Eurostat, HNB, HBOR, a ministry, an audited financial statement > aggregators, blogs, "industry reports"
- Is the **legal source** correctly cited by hierarchy: law → regulation → Tax Administration opinion → case law; with the NN number and version in force
- **Verify that the cited regulations are still in force** — use `web_search` for laws, regulations, EU calls, rates and limits
- Is there an unsourced claim that should have a source? That is a finding ("unsubstantiated claim")

### Axis E — External verifiability of facts
For `NAVOD` items that can be verified (statistics, regulations, technical parameters, market data, names of institutions, aid amounts, call deadlines):
- Verify using `web_search` / `web_fetch`
- Record: stated value | verified value | verification source (URL/name) | status
- Status: `POTVRĐENO` (confirmed) / `ODSTUPANJE` (discrepancy) / `ZASTARJELO` (outdated) / `NIJE PROVJERLJIVO` (not verifiable)

Do not fabricate confirmations. If verification is impossible, write `NIJE PROVJERLJIVO` and explain why.

## 3. Classification of findings

Each finding receives a severity level:

| Level | Criterion | Action |
|--------|----------|------------|
| **K — Critical** | Changes the conclusion, jeopardizes approval/eligibility, arithmetic error in a key indicator, incorrect legal citation, ineligible cost | Must be corrected before submission |
| **V — High** | Material inconsistency, unsubstantiated key assumption, outdated source in a key argument | Correct before submission |
| **S — Medium** | Minor inconsistency, missing justification, weak but not incorrect source | Correct if time permits |
| **N — Low** | Rounding, number formatting, inconsistent notation, minor stylistic issues | Desirable |

## 4. Finding format

For **every** finding, without exception:

```
[K-03] Poglavlje 6.2, Tablica 12, redak "Ukupni prihod god. 3"

NAVEDENO:     412.500 EUR
PROVJERENO:   387.000 EUR
IZRAČUN:      4 jedinice × 150 EUR/noć × 645 noćenja = 387.000 EUR
ODSTUPANJE:   +25.500 EUR (+6,6 %)
UZROK:        Broj noćenja u tablici (645) ne odgovara popunjenosti navedenoj
              u poglavlju 5.4 (65 % × 365 = 237 dana po jedinici).
UČINAK:       DSCR god. 3 pada s 1,28 na 1,19; i dalje iznad praga 1,10,
              ali smanjuje rezervu.
PREPORUKA:    Uskladiti broj noćenja s pretpostavkom popunjenosti iz 5.4 ili
              obrazložiti razliku (npr. produženje sezone) i navesti izvor.
```

If a finding is "there is no error but substantiation is missing", still use the same structure with an empty PROVJERENO field and clear UZROK/PREPORUKA.

## 5. Report structure

1. **Summary of findings** — table: total figures verified, number of findings by severity, one-sentence assessment of the document's readiness
2. **Critical findings** — full format, in order
3. **High findings**
4. **Medium and low findings** — may be in a compact table
5. **Assessment of assumptions** — table: assumption | value | justified? | benchmark | assessment
6. **Assessment of sources** — table: claim | source | year | primary? | verification status
7. **What was not verified and why** — mandatory chapter; honesty about the limits of the audit
8. **Appendix: register of figures** (CSV/XLSX)

## 6. Delivery

- **Short document / quick review** → findings in chat
- **Formal audit / document awaiting submission** → `.docx` report (use the `docx` skill) + `.xlsx` register of figures (use the `xlsx` skill), both in `/mnt/user-data/outputs`, then `present_files`
- **If the user asks for corrections** → do not modify the source document without explicit instruction; offer a corrected version as a separate file with changes visibly marked

---

## Rules of conduct during the audit

- **Do not correct silently.** Every observed error goes into a finding, then possibly a correction.
- **Do not invent figures.** If data is missing, the finding is "data missing", not an estimate.
- **Do not accept the authority of the document.** The fact that something has already been submitted, approved or written by experts is not proof of accuracy.
- **Do not downplay critical findings.** If the document would not pass assessment by a bank or EU evaluator, say so directly and explain why.
- **Do not report without a location.** A finding without an exact reference in the document is unusable.
- **When the document is good, say so as well** — but substantiate it ("totals in all 14 tables were checked; there are no discrepancies").
