# P2W Fixer - Run Report

**25 Dec 2026 · slot 07:48 → running IST · 23 min**


## Stage, and what this run did

**STAGE B.** Google refused **0 of 244** and LibreOffice refused **0 of 244** (gverify.py --report),
so no page-count row is the work; the gate is the frozen snapshot: **68 frozen, 18 still open,
0 undecided** (snapshot.py). classpick.py refuses with PENDING FIRST.

**Patch in hand: 1. Landed: 1.** `tools/p2w-bench/variant-convert.py` now runs the same five
post-passes as corpus-convert (`_merge_carriers`, `_merge_baselines`, `_page_fit`, `_rowgap`,
`_linebox`) and links the `.ocr.json` sidecar into its shards (commit `b33408d76`). Measured: an
arm build was the product on 210 of 244 documents and a DIFFERENT document on 34; after the fix a
fresh 244-document build matches the corpus build on **244 of 244** word/document.xml. This also
refutes the 00:4x run's headline: eq-matrix-05 is NOT a Google page-count refusal at HEAD — its
arm bytes were ee5b0b00, the product's are 043dbb48 (the 23 Dec store record, 1 page), and
_merge_baselines on the arm reproduces 043dbb48 byte for byte. Re-measured on the product today:
1 page (gpage.py --tag p2w-eqfix-25dec --suffix eqfix25dec --stems eq-matrix-05).

**Attempt: defect-group-big:gate, 9 of 10 — reverted.** The tight-guard autoflow arm
(-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip) was rebuilt and measured on the FIXED product path,
all 44 hairline-exact documents in Google (release p2w-tightfix44-25dec, suffixes tightfix44a-25dec
and tightfix44b-25dec, jobs 2; 43 of 44 scored, eq-matrix-05 refused):

| on the 44, Google | HEAD product | arm |
|---|---:|---:|
| clean (every check offered passed) | **0** | **8** |
| gained a check | - | 21 |
| lost a check | - | **5** |
| page-count refusals | 0 | **1** |

The 8 cleans: 20_numbered_list_separate_column_txtpos, 410_form_xobject_reused,
413_tagged_pdf_actualtext, 414_transparency_softmask, 415_inline_images, 601_fillable_admission_form,
checkbox-acroform-08, checkbox-blank-05. The 5 losses: 600_reviewed_invoice_with_annotations 39->38,
65_two_col_full_width_figure_caption 34->33, 76_devanagari_table 44->43,
magazine-2col-pullquote-spanning 33->32, script-telugu-03 36->35. And eq-matrix-05 goes 1 -> 2 pages
= a NEW Google refusal, which no check gain may be traded for. Engine reverted to HEAD
(f909929be1cbc03c), rebuilt, corpus at HEAD, store restored, regress.py --check PASS. Row now 9 of 10.

**Sub-agents: 2 deployed, both returned this turn.** A (loss mechanism): the 5 lost
59_shape_anchor (600), 47_margins (76, magazine), 34a_span_size_match (script-telugu-03), and no
single paragraph property separates the 5 from the 8 cleans. B (eq-matrix-05): the arm splits the
matrix paragraph and emits a fragment with w:ind w:right="6004" (116 tw of text width), wrapping one
glyph per line; a pitch-scoped arm (rewrite only paragraphs whose pitch is hairline, <=13 tw) avoids
the refusal and keeps all 8 cleans - the lead for attempt 10 of 10.


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 39 min |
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
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-03, defeB-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (50 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 06:47** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-03` | which check each of the 5 arm-loss documents lost, a | 08:11 | 08:11 | not recorded |
| `defeB-03` | why eq-matrix-05 renders 2 Google pages under the ar | 08:11 | 08:12 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 07:48 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **9.3 min** — from 08:02:15, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **18 min of 23 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **4 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `##############` |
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
