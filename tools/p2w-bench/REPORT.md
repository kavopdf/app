# Fixer report - 2026-12-29 01:56

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 01:56 → running IST · 38 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 411 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **49** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 01:56 vs TIMELINE.jsonl records the claim at 01:16, so the window was reset and the duration is short |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (33 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:27 | **reverted** | 4/None | attempt 52: SIZE-KEYED DejaVuSerif auto line box - autoLineEm(face,size) = 1.2002 only for DejaVuSerif at size >= 9.5 pt (below it Google's pixel rounding returns the 1.15 floor: 315_gazette_notification is 6.5 pt and was clean at 1.15), AUTO_LINE_EM 1.15 elsewhere. The face is the paragraph's large |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 01:56 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 87 |
| Longest silence | **6.3 min** — from 02:15:44, after `attempt 52: measuring 25 moved documents in Google` |
| Silences over 2 min | 4 |
| Time with no tool call | **17 min of 35 = 48%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#######` |
| build - compiling the engine | **7 min** | `#####` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `####` |
| record - attempt, handoff, class rows | **4 min** | `###` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `attempt 52: size-keyed DejaVuSerif auto box (>=9.5pt), building`
- `attempt 52: measuring 25 moved documents in Google`
- `18_displacement -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 130. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 130 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
