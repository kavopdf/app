# P2W Fixer - Run Report

**15 Dec 2026 · slot 11:56 → 12:21 IST · 25 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 144 documents |

## Stage A, and the two numbers that decide it

**Google refused 13, LibreOffice refused 5.** Both are above zero, so Stage A is the only work
allowed and the only row I took is `[page-count]`. Neither count moved this run.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| pass every check offered | **13** of 244 | **66** of the 231 pairs measured on both renderers |
| refused (page count) | **13** | **5** |
| not scored - page count did not match | 13 of 244 | 5 of 244 |
| measured on the engine in the tree (`514ec5c664d0e998`) | 244 of 244 | 244 of 244 |

Three measured arms were taken on `00_page_count` this run, all on the 5 LibreOffice refusals,
all refuted with numbers. The third is the one worth carrying forward: `lineRule=auto` with
`autoEm=2.15`, rendered across **all 244 documents in LibreOffice**, clears **3** of the 5 refusals
(78_mixed 2 -> 1, script-tamil-01 2 -> 1, legal-indian-court-03 3 -> 2) and **adds 3 new ones**
(405_sheet_music_lyrics, 64_newspaper_uneven_columns_ad_boxes, Prakashan_Print_Fidelity_Handbook -
the 10 -> 11 the 15 Dec note predicted). 5 refused before, 5 after, three swapped each way: net zero
and three documents worse, which the no-document-gets-worse rule forbids, so it was not landed. The
three clears are real; the next run's job is to scope the construct so it reaches them without the
three it breaks.

The Google leg is no longer blind. The 244-document Google re-measure landed at 06:10Z in four
committed batches (60, 120, 180, 244) and `gverify.py --report` now reads 244 of 244 on the tree
engine, up from 0 of 244 when this run started. That was not my work - see the slot section below.
## Progress

| Check-instances passing | **9231** of 10058 (91.8%) on 231 documents |
| Check-instances still failing | **827** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - gate snapshot: taken 2026-12-07 17:06 (187 h ago) vs the gate is answering with a snapshot older than two days; charter: FIXER-BRIEF says: today       13 clean of 228 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       13 clean of 231 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-109.63%** — mean 6.71 → 14.07 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **231** re-measured on this engine - **0** of the 231 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **13** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## The slot this run inherited was dead on the evidence, and the evidence was wrong

The relay found the fixer slot claimed at 05:30:00Z, beating twice (05:37:33Z and 05:39:09Z,
`corpus-slice: 1 of 1 converted`) and then silent. I watched the beacon every 55 s from 05:54Z:
15.3, 18.7, 23.3, 28.0, 32.7, 37.4, 42.1, 44.0, 45.9 minutes of silence - past
`CLAIM_STALE_MIN = 45`. I released it at 06:26Z, wrote the reason into `BLOCKERS.md`, and claimed at
11:56 IST.

**The run was not dead, and it was not silent either.** `TIMELINE.jsonl` records it beating at
11:29:29, 11:33:06 and 11:36:29 IST - "gverify: 60 of 244 measured and committed", "120 of 244",
"180 of 244" - and `round.py` refused every one of them with `heartbeat from a run that does not hold
fixer`, because `owned_slot()` found no sandbox-local claim marker in `/tmp` to match the committed
claim. Between 05:39 (beats landed on the beacon) and 05:59 (beats refused) the only thing that
changed was that marker, which is what a pod restart does. So a run measuring 244 documents through
Google had its beats thrown away, its beacon froze at 05:39, and the 45-minute window reaped it.

That is the defect, and it is written up with the evidence table in
`FINDINGS/A-RESTART-DISOWNS-THE-RUNS-OWN-CLAIM-AND-EVERY-BEAT-AFTER-IT-IS-DISCARDED-15DEC-agent.md`.
The release itself was the right call on the evidence a relay could see; the evidence was the
failure. My own first heartbeat this run was refused the same way, which is correct for a sandbox
that has not claimed yet - and indistinguishable, from outside, from the case above.

## What remains, in order

