# The joint revert pays the whole 15 Nov debt down to zero, and costs 8 documents against HEAD

**02 Dec 2026, fixer slot. Measured, not inferred. Nothing landed — the gate refuses it, and it is
right to. This is the measurement the next run needs to land it.**

## What was tested

`FINDINGS/29NOV-REGRESSIONS-ROOT-CAUSED-84-OF-84-TWO-COMMITS-0530-fixer.md` root-caused all 84
documents that are worse than the 15 Nov baseline to two commits and proposed reverting both hunks.
That study built four engines in scratch copies and compared `document.xml`; it never ran a scored
corpus pass on the joint revert, and it explicitly deferred the decision: *"re-measure those 13
through Google before landing, because that is the group the gate exists to protect."*

This run did exactly that — a full convert and a full score of all 214 documents on the joint
revert, in the tree, through the published instrument.

The patch is `02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch`, in this directory. It is 36 lines and
touches two places in `DocxWriter.java`:

1. `ROW_RUNG_UNDER_TW` 10 -> 0 (field, line 54, applied at 6601).
2. The cell-fill block at 7010-7014, disabled: raising a cell's `w:before` by its row's shortfall.

## The construct, read back out of the bytes

Before any score was spent, the two proof documents were converted on the built engine and the
`document.xml` attributes summed, against the same documents from the engine at HEAD:

| document | attribute | HEAD | reverted | delta | study predicted |
|:--|:--|--:|--:|--:|--:|
| `table-with-no-header-row` | sum `w:trHeight` | 9300 | 9560 | **+260** (26 rows x 10) | +260 |
| `price-list-2col-dense-right-aligned` | sum cell `w:before` | 68249 | 55172 | **-13077** | -13077 |

Both land on the study's number exactly. The change reaches the output.

## The measurement

Full corpus, engine `c3d683fab13bc32b`, 213/213 measured, published by `rank.py`.

`rank.py` verdict: **`OK: no regressions against baseline`**.

| | before (HEAD `b9e9003a`) | after (joint revert) |
|:--|--:|--:|
| documents worse than the 15 Nov baseline | **84** | **0** |
| mean `share5` over the 212 common documents | **7.2034** | **3.6705** |
| the 15 Nov baseline mean, for scale | 6.1506 | 6.1506 |

Two facts here are stronger than the study anticipated:

- **The debt does not go back to the baseline, it goes past it.** The mean lands at 3.6705, well
  below the 6.1506 baseline. Every one of the 84 restored documents is at or under its baseline, and
  the corpus as a whole improves 42 % against the reference.
- **No document is left in the debt.** The list is empty, not merely shorter.

## RESOLVED 04 Dec: refuted in Google. Do not land this revert.

The joint revert contains the Arm C hunk, and Arm C was rendered by Google on 04 Dec: it takes
`362_price_list_dense` and `16_right_aligned_amounts_txtpos` from **42/42 PASS** to 41/42 FAIL on
`18_displacement`, while gaining only `74_balance_sheet_indented_subitems`. Net −1 clean document.
The 8-document LibreOffice table below and the 8-document Google table in this finding's own body
both refuse it. See `ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md`.

## The gate refusal, for the record

`regress.py --check` refuses it, with 8 documents:

| document | HEAD | reverted | delta |
|:--|--:|--:|--:|
| `68_journal_wide_table_spanning` | 5.29 | 12.09 | +6.80 |
| `table-inside-two-column-page` | 30.72 | 35.87 | +5.15 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 54.30 | +3.05 |
| `itr-computation-with-slab-table` | 38.49 | 42.33 | +3.84 |
| `76_devanagari_table` | 6.25 | 7.91 | +1.66 |
| `text-held-twice-shadow-text` | 29.15 | 30.29 | +1.14 |
| `64_newspaper_uneven_columns_ad_boxes` | 3.00 | 3.46 | +0.46 |
| `77_arabic_rtl_document` | 11.57 | 11.89 | +0.32 |

The refusal is the ratchet clause, `regress.py:325`: a document may not move up against **the last
commit**, even when the change pays down a much larger debt against the baseline. These 8 are
documents the two bad commits had pushed *below* their baseline; reverting returns them to baseline
geometry, which is "up" against HEAD and "level" against the baseline.

This is the correct refusal and it should not be worked around. The repo's own doctrine: *"a fix that
improves 20 documents and damages 1 is not a fix, it is a trade, and nobody authorised the trade."*
The trade is 84 documents of debt erased for 8 documents moved from better-than-baseline to
at-baseline. That is probably a good trade, and it is not this run's to authorise.

## The one measurement that would land it

`regress.py:367-381` has the only escape: a LibreOffice regression is **ALLOWED** when Google
*strictly improves* on the same document (`g_after[d] < g_before[d]`). So the question for the next
run is not "is the revert right" — it is measured and it is — but **do these 8 documents pass more of
their 42 Google checks on the reverted engine than on HEAD?**

    git apply tools/p2w-bench/FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8
    python3 tools/p2w-bench/score-slice.py --budget 240        # x6 until "remaining 0"
    python3 tools/p2w-bench/rank.py
    python3 tools/p2w-bench/gverify.py --plan 20               # then the Drive loop, 8 documents
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

If fewer than 8 of them strictly improve, the honest repair is to keep the revert and *repair the
8 individually* — not to abandon it. Every one of the 8 is a table document, and the cell-fill and
row-rung hunks are the only two changes being reverted; a version that keeps the row rung for
uniform-pitch tables (where the study measured it as pure arithmetic error) while dropping the cell
fill is untested and is the obvious third arm.

## Timing, for the next run's budget

Measured on this pod: build 41 s, full corpus convert 1.2 min at `-j 8`, full score 6 slices of
240 s (about 26 min), `rank.py` 1 min. The 11 multi-page documents are the tail — the first five
slices reach 203/213 and the last slice spends its whole budget on those 11. Budget 35 minutes for
the whole measure, not 43.

## What this does not claim

`share5` is the **LibreOffice** render (`p2w.py:render()` uses `soffice`). The 29 Nov study called it
a Google render; that is wrong. So "0 documents worse than baseline" is a LibreOffice-leg result, and
the Google leg of this change is **blind** — no Google result is newer than the engine source.
`regress.py` says so itself in its own output. That is the next run's job and the reason this is a
lead and not a landing.
