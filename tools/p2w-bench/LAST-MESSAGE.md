# P2W Fixer - Run Report

**03 Dec 2026 · slot 22:02 → running IST · 54 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:56 | **lead** | 0/None | row-pitch dither CONFIRMED at XML level: mobile-bill trHeight 350/370 -> 358/357, table-with-no-header-row 350/370 -> 358 uniform. Substitution REFUTED on 03_stamp_vertical_90deg: share@5px 34.38 -> 1 |

## Why nothing moved, in this run's own words

> The change I built is real and I can show it at the XML level, but I could not show it is safe, so I did
> not land it. That is the honest reason nothing moved.
>
> The construct: `rowEdge[]` — the row separators the model detects — arrives snapped to whole points, and
> the engine wrote `w:trHeight` from that snapped value instead of from `rowTw`, the table's own extent
> divided by its row count. Two arms, one build apart, same tree: `mobile-bill` went from `w:trHeight`
> alternating 350 / 370 to 358 / 357, and `table-with-no-header-row` from 350 / 370 to a uniform 358. On
> mobile-bill that is 24 rows of up to 10 twips — up to 12 pt of pure dither, against a check whose whole
> tolerance is clamp(0.35*size, 1.5, 4.5) pt.
>
> The refutation: on `03_stamp_vertical_90deg` the substitution mixes the two pitches — 310 x16 becomes
> 291 x16 while three 240-twip rows keep their own — and its share@5px fell 34.38 -> 12.05 on the corpus
> pass. I built a guard (substitute for the whole table or none of it) and it did not protect that
> document, because the guard scans `keepRows`, which covers only the uniform prefix of the table. The
> fix is one line — scan all of `t.rows` — and it was not measured in this slot.
>
> Two things I could not do and am not dressing up: the Google leg was never run on this patch (every
> number above is XML or the LibreOffice proxy, and the proxy is not the truth), and the corpus pass ran
> out of budget at 48 of 243 documents, so the one "worse" verdict rests on a partial pass.
>
> What is left behind is worth more than a kept attempt would have been: a patch that is one line from
> correct, the exact document that proves the guard is wrong, and the two documents — both in the 14 that
> fail 18_displacement and nothing else — that will show whether it pays.

### The run before this one said

> No engine change landed, and the reason is not that nothing was tried - it is that both of this run's two
> agent angles died at their premise, and the third measurement changed the target rather than hitting it.
>
> 1. The whole-point quantisation of ruled-table geometry is real and the patch that removes it is correct at the
> value (a uniform 18.4 pt page stops declaring an alternating 17.5/18.5 pt ladder), and it moves no document:
> 0 of 6 scored documents changed verdict in LibreOffice, 120 of 156 corpus documents were byte-identical.
> 2. The "75-twip first-row deficit" does not exist in the emitted XML (largest deviation in the proof set: 18
> twips), and the target document it was meant to clear draws no interior rules at all, so the lead was aimed at
> the wrong construct.
> 3. The paired Google measurement is the useful thing this run produced: on the same three documents the
> LibreOffice leg reports 95, 86 and 5 out-runs where Google reports 16, 67 and 7 - six times the population on
> marksheet, and the opposite sign on 72_bank's median. Every attempt this class has had was tuned on the proxy's
> count. The class is also two shapes, not one: a uniform ~-2.7 pt block shift on eway-bill and a scattered tail
> on marksheet, which no single construct explains.
>
> What the next run should do: take eway-bill first, because a uniform shift is one construct and one Google round
> trip, and stop using the proxy's n_out as the target.
>
>
>
>
>
>
>
>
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
>
> Accounts share 10% of their significant words - a different account (the cut is 50%).

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.3 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed, and the cost is measured, not assumed.*

`FIXER-BRIEF.md` records the wall clock `delegate_task` actually held on a scheduled run: 27, 38.7, 30.6
and 49 minutes across four runs, because a scheduled run has nobody to answer a later result and the call
returns inside the turn anyway. This slot had 90 minutes and spent its first 20 on `pod-prep.sh` finishing
a corpus conversion that `install-gate.sh` needs and that no previous run had completed. A 25-49 minute
block would have been the whole remainder. The measured decision was therefore to spend the slot on the
Google loop and the instrument, which are on the critical path for every run after this one, and to say so
here with the number rather than deploy a pair at minute forty and land neither.

## Timing

| | |
|:--|:--|
| Slot window | 22:02 → running · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **20.8 min** — from 22:04:19, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **6 min** | `###` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `checking regress gate`
- `applying row-pitch dither fix`
- `regress after row-pitch fix`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

Do not chase a linear row drift measured in LibreOffice: `ROW_RUNG_UNDER_TW` is what makes Google land on
the pitch and what makes the proxy drift.