1. **A missing claim marker must not disown a live claim.** `OWN_CLAIM_DIR` defaults to `/tmp`,
   which a pod restart wipes: after it, every beat from a run that does hold the claim is refused
   and the run is reaped while it works. Land the two test cases named in the finding ("marker
   deleted, claim live, beat must land" and "marker deleted, claim stale, beat must not land") and
   the re-establish path. A beat per batch in `gverify.py` is still worth adding, and would not have
   saved this run.
2. The 5 LibreOffice refusals, as diagnosed below. `78_mixed` is a flow paragraph placed below the
   text bottom with `w:before="277"`; zeroing that gap gives 1 page, and so does writing its floored
   `w:line="13" lineRule="auto"` as `exact` - the floored-line construct is the next arm, not the
   footer-part transform (`footPart()` declines at `DocxWriter.java:2854` on a 4 %-of-sheet proxy,
   and a real footer part still renders 2 pages). `script-tamil-01` and `legal-indian-court-03` are
   a split table and answered to arm 3; the two account forms answered to nothing yet.
3. The previous run's scoped advance-box arm (`140c368bd`, kept, gated and off) still measures
   Google 13 -> 7 with 0 worse and LO unchanged. Landing it as default needs the 210-document
   one-sheet render - a 40-minute measurement that item 1 makes survivable.
4. The multi-sheet family (9, 9 and 10 sheets) needs `MULTI-SHEET-CELL-BOX`; the auto construct is
   measured non-monotonic there and must not be applied to it.
## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:01 | **reverted** | 0/5 | fitreserve=300 (15 pt) on the 5 LO page-count refusals: word/document.xml changed 5 of 5, LO page count identical 5 of 5 (041122 10, Fillable 10, 78_mixed 2, script-tamil-01 2, legal-indian-court-03 3 |
| 12:21 | **reverted** | 0/5 | pitchinline=1 (the whole pitch into w:line, before=0) on the 5 LO page-count refusals: LO page count identical 5 of 5 - 041122 10, Fillable 10, 78_mixed 2, script-tamil-01 2, legal-indian-court-03 3. |
| 12:21 | **reverted** | 0/5 | lineRule=auto + autoEm=2.15 on the FULL corpus, LO leg only: clears 3 of the 5 LO refusals (78_mixed 2->1, script-tamil-01 2->1, legal-indian-court-03 3->2) and ADDS 3 new ones - 405_sheet_music_lyric |

## Why nothing moved, in this run's own words

> Three arms were measured on `00_page_count` this run and all three were refuted on the leg that
> decides them. None of them was a guess; each was aimed at a mechanism the code or a previous
> measurement names, and each was measured before and after on the full set it could affect.
>
> ARM 1 - `-Dp2w.fitreserve=300`. The engine squeezes a page when its flow exceeds
> `pageBudgetTw - fitReserveTw`, the default reserve is 96 twips (4.8 pt), and the code's own note
> calls 300 "the first value that holds" on bank-statement-5-pages. Measured on the 5 LO refusals:
> `word/document.xml` changed on 5 of 5, LO page count identical on 5 of 5 (041122 10, Fillable 10,
> 78_mixed 2, script-tamil-01 2, legal-indian-court-03 3). It moves every document's bytes and no
> document's page count - a regression risk with no payoff.
>
> ARM 2 - `-Dp2w.pitchinline=1`. The engine writes the pitch as `before` plus a hairline `w:line`;
> this construct puts the whole pitch into `w:line` and leaves `before` at zero. Measured: LO page
> count identical on 5 of 5. A reader that honours `lineRule="exact"` lays the same pitch wherever
> the number sits, so this construct cannot reach an overrun at all.
>
> ARM 3 - `-Dp2w.lineRule=auto -Dp2w.autoEm=2.15`, and this is the one worth carrying forward.
> Measured on the FULL corpus, all 244 converted and all 244 rendered in LibreOffice: it clears 3 of
> the 5 LO refusals - 78_mixed 2 -> 1, script-tamil-01 2 -> 1, legal-indian-court-03 3 -> 2 - and it
> adds 3 new ones: 405_sheet_music_lyrics, 64_newspaper_uneven_columns_ad_boxes and
> Prakashan_Print_Fidelity_Handbook, the last being the 10 -> 11 the 15 Dec note predicted. Five
> refused before, five after, three swapped each way. Net zero with three documents worse is not a
> fix and the no-document-gets-worse rule forbids landing it. The three clears are real, and the next
> run's job is to scope the construct so it reaches those three without breaking the other three.
>
> WHY THE LO REFUSALS ARE NOT ONE MECHANISM, measured on the rendered page. On
> 78_mixed_english_devanagari_line the last block on sheet 1 has ink from y=804.3 to y=815.3 pt on an
> 841.9 pt sheet - about 27 pt below the text bottom - and the final line is on sheet 2 at y=55.2. The
> engine's own charge for that page is `flowTw=14659 budgetTw=16836 overTw=-2177`: it believes the
> page fits by 108 pt, so the undercharge is in the model, not in the shave. The other two clears
> (script-tamil-01, legal-indian-court-03) spill table rows and a restarted letterhead, so they are a
> split table and not a spilled line, and they answered to a different construct - which is exactly
> what arm 3 shows by moving them and not the two account forms.
>
> WHAT THE FOOTER QUESTION TURNED OUT TO BE, measured by the second agent. The spilled line IS an
> ordinary flow paragraph, not a footer part: there is no `word/footer*.xml` in the package and zero
> `w:footerReference` in `word/document.xml`. It is the last top-level `<w:p>` emitted by
> `DocxWriter.flowFromBox()` (`DocxWriter.java:6557`, spacing at `6587`) with `w:before="277"`.
> `footPart()` would have moved it into a real `w:ftr` part, and it declined at `DocxWriter.java:2854`
> - `if (before < (int)(0.04 * pageHeightTw)) return xml;` - 277 tw against a floor of 673 tw. The
> code's own foot-band test (`inFootBand`, 0.90 of the sheet, `:617-621`) says this line IS in the
> foot band (it sits at 0.955-0.968 of the sheet); only the `w:before` proxy disagrees. And the fix
> that follows from that is NOT sufficient: putting the line into a real footer part still renders 2
> pages, because the body's last line is then pushed over instead. What does give 1 page, measured:
> zeroing the footer paragraph's own 277-tw gap, or writing its floored `w:line="13" lineRule="auto"`
> as `exact`. So the next arm is the floored-line construct, not the footer-part transform.

### The run before this one said

> The one attempt this run was refuted on the LO leg before it reached Google, and the diagnosis below
> is the part worth keeping.
>
> WHAT WAS TRIED. `-Dp2w.fitreserve=300` on the 5 LibreOffice page-count refusals. The guard is the
> engine's own squeeze: it shaves gaps when a page's flow exceeds `pageBudgetTw - fitReserveTw`, and
> the code's own note says 96 twips (4.8 pt) is the default while 300 (15 pt) is "the first value
> that holds" on bank-statement-5-pages. So the hypothesis was: the LO refusals are the same
> undercharge, and a bigger reserve buys the missing line.
>
> MEASURED, both legs of the one leg that decides it. `word/document.xml` changed on 5 of 5 documents
> (the reserve did fire) and the LibreOffice page count was identical on 5 of 5:
> 041122-Account_Opening_Form 10, Account_Opening_Form_Fillable_filled 10,
> 78_mixed_english_devanagari_line 2, script-tamil-01 2, legal-indian-court-03 3. A change that moves
> every document's bytes and no document's page count is a regression risk with no payoff, so it was
> not kept. It is refuted as a page-count fix, not as a mechanism: the reserve fires, it just cannot
> reach the overflow.
>
> WHY IT COULD NOT REACH IT, from the rendered page. On 78_mixed_english_devanagari_line the last
> block on sheet 1 has ink from y=804.3 to y=815.3 pt on an 841.9 pt sheet - about 27 pt BELOW the
> bottom of the text area - and the final line ("कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९") is on
> sheet 2 at y=55.2. The flow is not one line over the paper; the engine placed a line past the
> bottom margin and LibreOffice answered with a page break. `shaveToFit()` cannot repair that: it
> takes the page's LARGEST `w:before`, which on this page is the top margin, so it would translate
> every line upward rather than remove the overrun - the same trap the 10 Dec very-long-single-
> column-table note records.
>
> WHAT THE NEXT RUN SHOULD TRY, in order: (1) the same measurement on the other four refusals, to see
> whether they share the "line placed below the text bottom" shape or are genuine content overflow -
> script-tamil-01's sheet 2 carries table rows and a note, legal-indian-court-03's sheet 2 carries a
> paragraph and sheet 3 restarts the letterhead, so those two look like a split table, not a spilled
> line, and they need a different arm; (2) for 78_mixed, whether the spilled line is the footer
> paragraph and whether it is written into the flow at an absolute gap instead of into the section's
> footer, which is the general rule that would fix it - a footer belongs inside the bottom margin,
> never in the flow.

Accounts share 32% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **43 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | which function in gverify.py must beat, and does a b | 12:12 | - | - |
| `00_pB-01` | is the spilled line on 78_mixed a flow footer or a f | 12:12 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:56 → 12:21 · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 81 |
| Longest silence | **11.3 min** — from 12:01:30, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 2 |
| Time with no tool call | **15 min of 25 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#########` |
| build - compiling the engine | **3 min** | `#####` |
| fix - diagnose and change the engine | **4 min** | `######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 230 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
