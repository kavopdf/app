# 17 Dec (relay run) — the even shave as the BODYGAP fallback clears `script-devanagari-heavy-08` in Google and costs nine documents on the LibreOffice leg. Refuted, reverted.

Stage A (`00_page_count`). Attempt 112 of the class. Engine reverted to HEAD `cc26032089ec6e51`.

## The page it was aimed at

`-Dp2w.debugGaps=1` on the tree engine, four single-sheet refusals:

| document | written | extra | budget | judged slack | shortfall to 1531 | gaps | cap |
|:--|--:|--:|--:|--:|--:|--:|--:|
| `330_cad_drawing_sheet` | 10373 | 766 | 11904 | 765 | 766 | 9 | 730 |
| `eq-matrix-05` | 8447 | 4560 | 16836 | 3829 | — | 57 | 1600 |
| `itr-computation-with-slab-table` | 17081 | 866 | 16836 | **-1111** | — | 10 | 920 |
| `script-devanagari-heavy-08` | 12791 | 2717 | 16836 | **1328** | **203** | 12 | 1536 |

`script-devanagari-heavy-08` is the only one of the four whose judged slack is inside the
`GOOGLE_UNDERCOUNT_TW` (1531) band with a shortfall the page's own gaps can pay under the
one-line cap. Its shortfall is 203 twips; 12 top-level gaps carry 8430 twips and the cap is 1536.

The BODYGAP arm (`DocxWriter.java:2825-2838`) computes exactly that 203 and calls
`shaveLastBodyGap`, which returns 0 — the page's last block is not a body line with a gap above it.

## The arm

One line, `DocxWriter.java:2829`:

```java
int gaveTw = shaveLastBodyGap(pg, wantTw);
if (gaveTw == 0) gaveTw = shaveEvenly(pg, wantTw);   // 17DEC
```

`shaveEvenly` already refuses unless the whole shortfall is payable at `EVEN_SHAVE_STEP_TW` (128)
a gap, and it moves every gap by the same small amount, so 203 twips lands as 17 twips (0.85 pt)
a gap rather than 203 on one line.

## Measured, both legs, this pod

**Corpus**: 28 of 244 `word/document.xml` changed (8 of those were already stale in the warm cache
and are not the arm's — the arm's real reach is 20 documents).

**Google** (`gpage.py`, release `p2w-arm2-17dec`, every changed document rendered under a unique
suffix, compared to `benchmarks/GOOGLE-PAGES.json` measured on the tree engine):

| | count |
|:--|--:|
| cleared | **1** — `script-devanagari-heavy-08` 2 → 1 pages |
| unchanged | 27 |
| worse | **0** |
| Google refused, corpus | **7 → 6** |

**LibreOffice** (`gverify.py --lo-stale` on the arm, then on a HEAD control rebuilt on this pod from
the same 28 sources — the control matters, because 9 of the 28 carried an older engine stamp):

| document | control | arm | new failures |
|:--|--:|--:|:--|
| `317_rti_response` | 42/42 | 40/42 | 18_displacement, 23_line_pitch |
| `370_offer_letter` | 47/47 | 45/47 | 18_displacement, 23_line_pitch |
| `373_leave_application_form` | 47/47 | 44/47 | 18_displacement, 23_line_pitch, 59_shape_anchor |
| `50_invoice_coloured_total_row` | 40/42 | 38/42 | 18_displacement, 25_invisible_text |
| `52_one_cm_margin_wide_body` | 42/42 | 39/42 | 18_displacement, 23_line_pitch, 59_shape_anchor |
| `checkbox-blank-05` | 42/42 | 39/42 | 18_displacement, 23_line_pitch, 59_shape_anchor |
| `73_marksheet_subject_marks_grade` | 42/42 | 41/42 | 18_displacement |
| `salary-slip-factory-wages` | 46/47 | 45/47 | 59_shape_anchor |
| `script-devanagari-heavy-08` | 45/47 | 43/47 | 18_displacement, 59_shape_anchor |

9 worse, 0 better — including the document the arm was written to fix.

## Why it failed, and why no scope rescues it

Every twip an even shave takes out of a top-level `w:before` is a twip LibreOffice lays the line at:
LO honours the gap that the engine's model treats as slack. 0.85 pt a gap still displaces lines and
moves anchored shapes. This is the same wall R72 and R83 hit from the other side (they cleared page
counts and were refused by the corpus check), and it is not a scoping problem: the document that
gains carries one table and `317_rti_response`, which pays, carries none, so no structural scope
separates them. A dose small enough for the LO leg to tolerate is smaller than the 203 twips the
page owes.

## State left behind

* engine at HEAD `cc26032089ec6e51`, `git diff` clean on `DocxWriter.java`
* corpus rebuilt 244/244 at HEAD (`corpus-convert.py --force`)
* LibreOffice store re-measured to **244 of 244 on the tree engine** (it was 208 of 244 when this
  run started; that is the measurement debt this run actually paid down)
* patch kept, not applied: `PATCHES/17DEC-EVEN-SHAVE-FALLBACK-CLEARS-ONE-GOOGLE-REFUSAL-COSTS-NINE-LO-REFUTED.patch`

## What the next run should take instead

The four single-sheet refusals are not one defect:

* `330_cad_drawing_sheet` and `eq-matrix-05` read a page that **fits** in the model (slack 765 and
  3829) and spill in Google — the model undercounts by more than 1500 twips, and no payment arm can
  be aimed at a debt the model does not see. The cause is the uncharged height, not the gaps.
* `itr-computation-with-slab-table` reads **-1111** judged slack: the rewrite landed the page over
  the sheet and the payment is a sign test (`:2784`, `autoSlackTw >= 0`), so it pays nothing.
* `script-devanagari-heavy-08` is the only one a payment arm can reach, and the payment is what the
  LO leg refuses.
