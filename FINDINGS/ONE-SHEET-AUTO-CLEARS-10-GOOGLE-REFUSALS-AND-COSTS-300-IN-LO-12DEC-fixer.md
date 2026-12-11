# The one-sheet auto line box clears 10 Google refusals and costs `300_prescription_rx` its LibreOffice page. Not landable; on a branch.

**12 Dec 2026 · fixer slot 04:24 IST · STAGE A · attempt 1 on `page-count:300_prescription_rx`**

## What was built

The 02:55 run measured the doc-wide `-Dp2w.lineRule=auto` flag on all 23 Google refusals through
Drive: **10 cleared, 9 unchanged, 3 WORSE** - and the 3 losses are the only multi-sheet documents in
the set (`041122` 12->14, `Account_Opening_Form_Fillable_filled` 12->14, `Prakashan` 13->19). Every
one of the 10 wins is a single-sheet source. That split is the whole argument for a scope, and this
run built it:

```java
    private static boolean ONE_SHEET_AUTO = false;
    private static boolean autoFlowLines() { return LINE_MODE != 0 || ONE_SHEET_AUTO; }
    private static boolean autoCellBoxes() { return LINE_MODE == 2 || ONE_SHEET_AUTO; }

    // documentXml(...)
    ONE_SHEET_AUTO = result != null && result.pages.size() == 1;
```

`result.pages.size() == 1` is the predicate the writer already uses for `footPart`
(`DocxWriter.java:2372`), and it is a property of the SOURCE, not of a document. The static is reset
at the top of `documentXml` for every document because corpus-slice converts the whole corpus in one
JVM.

Verified on the bytes that the scope is the source's and does not leak: with the patch,
`041122-Account_Opening_Form` (9 source pages) carries **349** `w:lineRule="auto"` paragraphs and
HEAD carries **349** - the multi-sheet document is untouched, and its 349 are the pre-existing
page-scoped rewrite. `320` goes 7 -> 86, `payslip` 0 -> 91, `341` 4 -> 304.

## Measured: the LibreOffice leg, all 23 refusals, HEAD against the arm

Same corpus, same `soffice --headless --convert-to pdf`, page count read with PyMuPDF.

| document | source | HEAD | arm | |
|:--|--:|--:|--:|:--|
| **`300_prescription_rx`** | 1 | 1 | **2** | **WORSE - the one blocker** |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | 10 | same |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | 2 | same |
| `390_wide_data_appendix` | 1 | 1 | 1 | same |
| `341_shipping_manifest` | 1 | 1 | 1 | same |
| `363_warranty_card` | 1 | 1 | 1 | same |
| `401_trifold_brochure` | 1 | 1 | 1 | same |
| `payslip-label-left-amount-right` | 1 | 1 | 1 | same |
| `newsletter-3col-header-footer` | 1 | 2 | 2 | same |
| `360_restaurant_menu` | 1 | 1 | 1 | same |
| `77_arabic_rtl_document` | 1 | 1 | 1 | same |
| `bus-timetable-station-left-times-right` | 1 | 1 | 1 | same |
| `59_landscape_mixed_portrait` | 2 | 2 | 2 | same |
| `eq-matrix-05` | 1 | 1 | 1 | same |
| `406_passport_mrz_page` | 1 | 1 | 1 | same |
| `320_balance_sheet_statutory` | 1 | 1 | 1 | same |
| `041122-Account_Opening_Form` | 9 | 10 | 10 | same |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 10 | same |
| `script-devanagari-heavy-08` | 1 | 1 | 1 | same |
| `330_cad_drawing_sheet` | 1 | 1 | 1 | same |
| `price-list-2col-dense-right-aligned` | 1 | 1 | 1 | same |
| `itr-computation-with-slab-table` | 1 | 1 | 1 | same |
| `price-list-right-aligned-amounts` | 1 | 1 | 1 | same |

**22 of 23 keep their LibreOffice page count. One does not.**

## Why `300_prescription_rx` breaks, and why no guard saves it

`300` is one page today in LibreOffice because its cell paragraphs carry a hairline box
(`w:line="10" w:lineRule="exact"`, 0.5 pt) and LibreOffice honours `exact` - the row is squeezed to a
height its content does not really need. The auto construct gives the cell a real box and the page
grows by one. **That is not a construct artefact: it is a genuine overflow that the hairline was
hiding in the secondary renderer.** The 22:55 run's arm A already found this shape and tried the one
guard that looks obvious - keep `exact` when the auto box would floor at zero, which is the
one-twip spacer case - and `300` stayed at 2 pages, because the spacers are 4 of its cells and the
rest of the growth is real.

So the trade is: **Google refusals 23 -> 13, LibreOffice refusals 7 -> 8.** That is exactly the trade
the brief forbids in the other direction ("a change that clears LO refusals and adds Google ones is
not a fix"), and it is forbidden in this one too: `300` is clean in LibreOffice today and a document
that is clean in Google and broken in LibreOffice is a document that breaks in Word.

## The full-corpus gate, and the two things it said

With the arm built and all 244 documents converted (`engine e0e29243b748c5ee`):

```
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
  docx: no document got worse, and no new one joined the debt
  REFUSED. This commit would land a regression or an unmeasured engine.
```

and, separately, `google-safe` refused six documents for `w:before-any` growing by exactly one:
`325_demat_holdings_statement` 80 -> 81, `326_itr_computation` 69 -> 70, `333_datasheet_spec_tables`
139 -> 140, `381_incident_report_timeline` 62 -> 63, `403_crossword_puzzle` 27 -> 28,
`bank-statement-horizontal-rules-only` 56 -> 57. **Every one of those six is an explicit
`w:before="0"`** (verified: `325` has 81 attributes of which 1 is a zero, `403` 28 of which 1), i.e.
the construct writes the default value explicitly where the attribute was absent. That is a false
positive in the detector and it is recorded, not fixed, in this run - the arm is not landing, so the
detector is not what is blocking the outcome.

The gate's `BLIND` line is not a verdict on the documents: `docx: no document got worse` is. The LO
leg is unmeasured on a new engine until `benchmarks/p2w.py` has walked all 243, and the one document
this run already knows about (`300`, 1 -> 2 pages) would fail it on its own.

## State, and what the next run should do

* The engine is reverted. The tree is HEAD, the corpus is reconverted against it, and
  `regress.py --check` prints **PASS**.
* The patch is preserved twice: `PATCHES/12DEC-ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-COSTS-300-IN-LO.patch`
  (47 lines, applies clean) and the branch `fixer/one-sheet-auto-12dec`.
* **The next arm on this class is `300`'s own overflow**, not another page-count construct: if the
  hairline in its cells is hiding a real overflow in LibreOffice, then `300` is a document whose
  LibreOffice page is wrong today and whose Google page is wrong today, and the honest fix makes both
  right at once. That is a defect on a document, and the row is `page-count:300_prescription_rx`.
* Do not re-derive the scope: it is measured. One sheet gets the construct, more than one does not.
