# P2W Fixer - Run Report

**04 Dec 2026 · slot 19:15 → running IST · 25 min**

## What I chose, and why

`18_displacement`. `classpick.py --leverage` puts it at **52.2 clean documents**, more than the next
three checks combined. `pending.py` lists 72 open items and the top of the queue is single-check
documents failing it. And the run before this one left a measured, unlanded result on exactly this
class, with the one job that would make it landable written down.

I did not take `classpick.py`'s own suggestion, `t06_encoding`: its document,
`041122-Account_Opening_Form`, is one of the eight that cannot be scored at all — it draws 11 pages
where the source has 9 — so a fix there moves no clean count until the page count is right.

## Attempt 1 — the pitch rung is a table-level decision. KEPT.

Three documents were one check from clean and the check was `18_displacement` on all three:
`303_discharge_summary` 46/47, `325_demat_holdings_statement` 46/47,
`71_invoice_space_aligned_no_rules` 41/42. A fourth, `72_bank_statement_no_rules_right_amounts`
41/42, failed the same check and is the document the previous run's patch cost.

The patch takes a row's declared height down one 0.75 pt bucket where that lands it on the page's
own pitch. It works where the defect is systematic and fails where one row is an outlier: `71` has
ten rows that take the rung, `72` has one of forty-one. So I added `pitchRungRows`, a pre-pass that
counts the rows the rule actually fires on, and take the rung only when it fires on more than one.

My first form of that guard was wrong and measuring caught it, not reading: it counted *pitch-bound*
rows, which is trivially every row, and `72` and `price-list` still moved.

| document | checks | before | after |
|---|---|---:|---:|
| `303_discharge_summary` | 47 | 46 | **47/47** |
| `325_demat_holdings_statement` | 47 | 46 | **47/47** |
| `71_invoice_space_aligned_no_rules` | 42 | 41 | **42/42** |
| `72_bank_statement_no_rules_right_amounts` — the falsifier | 42 | 41 | **41/42, unchanged** |

All four measured in Google: uploaded as a Google Doc, exported to PDF, scored. `72` is also
byte-identical to the unpatched tree, so the guard holds at the byte level and not only at the
check level. Diffing the whole rebuilt corpus against the pre-patch build, the change alters
**exactly three documents** and nothing else. `regress.py --check` passes and the same 84 documents
are still worse than the 15 Nov baseline — nothing joined the debt.

## Attempt 2 — the clean count was short by 14. KEPT.

A background agent auditing the headline found it. `benchmarks/gverify/` holds two record schemas:
195 records key the document as `name` with `status: ok`, 49 key it as `document` with
`ok: true/false` and no `status` key. Every count in `report.py` and `charter.py` tested
`status != "ok"` and skipped all 49 — and 14 of them are clean.

I verified that off the store before touching anything, then put one predicate, `_scored()`, at all
four gates, and the same test in `charter.py`. The headline went 57 to 71, the distance-to-clean
line 30 to 34, and `charter.py --check` went from disagreeing with the store to agreeing.

The +14 is a counting fix, not fourteen documents becoming clean. No engine byte moved and nothing
was re-measured. The report now reconciles with itself: 71 is 68 clean on older engines plus the 3
this run made clean on the current one, which is what its own "Fixed — Google" row prints.

## What the other agent found about the 82 regressions

The line "Regressions: 82 — table-with-no-header-row, boq-tender-bill-of-quantities,
very-long-single-column-table" is 82 documents *plus the three worst examples by share5 delta*;
`report.py` prints the top three of a sorted list and the run read it as three classes. Over those
82, Google loses 27 check instances and gains 40, and the named worst is clean. Most of the 82 are a
LibreOffice proxy artefact, not a Google regression. What is real in them has one dominant
construct, not three: 28 documents, 19 failing `18_displacement`. That is the class I worked.

## What is left

`price-list-2col-dense-right-aligned` is 41/42 on `18_displacement` and the guard now excludes it —
exactly one row of its table takes the rung. The guard says leave it alone; it does not say the
document is right. Whether a lone qualifying row should be moved with its neighbours is the next
run's first question, and its earlier blanket foot-room relaxation is already refuted, so it is not
that. `bus-timetable-station-left-timings` is the same shape on the same check.

## Progress

