# 18 DEC FIXER - STAGE A, GOOGLE 4 REFUSED / LO 0, ONE ARM CLEARED A REFUSAL AND WAS REFUTED ON THE PIXEL LEG

**Stage A.** slot 08:54 -> running IST. Google refused **4**, LibreOffice refused **0** - both read live off `gverify.py --report`
after the corpus was built and fully scored on this pod. While either is above zero the only legal row
is `[page-count]`, and that is the only kind touched.

**No patch landed. No refusal count was lowered. The one arm that reached Google 4 -> 3 was refuted by
its own pixel leg at corpus scale, reverted, and recorded as attempt 150.**

| | Google | LibreOffice |
|---|---:|---:|
| documents clean, every check offered | **13** | **68** |
| documents refused (page count) | **4** | **0** |

The four refusals, unchanged: `041122-Account_Opening_Form` 12/9, `Account_Opening_Form_Fillable_filled`
12/9, `Prakashan_Print_Fidelity_Handbook` 12/10, `eq-matrix-05` 2/1.

**What the pitch-in-line arm bought, before it was refuted:** `eq-matrix-05` 2 -> 1 (CLEARED,
450 characters preserved, ink bottom 817.3 of 842.0 pt) and `Prakashan` 12 -> 11. **What it cost:**
`410_form_xobject_reused` 0.00 -> 62.44, `417_rotate180_and_mirrored` 5.50 -> 66.79,
`script-bengali-02` 2.84 -> 63.71 and four more. The 8-document pixel screen had read 8 of 8 "same".
The cost is structural - preserving the advance while moving height into the box lifts every baseline
by `0.2 * delta`, and cancelling the lift grows the advance by the same amount.

**Left standing:** engine reverted to `d68eac4fcd2fedff`, corpus rebuilt on it, all 243 re-scored on
HEAD, `regress.py --check` **PASS**. Finding:
`FINDINGS/PITCH-IN-LINE-IS-REFUTED-AT-CORPUS-SCALE-18DEC-fixer.md`.

**New this run, and Stage-A work for the next one:** scoring HEAD's engine for the first time exposed
`script-mixed-indian-07` at **32.46** against a frozen baseline of **6.39** - a regression hidden for
weeks because `benchmarks/RANKING.csv` was measured on `7cef7b3b4a2da27c` and never on the engine in
the tree.

---

# P2W Fixer - Run Report

