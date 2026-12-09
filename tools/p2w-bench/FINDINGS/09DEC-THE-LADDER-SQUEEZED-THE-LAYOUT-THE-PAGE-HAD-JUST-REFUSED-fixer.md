# The ladder squeezed the layout the page had just refused

**09 Dec 2026 · fixer run 22:53 · attempt 1 of 5 on `page-count:01_stamp_rotated_15deg_upright`**

Hard rule 0 put this run on a `[page-count]` row and nothing else. `gverify.py --report` on the
engine in the tree (`0ef903d28c9bf6dd`): **121 refused**, 244 verified, 10 clean. The class was
censused first (read-only agent, 88 s): 108 of the 121 are Δ=1 with exactly one surplus sheet
carrying exactly one drawing; 90 of those carry 12–174 chars. So the overflow is one to three lines,
13–50 pt, not 200 — and any carrier/drawing lever is capped at 2 documents. That census is
`/scratch/input/refusal-census-121.md`; a second agent's lever ranking is
`/scratch/input/pagecount-levers.md`.

## The defect, in the code

`pageBody` is written twice on a refused page: once in measuring mode, then again by the auto-page
pass with the Google-safe construct. The second write is the one that answers Google. Then:

```java
if (writtenTw > pageBudgetTw) {              // the rewrite is over the paper
    String bestXml = pg.toString();          // the rewrite - correct seed
    float f = budget / needTw;               // needTw is the PRE-rewrite flow
    ... pageBody(...); if (w < bestWritten) { bestXml = ...; }   // shortest page wins
```

`needTw` is the height of the flow **before** the rewrite. The rewrite is always taller in the
writer's model (that is what the construct does), so `f = budget/needTw` is ≥ 1, the first attempt
re-writes the **original** layout, and because that layout is shorter it wins the shortest-page rule
and **replaces** the rewrite. The shave then measures the replaced page and sees nothing to pay.

Measured on `353_admit_card` (`-Dp2w.debugFlow=1`):

```
AUTOPAGE exact=15841 google=19438 extra=3597 budget=16836 auto=16840
```

The rewrite lands at **16 840 against a 16 836 budget — four twips** — and the document emitted
15 841, the refused layout. The four twips is the whole of that document's defect, and the shave
could have paid it: its trigger is `budget - fitReserve` = 16 740, and the rewrite at 16 840 is
100 tw past that.

## The change, and what it measured

Two edits in `DocxWriter.java`:

1. **The ladder squeezes the construct the page chose.** `f` is taken from `bestWritten` (the
   rewrite) instead of `needTw`, and each attempt is written with `ctx.autoPage` set, so every
   candidate is a squeezed **rewrite** and none of them can silently reinstate the refused layout.
2. **The reserve is 300 tw on a rewritten page, 96 elsewhere.** 96 was the proxy's first value and
   was never measured against Google. 300 is what the file's own comment already recorded from
   LibreOffice on `bank-statement-5-pages`.

Both are scoped by `keepAuto = autoRewrote && writtenTw - pageBudgetTw <= 300` — a rewrite within a
reserve of the paper. A rewrite far over budget is a page that does not fit in the Google-safe
construct at all; there the squeeze of the original is what the page needs and keeping the rewrite
would only move a page refused either way.

### Measured in Google, real Drive round-trip (`probe-docx.sh`)

| document | before | after |
|:--|:--|:--|
| `353_admit_card` | 2 pages, **REFUSED** | **1 page, 41/47, `01_page_count` PASS** |
| `01_stamp_rotated_15deg_upright` (this row) | 2 pages, 34/42 | **2 pages, 34/42 — unchanged** |
| `340_bill_of_lading` | 2 pages refused | 2 pages — its rewrite is 1084 tw over, outside the scope |

Written heights, same engine, before → after: `353` 15 841 → 16 536 (shave pays 301);
`340` 16 221 → 16 221 (scope excludes it); `350_question_paper`, `36_embedded_subset_font`,
`07_stamp_over_table` unchanged.

### Refuted on the way, with numbers

* **The ladder change alone** (reserve still 96): `353` emits 16 740, still **2 pages**. Keeping the
  rewrite is necessary and not sufficient — Google needs the 300 tw of slack.
* **The reserve raised on every page**: `regress.py --check` REFUSED. `041122-Account_Opening_Form`
  1272 → 1273 and `Account_Opening_Form_Fillable_filled` 1305 → 1307 on the google-safe `w:before`
  census. Correct refusal: those pages were never rewritten, so Google lays them 1:1 and 96 is right.
* **The ladder change unconditional**: same two documents, same refusal. Hence the `<= 300` scope.
* **This row is not the stamp family's lever.** `01_stamp_rotated_15deg_upright` is untouched by a
  change that moves line drift, which is what the brief already said: the stamp's overflow is an
  image and a table row, not accumulated pitch.

## Why it is not on main

`regress.py --check` on the narrowed change:

```
docx: no document got worse, and no new one joined the debt
debt ratchet: no document joined or deepened the debt
google-safe : no construct Google ignores has spread
REFUSED. This commit would land a regression or an unmeasured engine.
```

The refusal is the **engine stamp only** — the LibreOffice table has not been re-scored for this
engine, and `--stamp` refuses to write a stamp over a table older than the last engine change. The
full-corpus re-score is `score-slice.py` (≈43 min) + `rank.py`, which does not fit in this slot. The
patch is committed on `fixer/page-count-ladder-keeps-rewrite-0912` so the next run re-measures it
instead of re-deriving it.

## What the next attempt on this row is

1. **Land this patch properly**: re-score the corpus on this engine, `--stamp`, then commit. It is
   worth one document in Google (`353`) and it removes a real bug — a page's own Google-safe rewrite
   being discarded by the pass that was supposed to finish it.
2. **Widen the scope past 300 tw, measured**: `340` (1084 tw over) and `350` (2796 tw over) are the
   next candidates, but the 041122 pair sets the ceiling. Sweep the threshold on `340` alone and
   watch the google-safe census for those two.
3. **The stamp family needs its own lever.** 10 of the 121 are stamps, all `want 1 got 2`, 50–83
   chars and exactly one drawing. Line drift does not reach them.
