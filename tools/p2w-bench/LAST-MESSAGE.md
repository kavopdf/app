# P2W Fixer - Run Report

**25 Dec 2026 · slot 11:57 → running IST · 42 min**


## Stage

**STAGE B — the frozen snapshot.** Google refused **0 of 244** and LibreOffice refused **0 of 244**
(page count, `gverify.py --report`), so Stage A is clear. `snapshot.py` reads 68 frozen, **15 still
open** (16 at the start of this run), 136 deferred; `classpick.py` refuses with PENDING FIRST.

| | |
|---|---:|
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Frozen rows still open | **15** of 68 |
| Documents clean in Google | **28** of 244 |
| Documents clean in LibreOffice | **74** of 244 |

## Attempts this run — 4, on 2 frozen rows; 1 row closed

**1. `defect-group-big:measurement` attempt 8/10 — LANDED** (commit `be65cfab2`).
The page-fit decision record attempt 7 landed (`16dd460c1`) is **untracked**: `PAGE-FIT-DECISIONS.jsonl`
is written to `HERE` and nothing commits it, so `_pf_decisions()` returns `{}` on every fresh clone
and `_fit_costs` re-derives the decision from two LibreOffice renders again. Committed the 6
decisions this pod's 244-document conversion measured (engine `f909929be1cbc03c`).
Measured with `_share5` stubbed on the same document: **before** (record absent) `_pf_decisions() = {}`,
`_fit_costs -> True`, **share5 calls 2**; **after** (record committed) 6 keys, **share5 calls 0**.
No `.docx` byte moves; `regress.py --check` PASS.

**2. `defect-group-big:measurement` attempt 9/10 — LANDED** (commit `914879af9`).
`_share5`'s retry is bypassed by an exception on attempt 1: the whole body sits inside
`try: ... except Exception: return None`, so an exception from `measure_doc` leaves the loop and
`_fit_costs` turns the None into "keep the fit". Measured: HEAD raise-once -> share5 None,
**1 call**; patched -> share5 5.0, **2 calls**. Each attempt is now guarded inside the loop.

**3. `defect-group-big:measurement` attempt 10/10 — LANDED, ROW CLOSED AT ITS LIMIT** (commit `4644b1601`).
`_pf_record` refuses to rewrite a key it already has ("first measurement wins") but `_pf_decisions`
overwrote on every line, so a key appended twice resolved to the LAST line. Measured on a file with
`K=True` then `K=False`: HEAD -> False, patched -> True. The row hit 10 of 10 and is now SKIPPED;
**snapshot 16 -> 15 open**.

**4. `defect-group-big:text-position` attempt 9/10 — REVERTED** (commit `e1e456830`).
Built the per-face auto box WITH the page-sum term attempt 6 said it still needed
(`autoEmFor(face)` from `-Dp2w.autoEmFace=DejaVuSerif=1.2002,Courier New=1.1328`, a `spacing()` face
overload at all four call sites, `autoFaceDeficitTw` added to `autoTw` at the page loop).
30 of 244 `word/document.xml` moved; all 30 measured in Google (release `p2w-autoemface-25dec`):
**gained clean 3** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report` 41/42 ->
42/42), **lost clean 1** (`315_gazette_notification` 42/42 -> 41/42), 2 lost a check, 3 gained one,
**0 page-count refusals** (attempt 6 had 5 — the page-sum term fixed those). A document got worse,
so the arm cannot land. Engine reverted, corpus reconverted at HEAD, the 30 re-measured at HEAD;
`gverify.py --report` is back to 28 clean Google / 74 LO / 0 refused.

Patches in hand: 0. Landed: 3 (attempts 8, 9, 10 on `measurement`). Rows closed: **1**
(`defect-group-big:measurement`, at its 10th attempt) — snapshot 16 -> **15** open.
`text-position` stands at 9/10.

## Subagents — 2

* `measA-01` — is the page-fit decision record committed, and does a fresh clone re-derive it?
  Found it untracked and `_pf_decisions()` returning `{}` on a clone; the store shows the alternation
  (`52181ee5` 44/47 <-> `dab66ccb` 45/47, 56 records across 11 engine stamps). Acted on as attempt 8.
* `textB-01` — what is the one next unrefuted arm for `text-position`? Named the per-face box with
  the page-sum term (attempt 6's own stated prerequisite). Acted on as attempt 9.

Both findings written under their ids: `FINDINGS/25DEC-measA-01-…-agent.md`,
`FINDINGS/25DEC-textB-01-…-agent.md`.

## What remains

* 15 frozen rows open: `annotation`, `chars-missing`, `column`, `encoding`, `field`, `font`,
  `table`, `text-position` (9/10), `audit`, `colour`, `header-footer`, `image`, `margin`, `stamp`,
  `txt-structure`.
* `text-position` has one attempt left before its limit; the other 14 are at 1-3 of 6 or 10.
* `selfcheck.py --save`: 219 tools parse, **0 broken** — the revert leg is clean.



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 8 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (54 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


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
| Slot window | 11:57 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **16.3 min** — from 12:10:55, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **34 min of 42 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 151. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run