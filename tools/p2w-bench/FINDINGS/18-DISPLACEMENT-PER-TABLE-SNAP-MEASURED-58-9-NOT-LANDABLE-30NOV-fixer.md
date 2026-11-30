# The per-table snap, measured on the published instrument: 58 documents better, 9 worse, NOT landable

**30 Nov 2026 · fixer slot 22:57 → · engine `cb087222b584f145` (patched), `f4ce54f257d15f1c` (HEAD)**

This run took the exact step the 14:17 relay finding asked for: apply
`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`, convert the corpus, `score-slice.py` to a stamp, then
`regress.py --check`. The slot was long enough this time — a JDK was fetched from `api.adoptium.net`
(the pod ships no `java`), the engine was built, 214 documents were converted in 2.3 min, and all
213 were scored on the published instrument.

**The patch is measured and it is refused. The measurement also refutes the relay finding's blast
radius, and that is the more useful result.**

## 1. What was run

| step | result |
|---|---|
| `git apply PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` | clean, engine fingerprint `cb087222b584f145` |
| `tools/verify-engine.sh` | SUITE PASSED, 39 assertion tests |
| `corpus-convert.py --ensure -j 3` | 214/214 in 2.3 min |
| `score-slice.py` × 7 | 213/213 scored, 0 to go |
| `rank.py` | 213 rows published, worst `041122-Account_Opening_Form` 98.65 |
| `regress.py --stamp --only docx` | stamped |
| `regress.py --check` | **REFUSED — 9 REGRESSION(S)** |

## 2. The full before/after, 213 documents, one instrument

`rank.py` on the patched engine against the committed `RANKING.csv` at HEAD
(engine `f4ce54f257d15f1c`, same instrument, same corpus):

**58 better · 9 worse · 146 unchanged**

The nine worse — this is `regress.py --check`'s own list:

```
68_journal_wide_table_spanning            5.29 -> 12.09
marksheet-subject-left-marks-right        2.15 ->  8.69
purchase-order                           14.34 -> 16.80
itr-computation-with-slab-table          38.49 -> 40.51
76_devanagari_table                       6.25 ->  8.04
salary-slip-corporate                     2.45 ->  4.04
370_offer_letter                          7.63 ->  8.58
600_reviewed_invoice_with_annotations    61.86 -> 62.40
gst-invoice-3line-items                   1.12 ->  1.42
```

The largest gains, for the next run to keep in view:

```
price-list-2col-dense-right-aligned      27.89 ->  2.69
75_merged_header_cell_three_columns      26.77 ->  7.56
03_stamp_vertical_90deg                  34.38 -> 16.45
360_restaurant_menu                      50.18 -> 34.43
bus-timetable-station-left-times-right   11.40 ->  0.27
price-list-right-aligned-amounts         12.37 ->  1.89
73_marksheet_subject_marks_grade          7.95 ->  0.00
06_rect_paid_stamp_red_transparent        6.90 ->  0.00
36_embedded_subset_font                   4.91 ->  0.00
```

## 3. The narrowing did not narrow, and the blast radius was never 9

The 14:17 relay finding reported the per-table patch's blast radius as **9 of 214 documents, by
content hash, "0 worse"**. Two independent facts in this measurement contradict that:

1. **The nine regressions are the per-row attempt's set.** `SNAP-COSTS-8` (08:04) listed the per-row
   regressions as `68_journal_wide_table_spanning`, `marksheet-subject-left-marks-right`,
   `purchase-order`, `76_devanagari_table`, `itr-computation-with-slab-table`,
   `salary-slip-corporate`, `370_offer_letter`, `600_reviewed_invoice_with_annotations`. **Eight of
   those nine are the same eight here**, at the same magnitudes (`370` 7.63→8.58 both,
   `purchase-order` 14.34→16.80 both, `76_devanagari` 6.25→8.04 both). The per-table guard was
   supposed to exclude them *before a single row is touched*; it does not.

2. **58 documents moved, not 9.** The patch replaces `rowHeightTw -= ROW_RUNG_UNDER_TW` (the
   -10 twip rung) with the cumulative snap for *every* unruled, exact-row, single-pitch table of 8+
   rows whose pitch is 1-5 or 10-14 twips off the 15-twip grid. That is a large family of tables,
   not two. A hash-diff that finds only 9 documents changing is therefore either measuring a
   different tree or a different corpus.

**Why this matters more than the refusal.** A narrowing was accepted on the relay's "9 changed,
0 worse" and this run shows both numbers are wrong. The construct is still proved (16 and 22 are
42/42 in Google under the unguarded patch); what is not proved is that any narrowing tried so far
confines the change to the tables it helps.

## 4. What was NOT done, and why

* **Not committed.** `regress.py --check` refuses, rule 3 says no document gets worse, and there is
  no override. `app/`, `benchmarks/RANKING.csv` and `benchmarks/STATE.json` were reverted to HEAD;
  nothing unmeasured is left in the tree.
* **No Google measurement of the 9.** The `gverify` store is keyed on the engine, so a new engine
  makes all 206 non-exempt results stale, and the corpus folder in Drive
  (`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`) holds the HEAD-era `.docx`. Re-verifying even the nine
  changed documents needs a platform `upload` per file, and this slot spent its budget on the
  43-minute corpus stamp. The `.txt` half was unaffected and is byte-identical
  (`regress.py`: "txt : no document worse than baseline").

## 5. What the next run should do with this

The lever is real and large (58 better) and the cost is real (9 worse, 8 of them already known).
Two directions, both cheaper than another full narrowing:

1. **Ask whether the 9 are the snap or the instrument.** The patch changes only `w:trHeight`, yet
   `600_reviewed_invoice_with_annotations` moved 61.86 → 62.40 and `itr-computation-with-slab-table`
   38.49 → 40.51. Re-score those two a second time on the same engine; if a byte-identical `.docx`
   scores differently twice, the "regression" is prerender noise and the gate is charging the
   patch for it. That test is minutes, not a slot, and it decides whether rule 3 is protecting the
   corpus or blocking the largest lever in `18_displacement`.
2. **If it is the snap: gate on the table's own drift, not its pitch.** Snap a table only when its
   last row's residual under the cumulative snap is smaller than the drift the unsnapped table
   already carries — a per-table *outcome* test, computed before the rows are laid. Every table in
   the 9 regresses because the snap moves rows it cannot pay back; a table that can pay back is
   exactly the one whose residual returns to zero, which is what 16 and 22 do.

The patch is at `tools/p2w-bench/PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` and applies clean to
`f4ce54f257d15f1c`. It should not be re-applied and re-measured from scratch: this run's numbers are
the full 213-document measurement, and the two experiments above are the next questions.
