# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 06:58 |
| ended | 08:10 |
| how it ended | forced |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. PAKKA KARO - YE PAANCH BAATEIN PEHLE PADHO, YE GALAT SABIT HO CHUKI HAIN. (agent, 01-03 Dec) 1. share@5px: KAM = BEHTAR. Ye siyahi ka hissa hai jo apni jagah se 5 px se ZYADA door hai - p2w.py:1053 problem 'none' return karta hai jab share5 <= 1.0, comment 'at most 1 % of ink over 5 px away'. median_pt gawahi deta hai: rank 1 (041122, share5 98.65) ka median displacement 477.6 pt hai, rank 213 (412_page_labels_roman, share5 0.0) ka 0.0. Rank column worst-first sorted hai (p2w.py:2033, key=lambda x: -x['share5']), isliye sabse bada number sabse behtar LAGTA hai - hai nahi. cronreport.py aur regress.py dono pehle se sahi the; ek agent commit ne unhe ulta kar diya tha aur 91aedeb mein revert hua. Rank column dekh kar unhe dobara ulta mat karo. 2. 8fb4f503 (spacer) REFUTED hai - dobara mat try karo. Usne min(wantTw, roomTw) ko 0.70*wantTw se badla tha (DocxWriter.java:6171). min(fraction, room) bana kar, engine build kar ke, table-with-no-header-row convert kar ke naapa: 47.48 -> 47.48. Files alag hain, score ek hundredth nahi hila. 3. 33863086 ('a single-line cell is written at its row's height') UNTESTED hai - suspect, cause nahi. Us document mein 78 w:tr rows hain. Test karne ka ek hi tareeka jo chalta hai: woh ek commit revert karo, build karo, convert karo, share5 naapo, aur number hile tabhi maano. 4. WINDOW: table-with-no-header-row ka share5 0.61 tha 6582e6a7 (26 Nov 20:47) par aur 47.48 hua 560986db (27 Nov 20:43) par. Us window mein do engine commit hain aur dono tree mein hain, koi revert nahi hua: 8fb4f503 aur 33863086. 84 documents bigde, jinme 40 table-shaped hain mean +9.9 ke saath against +3.4 baaki sab ke - yeh ratio hi ek construct ka proof hai, 84 alag galtiyon ka nahi. 5. 18_displacement ke liye TEEN raaste REFUTED hain: partial-spend (68_journal_wide_table_spanning, corpus ka sabse bada gap 144 pt, unmodified engine par 41/42 aur partial spend ke saath 40/42 - kuch nahi badla, plus naya 59_shape_anchor); gap (border 1 apni rule se 0.5 pt ke andar); below=flowBoxPt*(1-LINEBASE) (flush par flowBoxPt 0 hai); aur kind!=0 guard (hataane se kuch nahi badla). Flush-by-top patch PROVEN hai (32strokelines Google mein FAIL->PASS) par 18_displacement todta hai. BACHA HUA: reader ki position carrier paragraph ke baad - woh untested hai. 6. LO STORE 149 ROWS PEEECHE HAI, 17 NAHI. benchmarks/gverify-lo/ mein 147 rows 2d7332b4 par, 65 e2e92d44 par, 2 a05b20eb par - tree ke engine par ek bhi nahi. RANKING.csv, jise docx ratchet padhta hai, ek aise engine ko describe kar rahi hai jo tree mein nahi hai. regress.py ab 'lo-leg : BLIND' chhapta hai. Google store bhi: 214 files, 206 scored, 8 page_count_refused - commit message mein '214 of 214' likhna galat hai. 7. ConvertOne <in.pdf> <outDir> leta hai, file path nahi. File naam dene se har 'docx' directory ban jaati hai aur measure_doc nau minute soffice ko uspar retry karta rehta hai. 8. Arithmetic jo symptom se match kare, woh evidence NAHI hai. 160 tw = 8 pt next to median_pt 4.8 proof jaisa laga tha - tha nahi. Sirf measurement count karti hai. DETAIL: FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md (refutation ke saath), FINDINGS/TABLE-REGRESSION-TRACED-NOT-THE-SPACER-01DEC-agent.md, FINDINGS/TWO-REFUTATIONS-NOT-IN-THE-REPO-03DEC-agent.md, FINDINGS/TWO-CLAIMS-VERIFIED-03DEC-agent.md, FINDINGS/THE-CORPUS-IS-IMPROVING-MEASURED-01DEC-agent.md READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. APPLY THE PAGE-TOP PATCH FIRST - it is measured twice and costs ~50 min to land. git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch, then corpus-convert.py --force, score-slice.py to DONE, rank.py, regress.py --stamp --only docx, restamp_txt.py --run --apply, regress.py --check. It takes 416_many_tiny_pages and 412_page_labels_roman to 42/42 in Google on the built engine (both 40/42 today) and pays the page-top gap down on every multi-page document whose first line sits below the sheet's top edge. Do not re-derive the mechanism - FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md has the 1:1 measurement on two documents and both refuted repairs. DO NOT take 60_text_column_right_edge or 47_margins: the font wall is now CLOSED by measurement - zero of the 214 PDFs use a Condensed DejaVu face and 76 carry a DejaVu face, so no legal metric-identical rename exists (FINDINGS/ExplA-01-ExplA-02-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-AND-NO-DOC-IS-CONDENSED-03DEC-fixer.md). The one live case is DejaVuSansMono -> Courier New at 0.9968 width, mono to mono, which needs a SAME_FACE entry with a proof obligation. After the patch, the next class is 18_displacement FILTERED to documents that declare only Google-carried faces: 4 of them, med_dy inside +-3.6 pt with no drift. INSTRUMENT: RUN.json's attempt counter disagreed with the ledger (3 vs 2) because a rebase merged two runs' RUN.json and the newer started_ts window over-counted; re-derived to 2. It is a derived value, so a merge can make it wrong again - report.py's self-check catches it.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 00_pB-01 | 00_page_count | B | coalesce the hairline furniture paragraphs onto the page carrier: 63/4 | 20:48 | 20:22 | running |  |
| 53_eA-01 | 53_embedded_faces | A | does 53 pass on the engine in the tree, and is there a change that mak | 21:17 | 21:11 | landed | FINDINGS/53-EMBEDDED-FACES-VERDICT-01DEC-agent.md |
| 59-CA-01 | 59-C | A | What is 59-C (check-side, reported worth 15.1 clean documents)? Which  | 04:24 | expected by 05:10 | running |  |
| pageB-01 | page-count-mismatch | B | The 8 documents gverify could not score because the page count did not | 04:24 | expected by 05:10 | running |  |
| txt A-01 | txt leg | A | is arm C's txt leg real or a fingerprint artefact - static call-graph  | 13:10 | 12:30 | running |  |
| rendB-01 | render budget | B | why the corpus pass cannot reach 212 - PER_DOC, rank floor, existing f | 13:10 | 12:35 | running |  |
| txt A-02 | txt leg | A | is arm C txt leg real or a fingerprint artefact | 13:10 | 12:30 | running |  |
| rendB-02 | render budget | B | why the corpus pass cannot reach 212 | 13:11 | 12:35 | running |  |
| gateA-01 | gate-strict-improve | A | is regress.py:372 refusing a Google tie, and what minimal change lets  | 13:35 | 13:25 | running |  |
| dejavusans-plan-01 | DejaVu Sans (69 doc) rename: patch shape (BASE14 + SAME_FACE), the solo-60 list, and the first document to prove on | the DejaVu Sans (69 doc) rename: patch shape, solo-60 list, first document to prove on | 14:59 | 14:59 | 16:00 | landed | FINDINGS/DEJAVU-SANS-PLAN-1025.md |
| 59c-spec-01 | what 59-C is, its exact diff, and whether it is really 15.1 documents clean | what 59-C is, its exact diff, and whether it really is 15.1 clean | 15:00 | 14:59 | 16:08 | landed | FINDINGS/59-C-SPEC-1030.md |
| 18_dA-01 | 18_displacement | A | timing probe: does delegate_task return in the background on a schedul | 20:36 | 21:04 | running |  |
| 18_dB-01 | 18_displacement | B | independent arithmetic check of the A/B conversion and scoring cost | 20:36 | 21:05 | running |  |
| 18_dA-02 | 18_displacement | A | does a width/column-scoped cell-box predicate fire on the small tables | 21:19 | 21:25 | running |  |
| 60_tB-02 | 60_text_column_right_edge | B | what causes 60 solo-5 - answered: rightTw is hard 0 for left-aligned b | 21:19 | 21:28 | running |  |
| 18_dsource audit of the scoped cell-box predicate: which tables it admits and the eight ways it can still be wrong-01 | 18_displacement | source audit of the scoped cell-box predicate: which tables it admits and the eight ways it can still be wrong | completed, 180 s, synchronous - returned a FINDINGS file naming eight  | 23:07 | 22:15 | running |  |
| 18_dsource audit of the scoped cell-box predicate-01 | 18_displacement | source audit of the scoped cell-box predicate | completed, 180 s, synchronous - returned a FINDINGS file naming eight  | 23:26 | 22:15 | running |  |
| 18_dA-03 | 18_displacement | A | derive a selection predicate for the cell-box construct that keeps the | 01:00 | 00:20 | running |  |
| 18_dA:measured-history-01 | 18_displacement | A:measured-history |  | 05:38 |  | landed | tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md |
| 18_dB:guard-predicate-01 | 18_displacement | B:guard-predicate |  | 05:38 |  | landed | tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md |
| ExplA-01 | Explore | A | measure which Google-carried font family is closest to DejaVuSerif/San | 06:39 | 06:16 | running |  |
| ExplA-02 | Explore | A | run the Condensed-face refutation test on the corpus: does any of the  | 06:42 | 07:11 | running |  |
| pageA-01 | page | A | does the page-top patch regress page count and first-line position acr | 08:07 | 07:30 | landed | FINDINGS/PAGE-TOP-MARGIN-GUARD-REFUTED-03DEC-fixer.md |
| singB-01 | sing | B | is the page-top patch worse on single-page documents on share@5 | 08:19 | 08:20 | landed | FINDINGS/SINGLE-PAGE-SHARE5-TABLE-03DEC-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `16:07` agent deployed: 59c-spec / what 59-C is, its exact diff, and whether it really is 15.1 clean - 15:00
- `19:39` attempt 194 on 18_displacement -> lead
- `21:01` attempt 195 on 18_displacement -> lead
- `21:19` agent deployed: 18_displacement / A - does a width/column-scoped cell-box predicate fire on the small tables and skip 
- `21:19` agent deployed: 60_text_column_right_edge / B - what causes 60 solo-5 - answered: rightTw is hard 0 for left-aligned body lines;
- `21:31` attempt 196 on 18_displacement -> lead
- `23:33` attempt 197 on 18_displacement -> lead
- `00:57` attempt 198 on 18_displacement -> lead (0/214 moved)
- `01:00` agent deployed: 18_displacement / A - derive a selection predicate for the cell-box construct that keeps the proven wi
- `02:31` attempt 199 on 18_displacement -> lead
- `03:58` attempt 26 on t12_word_invention -> kept (2/214 moved)
- `05:11` attempt 18 on 00_page_count -> lead
- `05:37` attempt 2 on t06_encoding -> lead
- `05:38` agent deployed: 18_displacement / A:measured-history - 
- `05:38` agent deployed: 18_displacement / B:guard-predicate - 
- `05:38` agent landed: 18_dA:measured-history-01 /  -> tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md
- `05:38` agent landed: 18_dB:guard-predicate-01 /  -> tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md
- `06:20` attempt 203 on 18_displacement -> lead (0/214 moved)
- `06:38` attempt 204 on 18_displacement -> lead (0/214 moved)
- `06:39` agent deployed: Explore / A - measure which Google-carried font family is closest to DejaVuSerif/Sans/SansMono
- `06:42` agent deployed: Explore / A - run the Condensed-face refutation test on the corpus: does any of the 214 PDFs u
- `08:07` agent deployed: page / A - does the page-top patch regress page count and first-line position across all 22
- `08:07` agent landed: page / A -> FINDINGS/PAGE-TOP-MARGIN-GUARD-REFUTED-03DEC-fixer.md
- `08:19` agent deployed: sing / B - is the page-top patch worse on single-page documents on share@5
- `08:19` agent landed: sing / B -> FINDINGS/SINGLE-PAGE-SHARE5-TABLE-03DEC-fixer.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
