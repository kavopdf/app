# THE RUNG'S BORDER TERM IS REAL, AND NO FORM OF IT LANDS — MEASURED ON BOTH LEGS, 21DEC

**Stage B. Google refused 0 of 243, LibreOffice refused 0 of 244, pending 183.**
**Attempt 4 of 5 on `regression:14_stamp_chars_positioned_td`.** Attempts 1-3 are in
`FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md` and
`FINDINGS/21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md`.

## What this attempt set out to answer

Attempt 2 changed `laidTw()` to the flat `round(d/15)*15` and moved 72 documents:
**WORSE 26, BETTER 30, SAME 15**. It was reverted. Nothing established *why* 26 got worse, so
attempt 3 went elsewhere and the law was left refuted-but-unexplained.

The explanation is in attempt 1's own three data points, and it is arithmetic:

```
laid(d) = round((d + borderTw) / 15) * 15      borderTw = 15 ruled, 0 unruled
```

For a **ruled** row that is algebraically HEAD's law —
`round(d/15 + 1) == round(d/15) + 1` — so the border-aware form is **byte-identical to HEAD on
every ruled table in the corpus** and can only ever move an unruled one. Attempt 2 used the flat
form, which is the unruled form applied to ruled rows as well: it lowered every ruled row by one
bucket, 0.75 pt, and 26 documents paid for it.

That was the hypothesis: attempt 2 failed because it was missing the border term, not because the
law is wrong.

## Leg 1 — the law as a law: the hypothesis is confirmed and the change still cannot land

Built: `laidTw(int declaredTw, boolean ruled)`, `rungRepairs(..., boolean ruled)`, the table's own
`t.ruled` threaded to all three call sites. Compiled, corpus rebuilt (244 in 3.4 min), diffed
against the committed `benchmarks/DOCX-HASHES.json`.

| | |
|---|---:|
| documents whose `word/document.xml` moved | **46 of 244** |
| attempt 2 moved | 72 |
| measured with the gate's own instrument (`measure-moved.py`, `p2w.measure_doc`) | 46 of 46, 0 errors |
| **WORSE 19 · BETTER 20 · SAME 7** | |

The 46 includes 14_stamp_chars_positioned_td, and it moved **6.84 -> 4.21**, which is exactly the
number attempt 1 predicted from Google's own export. The law is real.

It is also not landable. The eight unruled documents it broke are **identical to the hundredth** to
the eight attempt 2 broke:

| document | HEAD | border law |
|---|---:|---:|
| payslip-label-left-amount-right | 9.27 | **31.07** |
| 74_balance_sheet_indented_subitems | 0.23 | **18.15** |
| 71_invoice_space_aligned_no_rules | 11.19 | **23.02** |
| 36_embedded_subset_font | 0.01 | **11.47** |
| 80_gstin_pan_cin_ifsc_table | 5.41 | **15.95** |
| 52_one_cm_margin_wide_body | 0.01 | **7.68** |
| 42_table_coloured_header_alternating_rows | 0.00 | **7.15** |
| 79_inr_indian_digit_grouping_table | 2.12 | **8.87** |

Those rows are unruled, so both laws agree on them, and the border term does not reach the damage.
**So the border term is a correct diagnosis of attempt 2 that does not rescue it.** That is what
this leg proves and attempt 2 could not.

## Leg 2 — narrowed to the one case the two renderers agree on: still cannot land

The rung is a Google repair that is an LO cost. Google lays a rung-shortened unruled row one bucket
*short* of its declaration; LibreOffice lays the declaration. So withholding the rung is a Google
gain **and** an LO cost on any row whose declaration LO already had right — a per-document trade,
which 4d forbids.

There is one row where it is not a trade. An **unruled row declared exactly at the page's own
pitch** has no overshoot for the rung to repair: Google lays it at the pitch, LO lays it at the
pitch, and the ten twips the rung takes can only shorten it. That is the row this document
declares (360 tw against a pitch of 360 tw).

Built as `if (!ruled && round(rowH/15)*15 == round(pitchTw)) return false;` — every other row keeps
HEAD's law, so the change can only ever withhold a rung that lands a row exactly on the pitch.

| | |
|---|---:|
| documents moved | **21 of 244** |
| **WORSE 5 · BETTER 13 · SAME 3** | |

