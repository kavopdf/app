**Stage: `classify`** - the Google measurement is complete, so this run regenerated the capability table and committed it.

<<<<<<< HEAD
244 documents measured through Google: 236 scored, 8 refused on page count. 60 pass every check offered, 176 fail at least one.
=======
**03 Dec 2026 · slot 19:54 → running IST · 44 min**
>>>>>>> b8c400e2 (report 03dec 20:0x: Google charges 23/24 of an exact line box; pitch-in-box refuted in Google on bus-timetable; carrier-merge mechanism found (patch saved, not landed))

**What this run changed.** The LibreOffice half was one document short: a single pair still carried a LibreOffice result from an older engine, so the two halves were not both on the engine in the tree. That document was reconverted on engine `e2e92d44fae74de4` and re-measured. Both halves now read 236 of 236 pairs.

Top five failing checks, Google side:

<<<<<<< HEAD
| check | documents |
|---|---:|
| `18_displacement` | 122 |
| `04_chars_missing` | 67 |
| `60_text_column_right_edge` | 58 |
| `59_shape_anchor` | 54 |
| `45_char_accuracy` | 42 |
=======
| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 2 deployed vs no FINDINGS filename carries carrA-01, 18_dB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 20:36 | **lead** | 0/122 | Google law measured: charges 23/24 of an exact line box (0.9583 at 14.4/72/144pt), w:before 1:1, sub-floor box charged a 0.069em floor. Pitch-in-box corrected x24/23 REFUTED in Google on bus-timetable |
>>>>>>> b8c400e2 (report 03dec 20:0x: Google charges 23/24 of an exact line box; pitch-in-box refuted in Google on bus-timetable; carrier-merge mechanism found (patch saved, not landed))

Pass every check offered: LibreOffice 94 of 236, Google 60 of 236.

<<<<<<< HEAD
**Next:** the classifier cron groups the 176 failing documents into classes. This cron stops here - it does not classify and does not touch engine code.
=======
*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **59 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `carrA-01` | why the corpus run loses the merge write on 65 and 6 | 20:37 | - | not recorded |
| `18_dB-02` | what structural mechanism causes med_dy across 122 d | 20:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:54 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **37.4 min** — from 19:55:05, after `state check before agents` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `read brief, getting numbers`
- `classpick`
- `pending list`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **59 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `carrA-01` | why the corpus run loses the merge write on 65 and 6 | 20:37 | - | not recorded |
| `18_dB-02` | what structural mechanism causes med_dy across 122 d | 20:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:54 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **37.4 min** — from 19:55:05, after `state check before agents` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `read brief, getting numbers`
- `classpick`
- `pending list`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **58 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `carrA-01` | why the corpus run loses the merge write on 65 and 6 | 20:37 | - | not recorded |
| `18_dB-02` | what structural mechanism causes med_dy across 122 d | 20:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:54 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **37.4 min** — from 19:55:05, after `state check before agents` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `read brief, getting numbers`
- `classpick`
- `pending list`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **58 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `carrA-01` | why the corpus run loses the merge write on 65 and 6 | 20:37 | - | not recorded |
| `18_dB-02` | what structural mechanism causes med_dy across 122 d | 20:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:54 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **37.4 min** — from 19:55:05, after `state check before agents` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `read brief, getting numbers`
- `classpick`
- `pending list`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **58 min ago** |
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
| Slot window | 19:54 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **37.4 min** — from 19:55:05, after `state check before agents` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `read brief, getting numbers`
- `classpick`
- `pending list`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Why nothing moved, in this run's own words

**The class was not resisted this run. Its recommended patch was killed, in Google, with numbers.**

Two agents were deployed first, and both landed. One found the mechanism behind the carrier-merge carry-over: the
per-document cache key hashes the engine sources but not `merge-anchor-carriers.py`, the last thing that
writes the `.docx`, so an unmerged key is byte-identical to a merged one and the merge is never offered
the document again - plus two other entrances (`adopt_legacy()` keying a file this build did not write,
and `convert_shard()`'s `except` branches returning without merging what the JVM already wrote). Its
four-edit patch was verified on a poisoned cache and on a full 244-document rebuild (65 and 69 fold
25->1 and 36->1). It is in `FINDINGS/carrier-merge-key.patch` and **not landed**, because it invalidates
all 244 keys and so owes a full corpus conversion and `regress.py --check`, which this slot did not have
time to run honestly.

The other agent found that `18_displacement` is at least two faults: a 62-document accrual stratum and 41
documents with 40-650 pt block moves, so one change cannot close the class. It named the accrual as a
per-line charge on the exact line box and recommended moving the whole pitch into that box - and it said
plainly that the patch's sign depended on one Google measurement nobody had run: what Google charges for
an exact line box.

**That measurement is this run's work, and the Drive loop works from a fixer pod.** Upload, copy to a
Google Doc, export PDF, score - four minutes a document, no credential missing.

*Google charges 23/24 of a declared exact line box.* A two-paragraph probe declared 14.4, 72 and 144 pt
and was charged 13.80, 68.99 and 137.99 - 0.9583 at every scale, the deficit exactly one twenty-fourth of
the box. A second probe separated the channels: `w:before` is charged 1:1, and a sub-floor box is charged
a floor of 0.069 em rather than 23/24 of itself. So the engine's hairline-plus-`w:before` shape
over-charges 0.09 pt per row at 10 pt, which is the shape of the accrual.

*The recommended patch is refuted by its own correction.* Moving the pitch into the box, corrected by the
measured 24/23 so Google should charge the intended pitch, was applied to `bus-timetable` (41/42, failing
`18_displacement` alone) and measured in Google: 41/42 both ways, but med_dy 4.2 -> 6.2, worst_dy 5.9 ->
120.1, runs out of tolerance on page 1, 155 -> 174 of the 177 the page carries. The 120 pt is a row that fell to the next page: a box
larger than the cell's row height, which a table cell cannot absorb. The law is right for a body
paragraph and wrong inside a cell, and the next attempt has to consider the box and the row height
together.

## What the next run should do

Land the carrier-merge patch first - it is cheap, verified, and it decides whether two open documents
draw the right number of pages. Then take the 0.069 em floor to a body-paragraph document, not a table
cell, with the four-minute Google loop this run proved.
>>>>>>> b8c400e2 (report 03dec 20:0x: Google charges 23/24 of an exact line box; pitch-in-box refuted in Google on bus-timetable; carrier-merge mechanism found (patch saved, not landed))
