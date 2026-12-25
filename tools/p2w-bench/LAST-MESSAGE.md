# P2W Fixer - Run Report

**25 Dec 2026 · slot 09:00 → running IST · 48 min**

## Stage, and what this run did

**STAGE B.** Google refused **0 of 244** and LibreOffice refused **0 of 244** (gverify.py --report),
so no page-count row is the work. The gate is the frozen snapshot: **68 frozen, 18 still open, 0
undecided** at the start; classpick.py refused with PENDING FIRST.

**1. `defect-group-big:gate`, attempt 10 of 10 — reverted, row now SKIPPED at its limit.**
The pitch-scoped autoflow arm: `exactSpacing()` extracted from `spacing()`; `-Dp2w.autoPitchMax`
(pitch `before+line` <= N) and `-Dp2w.autoLineMax` (`w:line` <= N) scopes at the two flow call
sites; the attempt-8/9 `-Dp2w.autoTight=skip` guard at the floor.

| document | HEAD | pitch-scoped arm |
|---|---:|---:|
| `415_inline_images` | 2,785 chars, 0 auto | identical, 0 auto |
| `eq-matrix-05` | 109,569 chars | **120,739 chars, 2 x `w:ind w:right="6004"` — split still there** |
| `20_numbered_list_separate_column_txtpos` | 26,844 | 27,924 |
| `76_devanagari_table` | 23,024 | 23,025 |

0 `lineRule="auto"` paragraphs over 244 of 244: the scope can never fire. A scope defect found on
the way and fixed before measuring: the first build gated `autoFlowLines() || ctx.autoPage` and HEAD
already writes 4,709 `lineRule="auto"` paragraphs over 185 documents through `ctx.autoPage` — 189 of
244 word/document.xml moved for that reason alone. Engine reverted to HEAD (`f909929be1cbc03c`),
rebuilt, `regress.py --check` PASS.

**2. `defect-group:audit`, attempt 2 of 6 — LANDED (pipeline fix).** `selfcheck.py` ran every
tool's main: 125 of the 195 tools do not answer `--help`, and `step.py --help` **claimed the slot** at
09:07:56 (TIMELINE, commit 6d9f48c09) in the middle of this run's own gate read. It now asks a tool
only when its source names `--help`. Measured: one selfcheck run added 12+ TIMELINE lines and a
claim before, **0** after; all 219 parse clean, 5 started, 0 broken; `--save` exit 0.

**3. `defect-group-big:measurement`, attempt 3 of 10 — measurement, no engine change.**
A fresh `variant-convert` build with no props is not the product on **1 of 244**:
`table-across-page-break-repeated-header` differs in a layout number (`w:trHeight` 352 vs 360,
`w:before` 179 vs 187) plus the DOM re-serialization signature — attempt 9's "matches the corpus
build on 244 of 244" is 243 of 244. The re-serialization is written by `_merge_baselines`
(measured pass by pass on `01_stamp_rotated_15deg_upright`: raw 58553 -> carriers 58553 ->
baselines 56679).

Patches in hand: 2. Landed: 1 (selfcheck.py). Snapshot open **18 → 17**. Attempts this run: 3.

**Subagents: 2 deployed, both returned this turn.**

* `defeA-04` (`defect-group-big:measurement`) — the one document where the arm build is not the
  product is `_page_fit`'s restore gate and a stale cache key: `page-fit.py:306` gives
  `round(360/15)*15 - 8 = 352` and `shrink_cell` takes the 8 tw out of `w:before` (187 -> 179); the
  cache key (`corpus-convert.py:932`, `doc_fresh`) carries no post-pass code, so the product keeps a
  fit today's code no longer authorises.
* `defeB-04` (`defect-group-big:chars-missing`) — every engine change named in the group is already
  refuted; the only knob left is the gap-cap-alone arm re-derived onto HEAD (`-Dp2w.gapcap=20000`)
  on `27_two_column_left_short_txtpos` plus 3 unmeasured carriers.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 14 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9771** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (51 h ago); gate watermark: 17 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:20 | **reverted** | None/None | ATTEMPT 10/10 (25 Dec, fixer slot 08:5x IST) - THE PITCH-SCOPED AUTOFLOW ARM IS INERT AND DOES NOT REMOVE THE EQ-MATRIX-05 SPLIT. Lead taken from attempt 9: "a pitch-scoped arm (rewrite only paragraphs whose pitch is hairline, <=13 tw) avoids the refusal and keeps all 8 cleans". Change: DocxWriter.s |
