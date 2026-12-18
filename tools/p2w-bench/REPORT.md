# Fixer report - 2026-12-18 09:13

```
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

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (60 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (257 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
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

## Why nothing moved, in this run's own words

> Nothing was landed because all three arms measured on the renderer that decides came back at the same
> page count as HEAD, and the one arm that beat HEAD did it by deleting 31 painted ellipses.
>
> 041122-Account_Opening_Form is the row I took apart (source 9 pages, HEAD 12). One variable at a time,
> .docx edited directly, uploaded through the documented route, exported, pages counted:
>
>     HEAD                                                              12
>     all 2653 anchors stripped                                         11
>     2463 vector shapes coalesced per paragraph per fill (-> 27)        11
>     break carriers -> w:pageBreakBefore, all 8 breaks kept             12
>     coalesced + w:pageBreakBefore                                      10  and 31 ellipses gone
>     coalesced the way the engine was built (-> 60, ellipses kept)      12
>
> So the anchors are worth one of the three surplus pages and no more. The other two are text layout: the
> render leaves page 10 empty (0 words, 11 pt of ink) and pages 3, 5 and 6 stop at 396 / 266 / 216 pt of
> an 842 pt sheet. A page that ends a third of the way down and then starts a new one is not a hairline
> overrun; no reserve, gap, shave or charge arm reaches it, which is consistent with every earlier arm on
> this class being refuted.
>
> The coalescing looked like the answer twice and was wrong twice. A prstGeom shape carries its geometry
> in an attribute and has no <a:path>, so a merge that moves subpaths into one shape silently drops it:
> HEAD has prst="ellipse" 31, the coalesced file has 0. The pages came back because the radio buttons and
> round bullets went away. The engine build had the same defect and still rendered 12, so I reverted it
> rather than repairing it inside a slot that had already spent its measurement budget.
>
> w:pageBreakBefore is a real construct and every renderer honours it, but on this document it buys
> nothing, and landing it means changing 217 documents' bytes for a measured gain of zero. That is the
> trade the gate exists to refuse.
>
> What I did land is the thing that was blocking every run since 07 Dec: the pod now builds. The corpus
> is fetched from the repo's own release in 6 s, the JDK from adoptium in 4 s, the engine libs from
> maven, and gverify reads 244 of 244 current on BOTH legs. The 09:07 watchdog wrote that this was
> impossible here; it was a guess, and two commands disproved it. Every page-count arm this pipeline has
> refuted since 07 Dec was refuted on 5 rows of 244.

### The run before this one said

> The four Google page-count refusals were not cleared because the only construct the engine has
> for a page it believes is over budget makes the page TALLER, not shorter.
>
> Attempt 147 charged the 35 anchored text-box wrapper paragraphs of eq-matrix-05 at the size of the
> text they carry (243 tw each at 10.5 pt) instead of charging them nothing, which is what the engine
> did. The charge is correct: Google's own export of the same bytes lays 1063 pt of text where the
> model billed 650 pt. But raising the charge pushes the page into the auto construct, and the engine
> prints its own verdict on that construct: AUTOPAGE exact=16778 google=20649 auto=26760. Auto is
> 6,000-9,000 twips ABOVE what Google lays, not below it. So the rewrite inflates the sheet it was
> meant to compress: 041122 12 -> 14, Fillable 12 -> 14, Prakashan 12 -> 19, eq-matrix-05 2 -> 2.
>
> That is the mechanism behind the 182-document cost of the autoBox arm, and it is why the
> 17DEC-THE-UNCHARGED-TAIL three-change plan cannot work as written: change 1 raises the charge and
> changes 2 and 3 make more pages take the construct that raises them.
>
> The class needs a construct that lays FEWER or SHORTER line boxes in Google, not a different charge.
> eq-matrix-05 page 1 draws 40 line bottoms at a 13.4 pt median gap on an 841.89 pt sheet and Google
> lays each as its own box, so the page carries 78 lines where the sheet holds 62.

Accounts share 8% of their significant words - a different account (the cut is 50%).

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
| Tool beats | 136 |
| Longest silence | **8.4 min** — from 09:20:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **18 min of 30 = 63%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **14 min** | `###########` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

STAGE A IS STILL THE ONLY WORK, AND THE NUMBER IS 4, NOT 7. Read live off `gverify.py --report` at 09:24 IST on engine d68eac4fcd2fedff, 244 of 244 current on BOTH legs: Google refused 4, LibreOffice refused 0, Google clean 13, LibreOffice clean 68 of 240. The four are 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (12 for 10) and eq-matrix-05 (2 for 1). THE POD BUILDS - DO NOT BELIEVE ANY REPORT THAT SAYS IT CANNOT. `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing, 6 s, from this repo's own corpus-v1 release), `bash tools/p2w-bench/jdk-fetch.sh` (JDK 17 from api.adoptium.net, 4 s) and `bash tools/p2w-bench/pod-prep.sh` (pdfbox+bouncycastle from repo1.maven.org, stubs, engine, 244 conversions, 2 min 21 s) all succeed here; adoptium and maven both answer 200. The 09:07 watchdog's 'no JVM, no corpus PDFs, --ensure cannot build' was a guess and it is wrong. WHAT WAS MEASURED AND REFUTED TODAY (attempts 150-152, all reverted, HEAD kept): (1) stripping ALL 2653 anchors from 041122 still renders 11 pages for a 9-page source, so the anchored shapes are worth exactly ONE of its three surplus sheets; (2) coalescing the 2463 vector shapes per paragraph per fill looked like 12->11 and then 12->10 but it DELETES every prstGeom shape (prst="ellipse" 31 -> 0: the radio buttons), because a prstGeom carries its geometry in an attribute and has no a:path - do not rebuild it without converting prstGeom to custGeom and proving the painted set unchanged; (3) moving the page-break carrier onto the next paragraph as w:pageBreakBefore renders 12 pages, no gain, on 217 changed documents. ALSO: `breakPage()` (DocxWriter:1815) is DEAD CODE - BREAK_WHEN_UNFITTABLE is false at :552 - so the 8 carriers in 041122 come from the page loop at :2357-2364, one per source-page boundary. NEW TOOL: `python3 tools/p2w-bench/pgcensus.py <docx> --pages | --empty | --page N` gives a per-page census of the emitted document.xml. Its first run says 041122 declares 3778 / 1365 / 877 / 2645 / 5248 / 3150 pt of flow on pages 1-3 and 7-9 of an 842 pt sheet: the writer never charged those blocks against a sheet at all. That, not the anchors, is the next hour's work. CHEAPEST REMAINING REFUSAL: eq-matrix-05 is cleared by `-Dp2w.lineRule=auto` (Google 1 page, LibreOffice 1, measured twice on 17 Dec) and landing it costs one full-corpus Google measurement, 2-3 h of Drive calls, which this pod can now do. MEASURE WITH THE DOCUMENTED ROUTE ONLY: platform `upload` -> GOOGLEDRIVE_CREATE_FILE as application/vnd.google-apps.document -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE. `gcheck.py` uses GOOGLEDRIVE_UPLOAD_FROM_URL, which is a different converter. PENDING: 150 items, 5 closeable by a patch, 0 blocked on a Google measurement - but Stage A outranks the list until both refusal counts read 0. FINDINGS/18DEC-ANCHORS-ARE-ONE-PAGE-THE-COALESCING-WAS-DELETING-ELLIPSES-18DEC-relay.md carries every number above.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
