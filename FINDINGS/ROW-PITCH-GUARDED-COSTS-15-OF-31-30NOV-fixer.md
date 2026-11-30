# The guarded row-pitch patch, measured on the corpus at last: 15 of the 31 documents it moves get worse

**30 Nov 2026 · fixer run, slot 13:01 · tree `40b80498` + `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`**

The question three runs have carried - *"the guarded form has never been scored on the corpus in
either renderer"* (`ROW-PITCH-LANDABILITY-30NOV.md` §4.3) - is answered. The answer is no.

## What was measured

1. Patch applied to the tree (`git apply` clean), engine rebuilt: fingerprint **`072b500a4f61de28`**
   (baseline table `benchmarks/RANKING.csv` was measured on `f4ce54f257d15f1c`).
2. All 214 documents reconverted on the patched engine (4 workers, 2 slices, 262 s).
3. **Which documents moved**, by a hash of the `.docx` *content* - every zip entry except the
   timestamps: **31 of 214**. Not 34 (census, `w:trHeight` writes), not 78 (engaged), not 129
   (byte-changed). The 129 figure was the zip wall clock (`DOCX-NOT-REPRODUCIBLE-30NOV.md`); the
   content hash is the number that describes the patch, and it is committed beside this file.
4. Those 31 scored on the patched engine, compared against the committed table.

## The result - LibreOffice, `share@5px`, committed baseline vs patched build

| | |
|:--|--:|
| documents whose content changed | **31** of 214 |
| **worse by more than 0.5 pt** | **15** |
| better by more than 0.5 pt | 1 |
| within ±0.5 pt | 15 |

| document | before | after | delta |
|:--|--:|--:|--:|
| `370_offer_letter` | 7.63 | 20.26 | **+12.63** |
| `23_timetable_grid_txtpos` | 5.58 | 15.96 | **+10.38** |
| `341_shipping_manifest` | 0.00 | 7.55 | **+7.55** |
| `324_loan_amortisation_schedule` | 0.00 | 6.91 | **+6.91** |
| `301_lab_report_panel` | 0.02 | 4.77 | **+4.75** |
| `332_bom_on_drawing` | 2.83 | 7.17 | +4.34 |
| `316_contract_with_schedules` | 0.26 | 4.29 | +4.03 |
| `311_fir_police_form` | 5.59 | 8.55 | +2.96 |
| `342_packing_list` | 0.00 | 2.08 | +2.08 |
| `375_attendance_register` | 1.07 | 3.10 | +2.03 |
| `330_cad_drawing_sheet` | 4.91 | 6.69 | +1.78 |
| `344_customs_declaration` | 0.98 | 2.07 | +1.09 |
| `320_balance_sheet_statutory` | 0.00 | 0.90 | +0.90 |
| `305_vaccination_certificate` | 0.00 | 0.66 | +0.66 |
| `306_clinical_protocol_synopsis` | 1.11 | 1.64 | +0.53 |
| `333_datasheet_spec_tables` | 1.23 | 0.32 | **-0.91** (the one gain) |

`303_discharge_summary` and `325_demat_holdings_statement` - two of the four documents the patch was
proven CLEAN in Google - are in the 15 that did not move beyond the noise floor. `342_packing_list`
and `320_balance_sheet_statutory` were also Google-proven CLEAN and both get **worse** here.

## Why the number is trusted: a control on documents that did not change

A measurement is only as good as its ability to reproduce a document it did not touch. Six unchanged
documents were scored on the patched engine and compared to the committed table:

| document | baseline | patched build | delta |
|:--|--:|--:|--:|
| `electricity-bill` | 36.78 | 36.78 | 0.00 |
| `402_calendar_month_grid` | 0.00 | 0.00 | 0.00 |
| `admit-card` | 9.31 | 9.31 | 0.00 |
| `71_invoice_space_aligned_no_rules` | 26.99 | 26.88 | -0.11 |
| `gst-invoice-3line-items` | 1.12 | 1.42 | +0.30 |
| `300_prescription_rx` | 0.51 | 0.06 | -0.45 |

Three reproduce to the digit, and no delta exceeds 0.45 pt. **The noise floor is ±0.5 pt**, and every
one of the 15 regressions except `306` (+0.53) sits far outside it. This is a real regression, not
renderer jitter.

## Verdict

**The guarded row-pitch patch cannot land.** `regress.py --check` leg 2 is "share@5px went UP for any
document", and it goes up on 15. Rule 3 is not negotiable and the patch fails it by 12.6 points on
`370_offer_letter`.

The 30 Nov Google evidence for the patch is not wrong - it was measured on 9 documents and it is
true of those 9. It is the **population** that was never measured, and the population says the
correction moves the page's flow wherever the guard allows it, and the flow moves things the check
judges on 15 documents for every 4 it clears. The guard `!ctx.tableFollows` is too weak a filter:
`370_offer_letter` and `23_timetable_grid_txtpos` have no following table and still lose 10+ points.

What would overturn this: a narrower guard - by page position of the corrected table (last block of
the last page) rather than by "no table follows" - measured against these 31 documents. The list of
31 is committed with this file so that measurement costs 9 minutes, not 43.

## The tool that made this affordable - and it is the real prize

A full restamp is 43 min of scoring, which is why three runs could not afford one attempt. A
document whose `.docx` **content** did not change cannot score differently: same PDF, same bytes,
same instrument. `benchmarks/p2w.py` already has a `P2W_CHANGED_ONLY` path, gated on
`benchmarks/DOCX-CHANGED.json` - but the list it reads is built from raw `.docx` bytes by
`corpus-changed.py`, and those bytes carry the wall clock, so the list is either everything or
nothing.

`tools/p2w-bench/docx-content-changed.py` hashes the zip **entries**, not the file, and writes the
list. Measured this run: 31 of 214 changed, and the 31 scored in **9 minutes** across three
`score-slice.py` calls instead of 43. Every future engine patch pays 9 minutes for its restamp
instead of 43, and that is the difference between a slot that lands one attempt and a slot that
lands four.

## Disclosures

* The patch was applied, measured, and **reverted**; the engine was rebuilt back to `f4ce54f257d15f1c`.
  Nothing was committed with it, nothing was pushed with it, no document was deleted.
* `benchmarks/RANKING.csv` was never written: the scoring passes published
  `RANKING.partial.csv` only, as `p2w.py` is designed to on a partial pass.
* `benchmarks/DOCX-CHANGED.json` is tracked in the repo. It was overwritten twice during this run
  (the 31-document list, then the control list) and **restored from git** at the end; `git status`
  reports it clean.
* No Drive call, no upload, no probe document created, nothing in the user's Drive root.
