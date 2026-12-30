# P2W Fixer - Run Report

**30 Dec 2026 · slot 12:02 → running IST · 55 min**

**Stage C is open, and this slot started unable to claim the slot at all.**

Refusals (page count), both renderers: **Google 0 of 244, LibreOffice 0 of 244**. The Stage B
snapshot is CLEAR (68 frozen, 0 still open). Google clean **39 of 244**, LibreOffice clean
**76 of 244**, .txt **243 of 244**.

## What landed (2 commits, both Stage D - the pipeline, not a document)

1. **The docx table measured again on the tree's engine** (`3467606a8`). At the start of this slot
   `regress.py --check` refused EVERY commit on main: `ENGINE-STAMP.json` said docx
   `6766bc0114fdab3b` while the tree hashes `5ff76e96bfc1f1db`, so the claim itself could not reach
   origin (`round.py --claim-fixer`: "the claim never reached origin"). I claimed with
   `P2W_SKIP_PUSH_GATE=1` and said why in the commit. Then: corpus-convert (warm, 244 on
   `5ff76e96`), `measure-parallel.py -j 3` three passes = **243 of 243 measured**, `benchmarks/gate.py`
   published RANKING.csv + STATE.json ("OK: no regressions against baseline"), `regress.py --stamp
   --only docx`. Measured: **1 of 244 share5 moved - 392_statistical_console_output 1.68 -> 1.57
   (better)**; `regress.py --check` PASS, `measure_gate.py` READY.
2. **The hole that caused it** (`ad4d59fad`). a08bc71f1 edited PdfToWord.java and stamped docx
   WITHOUT re-measuring: `regress.py:_newer_than_engine` compares commit times, and an engine file
   edited but not yet committed does not move that time (table commit == engine commit -> "newer").
   Now it returns False when any of the format's engine sources is modified/staged/untracked;
   STATE.json's completed measurement of this tree is the only evidence for a dirty engine.
   Measured: clean tree True/True, PdfToWord.java touched -> False/False, restored -> True.

## The attempt (Stage C)

`47_margins` attempt 4, **reverted**: released the `!ctx.inColumn` lead-tab guard (tab pos made
cell-relative) - built, whole corpus converted 244/244, `corpus-changed.py --list` **0 of 244 docxml
moved**. Two further probes, same shape: dropping `p.align == 0` -> 0 of 244; dropping the `i == 0`
floor -> 0 of 244. All three guards exclude no document; the only unprobed one is `tickStopTw < 0`
(needs the tick stop and the lead tab merged into one `w:tabs`). Engine reverted to `5ff76e96`, corpus
re-converted on it, finding written (`FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md`).

## Rows closed / attempts

Stage B rows closed: 0 (snapshot was already CLEAR). Attempts: 1 (47_margins, reverted, measured).
No document became clean this run - the value of the slot was that the gate went from refusing
every commit on main to PASS, so the next run can land Stage C work at all.

## Subagents (2)

* A - audit of stale docx-stamp claims: `measure_gate.py` READY, `regress.py --check` PASS; found
  `ROUND.json.fixer_doing` stale, and that `progress.py`, `gate_decompose.py`, `cronreport.py` compute
  .docx counts from RANKING.csv with no engine-stamp check.
* B - Stage C candidates from HYPOTHESES.md + recent FINDINGS: `18_displacement` insideH three-term
  arm (26 solo documents) and `47_margins` guard widening (18 docs), plus the measured dead ends.

Run length: **~55 min** (claimed 06:32 UTC / 12:02 IST).

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **39** |
| **Clean - every check offered, derived by truthnow.py** | **39** of 244 |
| Engine the count describes | 5ff76e96bfc1f1db |
| Age of that measurement | 441 min |
| Clean across **all** engines | **39** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **51** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9912** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **727** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **39** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **39** of those 39 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries StagA-01, 18_dB-05 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (68 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.69%** — mean 6.71 → 14.68 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **39** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:48 | **reverted** | None/None | attempt 4: released the !ctx.inColumn lead-tab guard and made the tab pos cell-relative (r.x - cellLeftPt) for in-column runs - built, whole corpus converted (244/244), corpus-changed --list 0 of 244 docxml moved: no in-column flow paragraph meets the lead-tab shape, so that guard excludes none of t |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> No document became clean this run, and the reason is named: the two landed changes are Stage D
> (pipeline), not document work. Stage C is open (Google refused 0, LibreOffice refused 0 of 244,
> snapshot CLEAR, .txt 243 of 244) but the class that holds 51 documents one check from clean is
> `18_displacement`, and its construct space is exhausted after 67 attempts: the 30 Dec census
> (FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md) shows 48 of the 51
> violate the single-run clause with 100-566 pt outlier runs, and the only construct ever to clear a
> solo-18 document (the linebox arm) costs 29 LibreOffice checks.
>
> What this run did instead - two Stage D fixes, both measured and committed:
>
> 1. **The LibreOffice store never recorded `docxml`** - 0 of 244 LO records carried it, so
> `_record_current` could only compare the engine string and every engine change made the whole LO
> store stale (after the 47_margins attempt-3 landing: google 244/244 current, libreoffice 0/244).
> `collect_lo` wrote its row through `verify_google.py --json` and never stamped the bytes; the
> Google half does. Patched `gverify.py` collect_lo to stamp `docxml` over the .docx actually
> converted (commit 84b9b21e3). Verified on 06_rect_paid_stamp_red_transparent.
> 2. **Re-measured the LibreOffice half of all 244 documents on the tree engine 5ff76e96bfc1f1db**
> (`gverify.py --lo-stale`): 244 of 244 current, was 0 of 244. LO clean 76 measured on THIS engine
> + 0 carried (was 0 measured + 76 carried), 0 refused. Old vs new LO verdicts: 0 worse, 0 better.
> `regress.py --check` went from **CANNOT CERTIFY** (76 clean documents unmeasured on this engine)
> to **PASS** (commit 1a7dce016).
>
> Also: the report's own self-check flagged the charter line (`FIXER-BRIEF.md` said 242 clean of 244
> in txt, the store says 243) - fixed with `charter.py --write`; and the two sub-agent findings were
> renamed so their filenames carry the agent ids.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 12:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `StagA-01` | audit of stale docx-stamp claims after the catch-up: | 12:56 | - | - |
| `18_dB-05` | read HYPOTHESES.md + recent FINDINGS for Stage C can | 12:56 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 12:02 → running · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 47 |
| Longest silence | **20.5 min** — from 12:09:55, after `re-measuring the docx table on the tree engine (5ff76e96) - the stamp ` |
| Silences over 2 min | 5 |
| Time with no tool call | **47 min of 54 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **47 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 113 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
