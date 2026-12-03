# Fixer report - 2026-12-03 15:15

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 15:15 → 15:39 IST · 24 min**

> **6 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **68** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:38 | **kept** | 6/244 | the instrument's empty-source abstain (committed 6fb94f1, 15:10 IST) had never been measured; six image-only documents re-measured through Google Docs read 41/41, up from 41/42 |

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
| Slot window | 15:15 → 15:39 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Longest silence | **15.2 min** — from 15:23:06, after `lastmessage.py: running a tool for its numbers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `###############` |
| report - the report and the chain | **6 min** | `#######` |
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
