# Fixer report - 2026-12-04 17:54

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 17:54 → running IST · 38 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **54** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9650** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **633** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **54** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **11** of those 54 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **68** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (55 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:30 | **lead** | 0/None | w:trHeight bucket snap (laid=round(d/0.75+1)*0.75) cleans 303/325/71 in Google (47/47,47/47,42/42) but costs 72 in Google (share@5px 3.18->7.37), so it cannot land in this form. Next: table-level pre- |

## Why nothing moved, in this run's own words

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

### The run before this one said

> No document became clean, and the reason is **not** the gate. `regress.py --check` **PASSES** on every commit this run made, `pod-prep.sh` is warm (244 PDFs, JDK, libs, stubs, engine), and the gate is fast now that the corpus is converted. What stopped the landing is arithmetic: the change I found works feeds the `.docx` as well as the `.txt`, and the `.docx` rescore is 43 minutes.
>
> **The class and why.** `classpick.py --leverage` prices `18_displacement` at **52.2 clean documents**, the largest prize on the board, and the rotation names it. I overrode it, twice over. **One:** its standing lead is already in the tree - `DocxWriter.java:6952-6988` places the single-paragraph cell from `cellBaseY - rowTopPagePt`, bounded by `wantPt >= LINE_BASE * cellSz`; the finding that spawned the lead says that path "does not use them" and is stale. Its `!cellPlaced` variant is refused three times, and three independent measurements put the engine's own cell baseline within 0.1 pt of the page on 1655 of 1753 cells. **Two:** the `.txt` leg had never been censused and is cheap to measure. 16 `.txt` documents fail; seven are the `script-*` family failing the same two checks.
>
> **The construct, censused without the engine.** PyMuPDF over all 244 PDFs: **13 documents carry a zero-advance mark placed ahead of its successor**, and **8 of the 16 failing `.txt` documents are among them** - all seven `script-*` plus `Prakashan_Print_Fidelity_Handbook`. On `script-tamil-01`, **34 of the 46 missing word-kinds contain one**.
>
> **The mechanism, instrumented.** PDFBox reports a zero-advance mark at the position of the mark's **ink**, not where the pen had reached: the virama of `பள்ளி` comes back at x=68.59 with width 0 while the pen had reached 74.86. Two tests read that as structure - `gap=+6.193` clears the 6 pt outlier floor and cuts the line; `gap=-7.106` clears `gap < -gs*0.6` and inserts a space inside the word (`சென ்னை`). The rule is already written in the same file for the space *after* a mark - *"a glyph with no advance of its own is not a word boundary"* - and never for the space before one, nor for the line cut at all.
>
> **The patch, and the mistake I made measuring it.** First version: 60.5 → **59.7**. I called it a refutation and reverted it. It was not - it wrote `ref = gAdvances ? prev : anchor`, which still measured from the mark exactly when the next glyph advanced, the common case. Corrected to `ref = anchor`: **60.5 → 73.6**, paragraphs 41 → 16, and `பள்ளி விழா அறிக்கை`, `சென்னை`, `இன்று` all read as single words. **A refutation is not a refutation until the patch has been re-read against the case that motivated it.**
>
> **Why it is not landed.** `toLines` feeds the `.docx` **and** the `.txt` - `ConvertOne` writes both from one `Result`. The change moves docx paragraph structure on 13+ documents, so it needs `score-slice.py` to DONE (~43 min) before the gate will take it. The patch started working with about ten minutes left. Landing it unmeasured is the one thing the gate exists to refuse, so it is saved instead: `FINDINGS/TXT-INDIC-CLUSTER-SPLIT-04DEC-fixer.patch`.
>
> **What the next run does, in one line.** Apply the patch, run `score-slice.py --until-done`, `rank.py`, then `regress.py --stamp --only docx && regress.py --check`. If it passes, `script-*` t01 rises on all seven documents.
>
> **What is still open after it.** t01 needs 99 %; at 73.6 the remaining gap is the **source's own line-broken words** - the page draws `நடை` / `பெ` / `ற்ற` on three lines and the `.txt` now correctly rejoins them to `நடைபெற்ற`, which the check counts as an error. That is a check-side question and needs its own finding.
>
> **Third lead, also measured out.** The three worst `share5` regressions are one commit, `8fb4f503` (`ROW_RUNG_UNDER_TW = 10`), and `table-with-no-header-row` - the worst at 0.61 → 46.58 - is **47/47 in Google on this engine**. `pending.py` already files it as `regression-proxy`. Reverting the rung to restore share5 would trade a Google-clean document for a LibreOffice number.
>
> **What the next run should not do:** re-probe the `toLines` cut without the saved patch, land the `cellBaseY` lead, or restore a `share5` rise whose Google verdict is clean.
>
>
> No document became clean, and the reason is not the gate. `regress.py --check` **PASSES** on both commits, `pod-prep.sh` is warm (244 PDFs, JDK, libs, stubs, engine), and 89 documents converted in 218 s at 17:20. The gate is not what refused this run.
>
> **What refused it is a refutation I went and got.** The class I took was `t01_word_accuracy`, the worst .txt class at 13 documents, and the reason was arithmetic: 16 .txt documents fail, seven of them are the `script-*` family failing the same two checks, and nobody had censused that family. I censused it with an instrument that does not share a line of code with the engine — PyMuPDF over all 244 PDFs — and found **13 documents carrying a zero-advance mark placed ahead of its successor**, with **8 of the 16 failing .txt documents among them** (all seven `script-*`, plus `Prakashan_Print_Fidelity_Handbook`). On `script-tamil-01`, **34 of the 46 missing word-kinds contain one**. The .txt breaks `பள்ளி` into `பள்` / `ளி` at the virama.
>
> I then instrumented `toLines` and it cut exactly there — `prev=[்] next=[ள] gap=+6.193 wideGap=true prevW=0.0 px=68.590`. The mechanism is real and it is in the engine: PDFBox reports a zero-advance mark at the position of the mark's **ink**, not where the pen had reached, so the gap measured after it reads 6.19 pt (0.56 em), clears the 6 pt outlier floor, and `wideGap` splits the line. The same rule is already written down one function over — *"A glyph with no advance of its own is not a word boundary"* — and had never been applied to the line cut.
>
> **So I wrote that guard and it did not work.** Anchor the gap on the last glyph that advances the pen; never cut at a zero-advance glyph. Rebuilt, converted, verified: **`script-tamil-01` t01 went 60.5 → 59.7.** No gain, and one fragment came out differently wrong (`செ ்ன` → `சென ்`). Reverted, `git status app/` clean. The `toLines` cut is **not** what writes the two lines.
>
> **That is the finding, and it is worth more than the patch would have been.** `TxtWriter` consumes a `Para` whose runs carry `\n` and a parallel `lineY`; the two fragments arrive as two model lines with two different x, and the second one's indent tracks the `ள`'s own x (74.78). The break is downstream of `toLines` — in whatever splits a Para's line into several, or in `TxtWriter`'s own column split (`TxtWriter.java:255-263`, `:304`). The next run's first step is fifteen lines: dump the `PdfToWord.Result` for `script-tamil-01` over `Para.runs` and `Para.lineY` and read whether the two fragments are one Para with two `lineY` entries or two Paras. That one answer names the file. **Do not re-probe `toLines`; it is measured out.**
>
> **Why I overrode the rotation, and the second refutation.** `classpick.py --leverage` prices `18_displacement` at **52.2 clean documents** — the largest prize on the board — and the rotation names it. Its standing lead, the bounded `cellBaseY - rowTopPagePt` correction on the single-paragraph cell path, **is already in the tree**: `DocxWriter.java:6952-6988` places the single-paragraph cell from exactly that difference, bounded by `wantPt >= LINE_BASE * cellSz`. The finding it came from says that path "does not use them"; it describes `:7103-7113` as the only user, and that is stale. Its `!cellPlaced` variant is refused three times over, and three independent measurements put the engine's own cell baseline within 0.1 pt of the page on 1655 of 1753 cells. A slot spent there buys a null diff.
>
> **Third lead, also measured out.** The three worst `share5` regressions are one commit, `8fb4f503` (`ROW_RUNG_UNDER_TW = 10`), and `table-with-no-header-row` — the worst at 0.61 → 46.58 — is **47/47 in Google on this engine** (`gverify/table-with-no-header-row.json`, 04 Dec 05:57). `pending.py` already files it as `regression-proxy`. Reverting the rung to bring share5 back to 15 Nov would trade a Google-clean document for a LibreOffice number, which is the one thing the charter forbids.
>
> **What the next run should do:** open `script-tamil-01`'s `Result` and settle Para-vs-Para. **What it should not do:** re-probe the `toLines` cut, land the `cellBaseY` lead, or restore a `share5` rise whose Google verdict is clean.
>
> **The one honest gap in this run's coverage:** the `lo-leg` reports **BLIND**. `pod-prep.sh` re-converted 89 documents at 17:20 and nothing scored them, so the proxy leg rests on the previous engine's numbers rather than this one's. `score-slice.py` closes it in about 43 minutes and is the right first job for a run that inherits a cold pod.
>
>
>
>
> **No document was made clean, and the reason is not the gate.** Two things were priced in Google this slot, and one of them was priced wrongly by this run before it was priced right.
>
> 1. **The sub-floor hairline unclamp (`hairlinePt`), refuted where it is live.** `04_cB-01` measured that Google charges a sub-floor exact line box at `0.069 em` while the engine clamps it at 0.6485 pt, which predicts a `0.0415 pt/line` drift at 10 pt. Removing the clamp on `303_discharge_summary` moved the page **0.01 pt** - and the reason is that every run on that page is 7-9.5 pt, below the 9.4 pt where the clamp starts to bind, so the probe was **inert**. Re-run on two documents where the box actually changes: `57_centred_title_page_left_body_pages` unchanged (n_out 15), `70_magazine_drop_cap_photo_caption` **6 -> 17 runs out** and med_dy +2.9 -> +7.7 pt. The clamp is load-bearing; the finding is corrected in place rather than left as a false refutation.
>
> 2. **The pending queue was counting 14 closed rows as work.** All 66 share5 regressions carry a Google verdict on this engine, and 12 of them are clean in every check they were offered. `pending.py` recognised 7 of the 12 because its test was `total >= 47`; the other 5 were scored on the 42-check set, where the table checks 62-66 are not offered and cannot fail. The test is now `not failed and total >= 42`, the row prints the engine it was measured on, and the header counts closed-by-measurement separately from work: **69 actionable -> 55**. No document's verdict changed.
>
> **What the next run should not do:** unclamp the hairline (refuted on a live document), or restore a `share5` rise whose Google verdict is clean (14 rows). **What it should do:** the 18-displacement lead `pending.py` now names first in its Next-run block - the bounded `cellBaseY - rowTopPagePt` change on the single-paragraph cell path, which has two falsifiers already named and 24 documents failing that check alone.
>
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 43% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **10 min ago** |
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
| Slot window | 17:54 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 23 |
| Longest silence | **22.7 min** — from 17:54:59, after `setup done, deploying agents, investigating 60_text_column_right_edge ` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **12 min** | `#######` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `setup done, deploying agents, investigating 60_text_column_right_edge + 18_displacement before-break`
- `applying trheight bucket-snap patch, building engine`
- `building engine (trheight patch)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 70 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
