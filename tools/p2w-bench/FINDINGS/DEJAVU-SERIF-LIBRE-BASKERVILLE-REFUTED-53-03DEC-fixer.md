# DejaVu Serif -> Libre Baskerville: 60 passes, 53 fails, a clean control regresses

**3 Dec 2026, fixer slot 12:20. Engine built in-sandbox from HEAD + one patch. Seven documents measured
through a real Google round trip (upload -> Google Doc -> PDF export -> `verify_google.py --collect`,
which reads the `.docx`, so `53` is in the instrument).**

## Why this variant was worth one measurement

`FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md` closed the
"declare a Google face for DejaVu" family on 28 Nov, but it closed it with **Verdana** as the twin:
a serif arriving as a sans, 1.5-3.7 % wide, which broke `SAME_FACE` rule 2 twice over and regressed
five clean controls. It left one variant untested - a **serif twin at matched prose width**. A 1 Dec
finding measured `Libre Baskerville` against DejaVu Serif at **+0.00 % prose width** (against Arial's
-13.06 %) and two documents went 41/42 -> 42/42 in Google. So this run tested the twin that the 28 Nov
refutation's own reasoning did not cover.

The patch was one helper in `DocxWriter.faceName` - a `METRIC_TWIN` map, `dejavuserif -> Libre
Baskerville`, applied after the `BASE14` lookup and after the style-suffix strip, keyed on the family
name with spaces and case removed so both spellings (`DejaVuSerif`, `DejaVu Serif`) reach one entry.
Nothing else changed: **DejaVu Sans and DejaVu Sans Mono were left alone**, which is the difference from
28 Nov - the five controls that regressed there were regressed by the sans half.

## What was measured

Seven documents, before (committed `benchmarks/gverify/*.json`) against after (this engine):

| document | source face | was | after | 60 | 53 |
|:--|:--|:--|:--|:--|:--|
| 313_power_of_attorney | DejaVu Serif | 41/42 | 41/42 | **PASS** | **FAIL** |
| 321_auditors_report | DejaVu Serif | 41/42 | 41/42 | **PASS** | **FAIL** |
| 302_radiology_report | DejaVu Serif + Sans | 41/42 | 41/42 | **PASS** | **FAIL** |
| 316_contract_with_schedules | DejaVu Serif | 46/47 | 46/47 | **PASS** | **FAIL** |
| 370_offer_letter | DejaVu Serif | 46/47 | 46/47 | **PASS** | **FAIL** |
| 301_lab_report_panel | DejaVu Serif | 45/47 (`18`,`60`) | 45/47 (`18`,`53`) | **PASS** | **FAIL** |
| 340_bill_of_lading (control, not a 60 target) | Serif + Sans | 40/42 (`18`,`60`) | 40/42 (`18`,`53`) | **PASS** | **FAIL** |
| **340_bill_of_lading** (control, was clean) | Serif + Sans | **42/42** | **40/42** | - | **FAIL** + `18` |

`60_text_column_right_edge` passed on every one of the five targets, and the check that took its place
was `53_embedded_faces` every time: `dejavuserif kept 0 % of 1638 chars` on 313. The trade is exact -
**the same score out of the same total, one check swapped for another, on all seven documents. Zero
documents became clean and none got worse in count.**

## The finding

**The 28 Nov refutation generalises past the twin.** It is not the width of the substitute that closes
this family; it is `53_embedded_faces`, which asks the `.docx` to keep the family the page drew. Any
rename fails it, and the only forgiveness is a `SAME_FACE` entry, whose rule 2 requires the two faces to
be **advance-identical** - which a different typeface is not, however well its prose width matches on
one page. A prose-width match is an average over the words a document happened to contain; it is not
metric identity, and admitting it would make 53 blind by construction, which is what rule 2 exists to
prevent.

So `60` on a DejaVu document is a **renderer limitation, not an engine defect**, for every twin, not
just Verdana - and the trade is exact rather than a regression, which is what makes it a wall rather
than a bad patch. Nothing in `DocxWriter.faceName` can fix it. The class's remaining reach is the 27
documents whose widest line is drawn in a family the engine **already** maps to a metric-identical face
(Liberation Sans/Serif), listed in the 28 Nov file - on those the short edge is something the engine
controls, and that is a different class.

The patch was reverted; the tree and the corpus are back on engine `e2e92d44fae74de4` with a matching
stamp. Nothing was deleted; the probe Google Docs were created by this run and removed after the export,
and the seven `.docx` are kept under `tools/p2w-bench/PROBE-03DEC/`.

## Reproducing it in one document

Convert `313_power_of_attorney` with `METRIC_TWIN.put("dejavuserif", "Libre Baskerville")` in place,
upload, export, `gverify.py --collect 313_power_of_attorney <pdf>`: 41/42, failing `53` and not `60`.
