# P2W Fixer - Run Report

**03 Dec 2026 · slot 18:24 → running IST · 59 min**

> No change was kept this run. The numbers below say what was tried.

> The 16:51 run's carry-over patch was applied, compiled, converted and measured on the whole corpus and in Google. It is refuted as a landable fix; the mechanism it proved is real and is in `FINDINGS/`.

## What this run did

The 16:51 run wrote a patch (cell-raise carried by `w:after` instead of `w:before`) and never applied it. This run applied it, compiled it, converted the corpus, scored all 243 documents, and measured two documents in Google.

| step | result |
|:--|:--|
| patch applied + engine compiled | `DocxWriter.java` +41 lines, engine `14a068c5d68e6ea3` |
| construct lands (docx, renderer-free) | bus-timetable: 33 cells `before=317 after=0` → `before=254 after=63` |
| corpus re-converted | 244 documents, 3.0 min, 6 workers |
| corpus scored on the patched engine | 243 of 243 measured, 5 slices |
| `rank.py` | 243 rows published, verdict "no regressions against baseline" |
| `regress.py --check` | **REFUSED - 8 docx regressions** |
| Google, bus-timetable | 41/42 → 41/42: `18_displacement` CLEARED (med_dy 4.2 → 1.1), `46_text_crossing_rule` now fails |
| Google, 68_journal_wide_table_spanning | 40/42 → 40/42, displacement worse (med_dy −32.6 → −36.3) |

**Documents that become CLEAN if this works: 0.** The patch clears the displacement it was written for and pays for it with a different failing check on the same document, plus 7 LibreOffice regressions. The engine change was reverted; the tree is back on `e2e92d44fae74de4` and `regress.py --check` PASSES.

The finding is `FINDINGS/18-DISPLACEMENT-CELL-RAISE-CLEARS-18-BREAKS-46-03DEC-fixer.md`. Two new Google records are in `benchmarks/gverify/`, stamped with the engine they were measured on. Both probe Google Docs were trashed by exact id.

## Progress

