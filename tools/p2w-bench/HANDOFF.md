# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 12:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. CORPUS 244 HAI, 213 NAHI. 03 Dec ko 31 documents add hue: 8 scanned/handwritten, 6 equations, 8 legal+checkbox, 8 regional scripts, aur Prakashan_Print_Fidelity_Handbook (10 page, share5 98.19). Har count ab benchmarks/corpus-manifest.txt se aata hai - p2w.py, measure_gate.py aur classify_google.py teenon wahan se padhte hain. Agar koi file 213 ya 214 kehti hai toh woh purani hai. OCR AB HARNESS MEIN HAI - YEH NAYA HAI. Pehle ConvertAll.java:62 null hook deta tha kyunki ML Kit Android-only hai, toh aathon image-only scans ka .txt 0 bytes banta tha aur RANKING-TXT.csv mein applicable=0 ho jaate the (12 checks abstain, dono taraf text hi nahi). Ab tools/p2w-bench/ocr-sidecar.py un pages ko RapidOCR se padhta hai aur <name>.ocr.json likhta hai; ConvertAll use OcrHook ki tarah pass karta hai - wahi interface jo phone bharta hai. Engine untouched. Verified 8/8: hand-note-mixed-03 417 B, hand-note-plain-02 504, hand-note-ruled-01 426, hand-note-stamp-04 271, scan-form-clean-05 647, scan-form-shadow-06 636, scan-receipt-07 339, scan-tilted-08 694 - pehle sab 0 bytes the. DO CHEEZEIN YAAD RAKHNA: (1) 200 dpi par RapidOCR std::bad_alloc deta hai (pod par 2 GB RAM), 120 dpi use karo; (2) JSON escape theek se parse karo, warna newline literal 'n' ban jaata hai. PAGE-COUNT REFUSED KA FIX LAND HO GAYA. tools/p2w-bench/merge-anchor-carriers.py har page par consecutive anchorShape() carrier paragraphs ko pehle mein merge karta hai - Google har carrier ka sz=2 line box ~0.83 pt bill karta hai chahe w:line=1 exact kuch na maange, aur 60_page_border par 47 carriers = 1.4 pt over = ek blank page. corpus-convert.py ise har conversion ke baad chalata hai, CACHE KEY LIKHNE SE PEHLE (warna cache unmerged .docx record karta aur agla slice use skip kar deta). Verified: 041122 179 carriers, Account_Opening_Form_Fillable 179, 05_round 62, 60_page_border 46, 401_trifold 4. LibreOffice pages 1->1 aur chars 738->738, kuch delete nahi hua. DO DOCUMENTS IS FIX SE AFFECT NAHI HOTE aur unhe alag se naapna hai: 350_question_paper (0 carriers, genuine near-fit) aur itr-computation-with-slab-table (1 carrier). Google par page count verify abhi NAHI hua - LibreOffice is defect ko dekh hi nahi sakta. Asli proof gverify ka agla run dega. REPORTS MEIN TEEN NUMBER GALAT THE, TEENON FIX: (1) report.py check_instances() 238 documents kehta tha - woh 2 page_count_refused rows bhi ginta tha jinka total 0 hai; ab 236. (2) health.py 228 clean kehta tha - woh 8 not-applicable rows ko clean gin raha tha; ab 220 clean, 16 failing, denominator 236. (3) FIXER-BRIEF ki charter stale thi; charter.py --write chalao. WATCHDOG REPORT KABHI LIKHTI HI NAHI THI - ab likhti hai. Ek cron ke do naam the: cronreport.py --for watchdog report banata hai par lastmessage.py sirf 'health' jaanta tha, aur out_path('health') LAST-MESSAGE-health.md deta hai - toh watchdog apni report health file mein likhta tha aur LAST-MESSAGE-watchdog.md 27 Nov par padi rehti thi. Doosra: 'watchdog' validator list mein bhi nahi tha, toh report report.py ke fixer check par gir jaati thi jo Timing rows maangta hai. Dono fix ho gaye. BASELINE AUR CLASSIFIER CRON PROMPTS GALAT FILE COMMIT KARNE KO KEHTE THE - ab theek hain. Woh 'Commit LAST-MESSAGE.md' kehte the, par unki files LAST-MESSAGE-baseline.md aur LAST-MESSAGE-classifier.md hain; LAST-MESSAGE.md fixer ki hai. Isi wajah se unki reports 02 Dec aur 01 Dec par atki thi. KOTLIN 8 DOCX REFUSED ALAG PROBLEM HAI: 041122-Account_Opening_Form 11->9, Account_Opening_Form_Fillable_filled 11->9, Prakashan 11->10, baaki 5 two->one. Unme se 5 carrier merge se theek hone chahiye; 350_question_paper aur itr-computation-with-slab-table alag cause hain. PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18-AG-01 | 18_displacement | audit | independently verify that exactly 20 documents fail only 18_displaceme | 09:03 | 09:15 | landed | VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md |
| 18-AG-02 | 18_displacement | root-cause | does the whole-point quantisation of page geometry reach colX as well  | 09:03 | 09:15 | landed | PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `08:49` attempt 205 on 18_displacement -> lead
- `09:39` attempt 206 on 18_displacement -> reverted (0/244 moved)
- `11:07` attempt 207 on 18_displacement -> lead
- `11:36` attempt 1 on 45_char_accuracy -> kept
- `12:37` attempt 208 on 18_displacement -> lead
- `12:44` attempt 209 on 18_displacement -> lead
- `13:42` attempt 19 on 00_page_count -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
