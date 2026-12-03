# Fixer report - 2026-12-04 02:17

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 02:17 → running IST · 15 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 6.9 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_deng-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:32 | **lead** | 0/None | four arms measured in Google on table-with-no-header-row: 350+before-10tw reproduces the 3 Dec arm B exactly (n_out 188, worst 137.6) so a 10-tw box change is inert; box +-5pt gives n_out 92/100 vs co |

## Why nothing moved, in this run's own words

> I took `18_displacement`, the largest addressable group in the corpus by the tool's own leverage table
> (51.8 clean documents), and I took it as the 3 Dec finding left it: the acceptance test was `n_out` 28 on
> `table-with-no-header-row`, and the instruction was to move `w:trHeight` and `w:before` together.
>
> Four arms, each the shipped .docx with one attribute changed, each scored in Google through
> `probe-docx.sh` in 18 seconds. Arm A — 350 on the ten tall rows *and* their box pulled up by the 10 tw the
> declaration lost — came back `n_out` 188, `worst` 137.6, which is the 3 Dec run's arm B to the decimal
> (188, 137.62). That is the answer to the instruction: a 10-tw box change is inert; the declaration alone
> decides the row. Arms B and C moved the same box by ±5 pt with the declaration untouched and both were
> worse than control on `n_out` (92 and 100 against 28), while moving the median offset *towards* zero
> (+0.7 → −0.8). A uniform box change that reduces the median while tripling the out-of-tolerance count is
> not a block offset being corrected, it is a drift being made worse.
>
> So I closed two families rather than opening a third: the declaration set cannot reach the page's own
> 18.40 pt (the three measured spans give laid heights of 17.48 / 18.23 / 18.98, and 355, 360 and 365 render
> byte-identically), and a constant-per-row box value cannot null a drift that is proportional to the row
> index.
>
> Nothing landed because nothing moved a document, and I did not have the slot left to build the construct
> the numbers point at — a per-row ramp that tracks the running laid height against the page's own cumulative
> row edges. That is written into the finding with the arithmetic, and it is a different construct from every
> arm measured so far, which is the only thing worth handing over.
>
> Two things I did not do that the pending item asked for, and why. The carrier-merge patch: the previous run
> measured it as buying nothing (65 went 35/42 → 35/42) and costing a full 244-document reconversion, so
> landing it would spend a slot to move no document; it stays a patch in FINDINGS with its measurement. The
> sub-floor 0.069 em re-test: answered by measurement before this slot — `hairlinePt()` already writes the
> floor and the residual is 0.04 pt at 10 pt, under every tolerance. Both are closed as measured, not as
> done.

### The run before this one said

