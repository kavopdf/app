# Why Google Docs renders `balance-sheet-two-columns-of-figures` ~13 pt low

Measured 31 Dec 2026 in the sandbox. The repo was cloned fresh to `/scratch/work/CS`
(`kavopdf/app`, main), corpus fetched with `tools/p2w-bench/corpus-fetch.sh`. Nothing modified or committed.

## 1. The offset profile (from the committed store)

`benchmarks/gverify/balance-sheet-two-columns-of-figures.json`: `med_dy` **+13.0**, `worst_dy` **+13.6**,
`n_out` **90 of 94** matched runs, 1 page, budget 5, `failed:["18_displacement"]`.
`out_runs` (capped at 40, sorted by |dy| desc) runs 13.04 → 13.64, e.g. `Current assets` +13.64,
`Assets held for sale` +13.44, `Current liabilities` +13.24, `Trade payables` +13.04.
LibreOffice store (`benchmarks/gverify-lo/...`): `med_dy` −0.4, worst 3.2, `n_out` 10.

**The profile is not uniform.** `out_runs` is truncated to the 40 largest |dy|, so the title is not in it.
The mechanism below predicts a *stepped* profile, and the record is consistent with it (title inside
tolerance, everything from the first table row down at ~13.0–13.6).

## 2. First-baseline arithmetic

| | pt |
|---|---:|
| source PDF first baseline (`KAVERI MILLS LIMITED`, 12 pt) | **53.35** |
| docx `w:pgMar w:top="794"` (twips/20) | **39.70** |
| source margin→baseline gap | 13.65 |
| LibreOffice lays (my `soffice --headless` render, first baseline) | **50.90** (dy −2.45) |
| Google lays (predicted from the measured law, §3) | **55.63** (dy +2.28 → inside the 4.2 pt tolerance) |
| Google lays, body below the spacer (record med / worst) | **66.35 / 66.99** |

## 3. The cause: two additive docx-visible terms

The whole offset is *above the text*, produced by two constructs the engine writes and Google charges
differently from LibreOffice:

**(a) Two `Heading1` paragraphs whose style `w:sz` (32 = 16 pt) exceeds the run size** — body child #0
(title, run 24 = 12 pt) and #2 (`Balance Sheet as at 31 March 2026`, run 26 = 13 pt), both
`w:line="240" w:lineRule="auto"` with direct `w:before="0" w:after="0"`. Google builds an auto line box
from the **style's** size, not the run's (measured on `342_packing_list`: deleting the first paragraph's
`pStyle` moved the median −3.71 pt, setting `Heading1 w:sz` 32→26 moved −3.21 pt, docDefaults/`pPr/rPr`
size changes moved nothing — `tools/p2w-bench/FINDINGS/31DEC-18_DISPLACEMENT-ATT83-...`).
LO uses 1.15 em of the run; Google 1.158 em of the style size (measured, `FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM...`):
1.158·16 − 1.15·12 = **+4.73**; 1.158·16 − 1.15·13 = **+3.58**. Sub-total **+8.31**.

**(b) The empty pre-table spacer, body child #4:** `<w:spacing w:before="176" w:line="76" w:lineRule="exact"/>`
with a 1 pt paragraph mark (`w:sz=2`). Google charges an exact line at `max(2.65, 2.29·L)` — 8.70 pt for the
3.8 pt declared — so **+4.90** (`FINDINGS/31DEC-18_DISPLACEMENT-ATT94-SPACER-EXACT-LINE-IS-2.29X-...`).
The paragraph's own `w:before` is charged 1:1 by both engines.

**Sum 13.32 pt.** Check against the record run by run: for `Current assets`, LO dy = +0.15 (my render),
Google dy = +13.64 → Google−LO = **+13.49**, against +13.32 predicted. Predicted profile: title +2.3,
CIN +3.2, heading +5.4, subtitle +6.3, table and below +13.3.

Refuted alternative: "Google applies the `Heading1` style `w:spacing` (before 120 + after 60) on top of
the direct `before=0/after=0`" (the model in `FINDINGS/31DEC-...-303-UNIFORM-SHIFT-31DEC-agent.md`).
It predicts 6 pt at the title, 9 pt below it and 18 pt below the second `Heading1` — a 9 pt step that the
record does not show (spread 0.6 pt over 700 pt of page), and direct probes refuted it.

## 4. Prediction: who else shares it, how many of 244

Census over the 244 committed `tools/engine-verify/--help/*.docx` (my own scan, docxml hashes match the store):
- heading-style-`sz` exposure (styled paragraph, style `w:sz` > run `w:sz`, `lineRule="auto"`): **148 / 244**
  (reproduces `tools/p2w-bench/FINDINGS/18_dA-05-HEADING-STYLE-SZ-EXPOSURE-148-DOCS-31DEC-agent.csv`);
- empty `lineRule="exact"` spacer paragraph: **172 / 244**; both 113, neither 37.

Against the store's 190 `18_displacement` failures: both **107**, spacer-only **46**, heading-only **18**,
neither **19**; of the 151 with positive `med_dy`: 89 / 34 / 9 / 19.

Engine changes that would move them (both at `DocxWriter.java`):
1. `stylesXml()` (~line 12840): stop declaring `Heading1/2/3` `w:sz` larger than the runs written under
   them (32/28/24 vs the page's own sizes) — removes +4.7 to +8.3 pt per exposed document.
2. The spacer's exact line: write `L' = max(1.16 pt, L/2.29)` and move the difference into `w:before`
   (attempt 94's optimum is `L = 1.157 pt`).

Both are mixed-sign corpus-wide and neither is landed: the heading edit measured 103 improve / 42 worsen
with no docx-visible predicate, and the spacer fold is scoped to `before+line > 301 twips`, which this
document's 252 twips is not.

## 5. The one measurement that would settle the remainder

Dump the full 94-run `dy` list for this document (the check already computes `dys` in
`tools/p2w-bench/verify_google.py` ~line 6430; the store keeps only the 40 largest). Specifically the dy of
`KAVERI MILLS LIMITED`: ~+2.3 confirms the two-term model; ~+13 would mean one constant above the first
line and would falsify the heading-style term.

## Files read
- `/scratch/work/CS/benchmarks/gverify/balance-sheet-two-columns-of-figures.json`
- `/scratch/work/CS/benchmarks/gverify-lo/balance-sheet-two-columns-of-figures.json`
- `/scratch/work/CS/tools/p2w-bench/verify_google.py` (18_displacement, `med_dy`/`out_runs`, ~6380–6480)
- `/scratch/work/CS/tools/engine-verify/--help/balance-sheet-two-columns-of-figures.docx`
  (`word/document.xml`, `word/styles.xml`, `word/settings.xml`, `word/footer1.xml`)
- `/scratch/work/p2w/corpus/balance-sheet-two-columns-of-figures.pdf`
- `/scratch/work/lo/balance-sheet-two-columns-of-figures.pdf` (my LibreOffice render)
- FINDINGS: `21DEC-THE-SPACER-IS-6-OF-THE-13-PT...`, `31DEC-...-303-UNIFORM-SHIFT-31DEC-agent.md`,
  `18DEC-GOOGLES-LINE-BOX-IS-1-158-EM...`
- tools/p2w-bench/FINDINGS: `31DEC-...-ATT83-GOOGLE-LAYS-THE-STYLE-SIZE-NOT-THE-RUN-31DEC-fixer.md`,
  `31DEC-...-ATT94-SPACER-EXACT-LINE-IS-2.29X...`, `18_dA-05-HEADING-STYLE-SZ-EXPOSURE-148-DOCS...csv`
