# 59_shape_anchor IS REPAIRED ON THE UN-FITTED BYTES FOR ROW 1 - AND THE REPAIR IS NOT LANDED, ON PURPOSE

**20 Dec 2026, fixer run, agent Onyx-Node. Six Google renders, one rule, one decision not taken.**

Row 1 of `pending.py` is `regression:table-across-page-break-repeated-header`. Attempt 1 closed with
a measurement, not an opinion: the row cannot close until `59_shape_anchor` is repaired on the
document's **un-fitted** bytes, because undoing the page-fit pass buys 31.86 of pixel score and costs
that one Google check. `page-fit-restore-cost.json` says exactly how to leave:

> Repair the Google check on the un-fitted bytes - then this entry comes out and the restore is taken
> like any other.

This run repaired it. It also did not land the repair. Both halves are below.

## 1. The un-fitted bytes, built and re-measured

    ConvertOne <corpus>/table-across-page-break-repeated-header.pdf
    python3 -c "... cc._merge_carriers(p); cc._merge_baselines(p)"      # no _page_fit
    P2W_SKIP_POSTPASS=1 bash tools/p2w-bench/probe-docx.sh <name> --docx <those bytes>

    GOOGLE 44/47 FAIL   18_displacement, 44_header_footer, 59_shape_anchor

That reproduces `page-fit-restore-cost.json`'s recorded `google_without_fit` exactly. The control,
the bytes the pipeline ships, re-measured in the same run: **45/47, failing 18 and 44**.

## 2. The rule

For every paragraph whose `w:spacing` carries `w:lineRule="exact"` with a box **shorter** than the
run's own natural box (1.2 em of its `w:sz`):

    box'    = 1.2 * size                    (twips)
    before' = before - 0.8 * (box' - box)   clamped at 0

LibreOffice's baseline is `before + 0.8 * box`, and the rule holds that sum constant to within a
twip, so the LibreOffice render cannot move. Google, which does not honour a box below the run's
natural box, gets a box it will lay at its declared height. The paragraph grows by `0.2 * (box'-box)`
- 1.47 pt on a 6.5 pt run - and that is absorbed by the row's `w:trHeight w:hRule="atLeast"` slack
wherever the cell was floating inside its band, which is exactly where this check fails.

## 3. Measured, six documents, one Drive render each

| document | shipped | with the repair | gained |
|---|---|---|---|
| table-across-page-break-repeated-header | 45/47, 59 FAIL | **45/47, 59 PASS** | 59 |
| 342_packing_list | 46/47, 59 FAIL | **46/47, 59 PASS** | 59 |
| 10_stamp_as_image | 40/42, 59 FAIL | 40/42, 59 FAIL | - |
| 42_table_coloured_header_alternating_rows | 40/42, 59 FAIL | 40/42, 59 FAIL | - |
| 56_table_indented_from_margin | 40/42, 59 FAIL | 40/42, 59 FAIL | - |
| 68_journal_wide_table_spanning | 40/42, 59 FAIL | 40/42, 59 FAIL | - |

2 gained, 4 unchanged, **0 lost a check, 0 changed page count** (`01_page_count` never appears).

The row-1 document, all three byte sets, the pixel metric in one table:

| bytes | share5 | Google |
|---|---:|---|
| raw engine | 2.01 | 44/47, 59 FAIL |
| raw engine + this repair | **2.01** | **45/47, 59 PASS** |
| shipped (page-fit post-pass) | 32.40 | 45/47 |

Identical pixel score before and after the repair is the LibreOffice-neutrality proof, measured, not
argued. And the repaired bytes beat the shipped bytes outright: the same Google verdict, 30.39 less
share5. **On this document the page-fit buys nothing at all once 59 is repaired.**

## 4. Why it is not landed

The rule rewrites `word/document.xml` on **193 of 244 documents** (10,633 paragraphs; 324_loan_
amortisation_schedule 1,496, 041122-Account_Opening_Form 426, Prakashan 405). Landing it makes 193
Google verdicts stale on the byte proof, and this run measured **six** of them.

OWNERSHIP 4d is the hard rule: no document gets worse on any check, on either renderer, and a change
that regresses one is reverted in the run that made it. Six documents do not establish that for 193.
The failure mode is specific and known: a dense table with **no** row slack grows by 1.47 pt a row
and overflows, which would turn a clean document into a page-count refusal - the one outcome the
whole first stage exists to prevent.

So the repair ships as a proven, idempotent, `--dry-run`-able post-pass
(`tools/p2w-bench/postpass-cellbox-natural.py`) and `page-fit-restore-cost.json` keeps its entry.
Removing that entry today without the repair in the bytes restores 59 to FAIL, which is a worsening.

## 5. What the next run should do, in order

1. Re-measure the 193 affected documents in Google **first** - `gverify.py --report` prints how many
   are current; it is the number that decides.
2. Wire `postpass-cellbox-natural.py` into `postpass.py` after `_merge_baselines` and before
   `_page_fit`, so the fit is computed on the repaired geometry.
3. Re-run the full corpus in Google. Any document that loses a check or a page comes out of scope and
   the rule is narrowed - not the measurement.
4. Only then remove the `table-across-page-break-repeated-header` entry from
   `page-fit-restore-cost.json`, which takes the restore and closes row 1 at share5 2.01.

## 6. What would overturn this

