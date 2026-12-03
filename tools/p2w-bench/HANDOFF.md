# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 20:26 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. CARRIER MERGE CORPUS PAR KABHI CHALA HI NAHI - AB CHALTA HAI (03 Dec, fixer 2-12 padhne ke baad). Report kehti thi 'carrier merge refuted on Google, five documents still refuse'. Verify kiya aur asli wajah mili: merge convert_one() mein wired tha, par pipeline convert_shard() call karta hai - corpus-slice.py:264 aur corpus-convert.py ka apna build() (:578) dono. convert_shard mein merge code zero tha. Toh teen commit aur ek report us merge ko landed maan rahe the jo corpus ke kisi bhi document par kabhi nahi chala. Local docx Nov 25 ki hain aur unme abhi bhi 47/63/191 carriers hain. Ab ek hi helper _merge_carriers() hai module level par aur DONO paths use karte hain, cache key se PEHLE. Verified: 60_page_border par 46 carriers fold (47->1), text bilkul same (710 chars), regress PASS. IMPORTANT: report ka 'refuted on Google' INVALID hai - woh unmerged docx par naapa gaya tha. Merge asli mein chalne ke baad hi Google page count ka faisla hoga. PAGE_COUNT KA ASLI CAUSE IMAGES HAIN, CARRIER LINE BOXES NAHI. Extra pages par 0 words aur 16-29 images hain (60_page_border 16, 05_round 29, 401_trifold 21, 350_question_paper 1). Merge carriers kam karta hai par anchors/drawings nahi hataata (041122: 191 carriers -> 12, par 2653 anchors jaise the waise). Agar merge ke baad bhi Google refuse kare, toh cause image-height overflow + zero bottom margin hai - PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md. 041122 alag shape hai (2 poore pages, 579+125 words), use akele naapo. TXT KE 16 FAILURES MEIN 12 INSTRUMENT-SIDE HAIN, DOCUMENT KI GALTI NAHI. 7 script-* documents ka .txt poppler se exactly match karta hai (tamil 943 chars) par verifier duplicate marks charge karta hai; 5 eq-* documents Symbol-face control codes ke hain. verify_txt.py ko chhue bina pehle poore 244 par before/after lo. Ek engine fix jo documents seedha clear karta hai: U+FFFD fallback PdfToWord.java:2173-2183. PAGE-TOP-MARGIN FAMILY CLOSED BY SOURCE: w:pgMar w:top DocxWriter.java:2453-2455 par literal "0" hai aur class comment (:26-29) zero margin ko invariant banata hai, toh pageTopTw field engine mein exist hi nahi karta. Teeno wp:positionV emitters (:2660, :3023, :5651) relativeFrom=page hain aur us invariant ke tehat sahi hain. Is family ko dobara mat chalao. DO NOT re-derive the DejaVu Serif -> Libre Baskerville twin: measured twice today, it trades 60 for 53 and the SAME_FACE entry that would make it pass is check-blinding (FINDINGS/60-DEJAVU-METRIC-TWIN-5-CLEAN-IN-GOOGLE-03DEC-fixer.md, CORRECTION at the top). Also refuted: PAGE-TOP-MARGIN-03DEC landable form is inert at HEAD (w:pgMar top hard-coded 0). Next: 60's reach is documents whose widest line is in a family the engine already maps to a metric-identical face - that short edge the engine controls.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18-AG-01 | 18_displacement | audit | independently verify that exactly 20 documents fail only 18_displaceme | 09:03 | 09:15 | landed | VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md |
| 18-AG-02 | 18_displacement | root-cause | does the whole-point quantisation of page geometry reach colX as well  | 09:03 | 09:15 | landed | PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md |
| 18_dA-01 | 18_displacement | A | which of the 122 documents can an engine change actually reach | 15:38 | 15:30 | landed | FINDINGS/18_dA-03-QUANTISATION-OF-TABLE-GEOMETRY-REFUTED-03DEC-agent.md |
| 60_tB-01 | 60_text_column_right_edge | B | root cause of 60 and 59 and the smallest engine change that tests it | 15:38 | 15:30 | running |  |
| corp-01 | corpus stamp / _docx_ok |  |  | 16:45 |  | running |  |
| one--01 | one-check-away census |  |  | 16:45 |  | running |  |
| 00_pstamp-01 | 00_page_count | stamp | is the 08:49 corpus-stamp blocker real, and what does _docx_ok actuall | 16:45 | a stamp written on a cold pod, or a proven cause | landed | FINDINGS/00_pstamp-01-STAMP-BLOCKER-DOES-NOT-REPRODUCE-03DEC-fixer.md |
| 18_dcensus-01 | 18_displacement | census | which open documents are one check from clean, and what does that chec | 16:45 | a signature table with counts and code line references | landed | FINDINGS/18_dcensus-01-ONE-CHECK-AWAY-CENSUS-03DEC-fixer.md |
| 18_dA-02 | 18_displacement | A | root-cause the table-cell row-fill raise; Google-measure the patch on  | 18:07 | 11:31 | running |  |
| 18_dB-01 | 18_displacement | B | prove or refute the Google upload loop; deliver a reusable Drive verif | 18:07 | 11:31 | landed | FINDINGS/18_dB-02-FIRST-ROW-DEFICIT-PREMISE-FALSE-03DEC-agent.md |
| 18_dA-03 | 18_displacement | A | does removing the whole-point quantisation of ruled-table geometry mov | 21:05 | landed: 18-QUANTISATION-OF-TABLE-GEOMETRY-REFUTED-03DEC-agent.md | running |  |
| 18_dB-02 | 18_displacement | B | is the 75-twip first-row deficit real in the emitted XML and does clos | 21:05 | landed: 18-FIRST-ROW-DEFICIT-PREMISE-FALSE-03DEC-agent.md | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `12:37` attempt 208 on 18_displacement -> lead
- `12:44` attempt 209 on 18_displacement -> lead
- `13:50` attempt 36 on 60_text_column_right_edge -> lead
- `15:03` attempt 210 on 18_displacement -> lead
- `15:38` agent deployed: 18_displacement / A - which of the 122 documents can an engine change actually reach
- `15:38` agent deployed: 60_text_column_right_edge / B - root cause of 60 and 59 and the smallest engine change that tests it
- `15:38` attempt 2 on 45_char_accuracy -> kept (6/244 moved)
- `16:41` attempt 20 on 00_page_count -> lead
- `16:41` attempt 21 on 00_page_count -> lead
- `16:45` agent deployed: corpus stamp / _docx_ok /  - 
- `16:45` agent deployed: one-check-away census /  - 
- `16:45` agent deployed: 00_page_count / stamp - is the 08:49 corpus-stamp blocker real, and what does _docx_ok actually do with 
- `16:45` agent deployed: 18_displacement / census - which open documents are one check from clean, and what does that check measure?
- `16:45` agent landed: 00_pstamp-01 /  -> FINDINGS/00_pstamp-01-STAMP-BLOCKER-DOES-NOT-REPRODUCE-03DEC-fixer.md
- `16:45` agent landed: 18_dcensus-01 /  -> FINDINGS/18_dcensus-01-ONE-CHECK-AWAY-CENSUS-03DEC-fixer.md
- `18:05` attempt 210 on 18_displacement -> lead
- `18:07` agent deployed: 18_displacement / A - root-cause the table-cell row-fill raise; Google-measure the patch on 3 docs
- `18:07` agent deployed: 18_displacement / B - prove or refute the Google upload loop; deliver a reusable Drive verify driver
- `18:07` attempt 211 on 18_displacement -> lead
- `19:22` attempt 212 on 18_displacement -> lead
- `21:04` attempt 213 on 18_displacement -> lead
- `21:05` agent deployed: 18_displacement / A - does removing the whole-point quantisation of ruled-table geometry move any docu
- `21:05` agent deployed: 18_displacement / B - is the 75-twip first-row deficit real in the emitted XML and does closing it cle
- `21:06` agent landed: 18_displacement / A -> FINDINGS/18_dA-03-QUANTISATION-OF-TABLE-GEOMETRY-REFUTED-03DEC-agent.md
- `21:06` agent landed: 18_displacement / B -> FINDINGS/18_dB-02-FIRST-ROW-DEFICIT-PREMISE-FALSE-03DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