| verdict | | document | HEAD | narrowed |
|:--|--:|:--|--:|--:|
| WORSE | +11.81 | `03_stamp_vertical_90deg` | 22.64 | **34.45** |
| WORSE | +11.83 | `71_invoice_space_aligned_no_rules` | 11.19 | **23.02** |
| WORSE | +2.74 | `30_mixed_font_sizes_one_baseline_txtpos` | 7.13 | **9.87** |
| WORSE | +1.78 | `04_stamp_180deg_upside_down` | 3.28 | **5.06** |
| WORSE | +0.31 | `300_prescription_rx` | 4.76 | **5.07** |
| BETTER | -19.72 | `41_coloured_headings_white_bg` | 19.72 | **0.00** |
| BETTER | -14.66 | `59_landscape_mixed_portrait` | 14.67 | **0.01** |
| BETTER | -13.26 | `365_recipe_card` | 14.75 | **1.49** |
| BETTER | -12.14 | `marksheet-subject-left-marks-right` | 24.33 | **12.19** |
| BETTER | -12.07 | `56_table_indented_from_margin` | 12.08 | **0.01** |
| BETTER | -4.44 | `406_passport_mrz_page` | 8.30 | **3.86** |
| BETTER | -3.26 | `38_faux_bold_italic_synthesised` | 25.18 | **21.92** |
| BETTER | -2.63 | `14_stamp_chars_positioned_td` **(the row)** | 6.84 | **4.21** |
| BETTER | -2.38 | `314_tender_rfp_boq` | 2.38 | **0.00** |
| BETTER | -2.01 | `25_signature_block_underscores_txtpos` | 2.05 | **0.04** |
| BETTER | -1.25 | `07_stamp_over_table` | 4.05 | **2.80** |
| BETTER | -0.79 | `08_two_overlapping_stamps` | 0.90 | **0.11** |
| BETTER | -15.76 | `10_stamp_as_image` | 15.76 | **0.00** |
| SAME | | `22_invoice_four_columns_txtpos`, `29_dot_leaders_txtpos`, `Prakashan` | | |

**5 documents worse is 5 too many.** `03_stamp_vertical_90deg` is the informative one: it is worse
under the *narrowed* law (+11.81) than under the *wide* law (+2.05), so the predicate
"declared exactly at the page's pitch" is true on rows where withholding the rung is wrong. The
only quantity that decides it is `pitchTwHere`, and it is an estimate read off the page — when the
estimate is wrong the predicate fires on a row that had an overshoot after all.

## The conclusion, in one paragraph, for the next run

**The row rung is a per-renderer trade and no unconditional form of it can satisfy OWNERSHIP 4d.**
The rung is a Google repair (Google lays one bucket above the declaration) that is a LibreOffice
cost (LO lays the declaration exactly). Withholding it moves Google towards the page and LO away
from it, document by document, and this run measured that trade twice at two widths of gate:
19 worse / 20 better, then 5 worse / 13 better. **Do not rebuild either form.** What would land is
a gate on the *page's* pitch being measured rather than estimated — `pitchTwHere` is the whole
uncertainty, and the three data points that falsify the flat law came from Google's export, not
from the writer.

**Do not expect the rung to close this row even if it lands.** At 4.21 the row is still above its
3.89 baseline, and it still fails `04_chars_missing`, `13_text_colours`, `18_displacement`,
`45_char_accuracy`, `59_shape_anchor` and `60_text_column_right_edge` in Google: the stamp is a
`wps:txbx` carrying `rot="420000"` (7 degrees, and `35_rotation` passes), and Google's export of
this document contains **no stamp text at all** on either build.

## The reversion, measured

Engine reverted to `52aee07e3fb0f26f`, `DocxWriter.java` back to HEAD, corpus rebuilt at HEAD
(244 in 4.1 min), `benchmarks/DOCX-HASHES.json` and `DOCX-CHANGED.json` restored,
`regress.py --check` **PASS**, debt **170** unchanged. Candidate source kept out of the tree at
`/scratch/work/DocxWriter-CANDIDATE.java` (pod-local, not committed - a reverted patch is not a
candidate).

## The bigger number this run measured, which is not about this row

Read from `benchmarks/gverify/*.json`, 244 verdicts:

| | |
|---|---:|
| documents failing **exactly one** check, and it is `18_displacement` | **47** |
| documents failing `18_displacement` at all | **157** |
| documents clean in Google today | 21 |
| **so 18_displacement alone is the whole of 21 -> 68** | |

**46 of those 47 are in `pending.py`'s own list**, so the pending queue does reach them — but as 46
separate document rows, each needing the same check fixed. `18_displacement` itself is
**SKIPPED** (`skip.py --status`: "reached 3 attempts without closing (skip.py limit)"; its
`ATTEMPTS.json` record holds 28 attempts, parked 06 Dec on "no progress in the last 12 attempts").

This is stated as a measurement for the next run, not as a change of order: Stage B's order is
`pending.py`'s order and this run did not deviate from it. But no other single check is worth
47 documents, and a run that closes 46 document rows one at a time without the class will spend
46 attempts to learn what one class attempt learns.

## Numbers this finding is written against

| | |
|---|---:|
| Google clean, all checks | 21 of 244 |
| LibreOffice clean, all checks | 70 of 244 |
| Google refused (page count) | 0 of 243 |
| LibreOffice refused (page count) | 0 of 244 |
| Pending | 183 |
| Debt frozen | 170 |
| Engine in the tree | `52aee07e3fb0f26f` |
| Row 1 after this attempt | 4 of 5, OPEN |
