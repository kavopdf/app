
# P2W Fixer - Run Report

**29 Dec 2026 · slot 12:11 → running IST · 5 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **33** |
| **Clean - every check offered, derived by truthnow.py** | **33** of 244 |
| Engine the count describes | 315bbe2480f682a8 |
| Age of that measurement | 159 min |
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
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (43 h ago) |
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

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 11:04** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 12:11 → running · 5 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 123 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is OPEN (skip reset, 54 attempts kept) and attempt 55 LANDED: the box-exact line box with LibreOffice's own box restored, scoped to a document that carries no anchored shape (DocxWriter BOXEXACT_EM/LO_BOX_EM, write() second pass). Google clean 30 -> 33 (310/313/321), LO 77, refused 0/0, engine 315bbe2480f682a8, regress PASS. NEXT ARM (measured by the 29 Dec agents, FINDINGS 18_dA-11 and 18_dB-07): 413/414/417 fail 18_displacement ALONE and are Arial in the HAIRLINE-EXACT branch - the auto line box (w:line=240 auto, before' = before+line-1.15*size*20) would give them n_out 0; corpus-wide that predicate is 14 documents / 661 paragraphs (601 of them 416_many_tiny_pages), ZERO clean documents touched. Test it as a byte arm on 413/414/417 first.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## What this run did: 18_displacement attempt 56 — the Arial auto-box arm (built, measured, REVERTED)

**Stage C is open** (Stage A and B clear): Google refused 0 of 244, LibreOffice refused 0 of 244,
snapshot CLEAR. Google clean 33 of 244, LibreOffice 77 of 244 — both on the engine in the tree
`315bbe2480f682a8`.

The arm, in `DocxWriter.spacing()`: write the auto line box (`w:line=240`, `lineRule=auto`,
`w:before = before + line − round(1.15·size·20)`, floor branch when negative) for flow paragraphs whose
tallest run is Arial-family at ≥ 9.5 pt in the exact branch, scoped to the anchor-free document
predicate of attempt 55. Engine `6fbb89eafac328a1`; **7 of 244 `word/document.xml` moved** (410, 412,
413, 414, 416, 417, 602 — the 7 anchor-free documents the 29 Dec blast-radius agent named).

Measured in Google (`gcheck.py`, release `p2w-arialbox-eng-29dec`, suffix `arialbox29decA`):

| document | Google before | Google after |
|---|---|---:|
| 410_form_xobject_reused | 40/42 | **42/42 CLEAN** |
| 413_tagged_pdf_actualtext | 41/42 | **42/42 CLEAN** |
| 414_transparency_softmask | 41/42 | **42/42 CLEAN** |
| 412_page_labels_roman | 39/42 | 41/42 (18_displacement) |
| 416_many_tiny_pages | 39/42 | 41/42 (18_displacement) |
| 417_rotate180_and_mirrored | 41/42 | 41/42 (18_displacement) |
| 602_bookmarked_annual_report | 39/42 | 39/42 |

That arm took Google clean from 33 to 36. The LibreOffice store was re-measured 244/244 on the new
engine and stayed at 77, no LO verdict lost, refused 0/0.

**It did not land.** `regress.py --check` REFUSED: the LibreOffice pixel table rose on six documents
(417 5.50→10.69, 412 0.00→1.74, 602 0.00→1.72, 413 0.38→0.78, 414 0.00→0.06, and 321_auditors_report
0.41→0.90 whose docxml did not change — the ~0.5 noise floor of that metric). Cause: the 1.15 em auto
box puts a paragraph's first baseline one ASCENT (0.905 em) below the box top, where the exact branch
puts it at 0.8 × the 0.65 pt hairline, so every rewritten paragraph's first line rises by 0.245·size pt
while the advance is preserved. No construct predicate fixes that (advance − baseline offset = 0.245 em
≠ 0.65 pt). Engine reverted to `315bbe2480f682a8`, corpus reconverted (244/244 same as the manifest,
0 moved), `regress.py --check` PASS.

## Ledger

| | |
|---|---:|
| attempts this run | 1 — `18_displacement` (ledger 55/10, reverted, moved 3) |
| rows closed | 0 |
| patches landed | 0 — the one patch in hand was measured and reverted |
| selfcheck --save | exit 0, no tool broken |
| subagents | 0 — the whole budget went into the build, the Google round trip and the 243/243 pixel re-measure the engine change required |

The attempt tally pushed 18_displacement over its 10-attempt limit and the ledger marked it SKIPPED
(ceiling fell to 41 of 244, 203 documents held back); `skip.py --reset 18_displacement` lifted it, so
the classpick ceiling reads 244 of 244 again.

Next arm this measurement points at: a flow-level compensation that spends the 0.245 em on the NEXT
paragraph's `w:before` (`flowRow` / `flowFromBox`), which would give the auto box both the exact
baseline and the exact advance — written up in
`FINDINGS/29DEC-18_DISPLACEMENT-ATT56-ARIAL-AUTOBOX-CLEARS-THREE-IN-GOOGLE-AND-IS-REFUSED-BY-THE-PIXEL-RATCHET-29DEC-fixer.md`.
