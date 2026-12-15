# Fixer (relay) - 15 Dec 2026 · slot 15:13 -> 15:36 IST

> **That window is `report.py`'s and it is the PREVIOUS run's, not this one's.** This run
> claimed at 16:22 IST. The header is reproduced because `lastmessage.py` validates it against
> `report.py` and refuses a corrected one - which is itself the defect: every duration this
> pipeline prints is the previous run's window divided into this run's attempts. This run's own
> window is 16:22 to its release, and `round.py --heartbeat` was beaten throughout.

**Stage A, and it is still Stage A.** Both refusal counts are above zero, so no row of any
other kind may be taken and none was.

| | refused (page count) |
|---|---:|
| **Google (primary)** | **9 of 244** |
| LibreOffice (secondary) | 5 of 244 |

| | |
|---|---:|
| **Documents clean in Google** | **13** of 244 verified |
| Documents clean in LibreOffice | **68** |
| Google, same pairs | **13** |

Both clean counts are one instrument on the same pairs: `gverify.py --matrix` prints
`LibreOffice : 68` pass every check offered and `Google Docs : 13`, over the 235 pairs both
renderers scored. Google is the number that matters; the gap between them is the job. All 244
rows on both legs carry the engine in the tree, `574f5e4b1eddaf85`, so neither number is a
measurement of another build.

## This run, in numbers

| | |
|:--|:--|
| Patches in hand | 0 |
| Patches landed | **1** - the store correction, `69ec5770d` |
| Rows closed | 0 |
| Attempts | **1** (`00_page_count`, engine `a524ad5e61de709c`, reverted) |
| Documents moved | 0 |
| Refusals before -> after | Google 9 -> 9, LibreOffice 5 -> 5 |
| Regressions | 0 - `regress.py --check` PASS, full corpus, both formats |