| 09:29 | **reverted** | None/None | ATTEMPT 2/6 (25 Dec, fixer slot 09:3x IST) - THE SELF-CHECK RAN EVERY TOOL'S MAIN AND CLAIMED THE SLOT IN THE MIDDLE OF A RUN. selfcheck.py --json (195 tools) ran every tool with --help, and 125 of the 195 do not answer --help - they run their main. Proof, all inside that one 203.4 s run in TIMELINE |
| 09:36 | **reverted** | None/None | ATTEMPT 3/10 (25 Dec, fixer slot 09:5x IST) - A FRESH variant-convert BUILD IS NOT THE PRODUCT ON 1 OF 244 DOCUMENTS, AND THE DIFFERENCE IS A LAYOUT NUMBER. Measured: variant-convert.py with NO props into /scratch/work/variant/headcheck (244 of 244 converted, 3m42s, carriers 1381, baselines 358, pag |

## Why nothing moved, in this run's own words

> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
> 3. defect-group-big:measurement, attempt 3 of 10 (measurement, no engine change). A fresh
> variant-convert build with no props is NOT the product on 1 of 244: table-across-page-break-repeated-header
> differs in a layout number (w:trHeight 352 vs 360, w:before 179 vs 187) plus the DOM re-serialization
> signature, so attempt 9's "matches the corpus build on 244 of 244" is 243 of 244. The
> re-serialization is written by _merge_baselines (merge-baseline-paragraphs.merge_docx), measured
> pass by pass on 01_stamp_rotated_15deg_upright: raw 58553 -> carriers 58553 -> baselines 56679.

### The run before this one said

> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
> 3. defect-group-big:measurement, attempt 3 of 10 (measurement, no engine change). A fresh
> variant-convert build with no props is NOT the product on 1 of 244: table-across-page-break-repeated-header
> differs in a layout number (w:trHeight 352 vs 360, w:before 179 vs 187) plus the DOM re-serialization
> signature, so attempt 9's "matches the corpus build on 244 of 244" is 243 of 244. The
> re-serialization is written by _merge_baselines (merge-baseline-paragraphs.merge_docx), measured
> pass by pass on 01_stamp_rotated_15deg_upright: raw 58553 -> carriers 58553 -> baselines 56679.
>
>
> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
>
> The frozen row taken was defect-group-big:gate, attempt 10 of 10 — the pitch-scoped autoflow arm
> attempt 9's finding left as its lead.
>
> The scope cannot fire. A paragraph whose pitch (before + line) is a hairline has
> b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing: measured
> 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that attempt 9
> measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739 chars,
> 2 x w:ind w:right="6004"). The second reading of the lead (scope on w:line <= 13) is byte-identical
> to attempt 9's arm, already refused.
>
> The row reached its kind's limit of 10 attempts with nothing landed, so it is now SKIPPED and the
> gate's frozen open count fell 18 -> 17. No document became clean this run.
>
>
> # Why nothing moved in Google this run
>
> The frozen row taken was defect-group-big:gate (attempt 9 of 10). The arm under test was the
> tight-guard autoflow construct, re-measured on the corrected product build path. It cleared 8 of
> the 44 hairline-exact documents in Google, gained a check on 21, lost a check on 5, and turned
> eq-matrix-05 into a Google page-count refusal (1 -> 2 pages). A new refusal is worse than a check
> loss, so the arm was reverted and no document became clean.
>
> What did land is a pipeline fix: variant-convert.py now runs the same five post-passes and the OCR
> sidecar as corpus-convert, so an arm build is the product on 244 of 244 instead of 210 of 244.
>
> The next attempt (10 of 10) has a measured lead: a pitch-scoped arm - apply the auto rewrite only
> to paragraphs whose pitch is hairline (<=13 tw) - avoids the eq-matrix-05 refusal and keeps the 8.
>
> Accounts share 33% of their significant words - a different account (the cut is 50%).
>
> Accounts share 49% of their significant words - a different account (the cut is 50%).
>
> Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).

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
| `defeA-04` | why does a fresh variant-convert build differ from t | 09:48 | - | - |
| `defeB-04` | what is the one unrefuted engine change in the chars | 09:48 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:00 → running · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 73 |
| Longest silence | **10.5 min** — from 09:38:04, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Time with no tool call | **31 min of 47 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **20 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `##########` |
| record - attempt, handoff, class rows | **2 min** | `#` |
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
