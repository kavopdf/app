# P2W Fixer - Run Report

**14 Dec 2026 · slot 06:22 → running IST · 9 min**


## Stage A - the two refusal counts that decide it

| | |
|---|---:|
| Stage | **A** - refusals are not zero, so nothing else runs |
| **Google refused (page count)** | **16** of 244 |
| **LibreOffice refused (page count)** | **7** of 244 |
| **Google clean - every check offered** | **13** of 244 (13 of the 228 scored pairs) |
| **LibreOffice clean - every check offered** | **66** of the 228 pairs |
| Pending rows | **238** |
| Patches in hand | **1** built, **0** landed (reverted) |
| Rows closed | **0** |
| Attempts | **1** - attempt 43 on `00_page_count` |

Google is the primary renderer and the number that matters; the LibreOffice line is the second gate
and is quoted beside it, never alone. The slot was recovered from a dead claim first: the beacon on
origin had not beaten for 187.7 minutes while the claim stamp read 40, and the evidence is in
`BLOCKERS.md`.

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
| **Self-check** | **4 disagreement(s)** - .txt age: measured 23.2 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (43 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

### The run before this one said

> The arm was the reserve. `DocxWriter` pays 20 pt of reserve on a rewritten page only when the
> rewrite itself still overruns the sheet, so a rewrite that lands *under* is emitted with nothing
> shaved. I widened it to every page the rewrite touched, on the code's own argument that such a
> page already refuses in Google. Built, converted all 244, rendered LibreOffice on all 244 and
> Google on all 16 refusals.
>
> **Google: 0 of 16 cleared.** Every document came back at its HEAD page count - 14, 2, 2, 2, 2, 3,
> 14, 19, 2, 2, 2, 2, 2, 2, 2, 2. LibreOffice: refusals 4 -> 3, one page-count change in the whole
> corpus (`newsletter-3col-header-footer` 2 -> 1). The price was 48 of 244 `document.xml` changed,
> 32 of them documents that do not refuse. That is the trade OWNERSHIP 5 forbids, so it was reverted
> whole and the corpus rebuilt.
>
> Then I measured *why* a 20 pt reserve buys nothing, and it is the number worth keeping. For the
> thirteen single-sheet refusals, the writer's own post-rewrite height against the height Google
> actually laid (the 13 Dec `refusal-map.py` render, same engine, same bytes):
>
> | document | model | Google | short by |
> |:--|--:|--:|--:|
> | 300_prescription_rx | 833.2 pt | 873.9 pt | 40.7 pt |
> | itr-computation-with-slab-table | 854.0 pt | 949.6 pt | 95.6 pt |
> | 330_cad_drawing_sheet | 587.3 pt | 728.2 pt | 140.9 pt |
> | script-devanagari-heavy-08 | 775.4 pt | 925.6 pt | 150.2 pt |
> | price-list-2col-dense-right-aligned | 761.5 pt | 977.9 pt | 216.4 pt |
> | price-list-right-aligned-amounts | 809.4 pt | 1041.0 pt | 231.6 pt |
> | bus-timetable-station-left-times-right | 696.8 pt | 956.4 pt | 259.6 pt |
> | 363_warranty_card | 823.2 pt | 1284.2 pt | 461.0 pt |
> | eq-matrix-05 | 416.2 pt | 1035.8 pt | 619.6 pt |
> | newspaper-2col-fullwidth-headline | 833.7 pt | 1661.7 pt | 828.0 pt |
>
> **The shortfall runs from 41 pt to 828 pt - a factor of twenty.** A reserve is one number and the
> shortfall is not, which is why 20 pt bought nothing here and 120 pt bought two documents on 12 Dec
> for 72 documents' bytes. The size is not the lever, and this table is the arithmetic that says so.
>
> I also refuted two "missing term" hypotheses against the bytes before spending a render on them:
> the Google line excess IS charged on cell paragraphs (`cellExcessTw = cellLines *
> googleLineExcessTw(cellSz)`, per row, 1729 twips = 7 rows at 11 pt on script-devanagari), and a
> single-paragraph cell IS charged (line 9516). What is left is the size of the term, not its
> presence: `googleLineExcessTw(11)` charges 12.3 pt a line where Google lays 17.1 pt on that
> document.
>
> One verification worth recording: a full 244-document LibreOffice render of the tree's own build
> reproduced the store's four page-number refusals exactly (10, 10, 2, 2), so the LO leg is current
> and the store is trustworthy on this class.
>
>
> The atLeast arm is refuted, so this run did not re-run it. What it did instead was stop trusting
> the numbers the class is measured against, and two of them did not survive.
>
> FIRST: a HEAD control render of all 16 Google refusals, today, through Drive, with unique names and
> two separate suffixes. 13 of the 16 came back exactly as the store said, and all 13 are one-page
> documents Google lays as two - so the class is not a scattering of causes, it is one page that is one
> line too tall, thirteen times.
>
> SECOND: the other three did not come back the same. 041122-Account_Opening_Form rendered 14 pages
> today where the store held 12; Account_Opening_Form_Fillable_filled 14 against 12; Prakashan 19
> against 13. The document.xml inside yesterday's release asset and inside today's build is
> byte-identical (md5 d630223987a8ce25b04cfd80148501b8 and 036d731247242c7f0503c8fadd123ae4), so this is
> not a build difference and not a stale name: the same bytes rendered on two days give different page
> counts, and today's number repeated twice. Yesterday's "fresh" 12/12/13 is not more trustworthy than
> today's 14/14/19, and any arm measured against either is measuring the instrument.
>
> That is why the store's three counts were corrected by tool (pagecount-fix.py, with both renders and
> the md5 equality in the provenance) rather than left alone, and why the next measurement on those
> three is a repeatability test - render one of them three times in one slot - not another engine arm.
>
> THIRD, and this is the part that says where the next lever is: the judge/owed table for all 16, taken
> with -Dp2w.debugFlow=1 -Dp2w.debugBudget=1. It shows the rewrite landing 172 twips UNDER budget on
> 300_prescription_rx and Google still breaking the page; autoScopeTw reading total=0 on nine of the
> thirteen because the cell term is zeroed whenever the box term is zero; and the gaps already exhausted
> (FOOTERGAP gave=0 on 300 and 330, gave=1088 then no payment at all on price-list-2col). A page with no
> gap left cannot be shaved into fitting, so the next lever has to reduce the charge, not move a gap.
>
> The one arm built and measured was -Dp2w.autoEm=1.18, the measured Google line box against the default
> 1.15. It moves the judged sum the wrong way - 16664 to 16605, 59 twips - because the constant is
> consumed as pitch minus box. Reverted, with no Google render: the model's own number refuted it first.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **23.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 06:22 → running · 9 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **8.6 min** — from 06:23:05, after `relay: claimed the dead slot, building the tree for a page-count attem` |
| Silences over 2 min | 1 |
| Time with no tool call | **8 min of 9 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `##` |
| fix - diagnose and change the engine | **8 min** | `####################` |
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
