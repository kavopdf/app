# P2W Fixer - Run Report

**03 Dec 2026 · slot 12:00 → running IST · 46 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 236 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt scored: RANKING-TXT says 236 vs corpus says 244 |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:37 | **lead** | 0/None | anchor compensation refuted in three arms: rule applied exactly (2888 anchors, 12/12 docs, delta = pgMar top) but 3.7x-20x worse than guarded-only on 4 documents measured with p2w.measure_doc; page-re |
| 12:44 | **lead** | 0/None | page-top margin gated to multi-page documents: 199 of 211 affected documents are single page and become byte-identical to HEAD (proved on 4 by sha1), but the remaining 12 are 11 worse / 1 unchanged / |

Three carriers of the same idea, all measured on this engine today:

| carrier | outcome |
|:--|:--|
| gap → `w:pgMar`, guarded, every document | 131 of 243 worse (previous run) |
| + compensation on every page-relative anchor | **worse still** — 3.7×–20× the guard alone; the anchors were never charged |
| gap → `w:pgMar`, multi-page documents only | 11 of 12 worse, 1 unchanged, 0 better; two clean documents destroyed |

**The page-top-margin family is closed.** Full numbers, the anchor census and the reproduce block:
`FINDINGS/ANCHOR-COMPENSATION-REFUTED-THREE-ARMS-03DEC-fixer.md`. Both refuted patches are kept in
`PATCHES/` so nobody rebuilds them.

## Why nothing moved, in this run's own words

> The carry-over told me to build one rule and measure it. I built it, and it is worse than the thing it
> was meant to rescue. Then I built the narrower version the census implied, and it is worse again. That
> is two refutations in 90 minutes and no kept change - but the family that has cost this pipeline at
> least three runs is now closed by measurement at every carrier it has, so the next run starts on
> 18_displacement with the margin ruled out instead of re-proposing it.
>
> Nothing moved because I spent the slot proving a proposed landing does not land, rather than landing
> something smaller. The smaller thing was available and I did not take it: the run that closes a class
> by measurement and the run that closes one by a patch both count, and this one is the first.

## The txt

| | |
|:--|:--|
| Measured | **3.4 h ago** |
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
| Slot window | 12:00 → running · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **25.2 min** — from 12:00:37, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **11 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `checking gates at HEAD`
- `building patched engine`
- `rebuilding guarded-only arm`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

CORPUS 244 HAI, 213 NAHI. 03 Dec ko 31 documents add hue: 8 scanned/handwritten, 6 equations, 8 legal+checkbox, 8 regional scripts, aur Prakashan_Print_Fidelity_Handbook (10 page, share5 98.19). Har count ab benchmarks/corpus-manifest.txt se aata hai - p2w.py, measure_gate.py aur classify_google.py teenon wahan se padhte hain. Agar koi file 213 ya 214 kehti hai toh woh purani hai. OCR AB HARNESS MEIN HAI - YEH NAYA HAI. Pehle ConvertAll.java:62 null hook deta tha kyunki ML Kit Android-only hai, toh aathon image-only scans ka .txt 0 bytes banta tha aur RANKING-TXT.csv mein applicable=0 ho jaate the (12 checks abstain, dono taraf text hi nahi). Ab tools/p2w-bench/ocr-sidecar.py un pages ko RapidOCR se padhta hai aur <name>.ocr.json likhta hai; ConvertAll use OcrHook ki tarah pass karta hai - wahi interface jo phone bharta hai. Engine untouched. Verified 8/8: hand-note-mixed-03 417 B, hand-note-plain-02 504, hand-note-ruled-01 426, hand-note-stamp-04 271, scan-form-clean-05 647, scan-form-shadow-06 636, scan-receipt-07 339, scan-tilted-08 694 - pehle sab 0 bytes the. DO CHEEZEIN YAAD RAKHNA: (1) 200 dpi par RapidOCR std::bad_alloc deta hai (pod par 2 GB RAM), 120 dpi use karo; (2) JSON escape theek se parse karo, warna newline literal 'n' ban jaata hai. PAGE-COUNT REFUSED KA FIX LAND HO GAYA. tools/p2w-bench/merge-anchor-carriers.py har page par consecutive anchorShape() carrier paragraphs ko pehle mein merge karta hai - Google har carrier ka sz=2 line box ~0.83 pt bill karta hai chahe w:line=1 exact kuch na maange, aur 60_page_border par 47 carriers = 1.4 pt over = ek blank page. corpus-convert.py ise har conversion ke baad chalata hai, CACHE KEY LIKHNE SE PEHLE (warna cache unmerged .docx record karta aur agla slice use skip kar deta). Verified: 041122 179 carriers, Account_Opening_Form_Fillable 179, 05_round 62, 60_page_border 46, 401_trifold 4. LibreOffice pages 1->1 aur chars 738->738, kuch delete nahi hua. DO DOCUMENTS IS FIX SE AFFECT NAHI HOTE aur unhe alag se naapna hai: 350_question_paper (0 carriers, genuine near-fit) aur itr-computation-with-slab-table (1 carrier). Google par page count verify abhi NAHI hua - LibreOffice is defect ko dekh hi nahi sakta. Asli proof gverify ka agla run dega. REPORTS MEIN TEEN NUMBER GALAT THE, TEENON FIX: (1) report.py check_instances() 238 documents kehta tha - woh 2 page_count_refused rows bhi ginta tha jinka total 0 hai; ab 236. (2) health.py 228 clean kehta tha - woh 8 not-applicable rows ko clean gin raha tha; ab 220 clean, 16 failing, denominator 236. (3) FIXER-BRIEF ki charter stale thi; charter.py --write chalao. WATCHDOG REPORT KABHI LIKHTI HI NAHI THI - ab likhti hai. Ek cron ke do naam the: cronreport.py --for watchdog report banata hai par lastmessage.py sirf 'health' jaanta tha, aur out_path('health') LAST-MESSAGE-health.md deta hai - toh watchdog apni report health file mein likhta tha aur LAST-MESSAGE-watchdog.md 27 Nov par padi rehti thi. Doosra: 'watchdog' validator list mein bhi nahi tha, toh report report.py ke fixer check par gir jaati thi jo Timing rows maangta hai. Dono fix ho gaye. BASELINE AUR CLASSIFIER CRON PROMPTS GALAT FILE COMMIT KARNE KO KEHTE THE - ab theek hain. Woh 'Commit LAST-MESSAGE.md' kehte the, par unki files LAST-MESSAGE-baseline.md aur LAST-MESSAGE-classifier.md hain; LAST-MESSAGE.md fixer ki hai. Isi wajah se unki reports 02 Dec aur 01 Dec par atki thi. KOTLIN 8 DOCX REFUSED ALAG PROBLEM HAI: 041122-Account_Opening_Form 11->9, Account_Opening_Form_Fillable_filled 11->9, Prakashan 11->10, baaki 5 two->one. Unme se 5 carrier merge se theek hone chahiye; 350_question_paper aur itr-computation-with-slab-table alag cause hain. PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
