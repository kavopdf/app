# Fixer report - 2026-12-03 14:01

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 14:01 → 15:05 IST · 1h 03m**

> **6 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **68** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 0; charter: FIXER-BRIEF says: today       54 clean of 236 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       60 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **6** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `45_char_accuracy` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `45_char_accuracy` by hand instead |

## Why nothing moved, in this run's own words

> # Six documents moved, and the instrument that moved them was already committed
>
> The headline is not "why nothing moved". Six documents moved from failing to clean in Google Docs, and
> they are the six that failed `45_char_accuracy` and nothing else.
>
> **What was chosen, and why not the suggested class.** `classpick.py` suggested `17_matched_runs` on the
> strength of an open lead. I did not take it. `18_displacement` carries the largest leverage in the corpus
> (51.8 clean documents) and 189 attempts have gone into it without landing one, and the two agents this
> run re-derived its reachable population and disagreed with the last report in both directions. A class
> that is being measured rather than fixed is not where the next attempt belongs.
>
> `45_char_accuracy` was chosen on a different criterion: **six documents failed it and nothing else.** One
> check, six documents, no geometry, no font substitution, no displacement. That is the shortest distance
> in the corpus between a document and clean.
>
> **What was found.** The instrument carries two guards for a document whose source PDF has no text layer:
> an empty-source/empty-render pair is a match, and a document with no source text abstains instead of
> being charged 0 %. Both were committed in `6fb94f1` at 15:10 IST today. The six documents were last
> measured at 03:25 IST, twenty-two hours earlier, before either guard existed. The fix had landed and
> nobody had run it - the same failure this pipeline has recorded before: a tool nobody calls.
>
> **What was measured, before and after, against an independent source first.** `pdftotext` on all six
> source PDFs reads 0 characters, and the engine's own `.txt` reads 0 characters, so the check's question
> is unanswerable on them by construction and the abstain is correct rather than convenient. The
> LibreOffice leg then read 41/41 with no failed check on all six locally, and Google - the truth - read
> 41/41 on all six after upload, export and scoring. Before: 41/42 with `45_char_accuracy` failing, on
> every one.
>
> Clean in Google: **54 to 60**. Failing check-instances: 662 to 656.
>
> **What was tried and deliberately not built.** Attempt one was the carrier-merge census, the carry-over's
> first item. The merge now runs corpus-wide for the first time - 240 of 243 converted `.docx` carry zero
> foldable carrier runs - but three still fold (65: 24, 69: 35, admit-card: 3), and none of those three
> fails `00_page_count` or is page-count refused. Folding their carriers cannot clean them, so it stayed a
> lead instead of becoming a patch. I checked that before building on it, which is the only reason it is
> not another unlandable attempt.
>
> Agent B proposed the DejaVu Serif to Libre Baskerville twin for `60_text_column_right_edge`. It is
> already refuted twice today - it trades 60 for 53 and the `SAME_FACE` entry that would make it pass is
> check-blinding. It was not run.
>
> **What blocks the table, not the work.** `rank.py` refuses to publish `benchmarks/RANKING.csv` because no
> LibreOffice per-document measurement exists on engine `e2e92d44fae74de4`. That is the same lo-leg
> blindness the 14:01 run hit, and it is why this report cannot name its own six documents in the table
> above. Running `benchmarks/p2w.py --budget 250` until it prints `measured N/N` is what unblocks it. The
> gate itself passes.

### The run before this one said

