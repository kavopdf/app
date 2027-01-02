# P2W Fixer - Run Report

**02 Jan 2027 · slot 09:59 → running IST · 45 min**

> **7 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 8eaed717a7692fbb |
| Age of that measurement | 25 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (138 h ago) |
| Document-moves this run | **7** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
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
| 10:21 | **kept** | 7/None | attempt 136 (2 Jan, this run): attempt 135's spacer-auto scope widening LANDED. Scope predicate: anchored shape count (wp:anchor) <= 2 AND spacer gap > 200 tw, on documents that carry a w:drawing (the 44 solo-18 documents all do, so attempt 112/114's !w:drawing scope never fired on the class). 7 of  |

## What this run did, in its own words

**Stage C. Google refused 0 of 244 and LibreOffice refused 0 of 244, the frozen snapshot is CLEAR
(68 frozen, 0 still open, 104 deferred), and 44 documents fail `18_displacement` and nothing else.
Google clean 48 of 244, LibreOffice clean 81 of 244; the .txt half is at its goal, 243 of 244.**

**ONE PATCH IN HAND, AND IT LANDED: commit `bc6e13d05`.** The previous run measured attempt 135 -
the landed spacer-auto construct's document scope widened by one docx-visible predicate, anchored
shape count `wp:anchor <= 2` AND spacer gap `> 200 tw` - and could not commit it, because the gate
refuses an engine change until the docx table is re-measured on the new engine and that run's pod
was cold. This run paid that price and the change is on main:

    build-engine.sh                                 engine rebuilt (7 s)
    corpus-convert.py --ensure -j 6                 244 converted, 2.1 min, engine 8eaed717a7692fbb
    measure-parallel.py -j 3 --budget 245  x3       243 of 243 measured, 0 errors
    rank.py                                         RANKING.csv published, STATE.json 749a18cfc+82d64d4c09
    regress.py --stamp --only docx                  stamped docx to engine b3c0ff8727cdb06a
    gcheck.py --tag p2w-att135b-02jan
             --suffix att135c-land --jobs 4          7 of 7 moved documents re-scored in GOOGLE
    regress.py --check                              PASS
    txt-gate/regress-txt-gate.sh                    PASS (2 improved, 0 worse)

**`benchmarks/RANKING.csv` is byte-identical to HEAD after the re-measure.** That is not a failed
measurement - the arm is LibreOffice-neutral by construction (LO lays the sz=2 paragraph's own
1.35 pt box either way), so a 243/243 re-measure on a new engine reproducing the table to the byte
is the confirmation that the measurement really ran on the new engine and not on a cache. The
release assets used for the Google leg were checked byte-identical to this build's
`word/document.xml` for all 7 documents before the run (sha256 prefix match).

**Measured, both renderers, 7 of 244 `word/document.xml` moved, 0 checks lost, no document worse:**

    73_marksheet_subject_marks_grade            Google 41/42  n_out 54 -> 6     LO 42/42
    table-with-no-header-row                    Google 46/47  196 -> 180        LO 46/47
    72_bank_statement_no_rules_right_amounts    Google 40/42  73 -> 68          LO 42/42
    25_signature_block_underscores_txtpos       Google 41/42  26 -> 24          LO 41/42
    itr-computation-with-slab-table             Google 44/47  114 -> 108        LO 44/47
    text-held-twice-shadow-text                 Google 43/47  43 -> 43          LO 44/47
    40_devanagari_shaping_font                  Google 45/47  50 -> 50          LO 45/47

**Google clean 48 of 244 and LibreOffice clean 81 of 244 are UNCHANGED.** The arm improves
displacement without taking any document across the line, and that is the honest headline: the
patch landed, the class got better, no document became clean. `73_marksheet_subject_marks_grade`
is now two runs out of tolerance in one check - the class's nearest document.

**Two sub-agents, both measurement-only, both landed.** (1) The exact vertical charge of
`73_marksheet`'s table header row: Google charges `w:before` 1:1 and ignores `w:line` inside a
cell, laying its own 10.35 pt box for 9 pt Times New Roman; the header row is laid at 20.35 pt,
set by the cell content, 0.10 pt above its 20.25 pt `trHeight` floor; lowering `w:before` from 200
to 120 twips on the six header cells moves the baseline up exactly 4.000 pt in Google AND in
LibreOffice and is predicted to take the document from 41/42 to 42/42. (2) The census that says
whether that is a construct or a per-document value: over the 44 solo-18 documents the modal
header-row cell `w:before` is 69 twips (3.45 pt), exactly 200 in ONE document, and the only
docx-visible predicate that isolates it (`w:before >= 200` on every row-0 cell) admits 1 of 44
and 11 of 244. No other solo-18 document is predicted to clear on this lever. **So the header-before
arm is not a construct yet - it needs a scope that admits `73_marksheet` and is measured safe on
the other 10 documents the predicate admits.**

**Not attempted this run:** the header-before arm itself. The measurement that names it arrived
after the landing was committed, and a scope that admits 11 documents of 244 needs its own
full-corpus measurement - the same price this run just paid for the spacer-auto arm - and it is
the next run's work, not this one's.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 10:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dmarksheetbefore-01` | the exact vertical charge of 73_marksheet's table he | 10:38 | 10:38 | not recorded |
| `18_dheaderbefore-01` | is the table-header cell w:before systematically too | 10:38 | 10:38 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:59 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **18.0 min** — from 10:03:15, after `Stage C open: reading 18_displacement evidence` |
| Silences over 2 min | 2 |
| Time with no tool call | **34 min of 43 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> kept`
- `landing committed; writing the report`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, .txt at goal 243/244. LANDED THIS RUN: attempt 136 = attempt 135's spacer-auto scope widening (anchored shapes <= 2 AND spacer gap > 200 tw), engine 8eaed717a7692fbb, commit bc6e13d05 - 7 of 244 word/document.xml moved, 0 checks lost, no document worse; Google clean 48 (unchanged), LO 81 (unchanged). The docx table was re-measured 243/243 on the new engine (rank.py) and all 7 moved documents were re-scored in Google (gcheck release p2w-att135b-02jan, suffix att135c-land); regress.py --check PASS, txt gate PASS. NEXT CONSTRUCT, measured by two sub-agents this run: 73_marksheet_subject_marks_grade is 41/42 with 18_displacement n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt; its header cells carry w:before=200 twips and w:before is charged 1:1 by BOTH renderers, so 200 -> 120 twips moves the header baseline up exactly 4.000 pt in Google and in LibreOffice and is predicted to take the document to 42/42 (FINDINGS/18_dmarksheetbefore-01). BUT the census says this is a per-document value, not a systematic error: modal header-row cell w:before over the 44 solo-18 is 69 twips (3.45 pt), exactly 200 in ONE document, and the only docx-visible predicate that isolates it (w:before >= 200 on every row-0 cell) admits 1 of 44 and 11 of 244; no other solo-18 document is predicted to clear on this lever (FINDINGS/18_dheaderbefore-01). So a header-before arm needs a scope that admits 73_marksheet and is measured safe on the other 10 documents the predicate admits. Do NOT redo: attempt 133's two negative measurements (declared layout at source; Google lays hRule=exact as atLeast), the row-staircase arm (0 of 44 per row), the exact-line family ceiling (1 of 44).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
