# Fixer report - 2026-12-03 09:23

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 09:23 → running IST · 17 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 238 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; next-run evidence: the Next-run block names FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md vs that file is not in the repository - the block tells the next run to trust a measurement it cannot read, so either restore the file or remove the instruction to skip re-verification; .txt scored: RANKING-TXT says 236 vs corpus says 244 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:39 | **reverted** | 0/244 | slot-mean geometry patch (PdfToWord slotX/slotY at the cell emit, 7873) built and measured in Google on table-with-no-header-row: control n_out 12/215, patched n_out 100/215, same instrument (dy.py ov |

## Why nothing moved, in this run's own words

> **Because the repair the last run told me to build is now measured, in Google, and it is eight times worse.**
>
> I came in with the previous run's instruction: start at the root cause, not at the writer. `PdfToWord.java:7873`
> builds each cell rectangle from `keyX`/`keyY` — whole-point integers — so a page drawn at a uniform 18.40 pt
> pitch reaches the writer as 18/19, and the writer's `w:trHeight` alternates 350/370. Emit the slot mean instead,
> the slot already holds the unrounded `Edge` objects, and the page's true geometry comes back.
>
> I built exactly that. Three edits, one function, both axes — and it does what it says: the emitted docx goes
> from `350,350,370,350,370,...` to `358` on all 26 rows. 368 twips is the page's own 18.40 pt; `DocxWriter`
> then subtracts `ROW_RUNG_UNDER_TW` (10) and writes 358.
>
> Then I measured both arms in Google Docs, same four steps, same instrument:
>
>     control, HEAD            n_out  12 of 215    med dy +0.09    FIT +0.93 + 0.01022·y
>     slot mean applied        n_out 100 of 215    med dy +2.25    FIT +3.86 + 0.01795·y
>
> Eight times worse, and `verify_google.py` scores both `41/42 FAIL` — the binary check cannot tell them apart.
> The alternating 350/370 is not an artefact. It is the compensation `DocxWriter.java:6557` documents in its own
> comment: Google lays a declared `w:trHeight` about 1.5x the declaration's own change. Uniformising the pitch
> removes the compensation and hands Google a value 0.5 pt short of the page, 26 times.
>
> So the previous run was right for the reason it could not see, and its root-cause instruction was wrong in the
> direction it pointed. That is worth more than an attempt that half-worked: **the pitch family stays closed, and
> now it is closed from the parser end as well as the writer end.** The patch is kept at
> `PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch` so nobody rebuilds it.
>
> **What the control bought.** The control arm is `n_out 12` against a page budget of **11** — one run over, on
> 215. And the residual is not a pitch at all: `FIT dy = +0.93 + 0.01022·y`, top of page −1.36, bottom +3.52.
> The table starts 1.36 pt high and ends 3.52 pt low: **1.2 % too tall over its 26 rows, first row short, last row
> long.** A mean cannot fix a distribution, which is exactly why every uniform arm — six of the last run's, mine
> now — lands worse. The lever is the shape of the 26 declarations or the table's top edge. That is the next
> attempt and it is written down in the finding, not in a memory.
>
> **Two instrument faults found on the way, both real.** `verify_google.py --json` returns
> `detail["18_displacement"] == null` on this document with and without `--docx`, although commit `da43e56f`
> added the per-page `runs / n_out / budget / worst_pt` block at lines 6107-6120 — so the number the previous
> report is built on is not readable from the committed instrument on this document, and I measured both arms
> with `dy.py` instead of trusting the 28 in that report. And the corpus Drive folder holds **four** files named
> `table-with-no-header-row` (25, 27, 27, 30 Nov); `refresh-google.py` keys on name, so "213 names, 213 files"
> is not "213 documents".

### The run before this one said

> **Because the repair I had the evidence for was wrong, and I found that out in twelve minutes instead of
> forty-three.**
>
> I came in with a clean diagnosis. `table-with-no-header-row` declares `w:trHeight` 350 on 16 rows and 370 on
> 10, for a page whose rules and baselines are both a uniform 18.40 pt. The model's own table average is 368 tw
> — right — and it is thrown away per row because `rowEdge` is quantised to whole points before it is
> differenced (`PdfToWord.mergeEdges` keys a horizontal edge by `Math.round(e.top)`), so 86.52 / 104.92 / 123.32
> arrive as 87 / 105 / 123 and their differences alternate 18, 18, 19. The obvious repair is to use a uniform
> pitch. I built it, converted, rendered and scored it. It was worse: `n_out` 28 → 116.
>
> So I built the other obvious one — the file's own calibration says a declared 350 lays exactly 18.40 pt, so
> declare 350 everywhere. Worse again: 28 → 188, and the table came out 137 pt short. Then the four-point probe
> that the file's own note says is the way to get the constant: 355, 360 and 365 render **identically**, which
> means there is no constant to interpolate to. Six Google renders of one document, and the alternating 350/370
> the engine already writes beats every uniform value by a factor of four to seven.
>
> That is why nothing moved: the thing I was sure of was a rounding artefact that is, in the renderer, doing
> useful work. A uniform pitch has no cancellation; the alternating one does, and its 5.8 pt residual is much
> smaller than the 13 pt a uniform overshoot would leave. **The pitch family is closed and the next run should
> not reopen it without a new mechanism.**
>
> What the slot bought instead is the thing that made all six arms affordable: the Google loop now runs in-slot,
> documented and proved, so a candidate costs four Drive calls and one verifier run instead of a 43-minute
> corpus score. That is what turned a 50-minute mistake into a 12-minute one.
>
> **And it bought the root cause.** Six of my own renders said "no uniform declaration works" but could not say
> why. A sub-agent reading the parser said why in 105 seconds: the cell rectangles are built from
> `pointKey`'s rounded integers, so the page's true geometry is destroyed before the writer sees it and every
> `w:trHeight` value I could pick was scaling an input that already alternated. The next run does not have to
> search for that any more.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **17 min ago** |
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
| Slot window | 09:23 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **7.3 min** — from 09:23:32, after `gaps.py: reading the timeline` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: two agents back; slot-mean patch refuted on twips, going to Google`
- `relay: slot-mean patch applied, building`
- `relay: slot mean refuted in Google (12 -> 100), writing it up`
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
