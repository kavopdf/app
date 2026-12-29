# P2W Fixer - Run Report

**29 Dec 2026 · slot 09:19 → running IST · 36 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **33** |
| **Clean - every check offered, derived by truthnow.py** | **33** of 244 |
| Engine the count describes | 315bbe2480f682a8 |
| Age of that measurement | 19 min |
| Clean across **all** engines | **33** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9876** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **763** |
| Kept attempts vs documents clean | **52** classes with a kept attempt, **33** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **33** of those 33 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries pendratchet-curr, gatecold-pod-man - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (41 h ago) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **33** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Stage, and what this run did

**STAGE A cleared, STAGE B cleared, STAGE C open — and this run's work was STAGE D.**

| gate | reading | tool |
|---|---|---|
| Google refused (page count) | **0** of 244 | `gverify.py --report` |
| LibreOffice refused (page count) | **0** of 244 | `gverify.py --report` |
| frozen snapshot | **68 frozen, 0 still open, 0 undecided — CLEAR** | `snapshot.py` |
| `classpick.py` | no PENDING FIRST refusal; suggests `51_field_values` | `classpick.py` |

**That is the reading AFTER the build.** At 09:19 on this cold pod, before anything was built, the
same commit read **4 frozen rows open and 3 undecided** and `classpick.py` refused with
`PENDING FIRST: 3 frozen row(s) carry no attempt record: page-count:60_page_border,
regression:332_bom_on_drawing, regression:333_datasheet_spec_tables`. That was the day's defect.

### Five commits, all Stage D, none of them a document change

**1. `973524688` — the committed build manifest was 7 h older than the newest engine commit.**
The 02:00 run landed attempt 55 (engine `315bbe2480f682a8`) and never re-recorded
`benchmarks/DOCX-HASHES.json` (still at `2026-12-28T23:11:02`). `gverify._manifest_docxml` trusts
the manifest only when `at` >= the newest `app/src` commit, so it returned None, the currency
test fell back to an engine-string compare (store `dc5072e4a11656a6`, tree `315bbe2480f682a8`)
and called 4 frozen rows stale on a cold pod. Rebuilt the corpus 244/244 on the tree engine,
`corpus-changed.py --record` -> manifest `2026-12-29T04:00:41`, 3 of 244 docxml moved
(310_court_judgment, 313_power_of_attorney, 321_auditors_report). Before: snapshot 4 open /
3 undecided. After: 0 open / 0 undecided on the manifest path alone — confirmed on a fresh
clone with no build by sub-agent `gatecold-pod-manifest-check-01`.

**2. `4503c76f6` — two ways the 8 image-only scans silently built EMPTY on a fresh pod.**
(a) `ocr-sidecar.py` wrote `{"pages":[""]}` as a sidecar when tesseract had no tessdata
(`get_languages() == []` here after `pip install tesserocr`; `_tess_text` swallows the exception)
— `ensure_sidecar` then returned True and the document converted with an empty text body: 7 of 8
shared one body hash `2578c1fe0dd6`. An all-empty OCR result now writes NO sidecar and prints
the cause. (b) `corpus-convert.pdf_sig` keyed only the engine and the PDF, so a document converted
without its OCR text stayed "fresh" for the life of the engine — after installing tesserocr +
tessdata_best, `--ensure` said "corpus is warm … nothing to rebuild". The sidecar's bytes are now
folded into the sig. After: 8 re-converted in 11 s, docx-moved **0 of 244**.

**3. `34349001d` — `pending.py`'s ratchet branch compared the verdict's engine STRING with the
MODAL engine among the verdicts.** The modal engine is not the tree's (214 verdicts on
`dc5072e4a11656a6` vs 3 on the tree's), so three ratchet rows sat in the queue although every
document each class fails already carried a verdict on the bytes this tree emits: 61 of 61,
40 of 40, 1 of 1 by `gverify._record_current`. It now asks `_verdict_current`. pending
**127 → 124**, ratchet rows **3 → 0**. Sub-agent `pendratchet-currency-audit-01` confirmed SAFE.
Also re-measured `Account_Opening_Form_Fillable_filled` in Google on the tree engine (release
`p2w-r51-29dec`, suffix `r51a29dec`): 24/47, still failing `51_field_values`.

**4. `2cdd98261` — the last engine-string currency test in `pending.py`.** The
`measure: the docx table` row asked for **240 Google re-measurements** (`gverify.py --plan 240`,
about a thousand Drive calls) because 240 of 244 verdicts carry engine `dc5072e4a11656a6`, while
`_record_current` calls **244 of 244 current**. Now uses `_verdict_current`; the row is gone.
pending **124 → 123**.

