# P2W fixer - 15 Dec 2026, slot 06:02 -> running IST · 96 min

**Stage A. One document cleared on BOTH gates this run: `newspaper-2col-fullwidth-headline` is now 1 page
in Google and 1 in LibreOffice, where it was the only document in the corpus refused by both.**

## The stage and the two refusal counts

| | Google | LibreOffice |
|---|---:|---:|
| refused (page count), last measured engine | **14 of 244** | **6 of 244** |
| after this run's landed fix, measured directly | **13** | **5** |
| pass every check offered | **13** | **68** |

`gverify.py --report` on the engine now in the tree prints `0 of 244 measured on the engine in the tree`
- the store is one engine behind, because this run's fix moved the fingerprint. So the two columns above
are the last measured engine's numbers, and the 13/5 are this run's own direct measurements of the one
document that changed. **Re-measuring the corpus is the next run's first job, not a new class.**

## What landed, and what was refused

| | |
|---|---|
| **LANDED** `f09111520` | a placed picture's band is no longer charged twice inside a column cell. `newspaper-2col-fullwidth-headline`: row 11667 -> 8379 tw, **LibreOffice 2 -> 1 page, Google 2 -> 1 page**, 1 body changed of 244, `regress.py --check` PASS, `google-safe` PASS |
| **REFUSED** the floored-line unit arm | narrowed to 6 documents, built, converted 244, measured on both legs: **LibreOffice 6 -> 3 refusals, Google 14 -> 20.** Six new Google refusals. Refused on the Google leg, engine reverted |
| two audits committed | the 6 LibreOffice refusals with the construct and file:line for each; the 15 Google refusals with the engine's judged height against Google's measured last-ink y in twips |
| one pipeline fix landed | `round.py --heartbeat` committed the whole index, so a run's staged work landed under a beacon message past the gate; it now names its pathspec |

**Why the floored-line arm cannot be tuned.** Measured on the pod at 11 pt: `w:line="13" auto` gives
LibreOffice 7.50 pt (a fixed half-line clamp) and Google 0.65 pt; `w:line="13" exact` gives LibreOffice
0.65 pt and Google 12.98 pt. There is no third value, so every variant of that arm breaks one renderer.
The next arm on that class is reader-side fragment merge, named in the brief.

## Rows closed, attempts, and on which rows

| | |
|---|---|
| rows closed | **2** - `page-count:newspaper-2col-fullwidth-headline` and `page-count-lo:newspaper-2col-fullwidth-headline`, both cleared by measurement |
| attempts recorded | **5**: the two newspaper rows (landed), and `page-count-lo:78_mixed_english_devanagari_line` (3/3), `page-count-lo:legal-indian-court-03` (2/3), `page-count-lo:script-tamil-01` (2/3) - all three from the one refused arm |
| what those attempts measured | 2 arms, both renderers, full-corpus body diffs, 27 Google uploads with a docx sha256 per document |

## What remains

| | |
|---|---|
| Google refused | **13** documents |
| LibreOffice refused | **5** documents |
| pending rows | **232** |
| stage | **A**, until both refusal counts read 0 |
| the guard on the landed fix | `PICBAND_MIN_FRAC = 0.75` is fitted to three measured documents (band/gap 0.819, 0.630, 0.582), not proven - the brief says so, and says to move it on evidence |

## The txt

| | |
|:--|:--|
| Measured | **6.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 1h 36m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 212 |
| Longest silence | **22.6 min** — from 06:02:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **60 min of 95 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `###` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **21 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **56 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `heartbeat from a run that does not hold fixer: classify stage: lo-stale check + matrix table`
- `classifier released`
