# 21DEC - THE CLOSEST FIVE OF THE 47, AND THE 31 ATTEMPTS THAT NEVER NAMED ANY OF THEM

**Agent:** Explore, deployed by the 21 Dec fixer run. **Read-only**, from committed records only -
no build, no corpus, no Drive. Machine-readable output: `tools/p2w-bench/21DEC-18DIS-RANKED-47-BY-OVERSHOOT.csv`.

## 1. All 47 ranked by how far they are from passing, closest first

`budget = max(2, ceil(0.05 * runs))` per document, computed from `18DEC-18dis-one-check-47.csv`;
`worst/tol` is the checker's own `displacement.pages[].worst_over_tolerance`. The CSV does not carry
font size, so tolerance is not recomputable from it; the implied tolerance `worst_dy / ratio` lands
between 2.1 and 3.85 pt for every row, which is self-consistent with 6-11 pt type.

All 47 rows reconcile: `runs`, `n_out` and `worst_dy` match `benchmarks/gverify/<name>.json` exactly
for all 47 - **0 mismatches**. The CSV is a faithful summary of the committed verdicts.

The closest five:

| document | runs | budget | n_out | overshoot | worst_dy | worst/tol |
|---|---:|---:|---:|---:|---:|---:|
| `63_three_column_brochure` | 45 | 3 | 4 | **+1** | 4.9 | 1.75 |
| `31_times_body_arial_headings` | 29 | 2 | 4 | +2 | 4.0 | **1.26** |
| `53_single_space_body_15_headings` | 23 | 2 | 9 | +7 | 5.7 | 1.79 |
| `27_two_column_left_short_txtpos` | 33 | 2 | 12 | +10 | 5.3 | 1.72 |
| `checkbox-mixed-07` | 37 | 2 | 14 | +12 | 6.5 | 1.96 |

The far end is `341_shipping_manifest` (+271 overshoot, 149.24x) and
`bus-timetable-station-left-times-right` (239.63x).

## 2. The three groups

* **(a) count clause satisfied, only the tail out - 3 documents:** `413_tagged_pdf_actualtext`,
  `414_transparency_softmask`, `415_inline_images`. **Caveat that matters:** all three have
  `runs = n_out = 2`, so they also trip the every-run-out clause. Read strictly, "fails only the tail
  clause" is **empty**; read by budget arithmetic it is these three. Both readings are reported.
* **(b) tail satisfied, only the count budget out - 5 documents:** `63_three_column_brochure` (+1),
  `31_times_body_arial_headings` (+2), `53_single_space_body_15_headings` (+7),
  `27_two_column_left_short_txtpos` (+10), `checkbox-mixed-07` (+12).
* **(c) both / page-wide - 39 documents.** 3 + 5 + 39 = 47.

## 3. What the ledger says about them - and it is the useful part

`18_displacement` stands at **31 attempts** (12 lead, 13 reverted, 3 kept, 3 error, 1 failed), parked
06 Dec with "no progress in the last 12 attempts", re-opened 21 Dec, and **none of the 31 reasons
names any of the eight documents in groups (a) and (b)** except `checkbox-mixed-07`, which one attempt
made 14.99 worse. The 31 attempts have been aimed at the class, not at the documents that are one run
away.

## 4. What to work first, and why

1. **`63_three_column_brochure`** - the cheapest pass in the whole 47: `n_out` 4 against a budget of
   3, so **exactly one run** has to come inside tolerance, and the four out-runs sit at 4.5/4.5/4.9/4.9
   pt (2.09 pt of excess at most). It is **42/42 in LibreOffice**, so a Google-only fix carries no LO
   trade - the failure mode that killed the rung arms.
2. **`31_times_body_arial_headings`** - 4 out of 29, all inside a 0.27 pt band, ratio 1.26 (lowest in
   the set), 42/42 in LibreOffice.
3. **`53_single_space_body_15_headings`** - 9 runs in a 1.90 pt band and **no table**, so it tests the
   per-line-pitch lever on the one document in this set that cannot be a row-height artefact. 41/42
   in LibreOffice, so both legs must be checked.
4. **`27_two_column_left_short_txtpos`** - smallest per-run excess anywhere in the 47 (3.15 pt against
   3.08 pt tolerance, **0.07 pt over**), and it carries a 4-row table with 366.5 pt of declared
   trHeight, so the row-height mechanism has something to bite on.
5. **`415_inline_images` + `413_tagged_pdf_actualtext` + `414_transparency_softmask` in one pass** -
   numerically identical, all three at +0 overshoot. The question there is whether a 2-run page can be
   brought in at all, and answering it once answers it for three documents.

Together the first five would take the Google clean count from **21 to 26** without touching the 39
page-wide documents where 31 attempts have moved 0 of 47.

## 5. What is NOT in the repo

* **No y coordinate for any out-run.** `displacement.out_runs[]` carries `abs_pt`, `dy`, `size` and
  `text` and nothing else, so "which run at what y" cannot be answered for any document from the
  committed records. The one exception is `checkbox-mixed-07`, fitted against its source in the 20DEC
  finding, whose first out-run is at y = 317.8 - below its ruled block, not at a table top.
* No FINDINGS file names a **construct** for 413, 414 or 415; their shape is recorded, not their cause.
* The row-height lever reaches only **2 of these 8** (`63_three_column_brochure` and
  `27_two_column_left_short_txtpos` carry a table); the other six carry none. The "74% are a row
  height" result is about the 47 as a whole, not about the closest ones.
