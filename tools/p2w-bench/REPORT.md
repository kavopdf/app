# Fixer report - 2026-12-04 00:59

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 00:59 → running IST · 31 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 2 deployed vs no FINDINGS filename carries carrA-02, 04_cB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| Working on | `04_chars_missing` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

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

### The run before this one said

> The row-rung change was not refused for lack of time or for a failed build. It was measured,
> it worked in LibreOffice, and it was refused because the renderer the user actually opens says
> the opposite.
>
> `ROW_RUNG_UNDER_TW = 10 -> 0` moves row pitch from 18.400 to 17.900 pt — exactly -0.500 pt per
> row, a value I did not have to infer, it fell out of the y-clustered measurement on four
> documents. On the 21 documents that fail `18_displacement` alone, LibreOffice's check 18 goes
> 9 -> 15 passing and six documents reach 47/47. On the 40 Google-clean documents nothing regressed.
> That is the shape of a kept change.
>
> The six documents it "fixes" are stamped with this tree's engine in `benchmarks/gverify/`, so
> their Google displacement is measured, not predicted: med_dy -0.4, -2.7, -1.6, -0.6, +0.7, -1.2 pt.
> Five are already negative. `dy = render - source`, so Google's row pitch is already slightly too
> short; shortening every row by another 0.5 pt per preceding row pushes all five further from zero.
> The largest current Google error among the six is 2.7 pt. Six preceding table rows is 3.0 pt.
> Every one of these documents has far more than six table rows. The patch buys six LibreOffice
> passes with six Google regressions.
>
> Then I stopped treating it as one bad patch and asked whether the approach had any target at all.
> Of the 122 engine-matched documents that fail check 18 in Google, 43 have med_dy above +2.0
> (too tall), 33 below -2.0 (too short), and 46 sit within +-2.0 pt where the pitch is already
> right and the defect is somewhere else entirely. The sign is split 43 against 33. No single
> global change to row pitch can serve both halves — it trades one for the other. LibreOffice looked
> like a win because LibreOffice is short on nearly every document, so shortening rows helps almost
> everywhere in the proxy and splits the truth. That is the proxy hiding what the phone shows, and
> it is the whole reason non-negotiable 1 exists.
>
> There was a second, independent reason to refuse the blanket change: it is not monotone even in
> LibreOffice. `table-inside-two-column-page` gets worse, worst 87.5 -> 90.5 pt.
>
> So the honest outcome is `lead`, 0 moved, nothing committed to `app/`. What the run bought is the
> closure of a route that looked like the corpus's largest lever and is not one, plus the numbers
> that say where check 18 actually lives: 46 documents whose pitch is already correct and 43 whose
> Google displacement is positive, of which the only single-check document is the one the patch
> made worse. The next run starts from shape (b) — `bus-timetable` at +3.20 pt on 165 of 177 runs
> and `price-list` at +4.40 pt, both with pitch already exact and both positive in Google and
> LibreOffice alike. Sign agreement between the two renderers is the precondition the row-pitch
> route never met.
>
> Two agents ran, and the second one found the thing this run could not: the defect is not the row
> pitch at all. `DocxWriter.java:7010-7013` computes the cell's placement correctly from the page's
> own baseline and then overwrites it — a "deficit raise" whose guard fires on a row's real bottom
> padding and puts the text at the row foot. Guarding it with `!cellPlaced` takes bus-timetable from
> +3.160 to +0.010 pt and price-list from +3.170 to -0.010, and both go 41/42 -> 42/42 in
> LibreOffice, with `w:trHeight` byte-identical so the Google amplification that killed the first
> patch cannot apply.
>
> That is not committed, and the reason is the honest one: two of 211 documents were converted, so
> `regress.py --check` was never run and the change is not landable. It is a lead with a measured
> mechanism and an unmeasured corpus — which is exactly what a lead is for. The next run's first
> move is the full-corpus regression on this one-line guard, not another theory.

Accounts share 16% of their significant words - a different account (the cut is 50%).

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
| Slot window | 00:59 → running · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 38 |
| Longest silence | **22.5 min** — from 01:01:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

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
