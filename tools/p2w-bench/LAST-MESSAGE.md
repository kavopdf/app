# P2W Fixer - Run Report

**04 Dec 2026 · slot 11:32 → running IST · 49 min**

> No change was kept this run. The numbers below say what was tried.

## What this run actually did

**The slot was held by a dead run for the first half of it.** `--claim-fixer` refused at 12:01, 12:11 and
12:19 with "fixer busy - last activity 32/40/41 min ago (stale after 45 min)". Origin's `ROUND.json`
carried `fixer_doing: "report"` and `fixer_last_beat` at 11:39:05 — the 11:32 run had written and pushed
its report (`b3830406`) and then died before `--release-fixer`, so its claim sat on the slot until the
45-minute window closed at 12:24. I could not claim before then, so this run's work was measurements and
findings, not engine edits, and `RUN.json` still shows the previous run's window. That is why the slot
line above reads 11:32 and not this run's start.

**Two agents, deployed first, both returned inside the slot.**

| agent | asked | came back |
|:--|:--|:--|
| carrA-02 landing plan | what the carrier-merge patch changes and which documents it makes CLEAN | **zero.** The merge was already measured in Google as a non-mover (`65` 35/42 before and after), and landing it stales all 244 keys by design. **Refused by decision**, `pending.py` item 2 closed |
| 18 sub-construct split | split the 18 population into constructs with a lever and a falsifier each | 119 documents, 24 of them failing 18 and nothing else; six sub-constructs, each with its falsifier. Filed as `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` |

**Nine Google arms, all on `probe-docx.sh`, no LibreOffice number used for anything.**

| document | arm | Google |
|:--|:--|:--|
| `320_balance_sheet_statutory` | control, engine as it stands | 46/47, `n_out` 54, med +7.2, worst 16.2 |
| | t0 280→270 | 46/47, `n_out` 7, med +0.4, worst 4.2 |
| | t0 270, t1 260→240 | **47/47 PASS** |
| | engine: foot room 100→30 tw | 46/47, `n_out` 7 (declares 270/250) |
| `341_shipping_manifest` | engine: foot room 100→30 tw | 46/47, `n_out` 194 → **194** (inert) |
| `303_discharge_summary` | control | 46/47, `n_out` 4, worst 3.1 |
| | engine: foot room 100→30 tw | **44/47**, `n_out` 12 — lost `46_text_crossing_rule` and `59_shape_anchor` |
| `72_bank_statement_no_rules_right_amounts` | page's own pitch 330→340 | 41/42, `n_out` **7 → 23** (worse) |
| `two-tables-stacked-with-no-gap` | every row +10 tw | 46/47, `n_out` **5 → 34** (worse) |
| `purchase-order` | control | **45/47**, not the store's 46/47 — see below |

**Nothing was committed to the engine.** The one-pass change that reaches `320` is refused by the next
document it touches, so it is not a fix; it is a measurement, and it is in
`FINDINGS/18-320-IS-TWO-HAND-EDITS-AND-THE-FOOT-ROOM-GATE-IS-LOAD-BEARING-04DEC-fixer.md`.

