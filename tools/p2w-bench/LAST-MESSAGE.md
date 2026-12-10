slot 03:22 → running IST · 32 min **Stage A — refusals zero on both renderers, nothing else ran. One engine change landed: Google refuses 21 where it refused 22, and `07_stamp_over_table` renders 1 page instead of 2.**

Phase read `fix`, the slot was free, both refusal counts were above zero, so the only row kind taken was `[page-count]`.

## Progress

| | |
|:--|:--|
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **222** of the 223 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 222 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Not scored - page count did not match | **21** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 40 clear — 40 class(es) still have an OPEN document |


## Timing

| | |
|:--|:--|
| Slot window | 03:22 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 140 |
| Longest silence | **10.5 min** — from 03:43:40, after `p2w.py: scoring Account_Opening_Form_Fillabl (4 in this pass)` |
| Silences over 2 min | 4 |
| Time with no tool call | **23 min of 32 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `gverify: stage classify - LO stale check then matrix table`
- `00_page_count -> kept`


## The txt

| | |
|:--|:--|
| Measured | **26 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## The two refusal counts that decide the stage

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| refused on page count | **21 of 244** | **8 of 244** |
| pass every check offered | **13 of 244** | **64** pairs |

`gverify.py --report` prints `1 verified | 0 pass every check | 1 fail | 0 refused` because it counts
only records on the engine in the tree, and this run re-measured one document on the new engine
(`689aeca8027c0078`) while the other 243 records still carry `077d6e8750ab51e4`. The 21 and the 13 above are the whole store read through `gvrecord.scored()`. A mixed store is the honest state after
an engine change; the `:20 gverify` cron re-stamps it in about four runs.

## The patch in hand, and why it works

`07_stamp_over_table` renders 2 pages for a 1-page source. Its last row is 6318 tw of
`hRule="exact"` holding a foot line whose own `w:before` is 6078 — the same gap written twice, both
measured from the row's top. Google lays every row above it taller than the model charges, so that
row starts at 597 pt instead of the page's 492.9, and 597 + 315.9 = 913 pt of an 842 pt sheet:
`cantSplit` forbids splitting it and the renderer answers with a second sheet. `shaveLastGap` found
14 tw of the 1701 the page needed, because the last `w:before` on the page is a `0` in that same row.

`shaveFootRow()` gives the growth up from the row's height **and** from the gap inside it, so the
row's bottom moves up by the growth while the foot line keeps its place at the row's own foot. A
second line carrying the same gap is one baseline written twice and is collapsed; two different gaps
are left alone; a partial payment is refused.

Measured through Drive, one round trip per row, on the tree engine:

| variant | Google pages | checks |
|:--|:--|:--|
| as built | 2 | refused |
| gap moved, row left at 6318 | **2** | 31/42 |
| gap zeroed, row left at 6318 | **2** | 31/42 |
| **row → 4617, gap 6078 → 4377** | **1** | **35/42** |

The foot line lands at 789.8 pt against the source's 798.8.

## Rows closed, attempts, what did not close

One row closed: `00_page_count` attempt 16, kept, 1 document moved — Google 2 pages → 1, refused →
35/42. Four attempts on it in total: three byte variants refuted before the engine change, then the
engine change.

Two more measured and **not** closed: `363_warranty_card` is still 2 pages (36/42 — its row is 8076 tw
with a 7505-tw gap, and the growth is short of the 104 pt drift), and eight further refused documents
(300, 301, 320, 330, 341, 344, 360, 52) re-measured through Drive are still 2 pages. Their store
records were reverted rather than landing `verify_google`'s scored form where the collector writes
`page_count_refused` — that would have moved the refused count without fixing a page.

Only 3 of the 22 refused documents carry this construct at all. The other 19 need a different arm.

## Full corpus, both legs

244 reconverted in 1.4 min, 243 of 243 measured, `regress.py --stamp` then `regress.py --check`
**PASS** — no document got worse in either format, 158 frozen documents unmoved, 4 debt movements all
justified in the commit. The txt gate fails on 3 documents and it is **pre-existing**: the txt table
is stamped `d4a98ed8996f9fa1` while the tree is `689aeca8027c0078`, and those three documents' `.txt`
is byte-identical with this patch and with it stashed.

## What remains

Stage A: 21 Google refusals, 8 LibreOffice refusals. The next `[page-count]` run takes
`363_warranty_card` — same shape, bigger numbers — and the open question is whether `cellGrowTw` is
the right *amount*, since the drift on `07_stamp_over_table` measured 2080 tw against a `cellGrowTw`
of 1701. Pending list: 196 rows, 34 of them blocked on a Google measurement.
