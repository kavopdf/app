# 18_displacement: the whole-row charge is load-bearing - the finding's diff and a narrower variant both measured in Google

05 Dec 2026 · fixer · engine `d0a401b3843c1abf` (two variants, both uncommitted) · **REFUTED as a net win**

This answers `18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, which shipped a diff and no
after-state. Both arms below were built and measured **in Google Docs**, which is the renderer that
finding said it could not reach, on the 15 documents its instrumented engine named as carrying fired
cells. Nothing was committed to the engine.

## What was built

| arm | change to `DocxWriter.java` |
|:--|:--|
| **A** | the finding's diff verbatim: the deficit is paid as a trailing empty paragraph (`cellTailTw`) instead of as `w:before`, when `cellPlaced && parasAt(r,c).size() < 2` |
| **B** | no new paragraph at all. The 27 Nov rule is skipped where the page already placed the cell: `... && !cellPlaced` added to its condition |

Both were compiled with `tools/p2w-bench/build-engine.sh` and each document was published and scored
with `tools/p2w-bench/probe-docx.sh` (branch `probe-docx`, the p2w verify subfolder, nothing deleted).

## Arm A - measured in Google

BEFORE is `benchmarks/gverify/<doc>.json` (engine `ebbffd9f8191d9ca`, measured 05 Dec 06:09).
`n_out` is that store's own displacement count, the check's continuous measure.

| document | before | n_out | after (A) |
|:--|:--|--:|:--|
| 74_balance_sheet_indented_subitems | 41/42 FAIL 18 | 15 | **42/42 PASS** |
| 362_price_list_dense | **42/42 PASS** | 0 | **41/42 FAIL 18** |
| price-list-2col-dense-right-aligned | 41/42 FAIL 18 | 218 | 41/42 FAIL 18 |
| bus-timetable-station-left-times-right | 41/42 FAIL 18 | 155 | 41/42 FAIL 18 |
| 363_warranty_card | 41/42 FAIL 18 | 11 | 41/42 FAIL 18 |
| 403_crossword_puzzle | 41/42 FAIL 18 | 14 | 41/42 FAIL 18 |
| 72_bank_statement_no_rules_right_amounts | 41/42 FAIL 18 | 7 | 41/42 FAIL 18 |
| eway-bill | 46/47 FAIL 18 | 67 | 46/47 FAIL 18 |
| gst-invoice-3line-items | 46/47 FAIL 18 | 53 | 46/47 FAIL 18 |
| 341_shipping_manifest | 46/47 FAIL 18 | 194 | 46/47 FAIL 18 |
| 342_packing_list | 46/47 FAIL 18 | 10 | 46/47 FAIL 18 |
| 320_balance_sheet_statutory | 46/47 FAIL 18 | 54 | 46/47 FAIL 18 |
| 71_invoice_space_aligned_no_rules | 42/42 PASS | 0 | 42/42 PASS |
| 302_radiology_report | 42/42 PASS | 0 | 42/42 PASS |
| 16_right_aligned_amounts_txtpos | 42/42 PASS | 0 | 42/42 PASS |

One document becomes clean, one becomes broken: **net zero clean, and a Google regression.**
`regress.py --check` would refuse this, correctly.

The patch is not inert - it fires hard. The trailing paragraph is present in every affected
`.docx`: 519 in `362_price_list_dense`, 495 in `price-list-2col-dense-right-aligned`, 338 in
`bus-timetable-station-left-times-right`, 305 in `341_shipping_manifest`, 78 in the one document it
fixes.

## Arm B - the narrower rule, same four documents

| document | before | after (B) |
|:--|:--|:--|
| 74_balance_sheet_indented_subitems | 41/42 FAIL 18 | **42/42 PASS** |
| 362_price_list_dense | 42/42 PASS | **41/42 FAIL 18** |
| bus-timetable-station-left-times-right | 41/42 FAIL 18 | 41/42 FAIL 18 |
| price-list-2col-dense-right-aligned | 41/42 FAIL 18 | 41/42 FAIL 18 |

Arm B writes **no** new paragraph and still breaks `362_price_list_dense` and still fixes
`74_balance_sheet_indented_subitems`. So the regression is not caused by the tail paragraph; it is
caused by not overwriting a placed cell's baseline with the foot of its row.

## What this settles

1. The 27 Nov whole-row charge is **load-bearing**. The finding's premise - that it "fires even when
   `cellPlaced == true`" - is true, and relaxing it there is what breaks `362_price_list_dense`.
   Its own falsifier ("any document newly fails 18_displacement") fires on the first arm.
2. The 892-of-1806 fired cells are **not** the defect population. Most of them are the rule doing
   the job it was added for.
3. The discriminating pair is `74_balance_sheet_indented_subitems` (foot placement is wrong,
   `n_out` 15) against `362_price_list_dense` (foot placement is right, `n_out` 0). A candidate for
   this class must hold BOTH: 74 PASS and 362 PASS. Neither arm does.

## What the next attempt needs

Not another global relaxation of the block. Something that separates 74 from 362 - the finding's own
`err = (before + 0.8*box)/20 - (cellBaseY - rowTopPagePt)` is the natural candidate, since it is
computed per cell and both arms ignore its sign. A rule gated on `|err|` over the check's own 1.5 pt
floor is the smallest thing that could hold both documents, and it is measurable in four probes in
about four minutes with `probe-docx.sh`.

## Reproduce

```
export JAVA_HOME=/scratch/work/.p2w-jdk/jdk; export PATH="$JAVA_HOME/bin:$PATH"
bash tools/p2w-bench/build-engine.sh
bash tools/p2w-bench/probe-docx.sh 74_balance_sheet_indented_subitems
bash tools/p2w-bench/probe-docx.sh 362_price_list_dense
```