>
>
> # Why nothing moved
>
> One attempt, `18_displacement`, and the honest headline is that the fix this run was built to land is
> real in Google and refused by the proxy. Both halves are measured; neither is an excuse.
>
> **What was built.** The 00:18 run left `PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch` unmeasured on the
> corpus. It said so in its own words: "Two documents clean is measured; 'no document got worse' is
> **not**." That is what this run went to settle, because a patch that takes two documents from 40/42 to
> 42/42 in Google Docs is the goal and it was one sweep away from landing.
>
> **What the sweep found.** The patch applies clean, the engine rebuilds, and the patch is in the output -
> `412_page_labels_roman.docx` goes from `<w:pgMar w:top="0">` to `w:top="1227"` (61.35 pt, against a
> measured `med_dy` of -61.0). Its blast radius is not two documents: 226 of 244 converted `.docx` carry a
> non-zero `w:pgMar w:top`, so the change rewrites the top margin of nearly the whole corpus. That is why
> two documents could not have signed it off.
>
> The full corpus was then converted (244/244) and scored (243/243, seven slices, ~30 minutes) and
> `regress.py --check` returned **159 REGRESSION(S)** in the docx leg, txt clean. `41_coloured_headings_white_bg`
> went 2.16 -> 96.30 `share@5`; `marksheet-subject-left-marks-right` 2.15 -> 43.82; `318_court_summons_form`
> 0.00 -> 26.90. Non-negotiable 3 has no override, so the patch was reverted, `app/` and `benchmarks/`
> returned to HEAD, the corpus re-converted on `e2e92d44fae74de4`, and `regress.py --check` re-run to
> confirm **PASS**.
>
> **Why that refusal is the finding, not the failure.** The LibreOffice store scores
> `412_page_labels_roman` as **`clean`, `share@5` 0.0, `share@1` 0.0** both before and after the patch. The
> proxy cannot see a 61 pt page-top gap at all - on either side of the change. So the leg with the veto is
> blind to the defect the other leg measures, and this construct cannot be landed by any fixer until that
> is decided. That decision is the user's rule, not a fixer's judgement, and it is written down as the
> first item the next run inherits.
>
> **Two things the next run inherits that it did not have.**
>
> 1. `18_displacement`'s real reach is **14 documents, not 52**. Of the 21 that fail geometry alone, 14 are
> set in faces Google Docs actually carries and 7 are DejaVu-set; on those 7 the offset is the substitute
> face's metrics, not the engine's pitch. The class's 51.8-document leverage is not reachable, but it is
> worth roughly twice what this line first said.
>
> **CORRECTED 03 Dec (agent). This paragraph read "reach is 6 documents ... the other 15 are DejaVu-set"
> and both numbers were wrong, and inverted.** Measured four independent ways on the same 21 solo
> documents - source-PDF `get_fonts()`, the dominant span font, the `.docx` `w:ascii` faces, and the face
> of the widest line - every one returns **7 DejaVu-set / 14 non-DejaVu**. `tools/p2w-bench/dejavu_audit.py`
> on those 21 returns `n_docs_any_dejavu: 7`. The 7 are `303_discharge_summary`,
> `306_clinical_protocol_synopsis`, `320_balance_sheet_statutory`, `325_demat_holdings_statement`,
> `341_shipping_manifest`, `342_packing_list`, `403_crossword_puzzle`.
>
> The reach conclusion was understated by more than half, in the one paragraph the next run reads first
> and uses to decide whether the class is worth another attempt. It is worth one.
> 2. The **82 "regressions"** in this report are not a regression set. They are LibreOffice-only, against a
> 15 Nov baseline that records no engine, and `regress.py` already freezes them as debt. Across the 82,
> Google gained a check on 20, cleared 31, and 12 are Google-clean today - net **-31** check-instances.
> Nobody should quote them as documents that got worse.
>
> **What was not done.** No second attempt. The sweep consumed the slot's middle and the revert-and-restore
> consumed its end, so the one experiment that would have discriminated the 159 - render
> `41_coloured_headings_white_bg` in Google on the patched engine and see whether Google also moves it -
> was not run. It is the single cheapest next step in this pipeline and it is written at the top of the
> finding.
>
>
> Two things were settled, and one of them was already settled - which is the honest headline.
>
> **The carry-over's "landable form" is inert.** `PAGE-TOP-MARGIN-03DEC` says the fix is "when pageTopTw>0,
> subtract pageTopTw from every page-relative anchor offset". At HEAD `w:pgMar w:top` is hard-coded `"0"`
> (`DocxWriter.java:2454`), so `pageTopTw > 0` is never true unless the already-refuted margin carrier is in
> the same patch. Compiled with the rule alone and converted `375_attendance_register`: `word/document.xml`
> byte-identical to HEAD. `PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch` *is* that rule, refuted three
> ways at 12:00 today. The carry-over asked for a thing that cannot fire.
>
> **Then 60, and the wall the previous run had already hit.** `60_text_column_right_edge` is face
> substitution: 68 source PDFs are set in DejaVu, Google does not carry it, substitutes ArialMT 15.2 %
> narrower, and the body column's right edge stops short. I added a metric twin (`dejavuserif -> Libre
> Baskerville`) and measured five solo-60 documents in live Google - upload, copy as a Google Doc, export,
> score. Arm A, engine only: **60 passes and `53_embedded_faces` fails in its place**, `dejavuserif kept 0 %
> of 1638 chars`, 41/42 -> 41/42 on every document. Arm B, adding a `SAME_FACE` entry, gives 42/42 on all
> five - and it is check-blinding: it teaches 53 to stop noticing a real face change, which is
> non-negotiable 4. The 05:37 run today measured the same thing and refused it on the same ground, and I
> only read that text after I had measured it. So: 5 documents would pass and none of them should be counted.
>
> Nothing was kept, and nothing should have been. The tree is back on engine `e2e92d44fae74de4` with a
> matching stamp; `regress.py --check` passes. What the next run gets that it did not have: the refutation
> written down twice, and the bound on 60's real reach - the documents whose widest line is in a family the
> engine already maps to a metric-identical face, where the short edge is something the engine controls.
>
>
> # Why nothing moved
>
> The attempt was chosen because it was the last untested variant of a family the repo had already
> refuted, and the refutation's own reasoning did not cover it.
>
> `FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md` closed "declare a Google
> face for DejaVu" using **Verdana**: a serif arriving as a sans, 1.5-3.7 % wide. That breaks `SAME_FACE`
> rule 2 twice, so the file could not say whether the wall was the twin's *width* or the *rename itself*.
> A serif twin at matched prose width - `Libre Baskerville`, measured at +0.00 % against DejaVu Serif on
> 1 Dec, against Arial's -13.06 % - had never been put through a Google render. That is the variant this
> run tested, on seven documents, with `--collect` so `53_embedded_faces` was in the instrument.
>
> It is a wall, not a width. On all five targets `60_text_column_right_edge` passed and `53_embedded_faces`
> failed in its place: `dejavuserif kept 0 % of 1638 chars` on 313. The score out of the total is identical
> before and after on every document measured (41/42 -> 41/42, 46/47 -> 46/47, 45/47 -> 45/47, and the
> non-target control 40/42 -> 40/42 with `18` still there). One check swapped for another, document for
> document. Nothing became clean; nothing got worse in count.
>
> The reason is structural and does not depend on the twin: `53` asks the `.docx` to keep the family the
> page drew, and the only forgiveness is a `SAME_FACE` entry whose rule 2 requires advance identity. A
> prose-width match over the words one document happened to contain is not advance identity, and admitting
> it would make 53 blind by construction. So no entry in `DocxWriter.faceName` can fix `60` on a DejaVu
> document, and the class's real reach is the 27 documents whose widest line is drawn in a family the
> engine already maps to a metric-identical face - where the short edge is something the engine controls.
>
> The patch was reverted; the tree and the corpus are back on engine `e2e92d44fae74de4` with a matching
> stamp, and `regress.py --check` and `measure_gate.py` both pass. The seven Google results were recorded
> in the finding and then removed from `benchmarks/gverify/`, so the published store still describes the
> engine that exists in the tree.
>
> Second angle, landed by the delegated angles in the first ten minutes: `18_displacement` is an exact
> `w:line` box (`w:line < 240`, `w:lineRule="exact"`) carried on every paragraph, and a table row's height
> is the sum of `before + line` over its rows (20/20, 21/21 rows on two documents) - which is why every
> `w:trHeight`-only patch has been inert. 32 of the 35 documents fail on page 0 alone, so the page-break
> `w:before` drop is not their cause.
>
>
>
>
> The carry-over said APPLY THE PAGE-TOP PATCH FIRST, and its evidence was good: two Google renders, 1:1, a
> `w:before` at a page top after a hard break is dropped (416 lost 87.25 pt on 299 breaks, 412 lost 61.0), and
> both renderers honour `w:pgMar`. So the patch moves the page's top gap out of the before and into the section
> margin. I built it, converted all 244 and scored all 243 on the patched engine - the full table, not a sample,
> because the gate only reads the table.
>
> | | documents |
> |:--|--:|
> | share5 worse by more than 0.5 | **131** |
> | unchanged | 109 |
> | better by more than 0.5 | **3** (best -5.91, eq-fraction-03) |
>
> Then I split the 243 by one property of the page, and the split is the finding:
>
> | | worse | unchanged | better |
> |:--|--:|--:|--:|
> | `pgMar top > 0` **and** a page-relative anchor | **128** | 48 | 3 |
> | `pgMar top > 0`, no page-relative anchor | 3 | 9 | 0 |
> | `pgMar top = 0` - the patch never reaches the document | 0 | 52 | 0 |
>
> **A section top margin is not free.** The writer places a `relativeFrom="page"` anchor from the page edge; the
> renderer places it from the text area. Add 1230 tw of top margin and every one of those boxes moves down by up
> to that margin. One construct, 128 documents.
>
> Two things make this worth more than a failed attempt:
>
> * **The table cannot see what the patch buys.** 412_page_labels_roman reads share5 0.00 before and 0.00 after;
> 416_many_tiny_pages is not scored (300 pages, exempt). The Google gain (40/42 -> 42/42) is real and invisible
> to `RANKING.csv`, while the loss is 131 loud rows. `regress.py --check` refuses - correctly - and would refuse
> this patch for ever however right it is in Google. The landing needs the anchor compensation, not a
> re-argument with the gate.
> * **Three documents got worse without an anchor**: 76_devanagari_table and 78_mixed_english_devanagari_line,
> `pgMar top` 1322, first paragraph `before="0"` (the suppression fires), median 0.96 -> 11.04 pt. Their lines
> are written at `w:line="13"` exact (0.65 pt) and the renderer clamps that, so the flow's height moved, not
> its start. Not explained, and I did not assume it was the same cause.
>
> Full numbers, the twelve worst rows and the reproduce block:
> `FINDINGS/PAGE-TOP-MARGIN-IS-NOT-FREE-ON-ANCHORED-PAGES-REFUTED-AT-CORPUS-SCALE-03DEC-fixer.md`.
>
>
> **Because the repair the last run told me to build is now measured, in Google, and it is eight times worse.**
>
> I came in with the previous run's instruction: start at the root cause, not at the writer. `PdfToWord.java:7873`
> builds each cell rectangle from `keyX`/`keyY` — whole-point integers — so a page drawn at a uniform 18.40 pt
> pitch reaches the writer as 18/19, and the writer's `w:trHeight` alternates 350/370. Emit the slot mean instead,
> the slot already holds the unrounded `Edge` objects, and the page's true geometry comes back.
>
> I built exactly that. Three edits, one function, both axes — and it does what it says: the emitted docx goes
> from `350,350,370,350,370,...` to `358` on all 26 rows. 368 twips is the page's own 18.40 pt; `DocxWriter`
> then subtracts `ROW_RUNG_UNDER_TW` (10) and writes 358.
>
> Then I measured both arms in Google Docs, same four steps, same instrument:
>
> control, HEAD            n_out  12 of 215    med dy +0.09    FIT +0.93 + 0.01022·y
> slot mean applied        n_out 100 of 215    med dy +2.25    FIT +3.86 + 0.01795·y
>
> Eight times worse, and `verify_google.py` scores both `41/42 FAIL` — the binary check cannot tell them apart.
> The alternating 350/370 is not an artefact. It is the compensation `DocxWriter.java:6557` documents in its own
> comment: Google lays a declared `w:trHeight` about 1.5x the declaration's own change. Uniformising the pitch
> removes the compensation and hands Google a value 0.5 pt short of the page, 26 times.
>
> So the previous run was right for the reason it could not see, and its root-cause instruction was wrong in the
> direction it pointed. That is worth more than an attempt that half-worked: **the pitch family stays closed, and
> now it is closed from the parser end as well as the writer end.** The patch is kept at
> `PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch` so nobody rebuilds it.
>
> **What the control bought.** The control arm is `n_out 12` against a page budget of **11** — one run over, on
> 215. And the residual is not a pitch at all: `FIT dy = +0.93 + 0.01022·y`, top of page −1.36, bottom +3.52.
> The table starts 1.36 pt high and ends 3.52 pt low: **1.2 % too tall over its 26 rows, first row short, last row
> long.** A mean cannot fix a distribution, which is exactly why every uniform arm — six of the last run's, mine
> now — lands worse. The lever is the shape of the 26 declarations or the table's top edge. That is the next
> attempt and it is written down in the finding, not in a memory.
>
> **Two instrument faults found on the way, both real.** `verify_google.py --json` returns
> `detail["18_displacement"] == null` on this document with and without `--docx`, although commit `da43e56f`
> added the per-page `runs / n_out / budget / worst_pt` block at lines 6107-6120 — so the number the previous
> report is built on is not readable from the committed instrument on this document, and I measured both arms
> with `dy.py` instead of trusting the 28 in that report. And the corpus Drive folder holds **four** files named
> `table-with-no-header-row` (25, 27, 27, 30 Nov); `refresh-google.py` keys on name, so "213 names, 213 files"
> is not "213 documents".
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | which of the 122 documents can an engine change actu | 15:38 | - | - |
| `60_tB-01` | root cause of 60 and 59 and the smallest engine chan | 15:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:01 → 15:05 · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 198 |
| Longest silence | **9.5 min** — from 14:04:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **15 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `applying PAGE-TOP-MARGIN-GUARDED, rebuilding engine`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 195 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

CARRIER MERGE CORPUS PAR KABHI CHALA HI NAHI - AB CHALTA HAI (03 Dec, fixer 2-12 padhne ke baad). Report kehti thi 'carrier merge refuted on Google, five documents still refuse'. Verify kiya aur asli wajah mili: merge convert_one() mein wired tha, par pipeline convert_shard() call karta hai - corpus-slice.py:264 aur corpus-convert.py ka apna build() (:578) dono. convert_shard mein merge code zero tha. Toh teen commit aur ek report us merge ko landed maan rahe the jo corpus ke kisi bhi document par kabhi nahi chala. Local docx Nov 25 ki hain aur unme abhi bhi 47/63/191 carriers hain. Ab ek hi helper _merge_carriers() hai module level par aur DONO paths use karte hain, cache key se PEHLE. Verified: 60_page_border par 46 carriers fold (47->1), text bilkul same (710 chars), regress PASS. IMPORTANT: report ka 'refuted on Google' INVALID hai - woh unmerged docx par naapa gaya tha. Merge asli mein chalne ke baad hi Google page count ka faisla hoga. PAGE_COUNT KA ASLI CAUSE IMAGES HAIN, CARRIER LINE BOXES NAHI. Extra pages par 0 words aur 16-29 images hain (60_page_border 16, 05_round 29, 401_trifold 21, 350_question_paper 1). Merge carriers kam karta hai par anchors/drawings nahi hataata (041122: 191 carriers -> 12, par 2653 anchors jaise the waise). Agar merge ke baad bhi Google refuse kare, toh cause image-height overflow + zero bottom margin hai - PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md. 041122 alag shape hai (2 poore pages, 579+125 words), use akele naapo. TXT KE 16 FAILURES MEIN 12 INSTRUMENT-SIDE HAIN, DOCUMENT KI GALTI NAHI. 7 script-* documents ka .txt poppler se exactly match karta hai (tamil 943 chars) par verifier duplicate marks charge karta hai; 5 eq-* documents Symbol-face control codes ke hain. verify_txt.py ko chhue bina pehle poore 244 par before/after lo. Ek engine fix jo documents seedha clear karta hai: U+FFFD fallback PdfToWord.java:2173-2183. PAGE-TOP-MARGIN FAMILY CLOSED BY SOURCE: w:pgMar w:top DocxWriter.java:2453-2455 par literal "0" hai aur class comment (:26-29) zero margin ko invariant banata hai, toh pageTopTw field engine mein exist hi nahi karta. Teeno wp:positionV emitters (:2660, :3023, :5651) relativeFrom=page hain aur us invariant ke tehat sahi hain. Is family ko dobara mat chalao. DO NOT re-derive the DejaVu Serif -> Libre Baskerville twin: measured twice today, it trades 60 for 53 and the SAME_FACE entry that would make it pass is check-blinding (FINDINGS/60-DEJAVU-METRIC-TWIN-5-CLEAN-IN-GOOGLE-03DEC-fixer.md, CORRECTION at the top). Also refuted: PAGE-TOP-MARGIN-03DEC landable form is inert at HEAD (w:pgMar top hard-coded 0). Next: 60's reach is documents whose widest line is in a family the engine already maps to a metric-identical face - that short edge the engine controls.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