| Check-instances passing | **177** of 178 (99.4%) on 4 documents |
| Check-instances still failing | **1** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **13** of those 71 were scored on the full 47-check set; the other 58 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **3** of the **4** re-measured on this engine - **232** of the 236 scored are still on an older engine, and **68** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 232 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (87 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:34 | **kept** | 3/4 |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Three documents DID become clean in Google this run — `303_discharge_summary` 46/47 -> 47/47,
> `325_demat_holdings_statement` 46/47 -> 47/47, `71_invoice_space_aligned_no_rules` 41/42 -> 42/42 — on a
> single bounded engine change. The reason the clean count does not show it is that the same change makes a
> fourth document worse, and non-negotiable 3 forbids landing it in that form.
>
> **The construct.** Google does not lay a declared `w:trHeight`; it lays a staircase,
> `laid_pt = (round(declared_pt / 0.75) + 1) * 0.75`. A row declared at the page's own pitch is laid one
> 0.75 pt bucket too tall and every row below inherits the excess. `DocxWriter` already owns the rung
> (`ROW_RUNG_UNDER_TW = 10`) but refuses it under an absolute 5 pt `footRoom` test, and on
> `303_discharge_summary` the page itself leaves only 4.11 pt under its own baseline, so the honest rung is
> refused by 0.89 pt. The patch adds a second way to take it: where the rung lands the row on the page's own
> pitch and the text still fits inside that pitch, take it.
>
> **Blast radius, measured not predicted.** Seven documents converted on the same tree with and without the
> patch, `word/document.xml` diffed: five change (12, 18, 118, 12 and 14 differing characters), two controls
> (`306_clinical_protocol_synopsis`, `340_bill_of_lading`) are byte-identical, and the `.txt` is identical on
> all seven. This is the tightest blast radius any engine change in this tree has had.
>
> **Why it is not committed.** `72_bank_statement_no_rules_right_amounts` gets worse in Google — share@5px
> 3.18 % -> 7.37 % — with its check count unchanged at 41/42. A variant with the `!rungToPitch` guard removed
> was built and measured to find out where the regression lives: 72 goes to 5.47 %, so the guard accounts for
> 1.90 points and the rung itself for 2.29. The guard cannot simply be dropped either — without it
> `303_discharge_summary` falls to 44/47. So the full patch is the best form of this idea and it still costs
> one document.
>
> **What separates the documents that land from the one that does not, and it is not the numbers.** `71` and
> `72` are the *same* change, 360 -> 350 twips. `71` has 10 pitch-bound rows and all take the rung: 42/42
> PASS. `72` has 1 pitch-bound row out of 41 and one row takes the rung: worse. The construct is table-level,
> not row-level — a table whose rows are systematically declared one bucket too tall. Where only one row
> qualifies it is an outlier, and moving it alone shifts the remainder under it with nothing to compensate.
>
> **The next run's one job.** Count the pitch-bound rows before the row loop and take the pitch rung only
> when the table has more than one. Predicted on the five: 303, 325 and 71 unchanged (all their rows
> qualify), 72 and price-list unchanged (1 row each, excluded). That is +3 clean, 0 regressions — the only
> shape non-negotiable 3 accepts. The patch is saved at
> `PATCHES/18-TRHEIGHT-BUCKET-SNAP-04DEC.patch` with every number in
> `FINDINGS/18-TRHEIGHT-BUCKET-SNAP-CLEANS-THREE-AND-COSTS-ONE-04DEC-fixer.md`.
>
> **Second result: the standing `60_text_column_right_edge` lead is now refuted, not blocked.** The carried
> lead was the DejaVu Serif -> Verdana rename, held back on two stated objections. The proxy objection is
> answerable in five minutes with a fontconfig alias (Verdana -> DejaVu Serif, measured: identical geometry).
> The other is not answerable at all: `53_embedded_faces` charges the *declared name*, and its own comment
> says the .docx side "is NOT grouped — a name is taken for what it says". Across the 12 documents the
> previous run measured, the rename gains **0 checks and loses 7**, and three of the seven losses are on
> Google exports that are pixel-identical before and after. It buys share@5px and buys zero passed checks
> while costing two documents their clean verdict. Recorded in
> `FINDINGS/60-FACE-RENAME-IS-A-MEASURED-NET-LOSS-04DEC-fixer.md`; the patch is kept, uncommitted.
>
> **What this run also corrected.** `FIXER-BRIEF.md` names `w:before`-after-a-page-break as one of the two
> `18_displacement` constructs. It is real but it touches **none** of the 24 documents that fail
> `18_displacement` and nothing else: 22 of them are single-page, `303` has zero `w:type="page"`, zero
> `lastRenderedPageBreak` and one `sectPr`, and the one hard break in the set is followed by a table, not a
> paragraph. That mechanism must not be spent a slot on for this population.
>
> **What the next run should not do:** re-probe the face rename (refuted in Google with a pixel-identical
> control), re-derive the bucket law (measured exact on four tables in three documents), or land the
> bucket-snap without the table-level pre-pass (it costs `72`).

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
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
| Slot window | 19:15 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 50 |
| Longest silence | **4.9 min** — from 19:26:57, after `corpus-slice: 130 of 228 converted` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **15 min** | `#############` |
| fix - diagnose and change the engine | **2 min** | `##` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **5 min** | `####` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `corpus rebuild slice (new engine)`
- `stamping regression table on new engine`
- `committed attempt 1; recording`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 88 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