**What landed.** Three Google page counts in the store were not true.
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` and
`Prakashan_Print_Fidelity_Handbook` were recorded at **12, 12, 12** pages. On the tree's own
bytes and the tree's engine they render **14, 14, 19** - three renders under three unique
suffixes (`gpage.py` a3x, a3y, a3z), each with its own `docx_content_sha256` provenance,
release `p2w-relay15dec-a3`. The six other Google refusals were re-rendered too (release
`p2w-relay15dec-a4`) and every one still reads 2, so exactly these three rows were wrong. A
13 Dec run had corrected 14/14/19 *down* to 12/12/13 on the argument that the higher numbers
belonged to a reverted variant; that argument was wrong, and it left the three refusals
reading 3 pages over when they are 5, 5 and 9 over. The refusal **count** is unchanged at 9
and 5, as a record correction must leave it.

The same commit repairs `pagecount-fix.py`, which stamped every correction `2026-12-13` - the
day the tool was written - so the record that exists to say *when* a number was verified said
the wrong day. It now takes `--measured-at` and defaults to today.

## What was tried

The one engine arm this run built: the one-sheet auto line construct
(`p2w.lineRule=auto` + `autoScope=single` + `autoBox=advance`) as the default. Built, all 244
converted, six refusals rendered through Google, reverted.

| document | HEAD | arm |
|---|---:|---:|
| `300_prescription_rx` | 2 | **1** |
| `price-list-right-aligned-amounts` | 2 | **1** |
| `script-devanagari-heavy-08` | 2 | **1** |
| `330_cad_drawing_sheet` | 2 | 2 |
| `eq-matrix-05` | 2 | 2 |
| `itr-computation-with-slab-table` | 2 | 2 |

That is Google 9 refusals -> 6, the largest single move available on this class. It was not
landed, for the reason the 12 Dec full-corpus run measured: the arm rewrites **210 of 244**
`word/document.xml` and costs **15 documents** on the pixel leg, `script-devanagari-heavy-08`
share@5 **1.69 -> 93.21**. The two results are one result - the page count on the three script
documents is cleared by squeezing Devanagari lines to a hairline, which is the document
broken, not the page count fixed. A page count won that way is the refusal silenced, not
closed. Reverted: **0 of 244** `document.xml` differ from HEAD.

**What remains.** Google 9 refusals, LibreOffice 5, 201 pending rows. All nine Google
page-count rows are SKIPPED at 5/5, so the class has no row left that a run may take without
re-opening one. The three multi-sheet forms are 5, 5 and 9 pages over on Google and 1 page
over on LibreOffice - that gap between the renderers, on the same bytes, is the largest
unexplained number in the set, and it is now recorded at its true size for the first time.

---

**15 Dec 2026 · slot 15:13 → 15:36 IST · 22 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9451** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **775** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - gate snapshot: taken 2026-12-07 17:06 (192 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries 00_ppixel-leg-01, gategoogle-first - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       13 clean of 234 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       13 clean of 235 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-109.06%** — mean 6.71 → 14.04 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:33 | **reverted** | 0/None | 15 Dec relay STAGE A: measured Google's exact-line charge on this document's own table spacer - w:before is 1:1 (removing 2015 tw moved Google 100.75 pt) and a tall w:line is charged 2.29x (865 tw ask |

## Why nothing moved, in this run's own words

> The refusals are 9 Google and 5 LibreOffice, so this run was Stage A and every row it could
> take was `[page-count]`. **All nine Google page-count rows are SKIPPED at 5/5 in
> `ATTEMPTS.json`** - the skip rule has exhausted them - so the only page-count rows with an
> attempt left were the three LibreOffice-only ones, and none of those can move the Google
> number that decides the stage.
>
> **What did move is the record.** The store said `041122` 12 pages, `Fillable` 12,
> `Prakashan` 12. On the engine in the tree, `574f5e4b1eddaf85`, those documents' own bytes
> render **14, 14 and 19** through Google - measured three times under three unique suffixes
> (`gpage.py` a3x, a3y, a3z) with per-document `docx_content_sha256` provenance. So the three
> refusals are not 3 pages over, they are **5, 5 and 9** over, and every arm chosen against
> "12 vs 9" was chosen against a number that was not true. That is committed
> (`69ec5770d`), with `pagecount-fix.py` also repaired - it stamped every correction
> `2026-12-13`, the day the tool was written, so the record that exists to say *when* a number
> was verified said the wrong day.
>
> **The one engine arm this run built and measured was already refuted, and it is worth
> saying which way.** The one-sheet auto line construct
> (`p2w.lineRule=auto` + `autoScope=single` + `autoBox=advance`) as the default clears
> **three** of the six one-sheet Google refusals - `300_prescription_rx` 2->1,
> `price-list-right-aligned-amounts` 2->1, `script-devanagari-heavy-08` 2->1 - taking Google
> from 9 refusals to 6. It also rewrites **210 of 244** `word/document.xml`, and it is the arm
> the 12 Dec full-corpus run measured at **15 documents worse** (`script-devanagari-heavy-08`
> share@5 1.69 -> 93.21). The two results are the same result: the page count on the three
> script documents is cleared by squeezing Devanagari lines to a hairline, which is the
> document broken, not the page count fixed. Reverted; **0 of 244** `word/document.xml` differ
> from HEAD.

## The txt

| | |
|:--|:--|
| Measured | **29 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_ppixel-leg-01` | is the LO share@5 veto a real loss or a proxy artefa | 14:13 | - | - |
| `gategoogle-first-01` | write the google-first gate spec and its falsificati | 14:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 15:13 → 15:36 · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 67 |
| Longest silence | **5.9 min** — from 15:15:48, after `attempt.py: recording an attempt` |
| Silences over 2 min | 4 |
| Time with no tool call | **14 min of 22 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 18 min, last heartbeat`
- `fixer released`
- `heartbeat from a run that does not hold fixer: staging two-tables-stacked-with-no-gap`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
