# The single-line cell fill cannot be bounded by its own size — 35 better, 5 worse, and the target document is not a displacement failure at all

**08 Dec 2026 · fixer · document `price-list-2col-dense-right-aligned` (pending.py row 1) · attempt 4 of 5**

## The question

`price-list-2col-dense-right-aligned` was 2.69 share@5 on 15 Nov and 27.89 today. The commit that
moved it is `33863086` (27 Nov, "a single-line cell is written at its row's height, because Google
lays the cell"), which added this block to `DocxWriter`:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;      // move the glyph to the row's foot
}
```

The fill pays a row's shortfall by moving the glyph down to the row's foot, so the size of the
shortfall **is** the size of the move. The hypothesis: bound the fill by the threshold the instrument
itself uses — share5 counts text more than 5 px = 2.4 pt = **48 tw** from where the source put it — so
a fill larger than 48 tw is a visible move the page never asked for.

## The change

`DocxWriter.java`: `&& deficitTw <= FILL_MAX_TW` added to the guard, `FILL_MAX_TW = 48`.

## Measured — full corpus, not a sample

Built (`build-engine.sh`, 35 s), converted 244/244 (3.4 min), scored 243/243 (`score-slice.py` × 6,
`rank.py` published).

**Against HEAD (`regress.py --check`, which is what the gate judges):**

| | |
|---|---|
| documents better | **35** |
| documents worse | **5** |
| unchanged | 203 |

Against the 15 Nov baseline `rank.py` prints `OK: no regressions against baseline` — the patch pays
debt down, and still cannot land, because five documents move backwards against the last commit.

The five:

| document | share@5 |
|:--|--:|
| `marksheet-subject-left-marks-right` | 10.71 → 16.80 |
| `68_journal_wide_table_spanning` | 5.29 → 12.09 |
| `326_itr_computation` | 2.38 → 3.81 |
| `370_offer_letter` | 7.63 → 8.58 |
| `eq-matrix-05` | 25.80 → 25.94 |

The largest gains, for the record — this is the shape of a fix worth finding a separator for:

| document | share@5 |
|:--|--:|
| `price-list-2col-dense-right-aligned` | 27.89 → 6.67 |
| `75_merged_header_cell_three_columns` | 26.77 → 7.74 |
| `bus-timetable-station-left-times-right` | 11.40 → 0.27 |
| `price-list-right-aligned-amounts` | 12.37 → 2.72 |
| `73_marksheet_subject_marks_grade` | 7.95 → 0.41 |
| `79_inr_indian_digit_grouping_table` | 7.77 → 0.74 |
| `360_restaurant_menu` | 50.18 → 43.78 |

## REFUTED: no bound on the shortfall separates these documents

Read out of the emitted XML, pre-fill deficit per row (patched output gives `before` back; HEAD output
has it overwritten by the fill). `RAISE` = the document regresses when the fill is switched off.

| document | H | before | line | deficit tw | % of row | |
|:--|--:|--:|--:|--:|--:|:--|
| `326_itr_computation` | 280 | 215 | 11 | **54** | 19.3 % | RAISE |
| `79_inr_indian_digit_grouping_table` | 400 | 310 | 12 | **60** | 15.0 % | RAISE |
| `price-list-2col-dense-right-aligned` | 328 | 254 | 11 | **63** | 19.2 % | **must not** |
| `360_restaurant_menu` | 400 | 294 | 33 | **73** | 18.2 % | RAISE |
| `68_journal_wide_table_spanning` | 380 | 295 | 11 | **74** | 19.5 % | RAISE |
| `73_marksheet_subject_marks_grade` | 380 | 294 | 12 | **74** | 19.5 % | RAISE |
| `79_inr_indian_digit_grouping_table` | 400 | 310 | 12 | **78** | 19.5 % | RAISE |
| `370_offer_letter` | 610 | 314 | 213 | **83** | 13.6 % | RAISE |

The one document that must not be filled, 63 tw, sits **inside** a contiguous run of documents that
must be filled, 54 → 83 tw. Share-of-row does not separate them either: the must-not document reads
19.2 %, the must-fill set reads 13.6 %–19.5 %. Every absolute bound has the same failure on one side or
the other — 48 tw buys 35 documents and costs 5, 70 tw costs `326_itr_computation`, 80 tw costs
`370_offer_letter`. **The size of the shortfall carries no signal that distinguishes a row that needs
its height restored from a row that does not.** A previous attempt reached the same wall from the other
side ("the separating bound is 78–89 tw", `ATTEMPTS.json` → `360_restaurant_menu`).

So the next attempt must not tune this number. The discriminator has to be *where the page's own text
sits in the row* — `cellBaseY`/`cellPlaced` — and on this path that measurement is absent, which is
why the fallback and the fill both guess the foot.

## Google: the target document is not a displacement failure

`gverify.py` on the patched build, live Drive convert + export:
**`price-list-2col-dense-right-aligned` renders to 2 pages in Google where the source has 1** —
identical to HEAD's stored record (`status: page_count_refused`, pages 2, want 1,
engine 08755fe5a1d35dd9). Switching the fill off does not change the page count.

So the 27.89 → 6.67 the patch buys here is a **LibreOffice reading of a construct Google does not
score on this document**. Google refuses it on page count, and the fill is not what makes the second
page. The row is a `[page-count]` problem wearing a `[regression]` label: the share5 rise and the
Google failure have different causes, and fixing the first would have been scored as a win against
nothing the user sees.

## What is true now that was not true this morning

1. The fill's magnitude cannot be bounded. 35 documents improve and 5 regress, and the target sits in
   the middle of the regressors' range on both measures. Any future attempt on this construct must
   change the *discriminator*, not the threshold.
2. `price-list-2col-dense-right-aligned` fails Google on **page count (2 vs 1)**, not displacement.
   Its share5 regression is a proxy artefact; the next attempt on this row should work the page count.
3. Reverted. `regress.py --check` PASS on the reverted tree (244 documents, both formats).
