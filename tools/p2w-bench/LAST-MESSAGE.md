# P2W FIXER REPORT - 24 DEC 2026 · slot 00:01 → running IST · 20 min

## STAGE: B - the frozen rows

    Google refused (page count)     0
    LibreOffice refused             0 of 244
    frozen snapshot open            21 at claim -> 18 at release (3 rows closed at their 5/5 limit)

Stage A is clear on both renderers, so the gate is the frozen snapshot, not the live list.
`classpick.py` still answers PENDING FIRST (18 frozen rows open); Stage C is not open.

## THE NUMBERS, READ FROM THE TOOLS AT REPORT TIME

    Google clean (truthnow.py)      29 of 244  (engine f909929be1cbc03c, measured 45 min ago)
    Google clean (gverify --report) 28 verified, 0 carried from older engines, 0 refused
    LibreOffice clean               75 of 244, 0 refused
    .txt clean                      240 of 244 (4 failing)

Google is primary; LO is secondary and is quoted beside it, never alone.

## PATCHES IN HAND

1. **LANDED - ATTEMPTS.json**: three frozen regression rows closed at their kind's 5/5 limit
   (`regression:eq-display-02`, `regression:52_one_cm_margin_wide_body`,
   `regression:35_four_typefaces_one_page`). All three carried 5 of 5 attempts; the skip rule
   closes a row at its limit. History kept in ATTEMPTS.json; the rows are revisited in the last
   stage of the last cycle. Snapshot 21 -> 18 open. Commit `fad27bdaf`.
2. **NOT LANDED - the 415 exact-hairline probe** (frozen row `defect-group-big:gate`, attempt 3 of
   10). Hand-edited `415_inline_images.docx`, no engine change, no verdict written
   (`gone.py --no-collect`). Probe A (`w:line=240 lineRule=auto`, before 311/147): Google gap
   31.99 -> **20.00 pt** (source 19.99) but med_dy 27.23, LO 28.43. Probe B (A + `w:pgMar w:top`
   5230 -> 5004 tw = the source's first text top 250.18): Google med_dy **0.39**,
   `verify_google.compare` with its own .docx **42/42 failed []** (HEAD 41/42, 18_displacement
   only), LO 3.02 -> **1.52**. The falsifier did not fire: Google lays the declared auto pitch and
   charges the `exact` hairline as a 1.149 em box. Commit `74149b6cf`.

## ROWS CLOSED

    regression:eq-display-02                  5/5 -> SKIPPED, row closed
    regression:52_one_cm_margin_wide_body     5/5 -> SKIPPED, row closed
    regression:35_four_typefaces_one_page     5/5 -> SKIPPED, row closed
    frozen snapshot                           21 open at claim -> 18 at release

## ATTEMPTS

    defect-group-big:gate   attempt 3 of 10   one-document probe, both renderers, not landed

## WHAT REMAINS

- 18 frozen Stage-B rows open: 12 `defect-group-big:*`, 6 `defect-group:*`.
  Nearest the limit: `defect-group-big:text-position` 8/10, `defect-group-big:ledger` 7/10.
- The class fix the probe names, for the next run: the flow-line emitter `w:line=240
  lineRule=auto` with `w:before = pitch - 1.149 em`, plus the ink ascent at the first-line sites
  (`DocxWriter.java:6195`, `:6246`, `:6803`, `:7215`, `:7292`; `ASCENT=0.92` at `:236`) so
  `w:pgMar w:top` is the ink top, not the baseline. General: 44 of 44 documents whose first
  paragraph is a hairline `exact` fail `18_displacement`; median first-line dy 11.10 pt.
  Then `corpus-convert.py --ensure`, `regress.py --check`, `gverify.py --plan 0 --restamp-changed`.
- Stage C (new document fixing, 243 of 244 on Google, LO and .txt) stays closed until the
  snapshot is clear.

## SUBAGENTS - TWO DEPLOYED

1. **Top-margin source** (`24DEC-AGENT-TOPMARGIN-415.md`): `w:pgMar w:top` is never computed - it
   is `0` at `DocxWriter.java:4994` and then `foldTopGapIntoMargin` (`:3821`, `:3550`) adds the
   first paragraph's `w:before`, which the first-line branch set to `b.y - LINE_BASE*linePt`
   (`:7215`, LINE_BASE 0.8) - the baseline, not the ink top. 44/44 hairline-exact documents fail
   18_displacement; median first-line dy 11.10 pt. Smallest generalising change named.
2. **Table and txt-structure rows** (`24DEC-AGENT-TABLE-TXT-READ.md`): `defect-group-big:table`
   has one untried arm (spacer `w:line -> 1` gated on no anchored drawing on the page; ungated it
   measured 2 worse / 5 better / 1 newly clean, 0 page-count changes); `defect-group:txt-structure`
   attempt 3 landed in the code but ATTEMPTS.json records it reverted, and .txt stands at 240/244
   (4 failing: Prakashan, eq-inline-01, legal-pleading-us-02, script-telugu-03). t15-t18 are not
   in the 12 scored .txt checks.

## RUN LENGTH

Claimed 00:01 IST (18:31 UTC), report written about 01:45 IST - roughly 70 minutes.
(`runclock.py` reads 20 min because the 00:07 heartbeat refreshed the claim stamp - the known
run-window understatement.)

## Progress

| Check-instances passing | **9663** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **793** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       28 clean of 212 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 211 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 4 row(s) on an older engine, queued for re-measure (240 current: 240 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (42 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **240** re-measured on this engine - **3** of the 243 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 3 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **1** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 23:41** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 00:01 → running · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **13.4 min** — from 00:07:31, after `Stage B: reading frozen rows, choosing the attempt` |
| Silences over 2 min | 1 |
| Time with no tool call | **13 min of 20 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
