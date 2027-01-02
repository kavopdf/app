# P2W Fixer - Run Report

**02 Jan 2027 · slot 07:59 → 08:20 IST · 21 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 6 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (135 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:18 | **reverted** | 0/244 | attempt 133 (2 Jan, this run): THE FOOTERGAP SHAVE IS THE CLASS'S BLOCK SHIFT - measured on two real Google renders of the tree's own docx bytes (docxml hash == the stored verdict's), and counted over all 44 solo-18 documents. 341_shipping_manifest: source leaves 200.7 pt between the last table row  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### Why nothing moved, in this run's own words

Stage C. Google refused 0 of 244 and LibreOffice refused 0 of 244, the snapshot is CLEAR, and 44
documents fail `18_displacement` and nothing else. Google clean 48 of 244, LibreOffice clean 81 of
244.

**Nothing landed, and that is the honest headline.** One attempt was recorded (attempt 133) and it
built no engine change, because the measurement it produced has to be checked against the page count
before anything is gated on it.

**The finding: the FOOTERGAP shave is the class's block shift, and it is 3,280.7 pt over 29 of the 44.**
Two real Google renders of the tree's own `.docx` bytes (`gone.py`, docxml hash == the stored
verdict's) put the largest term on the class in plain view. On `341_shipping_manifest` the source
leaves 200.7 pt between the last table row and the foot, Google lays 27.6 pt, and the footer reads
**dy -143.45**. Instrumenting `flowFromBox` (`-Dp2w.debugGap`, debug only, reverted) shows the engine
computes the right gap - `beforeTw=3918` (195.9 pt) - and then `shaveLastGap()` gives **3450 tw** of
it back (`FOOTERGAP grow=3450 gave=3450`), so the document carries `w:before="317"`. That arm was
built to clear a **page-count** refusal, and the page count is now 0 refused on both renderers.
`ConvertAll -Dp2w.debugFlow=1` over all 44 solo-18 PDFs: **29 of 44 documents are shaved, 65,613 tw
= 3,280.7 pt in total**, median ~130 pt a document, against **636.6 pt** for the whole exact-line
family the class has been worked on for 20 attempts. This term had never been counted.

The other two terms on 341 are smaller and already known: row pitch 13.5 against a source 13.0
(+0.5 a row, 25 rows = 12.5 pt), and a head block accumulating +1.53 -> +17.62. And
`annual-review-2col-uneven-columns` is a constant **-4.17 pt** over all 44 runs with the pitch
exact, created in its four-line head block - a block shift, not a drift.

Two instrument facts came out of the same renders. Google's conversion is deterministic (two
exports of the same bytes give identical baseline lists) and a verdict re-collected from the fresh
export reproduces the stored numbers exactly, so the store is not noise. And `gdisp.py` reads max
146.59 pt over 254 matched where the check reads `worst_dy 328.26` over 304 - one of the extra
split-span/inside-run pairs is 328 pt out on a page whose largest real displacement is 146.59, and
`worst_here > 2.0` can be set by a mispairing alone.

**Next run, and it is one scoped gate:** gate the FOOTERGAP shave on the page fitting without it
(`autoTw + cellGrowTw <= pageBudgetTw`), then measure the 29 in Google for **page count first** - a
page-count refusal is a hard regression and `regress.py --check` will refuse it - and only then for
`18_displacement`.

**Sub-agents: none deployed this run** (0 of the cap of 2). The slot went on the measurement above;
recorded in BLOCKERS.md.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 05:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 07:59 → 08:20 · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **5.5 min** — from 08:09:24, after `attempt.py: recording an attempt` |
| Silences over 2 min | 2 |
| Time with no tool call | **9 min of 20 = 44%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#######` |
| build - compiling the engine | **4 min** | `#####` |
| fix - diagnose and change the engine | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. THE w:trHeight LAW IS NOW MEASURED AND THE ENGINE'S IS WRONG: Google lays round(d/15)*15 (nearest), the +1 bucket the engine's laidTw() carries is the table's insideH sz=3 rule (15 tw). Correcting it was attempt 130 - built, 63 docx moved, 12 of the 44 solo-18 - and REFUTED in Google on two real renders (365_recipe_card med_dy 1.2->6.1 n_out 17->40; 41_coloured_headings_white_bg med_dy 10.0->19.8 worst 15.0->33.5 and gained 23_line_pitch). The rung's 0.75 pt/row was COMPENSATING an unattributed offset - do NOT retry the row law alone. w:before IS honoured 1:1 at every value 1..300 tw (synthetic probe), so 365_recipe_card's 35-tw before that the real render did not apply has another cause and is still open. The real render of 365_recipe_card is fully decomposed in FINDINGS/18_d365-render-01: +4.18 pt/step = 2x(11pt space run x 1.1499) + 7.808 (155 tw before); the ingredient block is the engine's own declaration 14.0 against a 15.0 source pitch. Next: name and fix the +10..+20 pt offset (constant-offset decomposition could not attribute it to any docx-visible quantity) BEFORE any further row/spacer arm.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
