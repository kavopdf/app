# P2W Fixer - Run Report

**04 Dec 2026 · slot 23:59 → running IST · 22 min**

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
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| Committed | **8** files in 1 commit(s) from `edff170` — ...ement-row-rung-REJECTED-BY-GOOGLE-2359-fixer.md, HANDOFF.json, HANDOFF.md, RUN-HISTORY.json, RUN-LOG.md, RUN.json, TIMELINE.jsonl, TRACE.md |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:21 | **lead** | 0/None | ROW_RUNG_UNDER_TW 10->0 fixes 6 docs in LibreOffice but the committed Google store shows all six already at med_dy -2.7..+0.7; -0.5pt/row makes Google worse. Rejected on non-negotiable 3. Findings wri |

## Why nothing moved, in this run's own words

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

## The txt

| | |
|:--|:--|
| Measured | **4.7 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

**One deployed, synchronous** (it returned inside this turn, so it cost 19 min of the slot rather
than running beside it — the wrong choice for a 90-minute run and the reason this run made one
attempt, not four).

- **Displacement root cause.** Task: find and prove why `18_displacement` fires, and produce a
  measured fix. It instrumented a writable copy of the engine, reproduced the committed
  LibreOffice records exactly on three documents, and returned `ROW_RUNG_UNDER_TW = 10 -> 0` with
  an engine-level A/B on 21 documents and a 40-document regression set. Its own caveat was the
  decisive one: it could not reach Google, and it warned the patch would not transfer because
  `w:trHeight` is inert in Google and amplified ~1.5x. Its files are in `work-agent-displacement/`.
- What it did not do, and this run did: check its conclusion against the committed Google store.
  The patch is refused on that check, not on its reasoning.

## Timing

| | |
|:--|:--|
| Slot window | 23:59 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **20.3 min** — from 23:59:40, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `####################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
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

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
