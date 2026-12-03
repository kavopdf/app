# 18_displacement: which runs are out, and they are a table's top rows

**Run 03 Dec 22:20-23:50 (fixer, engine e2e92d44fae74de4). Outcome: lead.**

## What landed

`verify_google.py` now reports, inside `18_displacement`'s detail:

* `n_out` - the sum of `page_report[].n_out`, i.e. the count the check actually scores
* `out_runs` - the worst 40 out-of-tolerance runs, each with `abs_pt`, signed `dy`, `size` and the run's text

This is an INSTRUMENT change only: nothing in the payload is read by the verdict, which is still the
tuple's second element (`len(bad_pages)`). The code comment at the 18 block named this as the highest-value
change available to the class - a fixer could not tell a tail made of table-cell runs from a tail made of
superscripts, and the two are different constructs.

## The Google loop works, and it is 4 documents in 30 seconds

The brief's step zero is correct as written. `upload(toolkit='googledrive',
tool_slug='GOOGLEDRIVE_UPLOAD_FILE', path=<a file in /scratch/output>)` returns the `s3key`; then one
`run_program` with `GOOGLEDRIVE_CREATE_FILE(parents=['1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij'])` +
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` returned four PDFs in one gather. Note `CREATE_FILE` takes
`parents=[...]`, not `folder_to_upload_to=`, and the export path is `artifacts[0].workspace_path`.

Reproduced every stored verdict exactly: marksheet 46/47, 72_bank 41/42, eway-bill 46/47,
303_discharge_summary 46/47, all failing 18_displacement alone.

## What the out-runs say

| document | out / budget | worst_pt | the out-runs are |
|:--|--:|--:|:--|
| marksheet-university-consolidated | 16 / 9 | 2.56 | **two flat blocks** at dy -2.56 and -2.54: the 8 column-header labels and the 4 label/value pairs under them. Tolerance for 7.2 pt is 2.52, so the block misses by **0.04 pt** |
| 72_bank_statement_no_rules_right_amounts | 7 / 4 | 3.47 | the **first two table rows** only: dy -3.47 then -3.22, one row each |
| eway-bill | 67 / 7 | 4.68 | a contiguous run of **table rows**, dy -4.68 decaying by 0.5 pt per row |
| 303_discharge_summary | 4 / 3 | 3.05 | the **signature block and the footer lines**, dy POSITIVE +2.7 to +3.05 |

The shape is not "text drifts". In all four it is **the top of a table**: the first row is out by the most,
each row below it is out by less, and once the decay reaches the row's own tolerance the rest of the table
is inside it. A table whose rows are laid at a slightly different pitch than the source's starts wrong at
the top and converges - which is why the count clause (n_out > budget) fires while the tail clause
(worst > 2x tolerance) does not, on 16 of the 21 documents that fail this check and nothing else.

**This is the opposite of the block-shift reading the 21:04 run left.** That run read `med_dy -2.7` on
eway-bill as "a uniform ~-2.7 pt block shift" and went looking for one vertical offset. `med_dy` is the
median over ALL matched runs, so a table whose top is 4.7 pt out and whose 60th row is 0.2 pt out reads
-2.7 without any run being uniformly displaced. The per-run dump is what distinguishes them, and on these
four documents there is no uniform block shift anywhere.

## Refuted this run, with the number

`ROW_RUNG_UNDER_TW` (10 twips) looked like the construct: LibreOffice lays `table-with-no-header-row`'s
rows exactly 0.50 pt short each, accumulating to -101.5 pt by the foot of the table - a clean linear
drift that the rung's value explains exactly. It is a **proxy artefact**. Google's own record for the same
document says `med_dy 0.7, worst 4.0`; the rung's comment is measured Google behaviour (declared 360 lays
19.15 pt, declared 350 lays 18.40). LibreOffice lays the declaration as written, so subtracting the rung
makes LO drift and leaves Google right. **Do not chase a linear row drift measured in LibreOffice.**

## What the next run should do

Take **marksheet-university-consolidated** first. It is one flat block of 16 runs, all out by 2.55 pt
against a 2.52 pt tolerance, and the whole block is one table's first two rows. One construct, one Google
round trip, one document from 46/47 to 47/47. `72_bank` is the same shape with 3 runs over budget.
