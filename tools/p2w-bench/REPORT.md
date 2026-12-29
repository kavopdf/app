# Fixer report - 2026-12-29 14:58

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 14:58 → 16:22 IST · 1h 24m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **36** |
| **Clean - every check offered, derived by truthnow.py** | **36** of 244 |
| Engine the count describes | 3fd8de454c1d069e |
| Age of that measurement | 14 min |
| Clean across **all** engines | **36** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9880** of 10639 (92.9%) on 244 documents |
| Check-instances still failing | **759** |
| Kept attempts vs documents clean | **52** classes with a kept attempt, **36** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **36** of those 36 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       33 clean of 244 scored in Google;  242 clean of 244 in txt vs the stores say: ['today       36 clean of 244 scored in Google;  242 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (47 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.48%** — mean 6.71 → 14.67 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **36** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:11 | **kept** | None/None | 29 Dec attempt 60: THE ARIAL AUTO-BOX ARM SCOPED TO A ONE-SHEET ANCHOR-FREE DOCUMENT (attempt 56's construct, docSourcePages==1 added to the boxExactDocOk scope). Engine 3fd8de454c1d069e; 3 of 244 word/document.xml moved (410, 413, 414). GOOGLE: 410 40/42->42/42, 413 41/42->42/42, 414 41/42->42/42 - |

## Why nothing moved, in this run's own words

> A document DID move this run: Google clean 33 -> 36 of 244.
>
> Attempt 60 took attempt 56's Arial auto-box construct unchanged and changed only its SCOPE.
> Attempts 56-59 built the construct and were reverted on the LibreOffice pixel ratchet; read
> together they prove the lift that clears Google (Google is ~2.5 pt low at HEAD) IS the lift
> that costs LibreOffice (LO puts the first baseline of a 240-auto box at 0.936 em, Google at
> 0.905 em), so no w:spacing attribute separates the two readers. What was wrong was the scope:
> gated on boxExactDocOk alone the arm reached 7 anchor-free documents, and four of them (412,
> 416, 417, 602) pay LibreOffice pixels for no Google gain at all. Scoped to docSourcePages == 1
> - the one-sheet scope widgetAuto() already uses - the blast radius is 3 of 244 word/document.xml
> (410, 413, 414) and all three become 42/42 CLEAN in Google. LO share@5 rose on two of them
> (413 0.38->0.78, 414 0.00->0.06; 410 0.00->0.00), justified in DEBT-JUSTIFIED.json and frozen
> because Google gained on the same document (OWNERSHIP 4t).
>
> What the run could not fix, and wrote down instead: regress.py's "a LibreOffice regression is
> ALLOWED when Google improved on the same document" branch is DEAD for any document whose
> word/document.xml moved - google_failed_committed() puts the row in HEAD_STALE (line 1018) and
> the loop at 1618 pops it out of g_before, so the allowance test at 1758 refuses it before the
> comparison at 1760 is reached. Two sub-agents confirmed it from the code and from history: the
> branch has never fired since HEAD_STALE landed (20 Dec), and OWNERSHIP 4t (23 Dec) cites line
> numbers that are not the branch's. That is a real defect in the gate and it is the next run's
> Stage D work, not something to patch in the same commit as an engine change.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 14:27** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | does regress.py ALLOW a LibreOffice share@5 rise whe | 16:20 | - | - |
| `18_dB-01` | is the gate's LO-regression-allowed-when-Google-impr | 16:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:58 → 16:22 · 1h 24m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 192 |
| Longest silence | **11.7 min** — from 15:59:47, after `score-slice: scoring, 158 s in` |
| Silences over 2 min | 6 |
| Time with no tool call | **32 min of 84 = 38%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `###` |
| build - compiling the engine | **7 min** | `##` |
| fix - diagnose and change the engine | **11 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `###########` |
| other - not attributed to a tool | **6 min** | `##` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 219 to go`
- `score-slice: slice 1 starting, 187 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 120 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 120 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