**18 Dec 2026 · slot 09:13 → 09:44 IST · 30 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| Check-instances passing | **9193** of 9945 (92.4%) on 228 documents |
| Check-instances still failing | **752** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 2 engines over the 12 row(s) that are not this tree's document: 19282927258e6ed6=8, 7cef7b3b4a2da27c=4 vs those rows are a sum across builds; 232 row(s) are the tree's document; gverify-lo engines: 2 engines over the 48 row(s) that are not this tree's document: d68eac4fcd2fedff=45, 7cef7b3b4a2da27c=3 vs those rows are a sum across builds; 196 row(s) are the tree's document; oldest Google stamp: 2026-12-15T16:01:44 (60 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **12** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 12 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:38 | **reverted** | 0/None | THREE ARMS MEASURED ON THE RENDERER THAT DECIDES, ALL REFUTED; HEAD kept. (1) VECTOR-SHAPE COALESCING: 041122-Account_Opening_Form carries 2463 anchored vector shapes (2463 wp:anchor, 31 of them prstG |
| 09:43 | **reverted** | 0/None | PAGE-BREAK CARRIER -> w:pageBreakBefore ON THE NEXT PARAGRAPH, BUILT IN THE WRITER AND MEASURED: no gain. The page loop's carrier (:2357-2364, the live one; breakPage :1815 is dead code under BREAK_WH |
| 09:43 | **reverted** | 0/None | BOTH ARMS TOGETHER, BUILT AND MEASURED: 12 pages. Vector-shape coalescing as implemented in merge-anchor-carriers.coalesce_shapes() (2463 -> 60 anchored vector shapes, grouped per paragraph per fill a |
| 09:54 | **reverted** | 0/None | pitch-in-line landed as default: Google eq-matrix-05 2->1 CLEARED, Prakashan 12->11, refusals 4->3 - refuted on the full-corpus pixel leg, 7 documents displaced (410_form_xobject_reused 0.00->62.44, 4 |

## Why nothing moved, in this run's own words

> Nothing moved because the one construct that cleared a Google refusal had a cost the pipeline had
> never measured, and measuring it at full corpus scale is what refuted it.
>
> The pitch-in-line arm (`-Dp2w.pitchinline`, already in the tree gated OFF and never measured at
> corpus scale) folds the line pitch out of `w:before` and into `w:line`. It works on the primary
> renderer: eq-matrix-05 went 2 pages to 1 - CLEARED, against a control converted in the same session
> - and Prakashan went 12 to 11. Google refusals 4 -> 3, content byte-identical.
>
> It is refuted by its own pixel leg. Landing it and scoring all 243 documents made rank.py read seven
> documents displaced hard: 410_form_xobject_reused 0.00 -> 62.44, 417_rotate180_and_mirrored
> 5.50 -> 66.79, script-bengali-02 2.84 -> 63.71, script-malayalam-06 5.29 -> 57.95, checkbox-blank-05
> 0.00 -> 54.07, 20_numbered_list_separate_column_txtpos 0.02 -> 52.88, 412_page_labels_roman
> 0.00 -> 52.76.
>
> The cost is structural, not a tuning error. A line's baseline is `before + 0.8 * box`. Moving the
> pitch out of `before` and into the box lifts every baseline by `0.2 * delta`; cancelling that lift
> makes the advance grow by the same amount. No setting preserves both, so a reader that ignores
> `exact` cannot be charged the page's pitch without the text moving.
>
> The 8-document pixel screen read 8 of 8 "same" before the corpus pass, and so did the 6-document
> screen on 16 Dec. A screen that size cannot see this arm's cost. That is the finding: the corpus pass
> is not a formality, and the 16 Dec arm was correctly not landed.
>
> Three further arms were refuted without spending a build, each by a measurement rather than an
> argument: routing ruled-table cell boxes to the page carrier has ZERO dose on these four documents
> (0 of 2653/2656/502/36 anchors sits inside a w:tc); moving the final paragraph's anchors out of it
> changes nothing (still 2 pages); and pinning the 11 `atLeast` rows exact at natural height changes
> nothing (still 2 pages), as does stripping all 36 anchored shapes - so the surplus sheet is the text
> flow, not the drawing objects.
>
> Separately, scoring HEAD's engine for the first time exposed a regression nobody could see while the
> committed table was measured on an older engine: script-mixed-indian-07 renders 32.46 against a
> frozen baseline of 6.39. That is Stage-A work for the next run and it is left visible, not frozen.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 04:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Explore: Google-leg trace - which tool produces Google verdi` |  | - | - | not recorded |
| `Explore: empty-page mechanism - breakPage is dead code on HE` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:13 → 09:44 · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 312 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 30 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **6 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `##############` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `fixer: dead claim cleared by a force release - ran 12 min`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 150 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A IS STILL THE ONLY WORK, AND THE NUMBER IS 4, NOT 7. Read live off `gverify.py --report` at 09:24 IST on engine d68eac4fcd2fedff, 244 of 244 current on BOTH legs: Google refused 4, LibreOffice refused 0, Google clean 13, LibreOffice clean 68 of 240. The four are 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (12 for 10) and eq-matrix-05 (2 for 1). THE POD BUILDS - DO NOT BELIEVE ANY REPORT THAT SAYS IT CANNOT. `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing, 6 s, from this repo's own corpus-v1 release), `bash tools/p2w-bench/jdk-fetch.sh` (JDK 17 from api.adoptium.net, 4 s) and `bash tools/p2w-bench/pod-prep.sh` (pdfbox+bouncycastle from repo1.maven.org, stubs, engine, 244 conversions, 2 min 21 s) all succeed here; adoptium and maven both answer 200. The 09:07 watchdog's 'no JVM, no corpus PDFs, --ensure cannot build' was a guess and it is wrong. WHAT WAS MEASURED AND REFUTED TODAY (attempts 150-152, all reverted, HEAD kept): (1) stripping ALL 2653 anchors from 041122 still renders 11 pages for a 9-page source, so the anchored shapes are worth exactly ONE of its three surplus sheets; (2) coalescing the 2463 vector shapes per paragraph per fill looked like 12->11 and then 12->10 but it DELETES every prstGeom shape (prst="ellipse" 31 -> 0: the radio buttons), because a prstGeom carries its geometry in an attribute and has no a:path - do not rebuild it without converting prstGeom to custGeom and proving the painted set unchanged; (3) moving the page-break carrier onto the next paragraph as w:pageBreakBefore renders 12 pages, no gain, on 217 changed documents. ALSO: `breakPage()` (DocxWriter:1815) is DEAD CODE - BREAK_WHEN_UNFITTABLE is false at :552 - so the 8 carriers in 041122 come from the page loop at :2357-2364, one per source-page boundary. NEW TOOL: `python3 tools/p2w-bench/pgcensus.py <docx> --pages | --empty | --page N` gives a per-page census of the emitted document.xml. Its first run says 041122 declares 3778 / 1365 / 877 / 2645 / 5248 / 3150 pt of flow on pages 1-3 and 7-9 of an 842 pt sheet: the writer never charged those blocks against a sheet at all. That, not the anchors, is the next hour's work. CHEAPEST REMAINING REFUSAL: eq-matrix-05 is cleared by `-Dp2w.lineRule=auto` (Google 1 page, LibreOffice 1, measured twice on 17 Dec) and landing it costs one full-corpus Google measurement, 2-3 h of Drive calls, which this pod can now do. MEASURE WITH THE DOCUMENTED ROUTE ONLY: platform `upload` -> GOOGLEDRIVE_CREATE_FILE as application/vnd.google-apps.document -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE. `gcheck.py` uses GOOGLEDRIVE_UPLOAD_FROM_URL, which is a different converter. PENDING: 150 items, 5 closeable by a patch, 0 blocked on a Google measurement - but Stage A outranks the list until both refusal counts read 0. FINDINGS/18DEC-ANCHORS-ARE-ONE-PAGE-THE-COALESCING-WAS-DELETING-ELLIPSES-18DEC-relay.md carries every number above.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
