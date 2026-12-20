# THE SPACER-SPEND 1.00 ARM IS REFUTED ON GOOGLE — 3 BETTER, 7 WORSE, ZERO NEWLY CLEAN

**Run:** fixer, 20 Dec 2026, 11:28–12:40 UTC. **Row worked:** `regression:table-across-page-break-repeated-header`
(pending row 1), attempt 4 of 5.
**Patch in hand:** `PATCHES/SPACER-SPEND-FRAC-1.00-20DEC-unlanded.patch`, re-applied by hand because HEAD had
moved since it was written. **Verdict: REVERTED. Not landed. Do not rebuild it.**

## What was changed

Two edits to `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

1. `SPACER_SPEND_FRAC` 0.70 → **1.00** — the whole table gap moved from `w:line` into `w:before`.
2. New `SPACER_SPEND_FRAC_PAGE_TOP` = **0.70**, selected when `ctx.newPage || ctx.flowY < 0f`, so a
   spacer that STARTS its page keeps the 27 Nov split.

The emitter still writes `before + line = spacerTw`, so it is reader-neutral **by construction** — and
that is exactly why the LibreOffice leg could not see the defect.

## The measurement, before and after

| leg | before (HEAD) | after (arm) | verdict |
|---|---|---|---|
| LibreOffice, full corpus, `regress.py --check` | PASS | **PASS** | neutral — as designed |
| LibreOffice share5, 243 documents | 82 clean | **82 clean** | 238 identical, 1 better, 4 worse by ≤0.35 |
| **Google, the 131 documents whose bytes moved** | — | — | **3 better, 7 worse, net −4 checks** |
| **Google, documents made fully clean** | 0 | **0** | **the arm buys nothing** |

Corpus converted on engine `9074a65b27118d7f` (131 of 244 `.docx` moved); Google measured through the
release-asset path, release `fixer-20dec-spacer100`, all 131 documents, 0 refused, 0 not measured.
Per-document table: `FINDINGS/SPACER-SPEND-100-PER-DOCUMENT-20DEC-fixer.csv`.

**Better (3):** `payslip-label-left-amount-right` 38→39 (`47_margins`), `gst-invoice-multipage-item-table`
43→44 (`59_shape_anchor`), `404_sudoku_grid` 43→44 (`43_within_10pt_x`).

**Worse (7):** `041122-Account_Opening_Form` 26→25, `Account_Opening_Form_Fillable_filled` 24→23,
`eway-bill` 46→45, `script-tamil-01` 40→39 — all four by gaining **`25_invisible_text`**;
`373_leave_application_form` 45→44, `390_wide_data_appendix` 44→43 (`59_shape_anchor`),
`script-devanagari-heavy-08` 40→39 (same check list, denominator moved — read `total`, not `passed`).

## Why it fails — the mechanism

Putting the whole gap in `w:before` sets `w:line` to the 1-twip hairline. A 1-twip exact line box is a
**collapsed line box**, and Google reads the spacer paragraph's residual run as text that occupies no
space: `25_invisible_text` fires. The construct trades one Google defect (height over-charge on
`w:line`) for another (a zero-height text run) on the documents that carry a spacer with visible
residual ink. Five of the seven losses are that one check.

The patch's own premise is not wrong: the dose-response on `362_price_list_dense`
(HEAD med_dy +16.2 → zeroed −2.2 → all-in-`before` +13.0) does prove `w:line` exact is charged ~1.69×
on this construct, not the 21.6 % the old comment claims. **The premise is sound and the remedy is
wrong.** And the document the premise was proved on did not change at all: `362_price_list_dense`
stays 41/42, still failing `18_displacement`.

## What the next run should do instead

* Do not re-run this arm, and do not tune the fraction to 0.85 or 0.95 — the failure is not the dose,
  it is the 1-twip `w:line` hairline that the whole-gap form forces. Any form that puts ~all of the
  gap in `w:before` collapses the line box.
* If the `w:line` over-charge is to be paid at all, it must be paid **without collapsing the line box**:
  keep `w:line` at a value Google charges honestly (≥ its own minimum line box) and take the remainder
  out of `spacerTw`, i.e. declare a *smaller gap*, not the same gap in a different property.
* `regress.py --check` **cannot see this class of defect** — it is share5 on the LibreOffice render and
  the construct is reader-neutral there by construction. A reader-neutral change must be judged on
  Google, or the gate will keep passing changes that lose Google checks. This is the same lesson as
  `FINDINGS/REFUSALS-JUMPED-ON-07DEC...`: Google is the truth and LO is a proxy that hides it.
