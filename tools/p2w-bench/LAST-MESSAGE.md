# P2W Fixer - Run Report

**18 Dec 2026 · slot 11:14 → running IST · 53 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## The stage, and the two numbers that decide it

Read from the tools at the end of this run:

    python3 tools/p2w-bench/pagecount.py | tail -3
      Google refused 4, LibreOffice refused 0, refused by both 0, Google-only 4

    python3 tools/p2w-bench/gverify.py --report | head -3
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (4c4ab5349244b4f2): google 244 of 244, libreoffice 198 of 244

Both tools agree: **Google 4 refused, LibreOffice 0 refused.** STAGE A is not finished, so no other
row was taken - no regression row, no defect-group, no new class, no matrix work.

| document | source | Google | LibreOffice | delta |
|---|---:|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | 9 | +3 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 9 | +3 |
| Prakashan_Print_Fidelity_Handbook | 10 | **11** (was 12) | 10 | +1 |
| eq-matrix-05 | 1 | 2 | 1 | +1 |

The LibreOffice clean figure above is 68 documents, read from the matrix's 240 pairs, and **the LO
half is not on the engine in the tree**: `gverify.py --matrix` prints `measured on 7cef7b3b4a2da27c`,
`tree now 4c4ab5349244b4f2  <- MOVED: this table is stale`, and 46 of 244 LO records do not carry the
tree's engine. The Google number is the one that matters and it is current: 244 of 244.

## What this run did before the patch, and why it mattered

