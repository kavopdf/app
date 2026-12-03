# Fixer report - 2026-12-03 06:58

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 06:58 → 08:19 IST · 1h 20m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 208 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 0 vs ATTEMPTS.json history 1; next-run evidence: the Next-run block names FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md vs that file is not in the repository - the block tells the next run to trust a measurement it cannot read, so either restore the file or remove the instruction to skip re-verification; subagents: 2 deployed vs no FINDINGS filename carries pageA-01, patch-landing-re - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:00 | **error** | 0/43 | page-top gap carried by w:pgMar (PATCHES/PAGE-TOP-MARGIN-03DEC.patch): Google 40/42->42/42 on 416+412 as measured 06:01, but full-corpus LO score regresses 122 documents beyond the 6.8pt noise floor ( |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Because the repair the last run handed over is refuted on the full corpus, and this run proved it instead
> of landing it.**
>
> The 02:56 run left a measured patch: carry the page-top gap in `w:pgMar` instead of a page-top `w:before`,
> which takes `416_many_tiny_pages` and `412_page_labels_roman` from 40/42 to 42/42 in Google. It cost about
> 50 minutes to land and that run ended with 35 left. This one had the slot to land it.
>
> It did not land, and the reason is a measurement, not a clock. An independent agent re-measured the patch on
> all 22 multi-page documents in the corpus, unpatched against patched, in LibreOffice: 0 page-count changes,
> but six documents moved the wrong way — `57_centred_title_page_left_body_pages` by 170 pt and
> `12_stamp_across_page_break` to a first line 5 pt ABOVE the page top. The cause is structural: `w:pgMar` is
> a section property and the gap is a page property, and the patch read the gap from the last page it wrote and
> imposed it on the whole section.
>
> So the run wrote the guard the patch needed — one gap per document, admitted only when every page draws it
> within a point — and measured it twice. On the 22 multi-page documents it is exactly what it claims: 0 of 22
> moved, 0 page counts changed, and the two target documents keep `w:top` at 1227 and 1790 twips. On the whole
> corpus it is not: 213/213 documents scored on the guarded engine, and `regress.py --check` reports **142
> documents worse on share@5**, `30_mixed_font_sizes_one_baseline_txtpos` from 1.90 to 59.06. The gate refused
> the commit and was right to. The engine was reverted; `app/` is clean and the fingerprint is back to
> `6c932780c45671c4`.
>
> **Why the 22-document proof did not carry, and this is the finding worth the slot:** the sample was
> multi-page and the damage is single-page. 192 of the 214 documents are one page, and on a one-page document a
> uniformity guard admits trivially — there is only one page to agree with. The guard excluded exactly the
> documents where the section/page mismatch bites and admitted the whole single-page majority. And the sample
> was read with first-line y and page count while the corpus scores `share@5`: on the admitted multi-page
> documents the first line did not move, because the transfer really is exact there, while the pixel metric on
> single-page documents moves by tens of points. A construct that changes a page margin has to be judged on the
> pixel metric.
>
> One agent was deployed and it ran **24 minutes inside the turn**, not in the background: on an unattended run
> `delegate_task` returns its finished result in the same turn, so a second agent would have spent the slot this
> run needed to measure. It was worth its cost — it is the measurement that stopped a 142-document regression
> being committed.

## The txt

| | |
|:--|:--|
| Measured | **4.4 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-01` | does the page-top patch regress page count and first | 08:07 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 06:58 → 08:19 · 1h 20m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 392 |
| Longest silence | **8.6 min** — from 08:10:48, after `dead claim cleared by force release` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **17 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **46 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **3 min** | `#` |
| other - not attributed to a tool | **10 min** | `###` |

The unattributed row is 33 distinct beat(s) that matched no phase. They said:

- `applying page-top patch with a uniformity guard`
- `building guarded engine`
- `fetching corpus`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. PAKKA KARO - YE PAANCH BAATEIN PEHLE PADHO, YE GALAT SABIT HO CHUKI HAIN. (agent, 01-03 Dec) 1. share@5px: KAM = BEHTAR. Ye siyahi ka hissa hai jo apni jagah se 5 px se ZYADA door hai - p2w.py:1053 problem 'none' return karta hai jab share5 <= 1.0, comment 'at most 1 % of ink over 5 px away'. median_pt gawahi deta hai: rank 1 (041122, share5 98.65) ka median displacement 477.6 pt hai, rank 213 (412_page_labels_roman, share5 0.0) ka 0.0. Rank column worst-first sorted hai (p2w.py:2033, key=lambda x: -x['share5']), isliye sabse bada number sabse behtar LAGTA hai - hai nahi. cronreport.py aur regress.py dono pehle se sahi the; ek agent commit ne unhe ulta kar diya tha aur 91aedeb mein revert hua. Rank column dekh kar unhe dobara ulta mat karo. 2. 8fb4f503 (spacer) REFUTED hai - dobara mat try karo. Usne min(wantTw, roomTw) ko 0.70*wantTw se badla tha (DocxWriter.java:6171). min(fraction, room) bana kar, engine build kar ke, table-with-no-header-row convert kar ke naapa: 47.48 -> 47.48. Files alag hain, score ek hundredth nahi hila. 3. 33863086 ('a single-line cell is written at its row's height') UNTESTED hai - suspect, cause nahi. Us document mein 78 w:tr rows hain. Test karne ka ek hi tareeka jo chalta hai: woh ek commit revert karo, build karo, convert karo, share5 naapo, aur number hile tabhi maano. 4. WINDOW: table-with-no-header-row ka share5 0.61 tha 6582e6a7 (26 Nov 20:47) par aur 47.48 hua 560986db (27 Nov 20:43) par. Us window mein do engine commit hain aur dono tree mein hain, koi revert nahi hua: 8fb4f503 aur 33863086. 84 documents bigde, jinme 40 table-shaped hain mean +9.9 ke saath against +3.4 baaki sab ke - yeh ratio hi ek construct ka proof hai, 84 alag galtiyon ka nahi. 5. 18_displacement ke liye TEEN raaste REFUTED hain: partial-spend (68_journal_wide_table_spanning, corpus ka sabse bada gap 144 pt, unmodified engine par 41/42 aur partial spend ke saath 40/42 - kuch nahi badla, plus naya 59_shape_anchor); gap (border 1 apni rule se 0.5 pt ke andar); below=flowBoxPt*(1-LINEBASE) (flush par flowBoxPt 0 hai); aur kind!=0 guard (hataane se kuch nahi badla). Flush-by-top patch PROVEN hai (32strokelines Google mein FAIL->PASS) par 18_displacement todta hai. BACHA HUA: reader ki position carrier paragraph ke baad - woh untested hai. 6. LO STORE 149 ROWS PEEECHE HAI, 17 NAHI. benchmarks/gverify-lo/ mein 147 rows 2d7332b4 par, 65 e2e92d44 par, 2 a05b20eb par - tree ke engine par ek bhi nahi. RANKING.csv, jise docx ratchet padhta hai, ek aise engine ko describe kar rahi hai jo tree mein nahi hai. regress.py ab 'lo-leg : BLIND' chhapta hai. Google store bhi: 214 files, 206 scored, 8 page_count_refused - commit message mein '214 of 214' likhna galat hai. 7. ConvertOne <in.pdf> <outDir> leta hai, file path nahi. File naam dene se har 'docx' directory ban jaati hai aur measure_doc nau minute soffice ko uspar retry karta rehta hai. 8. Arithmetic jo symptom se match kare, woh evidence NAHI hai. 160 tw = 8 pt next to median_pt 4.8 proof jaisa laga tha - tha nahi. Sirf measurement count karti hai. DETAIL: FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md (refutation ke saath), FINDINGS/TABLE-REGRESSION-TRACED-NOT-THE-SPACER-01DEC-agent.md, FINDINGS/TWO-REFUTATIONS-NOT-IN-THE-REPO-03DEC-agent.md, FINDINGS/TWO-CLAIMS-VERIFIED-03DEC-agent.md, FINDINGS/THE-CORPUS-IS-IMPROVING-MEASURED-01DEC-agent.md READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. APPLY THE PAGE-TOP PATCH FIRST - it is measured twice and costs ~50 min to land. git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch, then corpus-convert.py --force, score-slice.py to DONE, rank.py, regress.py --stamp --only docx, restamp_txt.py --run --apply, regress.py --check. It takes 416_many_tiny_pages and 412_page_labels_roman to 42/42 in Google on the built engine (both 40/42 today) and pays the page-top gap down on every multi-page document whose first line sits below the sheet's top edge. Do not re-derive the mechanism - FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md has the 1:1 measurement on two documents and both refuted repairs. DO NOT take 60_text_column_right_edge or 47_margins: the font wall is now CLOSED by measurement - zero of the 214 PDFs use a Condensed DejaVu face and 76 carry a DejaVu face, so no legal metric-identical rename exists (FINDINGS/ExplA-01-ExplA-02-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-AND-NO-DOC-IS-CONDENSED-03DEC-fixer.md). The one live case is DejaVuSansMono -> Courier New at 0.9968 width, mono to mono, which needs a SAME_FACE entry with a proof obligation. After the patch, the next class is 18_displacement FILTERED to documents that declare only Google-carried faces: 4 of them, med_dy inside +-3.6 pt with no drift. INSTRUMENT: RUN.json's attempt counter disagreed with the ledger (3 vs 2) because a rebase merged two runs' RUN.json and the newer started_ts window over-counted; re-derived to 2. It is a derived value, so a merge can make it wrong again - report.py's self-check catches it.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
