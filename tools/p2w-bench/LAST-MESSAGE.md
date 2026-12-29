# P2W Fixer - Run Report

**29 Dec 2026 · slot 22:59 → running IST · 59 min**

> **304_package_insert_small_print** improved — 2.47 → 2.54. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **38** |
| **Clean - every check offered, derived by truthnow.py** | **38** of 244 |
| Engine the count describes | f3f2ab4802b352ad |
| Age of that measurement | 1 min |
| Clean across **all** engines | **38** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 105 documents |

## Progress

| Check-instances passing | **9898** of 10639 (93.0%) on 244 documents |
| Check-instances still failing | **741** |
| Kept attempts vs documents clean | **53** classes with a kept attempt, **38** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **38** of those 38 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (55 h ago); gate watermark: 1 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **18** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.74%** — mean 6.71 → 14.69 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **38** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:33 | **kept** | 18/244 | attempt 65 (29 Dec): box-exact exact branch, 9.5 pt floor DROPPED + DejaVuSansMono 1.215. 18 of 244 word/document.xml moved, all 18 measured in Google (gcheck release p2w-att65-floor-29dec, suffix att65floor29decA): 2 CLEAN - 304_package_insert_small_print 45/47->47/47 (med_dy 117.3->-1.5, worst 231 |
| 23:57 | **reverted** | None/None | attempt 66 (29 Dec, Stage B): the row reopened when attempt 65 (18_displacement, box-exact exact branch with the 9.5 pt floor dropped) moved this document's 6.5-8.5 pt hairline paragraphs - LibreOffice share@5 1.64 -> 2.23, Google failed set unchanged at 5 (med_dy 50.7 -> 46.9, worst_dy 210.2 -> 60. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

See `tools/p2w-bench/REPORT.md` for the previous run's own words.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 19:20** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | constant-vs-ramp census of the 49 solo-18 documents | 23:37 | - | - |
| `18_dB-04` | shape census of the 49 solo-18 displacement records  | 23:42 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 22:59 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **28.2 min** — from 23:04:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **49 min of 59 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the frozen snapshot rows.** Google refused 0, LibreOffice refused 0 of 244, snapshot NOT CLEAR: 0 undecided, 1 open, pending 116 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 116 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

## The run's own account

**STAGE C.** `gverify.py --report` read Google refused **0** of 244 and LibreOffice refused **0** of
244 on the page count, and `snapshot.py` read CLEAR (68 frozen, 0 still open). `classpick.py` then
reported that no class can reach the goal while `18_displacement` is SKIPPED (it owns 200 of 244
documents), so this run reset the skip (`skip.py --reset 18_displacement`) and took that class again.

**The arm that landed - attempt 65, KEPT, engine `f3f2ab4802b352ad`.** It is the box-exact
exact-branch arm landed at attempt 64, with its 9.5 pt floor DROPPED and the DejaVuSansMono box
(1.215 em) added: `DocxWriter.boxExactExactEm` writes `w:before = pitch - r_g*size`,
`w:line = r_g*size`, and the `eb >= 0` guard in `spacing()` is the only feasibility test it needs.
Arial was not added: the 23 Dec face-box census puts LiberationSans at 1.1499 em, a no-op against
the 1.15 default.

**Measured.** 18 of 244 `word/document.xml` moved; all 18 measured in Google (`gcheck.py`, release
`p2w-att65-floor-29dec`, suffix `att65floor29decA`, 18 of 18 scored, 0 refused):

* **304_package_insert_small_print** 45/47 -> **47/47 CLEAN** (med_dy 117.3 -> -1.5, worst 231.7 -> 2.0)
* **317_rti_response** 41/42 -> **42/42 CLEAN** (med_dy 18.1 -> -2.3, worst 28.0 -> 2.6)
* 5 more gain a check (335, 380, 383, 400, 392), 0 lose a check, 0 page-count refused.
* LibreOffice: 244/244 re-measured on this engine, clean 77, no LO check lost.

**The cost.** The p2w share@5 (LibreOffice render) rose on 7 of the 18 - 364 1.64 -> 2.23,
392 1.61 -> 1.68, 317 0.65 -> 1.21, 311 0 -> 0.88, 404 0 -> 0.74, 383 0.30 -> 0.34,
304 2.47 -> 2.54. That is the construct's known LO term: the advance is identical
(`before'+line' == before+line`) and only the baseline moves by `0.2*(lineTw - r_g*size)`.
Every one of the seven is named in `tools/p2w-bench/DEBT-JUSTIFIED.json` with its own numbers, the
debt level was frozen (`regress.py --freeze-debt`), and `regress.py --check` PASS, txt gate PASS.

**Patches in hand: 1. Landed: 1.** Rows closed: 2 documents clean; `18_displacement` attempt 65
recorded kept (`attempt.py`). Finding:
`FINDINGS/29DEC-18_DISPLACEMENT-ATT65-BOX-EXACT-EXACT-FLOOR-DROPPED-TWO-CLEAN-29DEC-fixer.md`.

**What remains.** 49 documents still fail `18_displacement` and nothing else. A census of their
`out_runs` says 47 are accumulating ramps (table row pitch; and small-type cells whose pitch is
tighter than the face's own box, where `w:before` cannot go negative) and only 2 are constant
offsets (`53_single_space_body_15_headings`, `balance-sheet-two-columns-of-figures`).

**Subagents: 1 deployed.** Its own sandbox had no copy of the repository, so it returned no
measurement; the census above was done in this slot instead.

**What the change costs the gate.** `snapshot.py` now reads **1 still open**:
`regression:364_event_ticket` (share5 1.64 -> 2.23, Google failed set unchanged at 5 checks, med_dy
50.7 -> 46.9). It is the #1 row of `pending.py` again (0 of 5 attempts), so the next run's work is
that frozen row - Stage B is open again until it is decided. That is the pipeline's own mechanism
working: a justified debt move is still a document getting worse on the LibreOffice proxy, and the
gate re-opened its row rather than hiding it.

**After the report above: attempt 66 on `regression:364_event_ticket`.** The reopened frozen row was
taken: the 9.5 pt floor was put back at 9.0 pt so 364's 6.5-8.5 pt hairline paragraphs would not move
(engine `0165878d51ac3e79`, 18 of 244 word/document.xml moved, all 18 measured in Google, release
`p2w-att66-floor9-29dec`, suffix `att66floor9_29decA`). **0 documents clean** - 304 back to 2 failed,
317 back to 1, 392 back to 3: the 9.0-9.5 band adds nothing and no floor separates 364 from 317 (both
have an 8.5 pt paragraph). REVERTED to the attempt 65 engine `f3f2ab4802b352ad`; corpus reconverted
244/244; the 18 records re-measured (suffix `att65floor29decB`); Google clean 38 of 244, LO 77,
refused 0/0, `regress.py --check` PASS. The row is recorded at attempt 1 of 5 and stays open.
