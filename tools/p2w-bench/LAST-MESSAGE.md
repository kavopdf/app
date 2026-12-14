# P2W Fixer - Run Report

**15 Dec 2026 · slot 01:57 → running IST · 57 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - restamped rows: 244 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (64 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (178 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:59_landscape_mixed_portrait` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:52 | **reverted** | 0/None | WRAP-CHARGE ARM REFUSED BY THE GATE. Charges each cell the lines the RENDERER wraps, not the lines the writer emitted (new cellLinesIn at the row model, DocxWriter :9565). MEASURED: 19 of 244 bodies c |

## Why nothing moved, in this run's own words

> # Why nothing moved: the arm that cleared a Google refusal also moved a page, and the gate will not take a trade
>
> The refusal count did not fall this run. Here is the diagnosis in one paragraph, because a table of
> attempts is not one.
>
> The 14 Dec relay named the arm: `cellWrapLines` is a measured wrap estimator that no code calls,
> while the row model charges one line per explicit break, so a cell the renderer wraps is charged one
> line and laid as two or three and the page is judged shorter than Google draws it. I built exactly
> that — `cellLinesIn(cv, sz, availTw)` at the row model, at the CELL's width rather than the first
> column's — and it works: 19 of 244 bodies change, and of those 19 Google was measured live through
> Drive for every one, with a same-batch HEAD control on the document that mattered.
> `59_landscape_mixed_portrait` goes **3 pages to 2** against a source of 2 and a control of 3, and the
> other 18 keep their source page count, so Google refused **15 → 14** and nothing became refused that
> was not refused.
>
> It cannot land because of one document. On `25_signature_block_underscores_txtpos` the estimator
> charges a 4-character cell (`"2.40"`) two lines against a 3-character capacity. That is not a wrap —
> 0.5 em is simply the wrong average for a number in a narrow column — but the charge is enough:
> `cellGrow` rises, the page's gap payer gives the growth back out of the first paragraph's
> `w:before` **1734 → 1599**, and because that gap is at the top of the sheet every line on the page
> moves up 6.75 pt (9 px). `share5` reads **2.05 → 22.62**. The whole document diff is that one
> attribute.
>
> The obvious save is the gate `cellWrapLines` already carries — charge only when the text is at least
> 3.0× the cell's capacity — and I applied it. At 3.0 the arm is **byte-identical on 244 of 244**: it
> clears nothing. So I swept the gate on the two documents that decide it, and there is no value that
> separates them: **at 1.0 both change, at 1.5 and above neither does.** The gain and the cost live in
> the same band. That is the same wall the floored line reached on 14 Dec (15 documents paid for 4 LO
> refusals) and the `AUTOSLACK` gate reached the same day (24 clean documents rewritten for 1 refusal),
> and it is now measured from a third direction.
>
> Two things this run leaves that the next one should use rather than rediscover. First, the refusal
> class splits, and the writer's own `-Dp2w.debugFlow=1` says how: seven of the 15 sit within 650
> twips of the judged page and are a genuine height class, but `bus-timetable-station-left-times-right`
> (2,901 twips of room), `price-list-right-aligned-amounts` (4,045) and `363_warranty_card` (5,671)
> spill with thousands of twips to spare — for those the surplus sheet is **not** the page's height and
> no shave will pay it. Second, `59_landscape_mixed_portrait` is written at HEAD **over its own paper**
> (16,313 twips against a 11,904-twip landscape sheet); that is a modelling error worth a run of its
> own, and it is why the wrap charge was able to move it two sheets.
>
> The run before this one spent its whole slot proving the floored box costs 17 Google refusals. This
> one spent its slot proving the wrap charge costs one document. Both are the same lesson from two
> sides: on this corpus a height construct has to be measured on the documents that are **clean**
> today, because that is the population that can be lost — and a 135-twip shave of the first paragraph
> is 20 points of `share5`.

### The run before this one said

> # Why nothing moved: the arm everyone wanted to land is a Google trade, and Google is primary
>
> The repository had one arm sitting unlanded with a measurement behind it:
> `FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE-MEASURED-NOT-LANDED-relay.md`.
> It closes 4 LibreOffice refusals and 1 Google refusal, it reproduces on a clean build, and the only
> thing it lacked was the full-corpus Google leg — quoted at ~3.4 hours, longer than any slot this
> pipeline has had. Six runs in a row ended "measured, not landed" on that cost.
>
> So this run paid the cost instead of assuming it. Two things made the leg affordable:
>
> * the four Drive calls are latency, not work, and `--jobs 12` turns ~50 s a document into ~3.2 s;
> * a **page count** needs only the upload, the convert and the export. The 42-check instrument is
> not needed to count pages, and counting pages is the whole refusal question.
>
> 244 of 244 documents measured. Google refusals **15 → 31**. Seventeen documents that are clean
> today become refused. LibreOffice refusals 6 → 2, exactly as recorded.
>
> That is the trade `OWNERSHIP.md` §4 forbids, and the reason the 14 Dec sample could not see it is
> the point worth keeping: the sample was drawn from the **15 documents that were already refused**,
> and every one of the 17 new refusals is a document that was **clean** — outside the population that
> sample looked at. A refusal-count arm has to be measured on the documents that are clean today,
> because that is the population that can be lost.
>
> Reverted. Nothing landed. The measurement is committed in
> `FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL-244-fixer.md`.
>
> What it leaves for the next run: the floored box is not a LibreOffice-only lever. Under
> `lineRule="auto"` Google honours a short `w:line` and lays the paragraph short; under `exact` it
> ignores the declaration entirely and lays a full line. The two renderers cannot both be given a
> 0.65 pt paragraph, so the three LibreOffice-only refusals (`78_mixed_english_devanagari_line`,
> `legal-indian-court-03`, `script-tamil-01`) cannot be closed by this construct without paying 17
> Google refusals for them. Any future arm on those three has to leave `w:lineRule` alone.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.6 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Patches in hand, and which one landed

**One patch was built, measured on the full corpus and both renderers, and refused. None landed.**

**The wrap charge** (the arm the 14 Dec relay named): a table cell is charged the lines the
RENDERER wraps instead of only the lines the writer emitted, at the cell's own width.

* 19 of 244 bodies change against a clean `--force` HEAD build.
* Google page counts taken live through Drive for **all 19**, with a same-batch HEAD control on the
  one that mattered: `59_landscape_mixed_portrait` **3 → 2 pages** (source 2, control 3) — **CLEARED**;
  the other 18 keep their source page count, so **no document becomes refused**. Google refused
  15 → 14.
* The full-corpus pixel leg, 243 of 243 scored, then `rank.py`:
  `REGRESSION: 1 document(s) worse — 25_signature_block_underscores_txtpos 2.05 → 22.62`.
  Mechanism measured, not guessed: the charge there is spurious (a 4-character cell charged two
  lines against a 3-character capacity), the page's gap payer gives the growth back out of the first
  paragraph's `w:before` **1734 → 1599** (135 twips, 6.75 pt, 9 px) and the whole sheet moves up.
* The measured 3.0× capacity gate makes the arm byte-identical on 244 of 244; a gate sweep shows
  **no value separates the two documents** — at 1.0 both change, at 1.5 and above neither does.

A second arm was **refuted before it was built**: `clipToPaper` (`PdfToWord.java:3558`, no call
site), whose javadoc blames `itr-computation-with-slab-table`'s refusal on off-page text. Measured:
`onPage` already drops those lines (`getY` 858.95–988.15 on an 841.89 pt sheet) and the converted
`.docx` does not contain them. Not armed.

Tree is back at `ee5a5b45773ee07f`; **0 of 244** bodies differ from the clean HEAD snapshot;
`regress.py --check` **PASS**; pushed as `385bc8321`, `84bcd6ef2`, `f27023c7c`.

## Rows closed

**0.** `page-count:59_landscape_mixed_portrait` attempt 6 recorded, outcome `reverted`.

## Attempts, and on which rows

1. `page-count:59_landscape_mixed_portrait` — attempt 6, the wrap charge. Built, converted over all
   244, measured before and after on both renderers, compared against a clean HEAD build, reverted
   with the reason above.
2. `page-count:itr-computation-with-slab-table` — the `clipToPaper` arm, refuted by measurement
   before any build.

## What remains

* Google 15 refusals, LibreOffice 6. Seven of the 15 sit inside 650 twips of the judged page and are
  a height class; `bus-timetable-station-left-times-right`, `price-list-right-aligned-amounts` and
  `363_warranty_card` have 2,900–5,700 twips of room and still spill, so for those the surplus sheet
  is not the page's height and no shave will pay it. The full per-document room table is in
  `FINDINGS/THE-WRAP-CHARGE-CLEARS-ONE-REFUSAL-AND-THE-GATE-REFUSES-IT-15DEC-fixer.md`.
* Pending: **232** rows, 220 closeable by a patch.
* A sub-agent's audit of the page model landed as
  `FINDINGS/DEAD-GATES-AUDIT-20-MORE-BEYOND-THE-KNOWN-SIX-14DEC-explore.md` — 20 dead things beyond
  the six already known, ranked, with the grep proof for each.

## Timing

| | |
|:--|:--|
| Slot window | 01:57 → running · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 161 |
| Longest silence | **8.5 min** — from 01:57:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **24 min of 56 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **4 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **6 min** | `###` |

The unattributed row is 13 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 46 min, last heartbeat`
- `STAGE A: HEAD baseline build before the wrap-charge arm`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 232 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
