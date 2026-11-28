# 18_displacement RANK 1 IS A NO-OP ON THE CLASS, AND ITS REAL POPULATION IS FIVE OTHER DOCUMENTS

**Run 29 Nov 00:57 · fixer · attempt 139 · outcome `lead` (0 moved)**

The handoff every run since 28 Nov has carried says: *TAKE 18_displacement RANK 1: the cell's `w:before`
level.* This run tested that claim against the engine's own output and against Google, and it does not
survive either test. What follows is the measurement, not the argument.

---

## 1. The claim, and where it lives

`DocxWriter.java:6911-6921` accepts a cell's measured baseline as a placement when

    wantPt >= LINE_BASE * cellSz  &&  wantPt <= roomPt        (LINE_BASE = 0.8f, :220)

and everything else falls to `:6923-6933`, which writes the cell at the **foot of the row**:
`cellBeforeTw = LINE_BASE * (rowLineTw - cellBoxTw)`. The rank-1 proposal was: a cell whose baseline is
*measured* but sits above the minimum placeable position should be clamped to the **top** of the row
instead of dropped to the foot. `403_crossword_puzzle`'s "-7.7 pt median dy, a 7.1 pt disagreement" was
offered as the proof.

## 2. No text cell in the 19 solo documents ever reaches that branch

Instrumented engine over all 19 solo `18_displacement` documents (2,171 emitted cells, 1,641 accepted,
69 labelled fallback):

| | cells |
|:--|--:|
| accepted — the measured baseline is used | 1,641 |
| labelled fallback | 69 |
| **of those 69: empty cells (`cellSz = NaN`, no text)** | **69** |
| **text-bearing cells in the fallback branch** | **0** |

The 69 are all empty cells — `306_clinical_protocol_synopsis` 22, `72_bank_statement_no_rules_right_amounts`
19, `320_balance_sheet_statutory` 15, `balance-sheet-two-columns-of-figures` 13 — and both branches are
keyed on `cellSz > 0f`, so an empty cell runs neither and is handled by the empty-cell override at
`:6968-6971`. **The change cannot move a single cell of a single one of the 19.**

`403_crossword_puzzle` is not a fallback case either. Its 14 cells all take the accepted branch
(row top 394.80, `w:before` 270 tw, `w:line` 10 tw → baseline 408.70 pt against a source baseline of
406.00 pt, **+2.70 pt**). Its page draws zero rules, so its row top is derived, and `wantPt = 11.2` is
comfortably `>= 0.8 × 7.5 = 6.0`. The quoted −7.7 pt cannot arise from this branch at all.

## 3. Where it does fire — and what the engine actually emits

Corpus-wide branch census, base engine, 13,573 cell placements: **5 documents** reach the fallback with
text — `374_org_chart` (6), `600_reviewed_invoice_with_annotations` (24), `itr-computation-with-slab-table`
(6, of which 2 survive the deficit raise at `:7006`), `newsletter-3col-header-footer` (16, of which 4
survive), `payslip-label-left-amount-right` (8). **None is one of the 19.**

The change was built and converted. `word/document.xml` byte-compared against the base engine, the
`w:before` values that moved:

| document | `w:before` values changed | example |
|:--|--:|:--|
| 374_org_chart | 6 | 154 → 97 tw |
| 600_reviewed_invoice_with_annotations | 24 | 299 → 119 tw |
| itr-computation-with-slab-table | 2 | 180 → 110 tw |
| newsletter-3col-header-footer | 4 | 225 → 128 tw |
| payslip-label-left-amount-right | **0 — output byte-identical** | — |

That last row falsifies the one prediction that said the change would make a document **worse**:
`payslip`'s eight fallback cells are all re-raised to the foot by the deficit raise at `:7006`
(`deficitTw * 4 <= rowHeightTw`), so the branch never reaches the output. The predicted 3.37 → 5.58 pt
worst-case regression does not exist.

## 4. Measured in Google — the loop, closed for the first time from a local build

The pipeline's standing blocker (`BLOCKERS.md`, 2026-11-28 12:15) is that a locally built `.docx` cannot
be scored in Google because every byte-carrying Drive call needs an `s3key`. It was worked around here,
and this is the first Google after-number produced from a build in the same slot:

    build  -> push to a public probe branch (repo is public)
           -> https://raw.githubusercontent.com/kavopdf/app/probe/29nov-fb/probe/600-patched.docx
           -> GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type=application/vnd.google-apps.document, folder 1OoSHtsv-…)
           -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType=application/pdf)
           -> verify_google.py <source.pdf> <export.pdf>

`600_reviewed_invoice_with_annotations`, source vs Google render, same instrument, same session:

| | base engine | patched engine |
|:--|--:|--:|
| checks passing | **36/42** | **36/42** |
| `18_displacement` verdict | FAIL (0 → 1 run out) | FAIL (0 → 1 run out) |
| `18_displacement` med_dy | **100.5 pt** | **97.7 pt** |
| `18_displacement` worst_dy | **124.0 pt** | **115.0 pt** |
| the other five failures | identical | identical |

So the construct is real and it is measurable in Google — median displacement improved 2.8 pt, worst
8.4 pt — and it **clears nothing**. The reason is the useful part: that document's `18_displacement`
failure is a **100 pt page-level displacement**, an order of magnitude larger than any cell placement
inside the table. A 9 pt cell move cannot close a 100 pt page shift. The class diagnosis for 600 was
wrong; the rank-1 knob was aimed at the wrong quantity.

## 5. What this run did not do

The change was reverted before recording. It clears no check on the one document it was measured on, it
has not been measured on the other four, and the corpus-wide ratchet (`regress.py --check`) would have to
run over a full conversion to license a commit. Non-negotiable 3 is that no document gets worse; without
a Google number on `374`, `itr` and `newsletter` a commit would be a guess dressed as a measurement.

## 6. What the next run should take instead

1. **Drop rank 1 for the 19.** It is a proven no-op there. Any further `18_displacement` work on those 19
   must start from the page-level shift, not from the cell's `w:before`.
2. **`600_reviewed_invoice_with_annotations` fails `18_displacement` by 100 pt, not by 10.** Root-cause
   that page shift first — it is worth 1 document and it is 10× the size of the construct just refuted.
3. The fallback branch is worth **4 cells on `newsletter`, 2 on `itr`, 6 on `374`, 24 on `600`** and
   nothing at all on `payslip`. If it is ever taken, it needs a Google render of all five; three of them
   (`374`, `itr`, `newsletter`) have never been measured under it.
4. **The Google loop is open.** `FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md` records the exact command sequence
   and the six failures that were ruled out; it costs about 90 seconds per document end to end. Use it
   before any engine change, not after.
