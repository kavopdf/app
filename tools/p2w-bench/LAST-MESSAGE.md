# P2W Fixer — Run Report

**15 Dec 2026 · slot 20:20 → running IST · 34 min**

## STAGE A — and the two numbers that decide it

| | |
|---|---:|
| **Google refused (page count)** | **9** of 244 |
| **LibreOffice refused (page count)** | **3** of 244 |

Both above zero, so STAGE A holds and `[page-count]` was the only row taken. Both numbers now carry
the whole corpus: **244 of 244 measured through Google on the engine in the tree
(`cfc62ded2403cb34`), 244 of 244 through LibreOffice** — `gverify.py --report`, this run, and
`pagecount.py` prints the same pair ("Google refused 9, LibreOffice refused 3, refused by both 2,
Google-only 7").

## Clean count, side by side

| | |
|---|---:|
| **Google, pass every check offered** | **13** of 244 |
| LibreOffice, pass every check offered | **68** of the 235 documents the pixel table compares |

`gverify.py --matrix`: same source, same instrument, only the renderer differs. Google is the number
that matters and it is the smaller one.

## What landed

| commit | what it is |
|---|---|
| `b6cce2bb1` | **the six carried Google refusals re-measured on the tree engine.** Six rows in `benchmarks/gverify/` were stamped `574f5e4b1eddaf85`, so the report could count only the three measured on the engine in the tree and read **3 refused** where the truth was **9**. Re-measured through Google against the tree's own docx (release `p2w-fixer15dec-2020`, `gpage.py` suffix `fx2020`, per-document docx sha256 in the provenance file), each collected as a full verdict: `Account_Opening_Form_Fillable_filled` 14→12, `Prakashan_Print_Fidelity_Handbook` 19→12, `eq-matrix-05` 2→2, `itr-computation-with-slab-table` 2→2, `price-list-right-aligned-amounts` 2→2, `script-devanagari-heavy-08` 2→2. All six still refused — two lost 7 and 5 surplus sheets on the last three engine commits, which is progress inside the class, not a cleared refusal |
| `c8df93cd2` | **`classpick.py`: STAGE A before the pending list.** Measured: Google 9 refused, LO 3 refused, and the tool answered `refused: PENDING FIRST: 52 item(s) you can close` — pointing a run at the work the user's order puts *second* while refusing the only legal row. `refusals()` reads both stores and reports how many rows are on the tree engine; both the plain path and `--leverage` print it. It now answers `suggest : 00_page_count` |
| `4ddd7907e` | the read-only diagnosis of the two Account Opening Forms, kept in `FINDINGS/` so the next run does not pay for it again |
| `77b543a2d` | the `TRACE.md` merge resolved with both sides kept — the pre-push gate refused the push for a committed marker, correctly |
| `9a3e0e5` | `HANDOFF.md`: the block every run reads still said "Google refused 15, LibreOffice refused 6". The tools say 9 and 3 |

Engine code: **nothing landed.** The one arm this run built was refused on its own primary leg.

## Rows, attempts, what remains

| | |
|---|---|
| Rows closed | **0 classes.** `00_page_count` stays open; it is the only legal row while a refusal stands |
| Attempts | **1** on `00_page_count` — attempt **73**, built, measured on both renderers, **reverted**, recorded in `ATTEMPTS.json` this run |
| Google refusals left | **9** — `041122-Account_Opening_Form` 12/9, `Account_Opening_Form_Fillable_filled` 12/9, `Prakashan_Print_Fidelity_Handbook` 12/10, `300_prescription_rx` 2/1, `330_cad_drawing_sheet` 2/1, `eq-matrix-05` 2/1, `itr-computation-with-slab-table` 2/1, `price-list-right-aligned-amounts` 2/1, `script-devanagari-heavy-08` 2/1 |
| LibreOffice refusals left | **3** — `041122-Account_Opening_Form` 10/9, `Account_Opening_Form_Fillable_filled` 10/9, `78_mixed_english_devanagari_line` 2/1 |
| Pending | **199** rows — not the work until both refusal counts read 0 |

## The arm, and why it was refused

Two Account Opening Forms carry one surplus sheet each, and it is one construct: a merged cell block
given **59 pt of a 532 pt cell**. `DocxWriter.java:9537` is the guard that exists for this defect and
it asks the **first line's** extent — 58 pt for `Annexure-1` — so it passes; the reader wraps the
paragraph into 27 and 29 lines, row 1 arrives at 280.2 pt against a declared 84.1, and `cantSplit`
moves the grown row to the next sheet.

The arm: (1) that guard and the per-paragraph inset at `:9950` ask the merged block's own width;
(2) a cell paragraph below 2 pt is charged a 1-twip box, not a 1.2 em line advance.

| document | source | LO before | LO after | Google before | Google after |
|---|---:|---:|---:|---:|---:|
| `041122-Account_Opening_Form` | 9 | 10 | **9** | 12 | **14** |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | **9** | 12 | **14** |

Both clauses are load-bearing — sub-2 pt box alone is 10 pages, inset alone is 10, together 9.
LibreOffice would have gone **3 → 1**. **Google went 12 → 14 on both**, measured through `gpage.py`
on the arm's own docx bytes (release `p2w-fixer15dec-2020-cellblock`, suffix `cellblock`).

Google is primary: a change that clears LibreOffice and adds Google refusals is not a fix. Reverted;
the patch is kept at `PATCHES/cellblock-inset-and-sub2pt-box-15DEC-relay.patch`, the finding at
`FINDINGS/THE-CELL-BLOCK-ARM-CLEARS-BOTH-LO-REFUSALS-AND-COSTS-TWO-GOOGLE-15DEC-relay.md`. The named
next arm is inset-only with the sub-2 pt box left at HEAD's 1.2 em, measured on Google; and if LO
then holds at 10, stop merging a multi-line block into one `CellPara` at read time.

Gates: `regress.py --check` **PASS** on the full corpus (docx and txt, no document worse, no construct
Google ignores has spread, debt ratchet unchanged); `regress-txt-gate.sh` **PASS** (244 of 244).

## The measurement is now the whole corpus

| | |
|---|---:|
| Google rows on the engine in the tree | **244 of 244** (140 of 244 when this run started) |
| LibreOffice rows on the engine in the tree | **244 of 244** |

This run re-measured the six that were stale and carried a refusal; the `:20 gverify` cron finished
the other 98 in the same window (`df81ce6c4`). Until today no number about the corpus was true on the
engine in the tree, and the report read "3 refused" for a corpus that refused 9.

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 20:20 → running · 34 min |
| Tool beats | 43 |
| Longest silence | **29.6 min** — from 20:21:11, after `fixer claimed the slot` |
| Silences over 2 min | 1 |
| Time with no tool call | **29 min of 33 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `###################` |

## What did not move, said plainly

No document became clean this run and no refusal count fell: Google read 3 because only 140 of 244
carried a verdict on the tree engine, and the nine documents it refuses are the same nine that were
refused before. What moved is the truth of both numbers — 140 of 244 measured to 244 of 244 on both
renderers, one stale handoff corrected, and a gate that will no longer send a run at the pending list
while a refusal stands. The arm that would have taken LibreOffice to 1 is built, measured, kept and
refused on Google.