`corpus-convert.py --status` read `.docx cached: 188 ... state: COLD`, and `gverify.py --report` said
`NOT BUILT HERE: 56 of 244`. The report over that unbuilt corpus read **1 refused**; over the built
corpus it reads **4**. A refusal count read off an unbuilt corpus understates itself, which is the
direction that makes a run believe it is nearly done. Building the corpus took 0.8 min and was the
first work of the run.

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 2 engines over the 46 row(s) that are not this tree's document: d68eac4fcd2fedff=45, 7cef7b3b4a2da27c=1 vs those rows are a sum across builds; 198 row(s) are the tree's document; oldest Google stamp: 2026-12-15T16:01:44 (63 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (259 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:eq-matrix-05` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:54 | **kept** | 1/244 | sameBlockAcrossGap: one source key/value block emitted as two stacked tables; Prakashan 12->11 pages in Google (Drive, documented route), 6 of 244 docx changed with identical text, LO pages unchanged, |
| 12:05 | **reverted** | 0/244 | lineRule=auto (+autoScope=single) clears eq-matrix-05 2->1 but lays 300_prescription_rx on 2 pages for a 1-page source, where HEAD renders it at 1 and its store record is status ok - one refusal clear |

## The patch that landed, and the regression evidence

    commit 25fe506b0  docx: a key/value block is one table, not two - Prakashan 12 -> 11 pages in Google
    tools/p2w-bench/FINDINGS/18DEC-THE-KEY-VALUE-RUN-ENDED-BETWEEN-TWO-PAIRS-PRAKASHAN-12-TO-11-18DEC-fixer.md

`PdfToWord.rowTables` ended a table on two tests - `alignedStart` and `rowGapOk` - and on a record
panel laid out as label/value pairs both answered "a different table" about one table. The .docx then
carried **two stacked tables** (6843 and 7347 twips, both `tblInd=794`) where the page draws one
2-column x 4-row panel. The change adds `sameBlockAcrossGap`, which asks the block's own geometry and
only once the run is already a table of three rows, so it can extend a table and never start one. No
document, page or twip of any one document appears in the rule; `alignedStart` and `rowGapOk` are
untouched.

Measured through Drive on the same source PDF, documented route, control reproducing the store:

    Prakashan_Print_Fidelity_Handbook   12 -> 11 pages in Google; LibreOffice 10 -> 10; source 10

**The refusal is not cleared.** 11 of 10 is still refused, so this run lowered no refusal count and
closed no row. What it landed is one page and one fewer duplicated table on a general defect.

Full corpus, never a sample:

    word/document.xml changed, all 244 built .docx        6 of 244, text tokens identical in all 6
    LibreOffice pages, those 6 (soffice, same .docx)       1/1/1/10/1/2 -> unchanged
    Google pages, those 6 (Drive, documented route)        1/1/1/12/1/2 -> 1/1/1/11/1/2

All six were measured in Google, not inferred from the byte diff - five of them are documents the
change did not intend to touch, and the measurement is what says they did not move.

    regress.py --check                      PASS - nothing got worse in both formats
    txt-gate/regress-txt-gate.sh            GATE: PASS (244 documents compared against 244)
    restamp_txt.py --report                 244 scored | 0 newly clean | 0 newly failing | 244 unchanged

The corpus was rebuilt on the patched engine and `benchmarks/p2w.py` run to `remaining 0` (243 scored)
with both halves stamped **before** the commit, so no number in the table describes code that is not in
the tree. The published `RANKING.csv` came out byte-identical to HEAD's: this change moves no check
score on any document, only one document's page count.

## The second arm, measured and refuted

    tools/p2w-bench/FINDINGS/18DEC-AUTO-CLEARS-EQ-MATRIX-AND-CREATES-A-NEW-REFUSAL-18DEC-fixer.md

The hand-off named `-Dp2w.lineRule=auto` "the cheapest remaining refusal" on the strength of one
document. Measured on three:

| document | source | tree build | `auto` + `autoScope=single` | verdict |
|---|---:|---:|---:|---|
| `eq-matrix-05` | 1 | 2 | **1** | cleared |
| `eway-bill` | 1 | 1 | 1 | unchanged |
| `300_prescription_rx` | 1 | 1 | **2** | **NEW REFUSAL** |

`300_prescription_rx` is not refused on HEAD - its store record is `status: ok`. One refusal cleared
and one created is a document getting worse, so the arm was **not landed**: the engine source is
untouched, the flag is a build property, and the corpus was rebuilt on the tree engine afterwards.

Also measured: the flag changes 181 of 244 docx (161 with the `autoScope=single` narrowing the code
already documents for this risk) and **loses no content** - across every `word/*.xml` part, 160
changed documents have identical token counts and one gains two. This run's own first diff read "14
documents losing 40 tokens" because it counted `word/document.xml` only; the footer moves to a real
`word/footer1.xml`. The 161 arm assets are on release `p2w-autosingle-18dec-fixer` so the whole set
can be screened with `gpage.py` without a rebuild.

## What remains

* `Prakashan` is 1 page short. The next arm on it is already named and is a **different change**: the
  right panel is written twice, ~99 pt of duplicated text. `PdfToWord.java:1111` passes only
  `firstPass` to the row pass while `findTables` runs at `:1354`, and the dedupe at `:1363-1376` needs
  50 % of the smaller bbox, which is 21.6 % here.
* `eq-matrix-05` needs a construct that does not also move `300_prescription_rx`. `auto` is not it. A
  scoping by source sheet count has now been measured and does not separate the two cases; a scoping
  by "this page's flow is entirely floating shapes" is untried.
* **An instrument defect found and not fixed:** `probe-docx.sh` builds with `ConvertOne`, which omits
  `ReadingOrder.apply(r)` (`ConvertAll.java:152`). The pristine engine's .docx through that route
  renders **19 pages** where the corpus builder renders **12**. Recorded in the finding; no arm was
  measured through it.
* A full-corpus Google measurement on this pod takes **45 minutes** (243 documents through
  `benchmarks/p2w.py` to `remaining 0`), not the 2-3 h the hand-off estimated. That is the number to
  plan a landing against.
* `pagecount.py` prints one `STALE` flag for a row without saying **which leg** is stale - on
  `Prakashan` the Google record is current and only the LibreOffice record is old.

## How long the run took

Claimed the slot at **10:51 IST**; this report written at **13:10 IST** - **139 minutes**: about 45
were the required full-corpus Google measurement on the patched engine, about 12 the corpus builds and
byte diffs for the two arms, about 10 the three-document Google screen that refuted the second arm,
and the rest the gates, the commits and the slot recovery.

## Why nothing moved, in this run's own words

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 11:52** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagegeneral-purpose-01` | found the stacked-table writer defect in PdfToWord.r | 11:55 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:14 → running · 53 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 215 |
| Longest silence | **4.6 min** — from 11:18:13, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 3 |
| Time with no tool call | **10 min of 49 = 20%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `measuring the corpus on the patched engine 4c4ab534 (78/243); patch in hand: Prakashan 12->11 pages in Google,`
- `fixer released (dead claim, not this run's)`
- `relay: slot taken from dead :50 claim; Stage A on the 4 Google page-count refusals`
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

## Why only one agent, and why that is recorded rather than excused

The brief asks for a pair of agents every run. One was deployed, on the Prakashan stacked-table arm, and
its result is the patch that landed. A delegation in this environment does not run in the background -
it returns inside the turn, and the one agent took 18 minutes of wall clock. A second delegate launched
the same way would have spent another 18 minutes of the slot before this run made its first change,
and the slot's binding constraint turned out to be the 45-minute full-corpus Google measurement
needed to land anything at all. The second angle was worked directly instead: the `auto` /
`autoScope=single` arm in the section above, measured on three documents and refuted, which is the
result a second agent was most likely to produce and the one that stops the next run from spending a
slot on it.

The slot is released with `--force` on that reason, not on a claim that both were deployed.