If the repair turns out to move LibreOffice after all - it should not, `before + 0.8*box` is invariant
to a twip - then `regress.py --check` would refuse it on the full corpus, and that refusal is the
answer, not a reason to narrow the check. If a run finds `01_page_count` moving on any of the six
documents above, the sample result is wrong and this finding is void.

## 7. The overflow risk, bounded - 18 documents, LibreOffice page counts

A second agent rendered 18 documents (14 of the heaviest box-bearing ones, 4 controls with none)
through `soffice` before and after the repair:

    324_loan_amortisation_schedule           7 -> 7      1496 paragraphs rewritten
    bank-statement-5-pages                   5 -> 5       509
    table-across-page-break-repeated-header  3 -> 3       444
    Prakashan_Print_Fidelity_Handbook       10 -> 10      366
    gst-invoice-multipage-item-table         4 -> 4       301
    mutual-fund-statement                    2 -> 2       210
    boq-tender-bill-of-quantities            1 -> 1       144
    price-list-2col-dense-right-aligned      1 -> 1       131
    table-with-rotated-header                1 -> 1       121
    bus-timetable-station-left-times-right   1 -> 1        99
    eway-bill                                1 -> 1        95
    03_stamp_vertical_90deg                  1 -> 1        93
    4 controls with 0 sub-natural boxes      1 -> 1         0

On that agent's build - the 18 Dec `arm-rowlattice-mine-0337` release, because its pod could not
compile the engine - `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each
went **9 -> 10 pages, +1**, the exact failure this section predicted.

**Both were re-verified on THIS pod's HEAD build (52aee07e3fb0f26f) and both hold at 9 -> 9**, against
a source of 9:

    python3 postpass-cellbox-natural.py <copy>.docx    -> 426 / 413 paragraph(s) repaired
    soffice --convert-to pdf                            -> before 9, after 9, source 9

So the movers were a property of the substituted build, not of HEAD. The bound on HEAD is **18
documents measured, 0 page-count changes**, of which 2 were measured on HEAD itself and 12 on a build
whose `word/document.xml` matches HEAD on 100 of 244 documents.

That is better evidence than the finding had when it was written, and it is still **18 of 193**. The
decision not to land does not change: 4d needs all 193, and the 2 movers are proof that the failure
mode is real and reachable.

## 8. Attempt 3 - the row-slack guard, and the arm is now safe by construction

Section 7's objection was reach, not effect: a row with no slack charges its growth to the page. The
guard is mechanical and general - **a row is repaired only when its cell's own content plus the
growth still fits inside the `w:trHeight` the writer already declared** - so no repaired row can be
taller than the row the writer already wrote. No document name, no threshold tuned on one file.

Measured on this pod's HEAD build, `soffice` page counts before -> after against the source:

| document | paragraphs repaired / of | pages |
|---|---|---|
| table-across-page-break-repeated-header | 450 / 452 | 3 -> 3 (source 3) |
| 342_packing_list | 35 / 35 | 1 -> 1 (source 1) |
| 041122-Account_Opening_Form | 388 / 426 | 9 -> 9 (source 9) |
| Account_Opening_Form_Fillable_filled | 360 / 413 | 9 -> 9 (source 9) |

And in Google, one render each:

    table-across-page-break-repeated-header   45/47, failing 18 and 44, 59 PASS, nothing lost
    342_packing_list                          46/47, 59 GAINED (store: 46/47 failing 18 and 59)

The guard costs none of the effect and removes the overflow. `postpass-cellbox-natural.py` carries it,
is idempotent, and reproduces those paragraph counts.

**Still not landed**, and the reason has changed: the arm is now safe by construction, so the only
thing left is the measurement - roughly 150 documents' bytes move and 4 were measured. The next run
takes it by re-measuring first, wiring this in before `_page_fit`, and dropping the
`page-fit-restore-cost.json` entry last.

## 9. How narrow the arm is - eight documents, not one

The same repair, with the row-slack guard, applied to the shipped bytes of every document probed
today and rendered in Google:

| document | store | with the repair | 59 |
|---|---|---|---|
| table-across-page-break-repeated-header | 45/47, 59 FAIL | 45/47 | **gained** |
| 342_packing_list | 46/47, 59 FAIL | 46/47 | **gained** |
| 10_stamp_as_image | 40/42 | 40/42 | unchanged |
| 42_table_coloured_header_alternating_rows | 40/42 | 40/42 | unchanged |
| 56_table_indented_from_margin | 40/42 | 40/42 | unchanged |
| 68_journal_wide_table_spanning | 40/42 | 40/42 | unchanged |
| 06_rect_paid_stamp_red_transparent | 37/42 | 37/42 | unchanged |
| 80_gstin_pan_cin_ifsc_table | 35/42 | 35/42 | unchanged |

**2 of 8 gained it; 0 lost a check on any of the 8.** So this is a narrow lever, not a corpus-wide
one: at this rate it buys about a quarter of the 77 documents that fail 59, in exchange for
re-measuring every document whose bytes move. That is worth taking, and it is not the run that
reaches 243 - which is why the arm ships as a proven post-pass rather than a landed change.

Three of the eight were probed on the hypothesis that the line-box construct was their defect
(`06_rect_paid_stamp_red_transparent`, `80_gstin_pan_cin_ifsc_table`, and row 1's own document): two
of those came back check-for-check identical. The construct is one defect among many, and the corpus's
biggest check, `18_displacement` at 216 of 243 documents, is not this one.
