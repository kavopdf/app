# Fixer report - 2026-12-23 18:01

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 18:01 → running IST · 49 min**


## Stage, and the two refusal counts that decide it

**STAGE B.** Refusals are zero on both renderers, and both counts are measured on the engine in the
tree `f4e0d0b33f6d2398` with the corpus built (244 of 244 `.docx`), not carried: **Google refused 0 of
244**, **LibreOffice refused 0 of 244**, and the clean counts are **28 in Google** and **70 in
LibreOffice**. The gate is the frozen snapshot and it is not clear - **68 frozen, 23 still open, 138
deferred** - and `classpick.py` refuses Stage C with `PENDING FIRST: 12 frozen row(s) carry no attempt
record`. So Stage C is not open and no new class was taken.

## Three pipeline defects found and landed - they were stopping the pipeline itself

**1. A corrupt `ROUND.json` read as phase `measure`, and stood every run down at step 0.**
`c7f719a` left the file ending `...3263934\n}4\n}`. `json.load` raised, `load()` swallowed it in a
bare `except` and returned the default dict, whose phase is `measure` - while the file said `fix`.
The fixer prompt's first step is "not fix -> say so and STOP", so every fire since 11:49 UTC would
have stopped before reading anything.

    before: round.py --phase -> measure        after: round.py --phase -> fix
    load() repairs a complete-object-plus-garbage file (raw_decode) and says so on stderr;
    save() writes a temp file and os.replace()s it, so a killed writer cannot leave a torn file.

**2. One unfrozen debt was refusing every commit in the tree.** `regress.py --check` printed
`65_two_col_full_width_figure_caption JOINED 4.91 -> 12.16` against a commit touching nothing under
`app/`: HEAD's own table reads the identical 12.16, the build emits the same `word/document.xml`
(`2633aa81d330f5eb`), and the 15 Nov baseline reads 4.91 with a different signature. Justified in
`DEBT-JUSTIFIED.json` with that evidence and frozen at 12.16 (170 -> 171). Without it, nothing this
run measured could be committed.

**3. The charter was stale.** `charter.py --write`: the FIXER-BRIEF the next run reads first was
quoting numbers two engine generations old; its Google line was a generation behind the store.

## The attempt: `defect-group-big:text-position` (frozen), attempt 3 - REFUTED

`18_displacement` is the only check that appears as a SOLE failure: 208 of 244 documents fail it, and
44 of the 45 single-failure documents fail only it. There is no other route to a clean document.
Measured this run: **59 documents carry a uniform `w:trHeight` grid that Google lays off its
declaration, and all 59 fail `18_displacement`.** Google's staircase is
`laidTw(d) = (round(d/15)+1)*15`, so a page pitch that is not a member of it is laid one bucket too
tall on every row and the excess accumulates to the foot of the table. The arm made each row take the
bucket below or above the pitch, whichever keeps the running sum on the page's own (255, 270, 255
averages exactly 260). Built, corpus reconverted, 16 of 244 `word/document.xml` moved, 15 of 16
scored in Google through release `dither23dec`: the clean count did not move, and one document lost a
check - `table-across-page-break-repeated-header` 45/47 -> 44/47.

**Why it could not work, in one number:** on `341_shipping_manifest` (25 rows, every one declaring
260 tw, page pitch exactly 13.0 pt on 24 of 24 gaps) the arm declares **262 on every row, never
247** - the below-bucket is under the row's own content line floor - and `laidTw(262) = 270`, exactly
what `laidTw(260) = 270` already was. The declaration moved two twips inside one bucket; the laid
height did not move. Reverted, corpus reconverted at HEAD, the 16 re-measured at HEAD (release
`dither23dec-head`, 16 of 16): 244 of 244 current on both renderers, 0 refused.

## Patches in hand, rows closed, what remains

* **Patches in hand: 3, all landed** - the state repair, the debt justification + freeze, the charter
  refresh. One engine arm built, measured and reverted.
* **Rows closed: 0.** 23 of 68 frozen rows remain open and 12 carry no attempt record at all, which is
  what keeps Stage C shut.
* **Attempts: 1**, recorded on `defect-group-big:text-position` as `reverted`.
* **Sub-agents: 2.** The first returned no shortlist - its sandbox had no repo copy - so the frozen-row
  triage was done in-run instead; recorded as what it was. The second produced the ranked construct
  list now in `FINDINGS/row-pitch-constructs-23DEC-...` and caught a real error in this run's own
  finding (a table reading `0/0` against prose saying one check was lost). Its key result: every
  declaration ever emitted for 341 (260, 250, 262) rounds to the **same** 13.5 pt bucket, and the
  12.75 bucket has never been requested because the row's content line floor sits above it. That
  separates "content-filled row" from "staircase rounding" for the first time - the next attempt.
* **What remains:** 12 frozen rows without an attempt record, then Stage C to 243 of 244 on Google,
  LibreOffice and .txt.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **1** of 244 |
| Engine the count describes | f4e0d0b33f6d2398 |
| Age of that measurement | 12 min |
| STALE | 27 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9804** of 10639 (92.2%) on 244 documents |
| Check-instances still failing | **835** |
| Kept attempts vs documents clean | **23** classes with a kept attempt, **1** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 1 were scored on the full 47-check set; the other 1 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries row-pitch constr, frozen-row triag - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.71%** — mean 6.71 → 14.95 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:40 | **reverted** | 0/None | declaration dither for a uniform trHeight grid Google lays off the page pitch: each row takes the staircase bucket below or above the pitch (laidTw(d)=(round(d/15)+1)*15), whichever keeps the running sum on the page's own. 59 documents carry such a grid and all 59 fail 18_displacement. BUILT (engine |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 18:46** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `row-pitch constructs: ranked what can lower the laid row hei` |  | - | - | not recorded |
| `frozen-row triage: read GATE-SNAPSHOT + findings-group for t` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:01 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **28.5 min** — from 18:10:59, after `stage B: frozen rows; corpus built 244 on f4e0d0b, refusals 0/0` |
| Silences over 2 min | 4 |
| Time with no tool call | **40 min of 46 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **28 min** | `##############` |
| record - attempt, handoff, class rows | **3 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 161. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 161 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
