# P2W Fixer - Run Report

**25 Dec 2026 · slot 00:55 → 01:39 IST · 43 min**

## Stage, and the two refusal counts that decide it

**STAGE B.** Both refusal counts read **0**: `gverify.py --report` prints `refused (page count),
both gates: google 0 of 244, libreoffice 0 of 244`. So no [page-count] row is the work, and the
work is the frozen snapshot: `snapshot.py` prints `68 frozen, 18 still open, 138 deferred (added
since)`. `classpick.py` refuses with `PENDING FIRST: 18 frozen row(s) still open`.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (primary)** | **28** of 244 |
| Documents clean in LibreOffice (secondary) | **74** of 244 |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| `gverify --report` headline | 244 verified \| 28 pass every check offered \| 216 fail at least one \| 0 refused |
| rows still owed by the gate snapshot | **18** of 68 |

## What landed this run

**1. The slot could not be claimed at all - fixed, `de7e51f7f`.**

`round.py --claim-fixer` answered `the claim never reached origin` four times over 15 minutes on a
free slot. Cause, measured: `api.adoptium.net` answered the JDK download with an HTML page
("Adoptium API temporarily offline"), `curl` exited 0, the 832-byte page was written as
`jdk.tar.gz`, and `build-engine.sh`'s `tar xzf` died with `Error is not recoverable`. `regress.py
--check` then printed `corpus : could not be built (1)`, the pre-push hook refused the push, and
the claim is a commit that is pushed. A fresh pod has no `javac`, so one upstream URL stopped the
whole pipeline.

`jdk-fetch.sh` now tries three sources (adoptium, the Oracle JDK 17 archive, the Temurin GitHub
release - all three probed HTTP 206 on this pod) and accepts a download only when `tar tzf` can
read it; `build-engine.sh`'s duplicate inline download is gone and it calls `jdk-fetch.sh`.
Measured after, with the JDK removed: the script prints the adoptium HTML, falls through to
Oracle, installs 17.0.12, exit 0; `build-engine.sh` exit 0; `regress.py --check` PASS; the claim
succeeded at 01:10.

**2. The push gate could not certify the corpus - fixed by measuring, `5f4fcf2ad`.**

Before: `gverify --report` read `234 verified | 20 pass every check offered`, `google 234 of 244`
current, `10 record(s) in the store are on an older engine and are queued for re-measure`, and
`regress.py --check` printed `CANNOT CERTIFY - ... 8 document(s) that were CLEAN are not measured
on this engine (google 8)`. A new refusal could have hidden in those 8.

`gverify --plan 0` named exactly those 10 documents. Published them as release
`p2w-stale10-25dec` and measured them with `gcheck.py --tag p2w-stale10-25dec --suffix
stale10-25dec --stems-from stale10.txt --jobs 4` -> `measured 10 of 10 (0 not measured, 0
refused-or-failed)`.

After: `244 verified | 28 pass every check offered | 216 fail at least one | 0 refused`, google
**244 of 244** current, libreoffice 244 of 244, refusals 0 of 244 on both, and `regress.py
--check` prints **PASS** instead of CANNOT CERTIFY. No engine change; the tree is still
`f909929be1cbc03c`; Google clean 28 -> 28, LO clean 74 -> 74, no document worse.

**3. A finding, `e6ee73929`** - `FINDINGS/25DEC-THREE-FROZEN-ROWS-HAVE-TWO-LEDGER-KEYS-AND-THE-GATE-READS-HALF-THE-WORK-25DEC-fixer.md`.
`defect-group-big:header-footer` and `defect-group-big:stamp` each have their attempts split
across two ledger keys (1 + 1 = 2 attempts, the gate reads 1), and `defect-group-big:margin` has
no `defect-group-big:` key at all - its one attempt sits under `defect-group:margin`, whose kind
gives a limit of 6 where the frozen id's kind gives 10. `snapshot.status()["rekeyed"]` already
prints the three pairs. Not fixed in this run.

**4. The release guard refused a run that changed no engine source - fixed, `9334d2832`.**

`round.py --release-fixer` printed `refused: the engine changed this run (e6ee73929 -> 7e51a9136)
and no attempt was kept`. Measured: `fixer_engine_at_claim` held `e6ee73929`, a FINDINGS-only
commit with no engine file in it, while the real engine commit is `7e51a9136` and `git diff
e6ee73929 HEAD -- app/src/main/java/com/kavopdf/app/engine/` is **empty**. Cause: a path-scoped
`git log -1 -- <path>` returns the tip in a **shallow** clone, and `step.py:refresh_clone()`
fetches `--depth 1`. The note already in that ROUND.json field said "step.py now unshallows before
asking" - `grep -n unshallow tools/p2w-bench/*.py` found nothing. Third recorded occurrence.
`round.py` gains `_engine_hash()` (unshallow, then the path log, else `unknown`) used at its three
sites; `step.py:engine_hash()` unshallows too; the guard no longer treats `unknown` as evidence;
the recorded hash is corrected to the measured `7e51a9136`. After: the guard passes and the
release stops at the frozen-snapshot gate instead, which is the true state.

## Attempts and rows closed

**Attempts recorded: 3. Rows closed: 0. The snapshot still owes 18.**

| frozen row | attempts before -> after | limit | outcome |
|---|---|---:|---|
| `defect-group-big:gate` | 3 -> **4** | 10 | lead - the JDK fetch fix above |
| `defect-group-big:measurement` | 1 -> **2** | 10 | lead - the 10-document re-measure above |
| `defect-group-big:gate` | 4 -> **5** | 10 | lead - the release-guard engine hash above |

All three are pipeline fixes, so all three are recorded as `lead`, not `kept`: no document became clean,
and `attempt.py` refuses `kept` with `moved=0`.

**Patches in hand: 3. Landed: 3** (`de7e51f7f`, `5f4fcf2ad`, `9334d2832`). No engine source was touched this run, so
no engine attempt was spent.

## What remains

- The gate still owes **18 frozen rows**; their attempt budgets stand at 1-8 of 10 (big groups)
  and 1-3 of 6 (`defect-group`). 123 attempts of budget remain across them.
- `18_displacement` is the single failing check on **44** of the 216 failing documents on Google (a direct scan of `benchmarks/gverify/*.json`: 44 documents have a one-element `failed` list and all 44 are `18_displacement`; `report.py`'s own "1 check from clean" row prints 40)
  (28 clean -> 72 if it cleared) and on 52 for LibreOffice; 216 documents fail at least one check.
- The three split-ledger rows above.

## Sub-agents: 2, and what each found

1. **Stage B gate audit** - cross-checked `snapshot.status()` against `GATE-SNAPSHOT.json`,
   `pending.py` and `ATTEMPTS.json`. Found the three split/re-keyed ledger rows reported above;
   confirmed no frozen row is skipped and none is past its limit; reported that the 44 one-check
   Google documents all fail `18_displacement` and 64 LibreOffice documents fail exactly one check
   (52 of them `18_displacement`).
2. **Is `18_displacement` measuring the right thing** - read `verify_google.py`. Verdict: a real
   defect, not a units or reference-point error (`ds = g.roy - r.roy`, `_tol(size) = clamp(0.35 *
   size, 1.5, 4.5)`), with a fringe: 7 of the 44 have |med_dy| under 3 pt and 3 fail on a 2-run
   matched population, so the tail clause fires on very few runs. Prior cause already on file:
   `FINDINGS/23DEC-18-DISPLACEMENT-MECHANISM-CENSUS-...md` - "the face-box lever closes 4, not 44".

## Measurement currency

`gverify.py --report`: google 244 of 244 current against the engine in the tree
(`f909929be1cbc03c`), of which 212 carry the engine stamp itself; libreoffice 244 of 244.
`selfcheck.py --save` exit **0** - no tool that was working is broken by this run's commits.

## Not done

No frozen row was closed and no document became clean. The two changes this run did land are
what stopped the pipeline from being able to claim a slot and from certifying the corpus.

---

# The tool-generated tables (report.py, run in this slot)

**25 Dec 2026 · slot 00:55 → 01:39 IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 19 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeB-01, defeC-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 212 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  236 clean of 240 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (43 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:gate` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:16 | **lead** | 0/0 | ATTEMPT 4/10 (25 Dec 01:2x IST) - THE SLOT COULD NOT BE CLAIMED. Measured 24 Dec 19:25 UTC: api.adoptium.net served an HTML 'Adoptium API temporarily offline' page; curl exited 0; build-engine.sh's tar xzf died 'Error is not recoverable'; regress.py --check printed 'corpus : could not be built (1)'; |
| 01:21 | **lead** | 0/0 | ATTEMPT 2/10 (25 Dec 01:3x IST) - THE GATE COULD NOT CERTIFY BECAUSE 10 GOOGLE RECORDS WERE ON AN OLDER ENGINE. Measured before: gverify --report '234 verified / 20 pass every check offered / 214 fail at least one / 0 refused', 'current against the engine in the tree: google 234 of 244', '10 record( |
| 01:37 | **lead** | 0/0 | ATTEMPT 5/10 (25 Dec 02:3x IST) - THE RELEASE GUARD REFUSED A RUN THAT CHANGED NO ENGINE SOURCE. Measured: ROUND.json fixer_engine_at_claim held e6ee73929 (a FINDINGS-only commit); the real engine commit is 7e51a9136 and 'git diff e6ee73929 HEAD -- app/src/main/java/com/kavopdf/app/engine/' is EMPTY |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 01:31** |
| Scored | **240** of 244 |
| Clean - every applicable check passes | **236** (98.3%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeB-01` | is the frozen snapshot count right and are any of th | 01:33 | - | - |
| `defeC-01` | is the 18_displacement check measuring the right qua | 01:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:55 → 01:39 · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 87 |
| Longest silence | **10.4 min** — from 00:58:25, after `corpus-slice: 40 of 228 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **23 min of 41 = 56%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **18 min** | `###########` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `######` |
| record - attempt, handoff, class rows | **2 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 158. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