**5. `regress.py --check` now WARNS when the manifest is older than the newest engine commit.**
That gate printed PASS through the whole defect: with the manifest at `2026-12-28T23:11:02`
`gverify._manifest_docxml` answers None and the gate reads 4 open / 3 undecided on a cold pod.
Warning, not refusal — a run that cannot build must not be blocked. Verified both ways: the
warning prints with the stale stamp and is silent with the re-recorded manifest.

### Rows closed

| row | before | after |
|---|---|---|
| `ratchet:04_chars_missing` | pending | closed by measurement (61 of 61 current) |
| `ratchet:47_margins` | pending | closed by measurement (40 of 40 current) |
| `ratchet:51_field_values` | pending | closed by measurement (1 of 1 current) |
| `measure: the docx table` | pending (240 to re-measure) | closed by measurement (244 of 244 current) |
| `page-count:60_page_border`, `regression:332_bom_on_drawing`, `regression:333_datasheet_spec_tables` | undecided on a cold pod | cleared by the manifest re-record |

**No engine attempt.** No document became clean this run and none was expected to: every change
was in the measurement path, which cannot move a verdict. What was measured before and after is
the gate itself (4 open / 3 undecided -> 0 / 0) and the pending queue (127 -> 123).
`regress.py --check` PASS on the full corpus after each commit; `selfcheck.py --save` exit 0.

### Sub-agent findings

* `pendratchet-currency-audit-01` — **SAFE**: 61/61, 40/40, 1/1 failing docs carry a current
  verdict; no kept class is left without coverage.
  `FINDINGS/29DEC-THE-RATCHET-CURRENCY-FIX-CLEARS-NOTHING-REAL-29DEC-agent.md`
* `gatecold-pod-manifest-check-01` — **POD-INDEPENDENT**: fresh clone reads 0 open / 0 undecided;
  the counterfactual (manifest `at` set back) reproduces 4 open / 3 undecided exactly.
  `FINDINGS/29DEC-THE-GATE-IS-POD-INDEPENDENT-AGAIN-29DEC-agent.md`

### What remains

1. **Stage C is open and no class was taken this run.** `classpick.py` suggests
   `51_field_values`; the leverage table is led by `18_displacement` (97.3 share -> 50 documents
   one check from clean), still at the research impasse from 50+ attempts.
2. **A fresh pod still needs `pod-prep.sh`.** This run built the corpus by hand in four steps
   (corpus-fetch, build-engine, corpus-convert, and only later OCR with tessdata_best after
   `pip install tesserocr`); `pod-prep.sh` does all of it in the right order. A run that skips it
   gets 8 empty scans and, until the manifest is re-recorded, a shut gate.
3. **The manifest re-record after an engine change has no caller.** Two runs in a row
   (28 Dec, 29 Dec 06:55) did it by hand; the 29 Dec 02:00 run did not, and that is what shut the
   gate this morning. `pod-prep.sh` calls `corpus-changed.py --record`; a run that rebuilds
   through `corpus-convert.py` alone does not.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 08:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pendratchet-currency-audit-01` | does the ratchet _verdict_current fix clear a row th | 09:52 | 09:52 | not recorded |
| `gatecold-pod-manifest-check-01` | is the gate pod-independent after the manifest re-re | 09:52 | 09:52 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:19 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **11.9 min** — from 09:38:21, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **23 min of 33 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **17 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `########` |
| record - attempt, handoff, class rows | **4 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 123 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 123 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is OPEN (skip reset, 54 attempts kept) and attempt 55 LANDED: the box-exact line box with LibreOffice's own box restored, scoped to a document that carries no anchored shape (DocxWriter BOXEXACT_EM/LO_BOX_EM, write() second pass). Google clean 30 -> 33 (310/313/321), LO 77, refused 0/0, engine 315bbe2480f682a8, regress PASS. NEXT ARM (measured by two agents, FINDINGS 18_dA-11 and 18_dB-07): 413/414/417 fail 18_displacement ALONE and are Arial in the HAIRLINE-EXACT branch - the auto line box (w:line=240 auto, before' = before+line-1.15*size*20) would give them n_out 0; corpus-wide that predicate is 14 documents / 661 paragraphs (601 of them 416_many_tiny_pages), ZERO clean documents touched. Test it as a byte arm on 413/414/417 first.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