| Check-instances passing | **9548** of 10201 (93.6%) on 234 documents |
| Check-instances still failing | **653** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **234** re-measured on this engine - **2** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (3 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:22 | **lead** | 0/None | cell-raise to w:after: clears 18_displacement on bus-timetable in Google (med_dy 4.2->1.1) but swaps it for 46_text_crossing_rule (41/42 both ways), regresses 7 docs on share@5 (68_journal 5.29->9.60, |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> # The eight documents nobody can score are not eight defects. They are eight stale verdicts.
>
> Nothing moved in Google this run, and the reason is not that the construct resisted. **This pod carries
> no Google credential**, so nothing here could be measured in the renderer the user opens. Everything below
> is a local measurement, labelled as one, and the run records a `lead` rather than a `kept`.
>
> **What was chosen, and why.** `classpick.py` refused to name a class: the pending list had two items and
> said to take them first. Item 1 was the carry-over (the carrier merge), item 2 was the stale `.txt` table.
> The carry-over was taken, because it is the one that decides whether eight documents are scorable at all.
>
> **What was found, in order.**
>
> *The 08:49 blocker does not reproduce.* BLOCKERS.md said the corpus stamp cannot be written, because
> `_docx_ok` reads "no .docx on disk" for eight image-only documents, and that this is why
> `gverify.py --collect` refuses every verdict. On this cold pod `pod-prep.sh` converted **244 of 244 in two
> slices and wrote the stamp**: `{"engine": "e2e92d44fae74de4", "documents": 244}`. The eight image-only
> documents each carry a real 7-8 MB `.docx` with `word/media/image1.png` and a 0-byte `.txt`, which is
> exactly the shape `_docx_ok`'s empty-`.txt` + media branch already accepts. The message that started the
> blocker was `convert_shard`'s catch-all `"no .docx written"`, printed for every kind of refusal. The
> repair the blocker proposed - mirror `p2w.py --status`, which counts names by glob - would have deleted
> the corpse guard and cached a killed writer's truncated file as finished. It was refused, and the
> refusal is now written into BLOCKERS.md with the two rules quoted side by side.
>
> *The carrier merge does run on the corpus path, and it has already done its work.* 243 converted
> `.docx`: 155 documents carry 0 carrier paragraphs, 72 carry one, 11 carry two, and four carry many.
> `merge_page()` over the whole corpus finds only **two** documents that still fold - 65 (24) and 69 (35) -
> because the other fourteen carry non-consecutive carriers, which the tool deliberately does not merge
> across. So the "corpus par kabhi chala hi nahi" carry-over is closed: it runs, and the remaining work is
> a different shape.
>
> *The eight page-count refusals all predate the merge.* This is the finding. The store's verdicts are
> timed 08:07-08:09 UTC (five of them) and 29 Nov (two), against a merge that entered the corpus path at
> **08:37:56 UTC today**. Not one of the eight has ever been offered a merged `.docx`. Measured through
> LibreOffice - a proxy, not the truth - **five of the eight now draw exactly the source page count**:
> 05_round_company_seal_curved_text, 350_question_paper, 401_trifold_brochure, 60_page_border and
> itr-computation-with-slab-table. They are not eight defects. They are eight verdicts that need a
> re-measure, and the next gverify pass can have them for the price of one upload each.
>
> *The lead that was refuted, so the next run does not spend a slot on it.* The three that still differ
> (041122-Account_Opening_Form 10 vs 9, Account_Opening_Form_Fillable_filled 11 vs 9,
> Prakashan_Print_Fidelity_Handbook 11 vs 10) are exactly the three with 12, 12 and 15 carriers - the ones
> the consecutive-only rule cannot fold. Folding them anyway was prototyped and measured twice. The obvious
> implementation, replacing the span from the first carrier to the last, **destroys every paragraph in
> between** and collapsed a nine-page document to one page. The correct implementation - delete each carrier
> paragraph, append its runs to the first, keep everything else - folds 11, 11 and 14 carriers and leaves
> the LibreOffice page count **unchanged at 10, 11 and 11**. So the remaining overflow on those three is not
> carrier-caused, and carrier folding is finished as a lead.
>
> **What is still unexplained, and where the next run should look.** Two documents still fold when the
> helper is called on them by hand - `65_two_col_full_width_figure_caption` 25 -> 1 and
> `69_two_col_legal_numbered_clauses` 36 -> 1 - after a corpus conversion that calls the same helper.
> Called directly through `convert_shard`, in this process and inside a `ProcessPoolExecutor` worker, both
> fold correctly. So the function is right and something in the corpus run lost the write.
> `_merge_carriers()` catches every exception and returns 0, which is why nobody has seen it. That silent
> catch is the first thing to open.
>
>
>
>
> # Six documents moved, and the instrument that moved them was already committed
>
> The headline is not "why nothing moved". Six documents moved from failing to clean in Google Docs, and
> they are the six that failed `45_char_accuracy` and nothing else.
>
> **What was chosen, and why not the suggested class.** `classpick.py` suggested `17_matched_runs` on the
> strength of an open lead. I did not take it. `18_displacement` carries the largest leverage in the corpus
> (51.8 clean documents) and 189 attempts have gone into it without landing one,  A class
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
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.7 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 18:24 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 177 |
| Longest silence | **7.8 min** — from 18:30:57, after `relay: corpus conversion slice 1 on patched engine` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **11 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **9 min** | `###` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `relay: applying the 18disp cell-raise patch`
- `relay: corpus conversion slice 1 on patched engine`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 4 item(s) you can close - run pending.py and take them in its order before the class below. CARRIER MERGE CORPUS PAR KABHI CHALA HI NAHI - AB CHALTA HAI (03 Dec, fixer 2-12 padhne ke baad). Report kehti thi 'carrier merge refuted on Google, five documents still refuse'. Verify kiya aur asli wajah mili: merge convert_one() mein wired tha, par pipeline convert_shard() call karta hai - corpus-slice.py:264 aur corpus-convert.py ka apna build() (:578) dono. convert_shard mein merge code zero tha. Toh teen commit aur ek report us merge ko landed maan rahe the jo corpus ke kisi bhi document par kabhi nahi chala. Local docx Nov 25 ki hain aur unme abhi bhi 47/63/191 carriers hain. Ab ek hi helper _merge_carriers() hai module level par aur DONO paths use karte hain, cache key se PEHLE. Verified: 60_page_border par 46 carriers fold (47->1), text bilkul same (710 chars), regress PASS. IMPORTANT: report ka 'refuted on Google' INVALID hai - woh unmerged docx par naapa gaya tha. Merge asli mein chalne ke baad hi Google page count ka faisla hoga. PAGE_COUNT KA ASLI CAUSE IMAGES HAIN, CARRIER LINE BOXES NAHI. Extra pages par 0 words aur 16-29 images hain (60_page_border 16, 05_round 29, 401_trifold 21, 350_question_paper 1). Merge carriers kam karta hai par anchors/drawings nahi hataata (041122: 191 carriers -> 12, par 2653 anchors jaise the waise). Agar merge ke baad bhi Google refuse kare, toh cause image-height overflow + zero bottom margin hai - PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md. 041122 alag shape hai (2 poore pages, 579+125 words), use akele naapo. TXT KE 16 FAILURES MEIN 12 INSTRUMENT-SIDE HAIN, DOCUMENT KI GALTI NAHI. 7 script-* documents ka .txt poppler se exactly match karta hai (tamil 943 chars) par verifier duplicate marks charge karta hai; 5 eq-* documents Symbol-face control codes ke hain. verify_txt.py ko chhue bina pehle poore 244 par before/after lo. Ek engine fix jo documents seedha clear karta hai: U+FFFD fallback PdfToWord.java:2173-2183. PAGE-TOP-MARGIN FAMILY CLOSED BY SOURCE: w:pgMar w:top DocxWriter.java:2453-2455 par literal "0" hai aur class comment (:26-29) zero margin ko invariant banata hai, toh pageTopTw field engine mein exist hi nahi karta. Teeno wp:positionV emitters (:2660, :3023, :5651) relativeFrom=page hain aur us invariant ke tehat sahi hain. Is family ko dobara mat chalao. DO NOT re-derive the DejaVu Serif -> Libre Baskerville twin: measured twice today, it trades 60 for 53 and the SAME_FACE entry that would make it pass is check-blinding (FINDINGS/60-DEJAVU-METRIC-TWIN-5-CLEAN-IN-GOOGLE-03DEC-fixer.md, CORRECTION at the top). Also refuted: PAGE-TOP-MARGIN-03DEC landable form is inert at HEAD (w:pgMar top hard-coded 0). Next: 60's reach is documents whose widest line is in a family the engine already maps to a metric-identical face - that short edge the engine controls.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The class I chose, and why

`18_displacement`, because the previous run had already written the patch and left it unapplied, and a patch that has never been through the gate is the cheapest thing in the repository to settle: apply it, measure it, land it or refute it. It is settled the second way, with the number that matters - 0 documents become clean.

The question asked before the attempt was "if this works, which documents become CLEAN?" The honest answer, before and after: none. bus-timetable was the strongest candidate - `18_displacement` was its only failing check on the pre-patch engine - and it comes back 41/42 with `46_text_crossing_rule` failing instead.

## What the next run should not repeat

- Do not apply this patch again as written. It is refuted, not untried.
- The patch comment's claim "the same document comes back 42/42" does not reproduce: the store reads 41/42 for bus-timetable before and after.
- The direction to go next is `46_text_crossing_rule` on bus-timetable: the text moved 3.1 pt up and now crosses a rule, which says the cell's content box is taller than the row it must live in - the same question `18_displacement` asks from the other side.
