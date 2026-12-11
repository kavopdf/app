# Fixer report - 2026-12-11 22:55

```
# P2W Fixer - Run Report

**11 Dec 2026 · slot 22:55 → running IST · 27 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **5** |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **21** documents - one class fix finishes each outright |
| 2 checks from clean | 18 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **4620** of 5048 (91.5%) on 117 documents |
| Check-instances still failing | **428** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **5** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 5 were scored on the full 47-check set; the other 5 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 22:55 vs TIMELINE.jsonl records the claim at 21:17, so the window was reset and the duration is short |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **5** of the **117** re-measured on this engine - **104** of the 221 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 104 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **23** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> **Stage A.** Google refused 7 and LibreOffice refused 7, so nothing else runs and this relay took no
> class, measured no document and made no attempt.
>
> **The :50 run holds the slot and is alive.** It claimed at 17:25:31Z and beat at 17:37:17Z
> ("corpus-slice: 16 of 16 converted"); at 23:14 IST that beat was 11 minutes old, inside the
> 45-minute window. So this run released nothing, claimed nothing, and stood down from the documents.
>
> **What it fixed instead.** Its own mandated first command,
> `round.py --heartbeat --doing "relay: cloned, checking the slot"`, printed "fixer claim refreshed"
> from a sandbox holding no claim at all. Then `install-gate.sh`'s conversion stamped 244 beats on a
> baseline slot that had been dead 122 minutes (`baseline_started` 17:37:57Z, `baseline_last_beat`
> 15:47:12Z). Both come from one rule - "a claim in ROUND.json is a claim this sandbox holds" - and the
> documented `git checkout -- tools/p2w-bench/` makes that true for a run that has never claimed. A
> beacon from a run that holds nothing certifies a slot nobody is working; the next relay reads it and
> stands down too, and nothing errors while the corpus does not move.
>
> Landed as `edf42c374`: `round.owned_slot()` answers from the sandbox-local marker `claim()` already
> writes, which a fresh clone cannot inherit; `round.py --heartbeat` resolves the slot through it and
> writes the timeline alone when it holds none; `corpus-slice._beat_slot()` returns the owned slot or
> `unclaimed` instead of "the newest claim in the file". `test_heartbeat_owns_slot.py` has 7 cases, and
> 6 of them fail on the code as it stood, reproducing the measured signature verbatim.
>
> Measured before and after on the live tree: the same `--heartbeat` call left `fixer_last_beat` at
> 1797010637.17 and `baseline_last_beat` at 1797004032.42 unchanged and wrote one timeline line.
> Before the patch it rewrote both. `regress.py --check` PASS - no engine, corpus or measurement file
> was touched, so there is no attempt row and no class is affected.

## The two renderers, side by side

Google is primary, LibreOffice secondary. Read from `gverify.py --report` and `gverify.py --matrix`.

| | Google | LibreOffice |
|---|---:|---:|
| Records measured on the engine in the tree (`fd52b320`) | 124 of 244 | 244 of 244 |
| Refused - the renderer drew a different page count | 7 | 7 |
| Pass every check offered | 5 (124 verified) | 66 (221 pairs) |
| Fail at least one check | 112 | 155 |
| Queued for re-measure on this engine | 120 (104 ok, 16 refused) | 0 |

The pair table, over the same 221 documents on both sides: LibreOffice 66 pass every check, Google
13. Google is stricter on 20 of the 21 checks it names, and the gap is `18_displacement` (195
against 119) and `23_line_pitch` (102 against 14).

The Google refusal count is a floor, not a fact: 120 of its records are still on an older engine and
16 of those are refused, so re-measuring them can only raise it. The 7 is what the tool prints for
the 124 it has measured on this engine.

## What landed

One patch, committed and pushed: `edf42c374`.

* `round.owned_slot()` - the slot this sandbox holds a claim on, answered from the sandbox-local
  marker `claim()` already writes, which a fresh clone cannot inherit.
* `round.py --heartbeat` resolves the slot through it: no `--slot` beats the slot this sandbox holds,
  an explicit `--slot` beats it only if it is held, and holding none writes the timeline and no state.
* `corpus-slice._beat_slot()` returns the owned slot or `unclaimed`, instead of "the newest claim in
  the file".
* `test_heartbeat_owns_slot.py` - 7 cases against a throwaway clone; 6 of the 7 fail on the code as it
  stood, and all 7 pass on the patch. `test_claim_remote.py` still passes all six of its cases.

`regress.py --check`: PASS - nothing got worse in both formats, and the table matches this engine.

## What remains

Stage A first: 7 Google refusals and 7 LO refusals. Then the 233 pending rows, in `pending.py`'s own
order. Then new document fixing until 243 of 244 pass every check on Google, and then on LibreOffice.

## The txt

| | |
|:--|:--|
| Measured | **3 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 22:55 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 233 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
