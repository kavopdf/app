# Fixer report - 2026-12-04 00:59

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 00:59 → 01:35 IST · 36 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:30 | **lead** | 0/None | Measured in Google on 65: the anchored wps:txbx text is invisible to Google Docs. Hoisting it into plain runs recovers all 627 lost chars (1305->1937) and clears 04/45/18, abstains 59. Crude placement |

## Why nothing moved, in this run's own words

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
> `FINDINGS/patches/carrier-merge-key-v2-04DEC.patch` — but I measured what it buys before landing it.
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
> that by reading the rendered character count instead of the exit code. And the run's `RUN.json` attempt
> counter reads 2 against 1 recorded attempt in `ATTEMPTS.json`; the extra one is inherited from the
> `install-gate.sh` run that preceded my claim at 00:59, and I left the bookkeeping as the tools wrote it
> rather than editing a counter to make a self-check agree.
>
> One bookkeeping note the report's own self-check raises, because it understates this run: the printed
> duration is short. The claim went in at 00:59 and `ROUND.json` was still pointing at it through the
> `pending.py`, `measure_gate.py` and agent work, but a tool re-wrote `fixer_started` at 20:00 UTC and
> reset the window, so the clock the report reads says 31 minutes when the wall time from claim to report
> was longer. The attempt counter carries the same artefact - 2 against 1 recorded attempt - for the same
> reason. I did not edit either number to make them agree with each other; the disagreement is the honest
> record of a window that moved.

## The txt

| | |
|:--|:--|
| Measured | **5.9 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `carrA-02` | where is the corpus cache key and does the 03 Dec pa | 01:30 | - | not recorded |
| `04_cB-01` | what does Google charge for a sub-floor exact line b | 01:30 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 00:59 → 01:35 · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 52 |
| Longest silence | **22.5 min** — from 01:01:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **6 min** | `####` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `gates before the carrier-merge landing`
- `testing behindDoc flip on 65 in Google`
- `attempt 2b: corrected hoist probe on 65`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
