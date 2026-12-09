# P2W Fixer — 09 Dec 2026 · slot 22:53 → running IST

**Refusals are the only work, and one of them is now proven fixable — but not landed.** Google clean **10** of 244, **refused 121**.

## The one line that matters

| | before | after |
|---|---:|---:|
| Documents clean in Google | 10 | **10** (landed 0) |
| Refused (`gverify.py --report`, corpus 244) | 121 | **121** (landed 0) |
| `353_admit_card`, measured in Google | 2 pages, REFUSED | **1 page, 41/47, `01_page_count` PASS** |

The patch that produces that last row is measured and committed to `fixer/page-count-ladder-keeps-rewrite-0912`. It is **not on main**: `regress.py --check` passes the docx leg and the google-safe leg and refuses only on the engine stamp, because the LibreOffice table has not been re-scored for this engine in the slot. Per FIXER-BRIEF that is a patch pushed to a branch, not a lost one.

## Patches in hand, and which landed

| patch | measured | landed |
|:--|:--|:--|
| Ladder squeezes the construct the page chose (`f` from `bestWritten`, attempts written with `ctx.autoPage`) + reserve 300 on a rewritten page within a reserve of the paper | Google: `353_admit_card` 2 pages REFUSED → 1 page 41/47 | **no** — branch `fixer/page-count-ladder-keeps-rewrite-0912` |

Three versions were built and measured; two were refused by the gate and narrowed away.

## Rows

| | |
|---|---:|
| Rows closed | **0** |
| Attempts recorded | **1** — `page-count:01_stamp_rotated_15deg_upright`, `reverted` |
| Rows skipped | **0** |
| Rows remaining in the queue | **216** (39 closeable by a patch, 152 blocked on a Google measurement, 26 no verdict) |
| Documents moved in Google | **1** (`353_admit_card`), 0 in the committed table |

## The defect, in one paragraph

`pageBody` is written twice on a refused page — once in measuring mode, then again by the auto-page pass with the Google-safe construct. If the rewrite is over the paper, the squeeze ladder then computes `f = budget / needTw` where `needTw` is the **pre-rewrite** flow. The rewrite is always taller in the writer's model, so `f ≥ 1`, the first attempt re-writes the **original** layout, and because that layout is shorter it wins the shortest-page rule and **replaces** the rewrite. The shave then measures the replaced page and sees nothing to pay. On `353_admit_card` the rewrite lands at **16 840 tw against a 16 836 budget — four twips** — and the document emitted the 15 841 layout Google refuses.

## Attempts, and what each proved wrong

1. **Ladder keeps the rewrite, reserve left at 96** — `353` emits 16 740 and is **still 2 pages in Google**. Proved: keeping the rewrite is necessary and not sufficient; Google needs the 300 tw of slack the code's own comment already recorded.
2. **Reserve 300 on every page** — `regress.py --check` REFUSED: `041122-Account_Opening_Form` 1272 → 1273 and `Account_Opening_Form_Fillable_filled` 1305 → 1307 on the google-safe `w:before` census. Proved: pages that were never rewritten are laid 1:1 by Google and must keep 96.
3. **Ladder change unconditional** — the same two documents, the same refusal. Proved: the scope must be on the rewrite's overrun, not on the fact of rewriting.
4. **The narrowed change** — docx leg PASS, google-safe clean, `353` 1 page 41/47. The row itself (`01_stamp_rotated_15deg_upright`) is **unchanged at 2 pages, 34/42**: the stamp family's overflow is an image and a table row, not line drift.

## Why the class is 121

A read-only census of every refused record on this engine: **108 of those 121** are Δ=1 with exactly one surplus sheet carrying exactly one drawing, and 90 of those carry 12–174 chars — one to three lines, 13–50 pt. 113 are Δ=1. The 13 that are not (led by `041122-Account_Opening_Form`, +8 sheets, 16 708 chars) are three different defects wearing the same status.

## Measurement in the code, before and after

```
353_admit_card   AUTOPAGE exact=15841 google=19438 extra=3597 budget=16836 auto=16840
                 before: emits 15841 (the rewrite discarded for being 4 tw over the paper)
                 after : SHAVE over=301 left=0 writtenTw=16536  -> 1 page in Google
340_bill_of_lading  unchanged at 16221 (rewrite is 1084 tw over, outside the scope)
350 / 36 / 07       unchanged
```

## Structure count

244 measured, **28 fail** (`STRUCTURE-LAST.json`): `t15_page_width` 21, `t16_columns` 7, `t18_structure` 2.

## Per-document share5 against RANKING-BASELINE.csv

**Not measured this run.** `RANKING.csv` was not re-scored on this engine — the corpus was reconverted (244 of 244, stamp `b636a5bde9b607be`) but `score-slice.py` was not run, so the only share5 diff available is against a table measured on `0ef903d28c9bf6dd`. Quoting it would be quoting the previous engine. The docx leg that did run says: **no document worse, no document joined or deepened the debt, 65 frozen**.

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Clean counts

| | |
|---|---:|
| `.docx` clean — **Google's number** (`gverify.py --report`) | **10** of 244, **refused 121** |
| `.txt` clean | **233** of 244 |
| Became clean this run | `.docx` **0**, `.txt` **0** — one document is proven clean in Google, the patch is not landed |

## Subagents

Two, both read-only, both in the first ten minutes, neither touched the tree: a census of all 121 refusals (`01_sA-01`, 88 s) and a ranked lever list with the refuted arms (`01_sB-01`, 358 s).

## Timing

| | |
|:--|:--|
| Slot window | 22:53 → running · 42 min |
| Tool beats | 104 |
| Longest silence | **16.3 min** — from 23:02:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **34 min of 42 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `#` |

## Next run

1. **Land this patch**: re-score the corpus on this engine, `--stamp`, commit. Worth one document in Google and it removes a real bug — a page's own Google-safe rewrite being discarded by the pass meant to finish it.
2. **Widen the 300 tw scope, measured**: `340` (1084 over) and `350` (2796 over) are the next candidates; the 041122 pair sets the ceiling.
3. **The stamp family needs its own lever** — 10 of the 121, all `want 1 got 2`, 50–83 chars, exactly one drawing. Line drift does not reach them.

**Run time: 52 minutes.** Slot released at the end.
