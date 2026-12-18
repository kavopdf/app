# P2W Fixer - Run Report

**19 Dec 2026 · slot 00:55 → 01:50 IST · 55 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 10.8 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 11 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:041122-Account_Opening_Form` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:33 | **reverted** | None/None | arm A: HEAD baseline re-measured through the documented Drive route - Google 12, LO 9, source 9 (control reproduces the store) |
| 01:34 | **reverted** | None/None | arm B: remove 2581 of 2653 anchored shapes (97%) - Google 12 -> 12. Google does not charge per anchored shape |
| 01:34 | **reverted** | None/None | arm C: every trHeight hRule atLeast -> exact (88 rows) - Google 12 -> 12. Google ignores hRule=exact and grows the row to its content |
| 01:34 | **reverted** | None/None | arm D: remove all 88 cantSplit - Google 12 -> 12. An unsplittable row is not what displaces the page |
| 01:34 | **reverted** | None/None | arm E: -Dp2w.pitchinline=1 through the full post-merge path - Google 12 -> 17. Refuted, and worse |
| 01:34 | **reverted** | None/None | arm F: delete all 26 tables - Google 12 -> 9. The three surplus pages are the tables, nothing else in the document |
| 01:34 | **reverted** | None/None | arm G: zero w:before on all 485 cell paragraphs - Google 12 -> 11. One of the three surplus pages is cell before |
| 01:37 | **reverted** | None/None | arm H: cell before=0 AND 88 trHeight hRule=exact together - Google 12 -> 11, identical to arm G, so exact adds nothing. Cell margins are 0 on all 26 tables, so padding is not the rest |
| 01:48 | **reverted** | None/None | arm I: every trHeight v -> 15*floor(v/15)-8 (the Google 0.75pt row staircase, laidTw(d)=(round(d/15)+1)*15) - declared 1961.3 -> 1902.0 pt, Google 12 -> 10. FIRST ARM IN FOUR RUNS TO CLEAR MORE THAN O |
| 01:48 | **reverted** | None/None | arm J: one bucket lower, v -> 15*floor(v/15)-15 - Google 12 -> 10, identical to arm I. The row-height gain saturates at 10 |
| 01:48 | **reverted** | None/None | arm K: arm I + arm G (cell before zeroed) - Google 12 -> 10, identical to arm I alone. The last page is neither the row height nor the cell before |

## Why nothing moved, in this run's own words

> The three page-count refusals are not three defects. They are one: the engine writes text into a
> table cell at a size and a measure the page never used, and Google lays the extra lines while the
> row is `cantSplit` and `atLeast`, so the row grows and the table spills.
>
> Measured on 041122-Account_Opening_Form, Google's export of this build's own bytes: the FORM NO.60
> table's rows 17-21 are declared 29.1 / 41.0 / 41.0 / 40.8 pt and laid 52 / 73 / 58 / 57 pt. The
> growth is one cell per row - a 456 twip (22.8 pt) trailing column carrying a truncated copy of the
> description at 1 pt, which Google lays as 8-9 lines of 2.7 pt each where the model charges 24 twips
> (1.2 pt) a line. 92 such cells exist in the corpus and every one of them is in these two documents.
> LibreOffice charges the same 1.2 pt and does not grow, which is why this is 9 sheets there and 12 in
> Google: the LO leg cannot see this class at all.
>
> The arm that followed from that diagnosis - `w:noWrap` on every cell set below 2.5 pt - changed the
> bytes and moved no page: 14 / 14 / 19 before and after, measured in Google on this pod's own build.
> So the wrapping is not what charges the row; the cell's CONTENT is. The next form must ask why a
> truncated copy of the description is written into a rule sliver at all, not how to stop it wrapping.
>
> And the control itself is in doubt: the store's numbers reproduce from the cache (12 / 12 / 11) while
> a clean build of the same source renders 14 / 14 / 19 in Google. `cache-vs-build.py --all` reports
> 187 of 244 cached .docx rebuilding to the cache and 57 not. Until the pipeline names which binary the
> cache is, every page-count arm is judged against a document nobody can rebuild - which is the
> mechanical reason this class has survived four runs.

### The run before this one said

> Nothing became clean, but the document moved, and it moved further than in any of the four
> runs before this one.
>
> Three runs had measured the **paragraph** population on these refusals - paragraph marks on the
> empty in-cell fillers, a real 1 pt run in them, and the declared `w:line` of the tail paragraphs.
> All inert. The 23:57 run closed pointing the next run at "a construct that changes how many lines
> Google lays", and the obvious candidate was the 2653 anchored shapes.
>
> Arm B killed that: 97 % of the shapes removed, Google still 12.
>
> Arm F answered it instead. Delete the 26 tables and nothing else and Google renders the source's
> 9 pages. Every previous arm had been measuring a population that contributes none of the surplus.
>
> Arm G found a third of it: 681 cell paragraphs carrying 4461 pt of `w:before` on rows declared
> `hRule="atLeast"`. 12 to 11.
>
> The second agent then found the law the engine already writes down at `DocxWriter:109`:
> `laidTw(d) = (round(d/15) + 1) * 15`. Google lays every declared `w:trHeight` at the next 0.75 pt
> lattice point plus one pixel, so it never lays a row at or below its declaration - +62.95 pt over
> this document's 88 rows, against 47.2 pt of room on the two segments that are 99.4 % and 95.0 %
> full.
>
> Arm I applied that: declare 8 twips under the lattice point. **12 to 10 pages.** First arm in
> four runs to clear more than one surplus page.
>
> It is not 9, so the row is open and nothing is claimed as fixed. Arms J and K bound what is left:
> a further bucket buys nothing, and the cell `before` does not compound with it. One page is still
> inside the tables and is neither the row height nor the cell `before` - and that, with the lattice
> rule ready to land at `DocxWriter:9560` / `:9643-9646`, is the next run's start.
>
> No engine change is in hand, because the lattice rule touches 152 of 244 documents and the Google
> leg for that cannot be measured in one slot. Landing it unmeasured is the failure mode OWNERSHIP
> names first.
>
>
> Nothing moved because the mechanism was in the wrong population, and this run's job was to
> find out which one.
>
> Three runs before this one measured the **paragraph** population on these three refusals:
> the paragraph mark on the empty in-cell fillers, a real 1 pt run in the same fillers, and the
> declared `w:line` of the tail paragraphs. All three were inert. The 23:57 run closed with the
> conclusion that what is left is "a construct that changes how many lines Google lays, not how
> tall each one is" - which is right about the construct and pointed the next run at the obvious
> candidate, the 2653 anchored shapes.
>
> Arm B killed that: 97 % of the shapes removed, Google still renders 12.
>
> Arm F answered it instead. Delete the 26 tables and nothing else, and Google renders exactly
> the source's 9 pages. So the surplus sheets are the tables, and every previous arm was measuring
> a population that contributes none of them.
>
> Arm G found the first third of it: the 681 cell paragraphs carry 4461 pt of `w:before` between
> them, on rows declared `hRule="atLeast"` that Google grows to its own content. Zeroing it takes
> 12 to 11. Arm C and arm H say Google ignores `hRule="exact"`, so the row cannot be pinned from
> the declaration - the content has to get shorter. Arms D and H say `cantSplit` and cell padding
> are not it either.
>
> That leaves two pages, and the arithmetic says where they are: declared segment 7 is 836.5 pt of
> 841.9 and segment 8 is 800.1 of 841.9, so both spill on any growth at all. The cell `before` is
> one page; the other two are inside the tables and are not the row declaration, not `cantSplit`,
> not cell margins, and not the shapes.
>
> No patch is in hand, and none is claimed. What is in hand is the localisation, and it is the
> first time this document has been pinned to one population in four runs.
>
>
> Three arms, all refuted, and the refutations are the result rather than a failure to produce one.
>
> The class asks a question that the docx cannot answer: how many line boxes Google will lay on a
> page. This run answered it two ways and both say the same thing.
>
> **The declared pitch is not the number.** Arm 3 took 5.6 pt of declared height off a page the prior
> run had measured as 2.0 pt over its sheet, and the Google render did not move at all — every one of
> the twelve sheet content bottoms was identical to the HEAD leg to 0.1 pt. Google lays its own
> 1.18 em line box whatever `w:line` says in this range. So every arm that doses the declared pitch
> — bucket, shave, reserve, gap, `autoSlack`, `autoEm` — was dosing a number Google never reads. That
> is why eight previous attempts each moved the count by exactly one page and none cleared it.
>
> **The empty paragraphs are not the number either.** Arms 1 and 2 tried to cheapen the 173 empty
> in-cell filler paragraphs, by the paragraph mark's `w:sz` and then by a real 1 pt run. Both returned
> 12. And the census showed why there was nothing to gain: 172 of the 173 are the cell's only
> paragraph, so the DOCX schema requires them, and the suggestion this run was handed ("merge the
> in-cell spacers") had nothing to merge.
>
> **What the arithmetic leaves.** Source page 7 of 041122 lays out at ~1121 pt in Google against an
> 842 pt sheet — 1.33 sheets — while LibreOffice fits the same content in 829.5 pt. The gap is the
> line-box model, on every line, and the engine already models it exactly (`googleLineExcessTw`,
> `DocxWriter:6486`). It is deliberately kept out of the page-break test because putting it in
> rewrote 183 documents of the 233 that fit today (`DocxWriter:1980`). So the pipeline is not missing
> a measurement; it is declining to act on one it has, for a reason it measured.
>
> That is the honest state of the class: clearing these three needs a construct that changes **how
> many lines Google lays**, not how tall each one is — and the two routes to that are fewer lines or a
> smaller em, both of which the 42 checks read as fidelity loss. Nothing this run tried could have
> closed a row, and the run says so rather than dressing three inert probes as progress.
>
>
>
>
>
>
> The arm was not wrong; the control was. I built same-baseline fragment grouping, converted the three
> refusals, and measured Google twice under unique names - the arm at 14/14/19 and a control built from
> the same tree with no arm at 14/14/19. A neutral arm cannot close a gap, so nothing moved.
>
> But the control was supposed to read 12/12/11, which is what the store says. It did not, and a clean
> build of the same engine hash emits different bytes (1452 paragraphs against 1273). So no arm on this
> class can be judged until the control is re-measured on the bytes the tree actually builds. That is
> what this run hands the next one: cache-vs-build.py, which converts and compares, and a rate - 3 of 4
> on the refusals, 2 of 14 at random.
>
> Accounts share 9% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 27% of their significant words - a different account (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 10.8 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagestructure-census-01` | What in the 041122 docx produces the 3 surplus Googl | 01:49 | 01:49 | not recorded |
| `pagerow-height-code-01` | Why does Google lay each table row 0.4pt taller than | 01:49 | 01:49 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 00:55 → 01:50 · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 47 |
| Longest silence | **21.9 min** — from 00:55:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **50 min of 55 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **8 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `################` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `found corpus cache built by stale classes, not the tree engine - force rebuilding`
- `probing whether Google charges per anchored shape (2653 shapes ~ 2.6 sheets)`
- `writing the finding: the 3 surplus pages are the tables, not the line boxes`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN (relay 21:15, all with controls in one Drive pass, gpage-local.py on released bytes): (1) the BREAK-RUN CHARGE is REFUTED - giving a page-break paragraph's run the mark's own sz=2 (18 documents, 47 paragraphs corpus-wide) moves nothing: Google 12/12/11 unchanged, LibreOffice 9/9/10 unchanged. Google bills a break-only paragraph at its PARAGRAPH MARK. Do not spend a slot on the breaks. (2) THE ANCHOR CHARGE on top of it takes both forms 12 -> 11 reproducibly, and the census of that export answers the blank-sheet question: page 9 holds everything at 843.9 pt of an 842.0 pt sheet (2.0 pt OVER), the break paragraph is stranded on p10, the break pushes the panel to p11 and p10 is left empty. So the blank sheet is a 1.9-2.0 pt OVERFLOW, not a freed page - there is no freed page. A construct that takes ~2 pt off that page collapses it. NOT LANDED: it buys 11 and never 9, and it costs 8 documents one check each (59_shape_anchor x5, 46_text_crossing_rule, 44_header_footer, 25_invisible_text), which regress.py --check refuses. Do not re-derive it. (3) FONT FAMILY NAMES ARE NOT THE WRAP COUNT - every w:rFonts names a hyphenated family (Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu); de-hyphenating every name makes Prakashan WORSE, 11 -> 13, and leaves 041122 at 12. Google resolves those names. (4) MEASURED BY SUB-AGENT B, and it corrects the previous run's reading: nine explicit page breaks lock Prakashan at 10 pages, and a variant that removes 212 pt still renders 10 in LibreOffice - so shrinking Prakashan CANNOT push LO under 10; the cost of shrinking is CONTENT, not pagination. Its hRule=exact row arm passes the page test (>=155.8 pt off Google, need 95) and is disqualified because on Google it clamps away ~155 pt of Nastaliq and Arabic cards - a hidden overflow, not a fit. NEXT ARM on the two forms: a construct that shaves a page whose laid height misses the sheet, scoped on the RENDERER-MEASURED height, not ctx.budgetTw - the writer's own budget has been the wrong number at every attempt on this document. NEXT ARM on Prakashan: the 6801 twips of Google line-box excess is >=307 pt of WRAP COUNT, which no height construct can see; the font-name route is refuted, so the remaining untested term is the table's cell width / text-extent arithmetic.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## This run (relay 19 Dec, 01:15 -> 01:45 IST)

