# P2W Fixer - Run Report

**24 Dec 2026 · slot 21:17 → running IST · 35 min**


## Stage, and the refusal counts that decide it

**STAGE B - the frozen snapshot.** Google refused **0 of 244** and LibreOffice refused **0 of 244** on
the page count, so Stage A is clear; `snapshot.py` reads **19 of 68 frozen rows still open** and
`classpick.py` refuses with **PENDING FIRST**, so Stage C is shut. The frozen rows are the work.

## Patches in hand - 1 landed, 0 in hand

**LANDED, Stage D (pipeline), commit `3b497143a`** - `gverify.collect()` wrote a record's `docxml`
from the TREE build even when `gcheck.py --build-from` rendered an ARM build, so 54 arm records read
as current and `--report` printed 31 clean where the tree's own bytes were 28. A sub-agent audit found
the hole in six places, not the "one line" the 24 Dec finding claimed: `_docxml_sha(name, path=None)`
with the cache keyed on the path, `collect(name, url, docx=None, docxml=None)`, `rec` and the refusal
`_rec` carrying `docxml`, and `gcheck.measure()` forwarding the arm path (plus the full asset hash
under `--allow-foreign`). Verified end to end: an arm docx for `401_trifold_brochure`
(docxml `74c312d1325a295c`) through the patched `collect()` wrote `docxml = 74c312d1325a295c`; HEAD
would have written the tree's `793a17943731dfa6`. `regress.py --check` PASS; engine untouched; the
store was restored from git after the test.

## The attempt, and what it proved

`defect-group:colour` attempt 2 of 6 (frozen row), **reverted**: the flow-text arm with the shape
kept. The `anchorBox -> flowFromBox` gate **recurses** - without a `ThreadLocal` guard 23 of 244
documents die with `StackOverflowError`; with it, **44 of 244** `word/document.xml` move (attempt 1
reported 5), and **12 documents lose a LibreOffice check** - `admit-card`'s `59_shape_anchor` is NOT
restored by an empty anchored box, and `magazine-2col-pullquote-spanning` loses `01_page_count`.
Twelve documents worse = refused on the secondary gate. 4 of 6 attempts remain.

## Release

The release guard first refused with "the engine changed this run (4fe6aa56f -> 7e51a9136)" - a
phantom: no engine file changed this run, and `fixer_engine_at_claim` had been rewritten to a commit
of this run's own that touches no engine file. Corrected to `7e51a9136` and the defect recorded
(`FINDINGS/24DEC-THE-RELEASE-READ-A-CLAIM-ENGINE-THAT-NO-ENGINE-COMMIT-PRODUCED-24DEC-fixer.md`).
The release then refused for the real reason - 19 frozen rows still owed - so the slot is held and
the work continues.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 16 min |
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
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (39 h ago); gate watermark: 19 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:39 | **reverted** | None/None | ATTEMPT 2 of 6 (24 Dec, this run) - THE FLOW-TEXT ARM WITH THE SHAPE KEPT IS REFUTED ON LIBREOFFICE, AND THE SHAPE-KEEPING ADDITION DID NOT RESTORE admit-card. Change (property-gated, no property = no byte): DocxWriter.anchorBox() routes a non-empty anchored box to flowFromBox() under -Dp2w.flowBox, |

## Why nothing moved, in this run's own words

> Nothing moved a Google clean document this run, and the reason is the row.
>
> **What this slot did that landed is a measurement fix, not a document fix.** `gverify.collect()`
> stamped an arm verdict with the TREE build's `docxml`, so a record measured on an arm read as current
> for ever — the 24 Dec finding measured the consequence: `--report` printed 31 clean where the tree's
> own bytes were 28. Fixed in six places and committed (`3b497143a`), verified end to end on an arm
> docx of `401_trifold_brochure`. It moves no document; it stops the clean count from lying.
>
> **The attempt was on `defect-group:colour` (frozen row, 1 -> 2 of 6), and it is refuted.** The
> flow-text arm (`anchorBox` -> `flowFromBox`) that attempt 1 left one LibreOffice check short was
> re-tried with an empty anchored box added so the shape survives. Measured: the gate recurses without a
> `ThreadLocal` guard — 23 of 244 documents die with `StackOverflowError`; with the guard, 44 of 244
> `word/document.xml` move (attempt 1 reported 5, so its number does not describe this construct), and
> 12 documents lose a LibreOffice check — `admit-card`'s `59_shape_anchor` is NOT restored by the empty
> anchor, and `magazine-2col-pullquote-spanning` loses `01_page_count`. Twelve documents worse is a
> refusal on the secondary gate, so the engine is reverted and the corpus build is untouched.
>
> What would move Google is still the 44 documents that fail `18_displacement` and nothing else, and
> the frozen rows that own it are measured and refuted (autoEm 1.20 global, 1.20 per-face, 1.12
> downward, the per-face table at flow sites — 0 of 244 moved). This slot did not re-propose a refuted
> dose. The other frozen rows are untouched, and the two sub-agent reads this run named which of the 19
> are dead and which is cheapest to close (`open:401_trifold_brochure`, at limit-1).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 21:47** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-07` | which of the 19 open frozen rows is closest to closa | 21:49 | 21:49 | not recorded |
| `gverB-01` | does collect() stamp the bytes it measured, and wher | 21:49 | 21:49 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:17 → running · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **18.3 min** — from 21:22:11, after `claimed, gathering work` |
| Silences over 2 min | 1 |
| Time with no tool call | **18 min of 33 = 54%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | round.py reports "0 agent(s)" for this run, but two subagents were deployed through the delegation tool (defec |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 152. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 152 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
