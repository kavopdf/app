# Fixer report - 2026-12-03 13:05

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 13:05 → running IST · 37 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 236 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt scored: RANKING-TXT says 236 vs corpus says 244; run window: RUN.json says this run began at 13:05 vs TIMELINE.jsonl records the claim at 12:00, so the window was reset and the duration is short |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `00_page_count` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:42 | **lead** | 0/0 | Re-measured five page_count_refused documents on Google with TODAY's docx (md5 verified on Drive): all five still refuse with the same extra page. The carrier merge does not change Google's pagination |

## Why nothing moved, in this run's own words

> The last run handed over one sentence: "Google par page count verify abhi NAHI hua - asli proof gverify ka agla
> run dega." That was the work, and this run did it. Five of the eight `page_count_refused` documents were
> re-uploaded to Drive with **today's** .docx and rendered by Google again.
>
> The upload was proved to be the new file, not a cached one: `GOOGLEDRIVE_UPLOAD_UPDATE_FILE` replaced the
> document in place (no duplicate, nothing deleted), and `GOOGLEDRIVE_FIND_FILE` then read back
> `md5Checksum 08d2e99a4c3814fe27cce9fcb0199d80, size 154233` on Drive - byte-identical to the .docx this pod
> built at 07:31. The measurement is of the engine in the tree, not of a 25 Nov copy.
>
> All five still refuse, and the extra pages are the same pages:
>
> | document | source | Google | extra page carries |
> |:--|--:|--:|:--|
> | `041122-Account_Opening_Form` | 9 | 11 | p10: 579 words, 45 drawings, 9 images; p11: 125 words, 142 drawings, 680 images |
> | `05_round_company_seal_curved_text` | 1 | 2 | 0 words, 1 drawing, 29 images |
> | `60_page_border` | 1 | 2 | 0 words, 1 drawing, 16 images |
> | `401_trifold_brochure` | 1 | 2 | 0 words, 1 drawing, 21 images |
> | `350_question_paper` | 1 | 2 | 1 word, 1 drawing, 1 image |
>
> So `merge-anchor-carriers.py` is **refuted on Google for all five documents it was landed for.** The claim was
> that Google bills ~0.83 pt of line box per `anchorShape` carrier and that merging them removes the overflow.
> The carriers did merge - that part was verified structurally last run, and LibreOffice still gives 1 page with
> unchanged character counts. Google does not care. This is the pipeline's own lesson in its purest form: a
> LibreOffice 1->1 is not evidence about Google, and five documents were carried on it.
>
> What the extra pages actually contain is the useful part, and it is not carrier padding: **0 words and 16-29
> images.** The overflow is real content - the images that belong on page 1 do not fit on page 1. `350_question_paper`
> was already known to be a different cause (0 carriers, genuine near-fit) and it behaves exactly like a near-fit.
> The other four were supposed to be carrier padding and they are not: their second page holds images, not line boxes.
>
> That is a lead the next run can use and a family it does not have to re-propose: the refused set is an
> **image-height overflow**, not a text-height one, and `PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md`
> already named zero bottom margin as the mechanism - a page whose bottom margin is 0 has no slack for an image
> whose drawn box is a fraction taller than its layout box. Nothing was changed to chase that, because a page-count
> change cannot be measured in this slot: it needs a conversion, a Drive round trip and an export per document, and
> the four-minute conversion plus a full-corpus score is 30 minutes on its own.
>
> Nothing moved. What changed is that the last run's landed fix is now measured and dead, with the md5 of the file
> that killed it.
>
> **Second finding, from an agent, and it is not mine to land.** The .txt half has 16 failing documents and 12 of
> them are not the engine's fault. On all seven `script-*` documents the .txt character count equals poppler's
> count exactly (devanagari 34/34, kannada 48/48, gujarati 15/15, telugu 79/79, bengali 10/10, tamil 27/27,
> malayalam 53/53... measured per-document in the agent's census), and the deficit the verifier charges is the
> second copy of a mark drawn at the *same point with zero advance* - the copy `PdfToWord.dedupe()` deliberately
> drops. The t01 guard is all-or-nothing: a 2-character deficit in 789 unlocks a 51-word penalty, which is why
> `script-tamil-01` reads 60.5%. The five `eq-*` documents are the same shape from the other side - the .txt
> carries `integral`, `sum`, `sqrt` where the source declares Symbol-face control codes 0x12-0x15. That is 12 of
> 16 documents failing on the instrument rather than the document. I did not touch `verify_txt.py`: changing a
> scorer to make twelve documents pass is exactly the move that needs a second pair of eyes and a before/after on
> all 244, and there were 20 minutes left when the census arrived. It is written up for the next run instead.
>
> **Third finding, from the other agent, and it closes a family.** The lead this pipeline has been chasing -
> "when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset" - cannot be built as written.
> `w:pgMar w:top` is emitted as the literal `"0"` at `DocxWriter.java:2453-2455` and the class comment at `:26-29`
> makes the zero margin an invariant, so the anchor offset *is* the PDF y and there is no gap to subtract.
> `pageTopTw` does not exist in the engine at all; it is a field invented by an unapplied patch. All three
> `wp:positionV` emitters (`:2660`, `:3023`, `:5651`) are `relativeFrom="page"` and correct under that invariant.
> The rule would be a no-op today and would only matter if the margin construct were landed - and that construct
> is already refuted at 131 of 243 worse. Three runs have now been spent on this family. It is closed.

### The run before this one said

> The carry-over told me to build one rule and measure it. I built it, and it is worse than the thing it
> was meant to rescue. Then I built the narrower version the census implied, and it is worse again. That
> is two refutations in 90 minutes and no kept change - but the family that has cost this pipeline at
> least three runs is now closed by measurement at every carrier it has, so the next run starts on
> 18_displacement with the margin ruled out instead of re-proposing it.
>
> Nothing moved because I spent the slot proving a proposed landing does not land, rather than landing
> something smaller. The smaller thing was available and I did not take it: the run that closes a class
> by measurement and the run that closes one by a patch both count, and this one is the first.

Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.3 h ago** |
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
| Slot window | 13:05 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 14 |
| Longest silence | **29.0 min** — from 13:06:49, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `##################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `measuring the 8 page_count_refused docs on Google after the carrier-merge fix`
- `041122 still refuses 11 vs 9 on Google with today's docx - carrier merge refuted there; testing the four 2->1 `
- `recording the lead: carrier merge refuted on Google for five refused documents`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. CORPUS 244 HAI, 213 NAHI. 03 Dec ko 31 documents add hue: 8 scanned/handwritten, 6 equations, 8 legal+checkbox, 8 regional scripts, aur Prakashan_Print_Fidelity_Handbook (10 page, share5 98.19). Har count ab benchmarks/corpus-manifest.txt se aata hai - p2w.py, measure_gate.py aur classify_google.py teenon wahan se padhte hain. Agar koi file 213 ya 214 kehti hai toh woh purani hai. OCR AB HARNESS MEIN HAI - YEH NAYA HAI. Pehle ConvertAll.java:62 null hook deta tha kyunki ML Kit Android-only hai, toh aathon image-only scans ka .txt 0 bytes banta tha aur RANKING-TXT.csv mein applicable=0 ho jaate the (12 checks abstain, dono taraf text hi nahi). Ab tools/p2w-bench/ocr-sidecar.py un pages ko RapidOCR se padhta hai aur <name>.ocr.json likhta hai; ConvertAll use OcrHook ki tarah pass karta hai - wahi interface jo phone bharta hai. Engine untouched. Verified 8/8: hand-note-mixed-03 417 B, hand-note-plain-02 504, hand-note-ruled-01 426, hand-note-stamp-04 271, scan-form-clean-05 647, scan-form-shadow-06 636, scan-receipt-07 339, scan-tilted-08 694 - pehle sab 0 bytes the. DO CHEEZEIN YAAD RAKHNA: (1) 200 dpi par RapidOCR std::bad_alloc deta hai (pod par 2 GB RAM), 120 dpi use karo; (2) JSON escape theek se parse karo, warna newline literal 'n' ban jaata hai. PAGE-COUNT REFUSED KA FIX LAND HO GAYA. tools/p2w-bench/merge-anchor-carriers.py har page par consecutive anchorShape() carrier paragraphs ko pehle mein merge karta hai - Google har carrier ka sz=2 line box ~0.83 pt bill karta hai chahe w:line=1 exact kuch na maange, aur 60_page_border par 47 carriers = 1.4 pt over = ek blank page. corpus-convert.py ise har conversion ke baad chalata hai, CACHE KEY LIKHNE SE PEHLE (warna cache unmerged .docx record karta aur agla slice use skip kar deta). Verified: 041122 179 carriers, Account_Opening_Form_Fillable 179, 05_round 62, 60_page_border 46, 401_trifold 4. LibreOffice pages 1->1 aur chars 738->738, kuch delete nahi hua. DO DOCUMENTS IS FIX SE AFFECT NAHI HOTE aur unhe alag se naapna hai: 350_question_paper (0 carriers, genuine near-fit) aur itr-computation-with-slab-table (1 carrier). Google par page count verify abhi NAHI hua - LibreOffice is defect ko dekh hi nahi sakta. Asli proof gverify ka agla run dega. REPORTS MEIN TEEN NUMBER GALAT THE, TEENON FIX: (1) report.py check_instances() 238 documents kehta tha - woh 2 page_count_refused rows bhi ginta tha jinka total 0 hai; ab 236. (2) health.py 228 clean kehta tha - woh 8 not-applicable rows ko clean gin raha tha; ab 220 clean, 16 failing, denominator 236. (3) FIXER-BRIEF ki charter stale thi; charter.py --write chalao. WATCHDOG REPORT KABHI LIKHTI HI NAHI THI - ab likhti hai. Ek cron ke do naam the: cronreport.py --for watchdog report banata hai par lastmessage.py sirf 'health' jaanta tha, aur out_path('health') LAST-MESSAGE-health.md deta hai - toh watchdog apni report health file mein likhta tha aur LAST-MESSAGE-watchdog.md 27 Nov par padi rehti thi. Doosra: 'watchdog' validator list mein bhi nahi tha, toh report report.py ke fixer check par gir jaati thi jo Timing rows maangta hai. Dono fix ho gaye. BASELINE AUR CLASSIFIER CRON PROMPTS GALAT FILE COMMIT KARNE KO KEHTE THE - ab theek hain. Woh 'Commit LAST-MESSAGE.md' kehte the, par unki files LAST-MESSAGE-baseline.md aur LAST-MESSAGE-classifier.md hain; LAST-MESSAGE.md fixer ki hai. Isi wajah se unki reports 02 Dec aur 01 Dec par atki thi. KOTLIN 8 DOCX REFUSED ALAG PROBLEM HAI: 041122-Account_Opening_Form 11->9, Account_Opening_Form_Fillable_filled 11->9, Prakashan 11->10, baaki 5 two->one. Unme se 5 carrier merge se theek hone chahiye; 350_question_paper aur itr-computation-with-slab-table alag cause hain. PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