**Stage A, and it stayed Stage A. Nothing on the corpus moved; one thing in the pipeline did.**

* **Landed** (`d25b0dd18`): `build-engine.sh` judged staleness by mtime, and a fresh clone stamps every
  source with its checkout time - so on a warm pod the previous run's arm classes read newer than
  HEAD's sources, the compile was skipped, and the corpus was converted by the arm's binary under this
  tree's stamp. It now fingerprints the engine sources by content (`out/.engine-src.fp`);
  `corpus-convert.ensure_engine_built()` asks it instead of keeping a second mtime copy of the question.
  Verified: first call compiles, second skips, a content edit compiles, the revert compiles, a bare
  `touch` correctly skips.
* **Refuted and reverted**: `w:noWrap` on the 92 table cells set below 2.5 pt (all of them in the two
  Account forms). The FORM NO.60 rows grow in Google for the reason the diagnosis says, but the
  construct moves no page - 14 / 14 / 19 before and after, `gpage.py` suffix `anw1`. Engine at HEAD.
* **The control is in doubt**: the store's numbers reproduce from the cache (12 / 12 / 11 on this
  build's own released bytes), while a clean build of the same source renders 14 / 14 / 19 in Google.
  `cache-vs-build.py --all`: 187 of 244 rebuild to the cache, 57 do not. Written up in
  `FINDINGS/19DEC-THE-CACHE-IS-CONVERTED-BY-A-CLASS-FILES-WE-CANNOT-NAME-19DEC-relay.md`, with what is
  NOT established: which of the two the app ships, and therefore whether the clean count describes the tree.