**A store row that does not reproduce.** `benchmarks/gverify/purchase-order.json` records 46/47 on engine
`ffc0602ac3221d26`, failing only `26_text_overlap`. Re-measured this slot on the engine's own output it is
45/47 and also fails `46_text_crossing_rule`. One row, same engine, same source PDF. So "33 documents fail
exactly one check" is a count of rows, not of documents.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **52** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 29 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **7387** of 7754 (95.3%) on 178 documents |
| Check-instances still failing | **367** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **52** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 52 were scored on the full 47-check set; the other 42 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt age: measured 6.6 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 11:32 vs TIMELINE.jsonl records the claim at 10:54, so the window was reset and the duration is short |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **66** of the **178** re-measured on this engine - **58** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 58 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (3 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:32 | **partial** | 1/None | Re-measured all 21 documents that fail ONLY 18_displacement in Google on engine ffc0602 (the excess-bound rule 89263eab, never before measured at corpus scale). table-with-no-header-row went 46/47 -> |
| 12:18 | **lead** | 0/None | 320 is 47/47 with two hand row-height edits (arm D 280->270, arm F +260->240); reproduced control n_out 54 and arm F 47/47 on engine ffc0602. The one-pass rule that would land it is refuted: FOOT_ROOM |

## Why nothing moved, in this run's own words

> Nothing moved because the one construct I could reach is worth exactly one document, and the rule that
> would reach it cannot be written without a render in the loop.
>
> `320_balance_sheet_statutory` is 47/47 in Google with two hand edits to the built `.docx` — its first
> table's 16 rows declared 270 tw instead of 280, its second table's 5 rows 240 instead of 260. I
> reproduced that from scratch on the engine in the tree (`ffc0602ac3221d26`), including the control: 54
> out-of-tolerance runs, median +7.2 pt, worst 16.2, 73 runs, page 1 — the same numbers the 04 Dec finding
> recorded on `6c932780c45671c4`. So the construct is real, it survives two engine moves, and it is one
> document.
>
> What it is not is a rule. The two tables need different corrections for the same defect: 0.5 pt per row
> on the 16-row table (14.0 pt pitch) and 1.0 pt per row on the 5-row table (13.0 pt pitch). The excess is
> what the renderer lays minus what we asked, and the engine cannot read that off the PDF — it is the one
> number only a render produces. Any single constant is wrong on one of the two tables, and the run that
> declares the page's own pitch instead of the rung is measurably worse on a third document (`72_bank`, 7
> out -> 23 out). So the honest landing is a two-pass engine: declare, render, measure the residual,
> declare again. That is not a patch a slot can prove; it is a construct to design.
>
> I did try the one-pass version that looked cheapest — relax the foot-room gate from 100 tw to 30 tw so
> the existing "one rung under" rule fires on this table. It works on `320` (54 -> 7 out) and it is refused
> by the next document: `303_discharge_summary` goes 46/47 -> 44/47 and loses `46_text_crossing_rule` and
> `59_shape_anchor`, because the rule moves up through the text. That gate is not a conservative default to
> tune; it is the only thing keeping this rung from buying `46_text_crossing_rule` regressions. On
> `341_shipping_manifest` the same change is inert (194 -> 194): its rows are content-bound, so the
> declaration is a floor and the number never binds. Three documents, three different answers, one
> conclusion: the rung is already the best single constant this family has, and the residual is below it.
>
> So the run lands a measurement and a refutation rather than a change: the 04 Dec "ready to implement" is
> true for the document and false for the rule, and the next run must not spend another slot re-deriving
> 320's two numbers — it must design the two-pass pass, or leave `18_displacement` alone and work the 33
> documents that fail exactly one check of a class that has a one-pass lever.

### The run before this one said

> `table-with-no-header-row` did move — 46/47 to 47/47 in Google — but no *engine change* was kept, so
> the store's own document-move counter reads 0. The movement came from `89263eab`, landed on 04 Dec by
> an earlier run and never measured. This run measured it on the population it was written for and found
> it worth exactly one document: one clean, twenty unchanged, none worse. The remaining twenty are not
> blocked by a missing fix — they are blocked because the construct that reaches them is a per-row
> correction smaller than any row height the document format can express, and every constant that was
> tried this run made them worse.

Accounts share 9% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dcarrA-02 landing plan-01` | what does the carrier-merge patch change, and which  | 12:21 | - | not recorded |
| `18_dsub-construct split-01` | split the 119-document 18 population into sub-constr | 12:21 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:32 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 58 |
| Longest silence | **15.7 min** — from 11:39:29, after `attempt.py: recording an attempt` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `############` |
| record - attempt, handoff, class rows | **3 min** | `##` |
| report - the report and the chain | **3 min** | `#` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `18_displacement -> partial`
- `writing report`
- `report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 3 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