> Nothing was kept because the only change that recovers the text is also a change that has not been
> placed yet, and I would rather hand over a proven mechanism than a patch that costs two checks.
>
> The run took the pending item first. The carry-over said: land the carrier-merge patch, then re-test the
> sub-floor 0.069 em box charge on a body paragraph. I did both, and both came back negative, measured in
> Google rather than in the proxy.
>
> The carrier merge is already wired into the build. `convert_one()` and `convert_shard()` in
> `corpus-convert.py` both merge before they write a key. What was still open was the cache key, which
> could not see the post-processor move, so `adopt_legacy()` could certify a document the merge had never
> touched. That is a real defect and the patch for it is correct — it is saved at
> `FINDINGS/carrA-02-carrier-merge-key-v2-04DEC.patch` — but I measured what it buys before landing it.
> `65_two_col_full_width_figure_caption` is the one document in the corpus where 24 carriers can still
> fold. Folding them took it from 25 carriers to 1 and its Google verdict from 35/42 to 35/42, with the
> identical failure set. A guard that moves no document is not progress on the goal, and landing it makes
> every key and the corpus stamp stale by design — a full 244-document reconversion to buy nothing. So it
> is a patch, not a commit.
>
> The sub-floor question was answered by an agent before I got to it: Google charges a body paragraph's
> sub-floor exact line box at 0.069 em, the same floor as a table cell, measured across a 9.5 to 18 pt
> sweep on `57_centred_title_page_left_body_pages`. `DocxWriter.hairlinePt()` already writes
> `min(0.069*size, 0.6485)`, so the engine's own floor is right; the residual is 0.04 pt per line at 10 pt,
> which is under every tolerance. Nothing to change there.
>
> Then the run turned to what the census had put in front of it and nobody had followed: `04_chars_missing`
> sits on nearly every open document. I asked which construct separates the documents that fail it from
> the documents that do not, and got a clean split from the committed store joined to the `.docx` — 45 of
> 45 scored documents carrying a `<wps:txbx>` text box fail it and none is clean, while 60 of 190 without
> one are clean. That is 100 % of the population and 25 % of every open document.
>
> I then tested that in Google on `65_two_col_full_width_figure_caption`, which loses 627 of its 1932
> source characters, and checked each variant against the source PDF rather than against the file I had
> just edited. Three hypotheses died: the carrier merge (identical 35/42), `behindDoc="1"` — which is the
> engine's own stated cause at `DocxWriter.java:412` — flipped to `0` on all 74 anchors (identical 35/42,
> identical 1305 rendered characters), and `<wp:anchor>` rewritten to `<wp:inline>` (still 1305
> characters, and it added a page). The fourth worked: replacing each drawing-bearing run with the text of
> its box gave 1937 rendered characters against the source's 1932, and `04_chars_missing`,
> `45_char_accuracy` and `18_displacement` all cleared while `59_shape_anchor` stopped judging.
> A fifth variant closed the last route that would have kept the layout: an `mc:AlternateContent` with a
> VML `<v:textbox>` fallback around the same content came back 35/42 with the same 1305 characters, so
> Google takes the DrawingML choice and throws the text away. Every way of keeping the shape is now
> refuted; only moving the text out of the shape recovers it.
>
> It still scores 33/42 against 35/42, because I dumped the text into the flow at the carrier's position
> and the lines landed on top of each other — `26_text_overlap` 7, `28_clipped_at_edge` 6, `47_margins`,
> `32_stroke_lines`. That is a placement failure, not a mechanism failure, and the mechanism is what the
> next run needs. The fix is to place the box's text as an ordinary paragraph carrying the box's own
> `w:before` and `w:line`, which is the trade the engine already makes in exactly one band: `inFootBand()`
> keeps the foot as text instead of an anchor because "in the bottom tenth the gap is spent as space".
> This finding asks for that band one wider, at `anchorShape()`.
>
> Two things I could not close. My first two hoist probes were invalid — one captured escaped markup, one
> left the replacement nested inside the original `<w:r>` and Google dropped the run — and I only found
> that by reading the rendered character count instead of the exit code. A run that trusts a variant's exit
> code here measures its own edit, not Google.
>
> The run's own bookkeeping moved under it twice. `attempt.py` re-wrote the window start to 01:30 and the
> force-release wrote an end at 01:32, so the first version of this report described a 2-minute run that
> had deployed nobody. I put the window back to the claim `TIMELINE.jsonl` records at 00:59:26 and recorded
> the two agents against it, because TIMELINE is append-only and the claim event is the second source the
> report's own self-check points at. The duration and the agent table above are that corrected record, not
> a number typed in to look better. The `google-safe` leg of the commit gate did not run — it reports "no
> .docx output directory" — which for a findings-only commit is moot, but it is a gate leg that has been
> silent for this class of commit and the next run should not read its PASS as covering it.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_deng-01` | the exact engine site that emits a text box as an an | 02:32 | - | not recorded |
| `18_dcensus-02` | how many documents become CLEAN if the text-box cons | 02:32 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 02:17 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **8.8 min** — from 02:17:47, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **3 min** | `####` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `probe: arm350b on table-with-no-header-row in Google`
- `gate: regress.py --check before committing findings`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

Take the per-row ramp, not another constant: track the running laid height against rowEdge[r]-rowEdge[0] and charge each row's box the difference. Acceptance test: beat n_out 28 on table-with-no-header-row with probe-docx.sh (18 s an arm) before any corpus pass. FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md has the arithmetic.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
