# P2W Fixer - Run Report

**04 Dec 2026 · slot 17:54 → 18:34 IST · 40 min**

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
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3 |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **68** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (74 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:30 | **lead** | 0/None | w:trHeight bucket snap (laid=round(d/0.75+1)*0.75) cleans 303/325/71 in Google (47/47,47/47,42/42) but costs 72 in Google (share@5px 3.18->7.37), so it cannot land in this form. Next: table-level pre- |
| 18:33 | **reverted** | 0/None | DejaVu Serif->Verdana rFonts rename: across 12 documents 0 gain a check and 7 lose one; 53_embedded_faces charges the declared name, and 3 of the 7 losses are on pixel-identical Google exports. Refute |
| 18:34 | **reverted** | 0/None | variant with the !rungToPitch guard removed: 72 improves 7.37->5.47 but 303 falls 47/47->44/47. The guard is necessary; the full patch is the best form. |

## Why nothing moved, in this run's own words

Three documents DID become clean in Google this run — `303_discharge_summary` 46/47 -> 47/47,
`325_demat_holdings_statement` 46/47 -> 47/47, `71_invoice_space_aligned_no_rules` 41/42 -> 42/42 — on a
single bounded engine change. The reason the clean count does not show it is that the same change makes a
fourth document worse, and non-negotiable 3 forbids landing it in that form.

**The construct.** Google does not lay a declared `w:trHeight`; it lays a staircase,
`laid_pt = (round(declared_pt / 0.75) + 1) * 0.75`. A row declared at the page's own pitch is laid one
0.75 pt bucket too tall and every row below inherits the excess. `DocxWriter` already owns the rung
(`ROW_RUNG_UNDER_TW = 10`) but refuses it under an absolute 5 pt `footRoom` test, and on
`303_discharge_summary` the page itself leaves only 4.11 pt under its own baseline, so the honest rung is
refused by 0.89 pt. The patch adds a second way to take it: where the rung lands the row on the page's own
pitch and the text still fits inside that pitch, take it.

**Blast radius, measured not predicted.** Seven documents converted on the same tree with and without the
patch, `word/document.xml` diffed: five change (12, 18, 118, 12 and 14 differing characters), two controls
(`306_clinical_protocol_synopsis`, `340_bill_of_lading`) are byte-identical, and the `.txt` is identical on
all seven. This is the tightest blast radius any engine change in this tree has had.

**Why it is not committed.** `72_bank_statement_no_rules_right_amounts` gets worse in Google — share@5px
3.18 % -> 7.37 % — with its check count unchanged at 41/42. A variant with the `!rungToPitch` guard removed
was built and measured to find out where the regression lives: 72 goes to 5.47 %, so the guard accounts for
1.90 points and the rung itself for 2.29. The guard cannot simply be dropped either — without it
`303_discharge_summary` falls to 44/47. So the full patch is the best form of this idea and it still costs
one document.

**What separates the documents that land from the one that does not, and it is not the numbers.** `71` and
`72` are the *same* change, 360 -> 350 twips. `71` has 10 pitch-bound rows and all take the rung: 42/42
PASS. `72` has 1 pitch-bound row out of 41 and one row takes the rung: worse. The construct is table-level,
not row-level — a table whose rows are systematically declared one bucket too tall. Where only one row
qualifies it is an outlier, and moving it alone shifts the remainder under it with nothing to compensate.

**The next run's one job.** Count the pitch-bound rows before the row loop and take the pitch rung only
when the table has more than one. Predicted on the five: 303, 325 and 71 unchanged (all their rows
qualify), 72 and price-list unchanged (1 row each, excluded). That is +3 clean, 0 regressions — the only
shape non-negotiable 3 accepts. The patch is saved at
`PATCHES/18-TRHEIGHT-BUCKET-SNAP-04DEC.patch` with every number in
`FINDINGS/18-TRHEIGHT-BUCKET-SNAP-CLEANS-THREE-AND-COSTS-ONE-04DEC-fixer.md`.

**Second result: the standing `60_text_column_right_edge` lead is now refuted, not blocked.** The carried
lead was the DejaVu Serif -> Verdana rename, held back on two stated objections. The proxy objection is
answerable in five minutes with a fontconfig alias (Verdana -> DejaVu Serif, measured: identical geometry).
The other is not answerable at all: `53_embedded_faces` charges the *declared name*, and its own comment
says the .docx side "is NOT grouped — a name is taken for what it says". Across the 12 documents the
previous run measured, the rename gains **0 checks and loses 7**, and three of the seven losses are on
Google exports that are pixel-identical before and after. It buys share@5px and buys zero passed checks
while costing two documents their clean verdict. Recorded in
`FINDINGS/60-FACE-RENAME-IS-A-MEASURED-NET-LOSS-04DEC-fixer.md`; the patch is kept, uncommitted.

**What this run also corrected.** `FIXER-BRIEF.md` names `w:before`-after-a-page-break as one of the two
`18_displacement` constructs. It is real but it touches **none** of the 24 documents that fail
`18_displacement` and nothing else: 22 of them are single-page, `303` has zero `w:type="page"`, zero
`lastRenderedPageBreak` and one `sectPr`, and the one hard break in the set is followed by a table, not a
paragraph. That mechanism must not be spent a slot on for this population.

**What the next run should not do:** re-probe the face rename (refuted in Google with a pixel-identical
control), re-derive the bucket law (measured exact on four tables in three documents), or land the
bucket-snap without the table-level pre-pass (it costs `72`).


## The txt

| | |
|:--|:--|
| Measured | **12 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None registered with a ledger this run, but two were deployed and both decided the slot.*

| agent | problem given | what it returned |
|---|---|---|
| face-rename | can the DejaVu Serif -> Verdana rename land without the LibreOffice proxy regressing | `53_embedded_faces` charges the declared name, so the rename gains 0 checks and loses 7 across 12 documents; the proxy objection is answerable with a fontconfig alias. **Refuted, not blocked.** |
| 18_displacement | which single construct fails `18_displacement` on the 24 documents where it is the only check | the `w:trHeight` bucket law, a measured patch, and a byte-level blast radius over 24 documents: 5 change, 19 identical. |

## Timing

| | |
|:--|:--|
| Slot window | 17:54 → 18:34 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **13.5 min** — from 17:54:59, after `setup done, deploying agents, investigating 60_text_column_right_edge ` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `#######` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **9 min** | `#####` |
| other - not attributed to a tool | **12 min** | `#######` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 88 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
