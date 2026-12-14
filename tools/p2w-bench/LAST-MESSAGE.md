# P2W Fixer - Run Report

**14 Dec 2026 · slot 06:22 → running IST · 15 min**


## Stage A - the two refusal counts that decide it

| | |
|---|---:|
| Stage | **A** - refusals are not zero, so nothing else runs |
| **Google refused (page count)** | **16** of 244 |
| **LibreOffice refused (page count)** | **7** of 244 |
| **Google clean - every check offered** | **13** of 244 (13 of the 228 scored pairs) |
| **LibreOffice clean - every check offered** | **66** of the 228 pairs |
| Pending rows | **238** |
| Patches in hand | **2** built, **0** landed (both reverted) |
| Rows closed | **0** |
| Attempts | **2** - attempts 43 and 44 on `00_page_count` |

Google is the primary renderer and the number that matters; the LibreOffice line is the second gate
and is quoted beside it, never alone. Both arms were reverted with the tree rebuilt to HEAD
`a8562a56bb5e7cb3` and the corpus converted on it, 244 of 244.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - .txt age: measured 23.3 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (43 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:59_landscape_mixed_portrait` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:31 | **reverted** | 0/16 | EVEN-SHAVE SCOPED BY THE DEBT INSTEAD OF THE SCRIPT (43rd attempt). The 13 Dec refusal map names exactly two documents whose surplus sheet is a SHORT TAIL and not a page Google lays taller: 300_prescr |
| 06:38 | **reverted** | 0/16 | LAST-PAGE SCOPE ON THE EVEN-SHAVE ARM (44th attempt). The previous attempt this run cleared 59_landscape_mixed_portrait (Google 3 -> 2 = source) but changed 26 of 244 document.xml for it, and I predic |

## Why nothing moved, in this run's own words

> The arm was the even-shave one, and its own corpus diff refuted it before a single render could
> flatter it. `DocxWriter` already pays a page's Google overrun out of its gaps evenly, capped at 60 pt
> (`EVEN_SHAVE_MAX_TW = 1200`), and it was gated on `carriesRtlText(pg)` - a property the two
> `tail-spill` documents in the 13 Dec refusal map do not have. I removed the gate and kept the arm's
> own three scopes.
>
> Built, converted 244 of 244, and the content diff said: **26 of 244 `word/document.xml` changed, and
> neither `300_prescription_rx` nor `newsletter-3col-header-footer` is among them.** The arm does not
> fire on either document it was written for, because on both the page already overruns the writer's
> own model and the squeeze owns it, so this arm never sees a `googleOverTw` on a page the model says
> fits.
>
> It did change six refusals, so I spent the renders: **`59_landscape_mixed_portrait` 3 -> 2 pages,
> its source**; 041122 12, Fillable 12, Prakashan 13, 330 2, price-list-right 2, all unchanged. One
> Google page, bought with twenty non-refused documents' bytes moved and not measured. That is
> displacement bought for one page, which `OWNERSHIP.md` §5 forbids, so the change was reverted whole
> and the corpus rebuilt on `a8562a56bb5e7cb3`.
>
> The next arm is the same shave scoped to the LAST source page - an overrun with another page after
> it costs nothing, and `59` cleared because its surplus was on its last page.

## The txt

| | |
|:--|:--|
| Measured | **23.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | is the eq-matrix shortfall in its table rows? measur | 06:32 | - | - |
| `00_pB-01` | which term is the 425 twips devanagari is short? the | 06:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:22 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Longest silence | **8.6 min** — from 06:23:05, after `relay: claimed the dead slot, building the tree for a page-count attem` |
| Silences over 2 min | 2 |
| Time with no tool call | **12 min of 15 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `##` |
| fix - diagnose and change the engine | **8 min** | `#################` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
