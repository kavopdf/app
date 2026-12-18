# Fixer report - 2026-12-18 13:59

```
# P2W Fixer - Run Report

**18 Dec 2026 · slot 13:59 → running IST · 56 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 134 documents |

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - kept change: 1 code commit(s) in this window, first: revert: the sz=2 drawing run costs 8 documents a vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gverify-lo engines: 1 engine over the 231 row(s) that are not this tree's document vs 13 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (262 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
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
| 14:42 | **reverted** | 0/None | full-corpus Google re-measure: 7b38fcc0f's global sz=2 drawing run costs 8 documents one check each (5x59_shape_anchor, 46_text_crossing_rule, 44_header_footer, 25_invisible_text) and buys no clean pa |

## Why nothing moved, in this run's own words

> **STAGE A. Google 4 refused, LibreOffice 0 refused — and the first job was the measurement itself.**
>
> At claim time `gverify.py --report` read `27 verified | 0 refused (page count)`, and that zero was a
> lie about the corpus rather than a fact about it: 217 of the 244 records were on an older engine, and
> the 27 that were current happened to contain no refused document. OWNERSHIP §4b is explicit — an
> unmeasured tree means no number about the corpus is true, and the only work is re-measuring it. So
> this run measured all 244 in Google through `gcheck.py` (four chunks, `--jobs 6`, release
> `p2w-shaperun-full-18dec-relay`), then the LibreOffice half (`--lo-stale`, all 231 stale). The true
> Google count is **4 refused, not 0**, and 13 clean.
>
> That measurement is what turned a two-document arm into a visible loss. `7b38fcc0f` (18 Dec 08:10)
> put a global `<w:sz w:val="2"/>` on every anchored-shape run for a measurement on `041122` and its
> twin alone. Measured on all 244 it costs **eight documents exactly one check each** — five of them
> `59_shape_anchor`, the rest `46_text_crossing_rule`, `44_header_footer` and `25_invisible_text` — and
> it buys **no clean page**: the pair it was written for goes 12 → 11 pages against a 9-page source and
> is still refused either way. An A/B on the same ten documents with only that hunk reverted (release
> `nosz2-18dec-fixer`) returns all eight to their committed pass count. So the hunk is reverted
> (`5b83db014`), the commit's finding and timeline kept, and `regress.py --check` passes on the full
> corpus: nothing got worse in either format.
>
> **Why no document became clean.** The four refusals are four different deficits and none of them is
> one construct away. `041122` and its `Fillable` twin are three pages over on a 9-page form whose 2,653
> drawing runs already pay 1.2 pt each; the 17 Dec census places the growth across pages 1–8, not in one
> construct. `Prakashan` is 11 for 10. `eq-matrix-05` is 2 for 1 and is 18 paragraphs on 4 lines, not
> its 36 text boxes — both arms on it are refuted in the engine. The cost of one landed engine change is
> now paid: both halves are measured on `4c4ab5349244b4f2`, 244 of 244 current.
>
> **Two defects this run hit, both measured.** (1) The `041122` record written at 08:53 by a concurrent
> run read 11 pages on this same engine; the same build measured twice in this run reads 12. That is the
> non-deterministic-build defect recorded on 17 Dec — a verdict keyed on a byte-identical rebuild is not
> available for these documents — so I re-measured and committed the 12. (2) `runclock.py` printed
> `claimed 09:12, elapsed 11 min` for a run that claimed at 08:29; the window is still restamped by
> whoever claims next, which is `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`,
> still open. This run's true duration is about 58 minutes.
>
> **The self-check's "kept change with no kept record" is the revert.** The one code commit in this
> window is the removal of `7b38fcc0f`'s engine hunk, and it is recorded as `00_page_count` attempt 167
> with outcome `reverted` — which is what it is: the previous run's arm undone, not a new arm kept. No
> class was advanced.

### The run before this one said

>
>
>
>
> The refusal count did not move because the four remaining refusals are four different deficits, and
> the one document this run worked needed 3 pages, not 1.
>
> Prakashan_Print_Fidelity_Handbook went from 12 pages to 11 for a 10-page source, and it is now 1 page
> short. The arm that did it is a real general writer defect: `PdfToWord.rowTables` ended a key/value
> table between two pairs of the same block, because `alignedStart` compares `get(0)` and on the
> right-hand panel `get(0)` is a cell sorted first by a hundredth of a point of baseline, so the run
> compared x=306 against x=40 and broke; and `rowGapOk` allows 16 pt where the pair gap is 16.07 pt.
> Fixing that removed one stacked duplicate table and 4.8 pt of advance. The 18 Dec finding that named
> this construct estimated 122 pt and a 4-column source row; both numbers were wrong (the source draws
> a 2-column x 4-row panel, and the stacking costs 4.8 pt). A page that was over by 4.8 pt is exactly
> the size of what the arm recovered, which is why 11 and not 10.
>
> The other three refusals were not touched, on purpose. `041122` and its `Fillable` twin are 3 pages
> over on a dense 9-page form whose growth the 17 Dec per-page census places across pages 1-8, not in
> any one construct; nine single-construct arms were refuted on these documents earlier today, so
> rebuilding one would have been a tenth reading of the same evidence. `eq-matrix-05` is 1 page over
> and is the smallest, most tractable of the four, and this run spent its measurement budget on
> landing the patch instead.
>
> The reason the run spent 45 minutes measuring rather than 45 minutes trying a second arm is the
> pipeline's own rule: an engine change on an unmeasured tree makes every number about the corpus
> untrue, so the patch could not land until 243 documents were re-measured in Google and both halves
> stamped. That is the cost of one landed change and it is now paid.
>
> A second arm was measured and refuted in the same run, and it is the more useful result. The hand-off
> called `-Dp2w.lineRule=auto` "the cheapest remaining refusal" because it was measured on
> eq-matrix-05 alone. Measured on three documents it clears eq-matrix-05 (2 -> 1 page) and lays
> `300_prescription_rx` on **2 pages for a 1-page source**, where the tree renders it at 1 and its store
> record is `status: ok`. One refusal cleared and one created is a document getting worse, so the arm
> was not landed. The flag changes 181 of 244 documents (161 with the `autoScope=single` narrowing the
> code already documents for exactly this risk) and loses no content at all: counted across every
> `word/*.xml` part, 160 changed documents have identical token counts and one gains two. This run's
> own first diff read "14 documents losing 40 tokens" because it counted `word/document.xml` only - the
> footer moves to a real `word/footer1.xml`. A probe that reads one part of a .docx and calls the
> difference content loss is the same error as a refusal count read off an unbuilt corpus, and it is
> recorded so the next run does not repeat it.

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 13:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 13:59 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **10.1 min** — from 14:43:13, after `heartbeat from a run that does not hold fixer: re-measuring the LibreO` |
| Silences over 2 min | 9 |
| Time with no tool call | **51 min of 54 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 15 min, found dead, no beat`
- `re-measuring the Google leg on the tree engine, chunk 1 of 4`
- `re-measuring the Google leg on the tree engine, chunk 2 of 4`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A IS STILL THE ONLY WORK, AND THE NUMBER IS 4. Read live off `gverify.py --report` at 09:24 IST on engine 4c4ab5349244b4f2, all 244 current on BOTH legs: Google refused 4, LibreOffice refused 0, Google clean 13, LibreOffice clean 68 of the documents both renderers scored. The four are 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10) and eq-matrix-05 (2 for 1). `7b38fcc0f` WAS REVERTED THIS RUN (`5b83db014`): its global `w:sz w:val="2"` on every anchored-shape run costs 8 documents one check each and buys no clean page - do not rebuild it. THE POD BUILDS - DO NOT BELIEVE ANY REPORT THAT SAYS IT CANNOT. `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing, 6 s, from this repo's own corpus-v1 release), `bash tools/p2w-bench/jdk-fetch.sh` (JDK 17 from api.adoptium.net, 4 s) and `bash tools/p2w-bench/pod-prep.sh` (pdfbox+bouncycastle from repo1.maven.org, stubs, engine, 244 conversions, 2 min 21 s) all succeed here; adoptium and maven both answer 200. The 09:07 watchdog's 'no JVM, no corpus PDFs, --ensure cannot build' was a guess and it is wrong. WHAT WAS MEASURED AND REFUTED TODAY (attempts 150-152, all reverted, HEAD kept): (1) stripping ALL 2653 anchors from 041122 still renders 11 pages for a 9-page source, so the anchored shapes are worth exactly ONE of its three surplus sheets; (2) coalescing the 2463 vector shapes per paragraph per fill looked like 12->11 and then 12->10 but it DELETES every prstGeom shape (prst="ellipse" 31 -> 0: the radio buttons), because a prstGeom carries its geometry in an attribute and has no a:path - do not rebuild it without converting prstGeom to custGeom and proving the painted set unchanged; (3) moving the page-break carrier onto the next paragraph as w:pageBreakBefore renders 12 pages, no gain, on 217 changed documents. ALSO: `breakPage()` (DocxWriter:1815) is DEAD CODE - BREAK_WHEN_UNFITTABLE is false at :552 - so the 8 carriers in 041122 come from the page loop at :2357-2364, one per source-page boundary. NEW TOOL: `python3 tools/p2w-bench/pgcensus.py <docx> --pages | --empty | --page N` gives a per-page census of the emitted document.xml. Its first run says 041122 declares 3778 / 1365 / 877 / 2645 / 5248 / 3150 pt of flow on pages 1-3 and 7-9 of an 842 pt sheet: the writer never charged those blocks against a sheet at all. That, not the anchors, is the next hour's work. CHEAPEST REMAINING REFUSAL: eq-matrix-05 is cleared by `-Dp2w.lineRule=auto` (Google 1 page, LibreOffice 1, measured twice on 17 Dec) and landing it costs one full-corpus Google measurement, 2-3 h of Drive calls, which this pod can now do. MEASURE WITH THE DOCUMENTED ROUTE ONLY: platform `upload` -> GOOGLEDRIVE_CREATE_FILE as application/vnd.google-apps.document -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE. `gcheck.py` uses GOOGLEDRIVE_UPLOAD_FROM_URL, which is a different converter. PENDING: 150 items, 5 closeable by a patch, 0 blocked on a Google measurement - but Stage A outranks the list until both refusal counts read 0. FINDINGS/18DEC-ANCHORS-ARE-ONE-PAGE-THE-COALESCING-WAS-DELETING-ELLIPSES-18DEC-relay.md carries every number above.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
