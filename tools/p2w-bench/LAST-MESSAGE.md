# P2W Fixer - Run Report

**25 Dec 2026 · slot 11:57 → running IST · 2h 10m**


## This run — Stage B, one frozen row closed, one attempt measured

**Stage: B.** Both refusal counts are 0, so the gate is the frozen snapshot: 15 of its 68 rows are still
open. Google refused 0 of 244, LibreOffice refused 0 of 244. Google clean 28, LibreOffice clean 74.

**Attempt: `defect-group-big:text-position`, 10 of 10 — measured, did not land.** Row closed at its
limit (SKIPPED); snapshot open 15 -> 14 at the time, 15 now because another run's audit re-opened
`defect-group-big:gate` in the same window.

* The lead was the one the 22 Dec finding left open: `linebox.py` (raise a paragraph's exact line box to
  Google's floor, pay the surplus out of `w:before`) reaches 19 solo-18 documents and only 7 had ever
  been measured in Google. The other **13, measured in Google this run** (release `p2w-linebox13-25dec`,
  `gcheck --build-from` the arm build, 13 of 13 scored, 0 refused): `41_coloured_headings_white_bg`
  41/42 -> **42/42 CLEAN**, the other 12 unchanged, LibreOffice unchanged on all 13. The class is now
  measured whole: 19 documents, 2 clear, 0 lost, 0 refused.
* Then the pass as a **default**, whole corpus (`linebox.py enabled()` default on, tier 2 stays off;
  corpus rebuilt 244/244 in 1.9 min; **99 of 244 `word/document.xml` moved**; all 99 measured in Google
  through release `p2w-linebox-all-25dec`, 99 of 99 scored):

| whole corpus, Google | HEAD | pass on |
|---|---:|---:|
| clean | 28 | **29** |
| documents that gained a check | — | **35** |
| documents that lost a check | — | **4** |
| page-count refusals | 0 | 0 |

  LibreOffice: 4 documents gain a check, **3 lose one**.
* **Why it did not land:** NO DOCUMENT GETS WORSE. Four Google documents lost one check each —
  `76_devanagari_table` 44->43 (`47_margins`), `balance-sheet-and-profit-loss` 45->44 (`23_line_pitch`),
  `checkbox-acroform-08` 39->38 (`59_shape_anchor`), `script-telugu-03` 36->35 (`34a_span_size_match`)
  — on four different checks, so no single scope predicate removes them. Reverted: linebox.py restored,
  corpus rebuilt at HEAD `f909929be1cbc03c` (244/244), `benchmarks/gverify` and `gverify-lo` restored to
  HEAD, `gverify --report` back to 244 verified / 28 clean / 0 refused / 244 of 244 current.
  `regress.py --check` PASS.
* Finding: `FINDINGS/25DEC-TEXT-POSITION-ATTEMPT-10-THE-EXACT-LINE-BOX-PASS-DEFAULT-ON-GAINS-35-CHECKS-AND-COSTS-4-25DEC-fixer.md`.
* Two subagents deployed: one read every recorded lever for `18_displacement` (208 of 244 fail it, 43
  fail nothing else) and returned the refuted list plus six untried leads — the one taken here was the
  unmeasured 13; the other audited the 4 failing .txt documents and named the one untried lever for the
  frozen `defect-group:txt-structure` row (`TxtWriter.java:788`, the table early-return in
  `pageOrderByColumn`), not worked this run.
* Patches in hand: one (the `linebox.py` default), built and measured on every document it moves in
  both renderers, **not landed**. Rows closed 1, attempts recorded 1. This run took 40 minutes from the
  claim.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 96 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **42** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 115 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (56 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 12:08 | **reverted** | None/None | ATTEMPT 8/10 (25 Dec, this run) - THE DECISION RECORD LANDED BY ATTEMPT 7 IS UNTRACKED, SO EVERY FRESH CLONE RE-DERIVES IT. tools/p2w-bench/PAGE-FIT-DECISIONS.jsonl is written by _pf_record to HERE (corpus-convert.py:699) and nothing commits it: git ls-files shows no .jsonl and git show HEAD:... fai |
| 12:09 | **reverted** | None/None | ATTEMPT 9/10 (25 Dec, this run) - THE RETRY IN _share5 IS BYPASSED BY AN EXCEPTION ON ATTEMPT 1. _share5 (corpus-convert.py) retries a render that came back with no share5, but the whole body sits inside try/except Exception: return None, so an exception from measure_doc on attempt 1 leaves the loop |
| 12:27 | **reverted** | None/None | ATTEMPT 9/10 (25 Dec, this run) - THE PER-FACE AUTO BOX WITH THE PAGE-SUM TERM: 3 GAINED, 1 LOST, 0 REFUSALS. Arm: DocxWriter.autoEmFor(face) from -Dp2w.autoEmFace=Face=em (empty by default); spacing() gains a face overload so boxTw = round(autoEmFor(face)*size*TWIPS_PER_PT); the four call sites pas |
| 12:39 | **reverted** | None/None | ATTEMPT 10/10 (25 Dec, this run) - THE DECISION RECORD RESOLVES A DUPLICATE KEY BACKWARDS. _pf_record refuses to rewrite a key it already has (first measurement wins) but _pf_decisions overwrote on every line, so a key appended twice by two workers resolved to the LAST line. Measured on a file with  |
| 14:04 | **reverted** | None/None | ATTEMPT 10/10 (25 Dec, fixer slot 13:19 IST) - THE EXACT-LINE-BOX PASS ON THE WHOLE POPULATION IT REACHES, DEFAULT ON: 35 DOCUMENTS GAIN A CHECK, 4 LOSE ONE, 0 REFUSALS, GOOGLE CLEAN 28 -> 29. Change: tools/p2w-bench/linebox.py enabled() default P2W_LINEBOX 0 -> 1 (tier 2 stays off), so the corpus p |

## Why nothing moved, in this run's own words

> The only document that became clean this run was 41_coloured_headings_white_bg, on the exact-line-box
> pass — and the same pass cost four Google documents one check each, so it was reverted and no
> document is clean on the tree. The clean count is 28 before and 28 after: the work this run did was to
> measure a class that had never been measured whole (the 19 solo-18 documents that carry an exact line
> box below Google's floor) and to close one frozen row at its attempt limit.

### The run before this one said

>

Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `measA-01` | is the page-fit decision record committed and does a | 12:34 | 12:34 | not recorded |
| `textB-01` | what is the one next unrefuted arm for defect-group- | 12:34 | 12:34 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:57 → running · 2h 10m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 85 |
| Longest silence | **41.8 min** — from 12:39:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **114 min of 129 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **23 min** | `####` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 43m** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 149. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 149 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
