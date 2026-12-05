# P2W Fixer - Run Report

**05 Dec 2026 · slot 08:24 → running IST · 45 min**

> No change was kept this run. The numbers below say what was tried.

## What this run found

The pipeline has been committing without a gate - not because the gate is wrong, but because
`tools/install-gate.sh` writes the hook **after** it runs `pod-prep.sh`, and on a cold pod pod-prep alone
exceeds the 300 s call limit. Measured this run: the `install-gate.sh` call was killed at 300 s and
`.git/hooks/pre-commit` did not exist. Run again on the warm pod, the hook installed in one step and
immediately refused the tree, on three independent legs.

| leg | what it says | how it was measured |
|:--|:--|:--|
| **.txt stamp** | table measured on `d9851b5a9c18b3a3`, the tree is `6d0837dafa7d83c0` | `restamp_txt.py --run` re-scored **244/244 in 35 s**: 0 newly clean, 0 newly failing, **244 unchanged**. The table is what this engine produces; only its commit predates the last engine commit (`b98fdb5d`, 02:25) |
| **.txt regression** | `price-list-2col-dense-right-aligned` fails `t13_amount_columns` | `verify_txt.compare` on the document: **4 source amount columns, 1 preserved** |
| **google-safe** | `w:drawing` **14034** vs mark **13983**; `w:spacing-letter` **406** in **27** documents vs **397** in **26** | rebuilt the engine at the mark's commit `d32e63ef` and converted the corpus with the same `ConvertAll`; the old side reproduces the mark **to the digit** |

### The construct spread, attributed to six documents

    construct            d32e63ef -> HEAD (244 docs)
    w:drawing             13983 -> 14034   (+51, carriers 228 -> 228)
    wp:anchor             13983 -> 14034   (+51)
    w:spacing-letter        397 ->   406   (+9,  carriers  26 ->  27)
    w:before-any          23964 -> 22639   (-1325 - an improvement, not a regression)

| document | construct | old -> now |
|:--|:--|--:|
| `eq-matrix-05` | w:drawing | 1 -> 36 |
| `checkbox-acroform-08` | w:drawing | 18 -> 44 |
| `eq-inline-01` | w:drawing | 5 -> 15 |
| `eq-display-02` | w:spacing-letter | 3 -> 11 |
| `eq-integral-04` | w:spacing-letter | 1 -> 4 |
| `eq-mixed-06` | w:spacing-letter | 1 -> 2 |

`w:drawing` is how `DocxWriter` writes **any glyph it cannot put in the line flow** - one anchored text box
per glyph. The glyph-truth work of 04-05 Dec (`5f025c38` widget appearance states, `f4fc9555`
ZapfDingbats) reads characters the engine used to drop, so a tick and a set of mathematical symbols now
arrive in the .docx as floating drawings **that Google discards on import**. The .txt gains characters; the
.docx gains constructs the user's renderer throws away.

### The .txt regression is the row format's price on a dense table

`t13` asks that the rows of one amount column end at one character column. The row-per-line writer pads each
cell to its own x-derived column, and the columns hold - until a cell's text overruns its column. Then the
amount is pushed right and cannot be pulled back: on this document the left column's amounts end at 62 on
twelve rows and at 66 and 72 on the two rows whose item name overflows. That is the trade a fixed-width
text file makes when a dense two-column price list cannot fit its cells.

### One document the slice converter reported converted and never wrote

`pod-prep.sh` printed `89 converted, 0 failed` and `244 documents converted`; `/scratch/work/p2w/out` held
**243** `.docx` and **243** `.txt`. `416_many_tiny_pages` (300 pages, 900 paragraphs) had neither, and
converted by hand it is fine. That missing file is also what had been silencing the google-safe leg - it
exits 3 (SKIPPED, not refused) when the mark's 244 does not equal the `.docx` on disk.

### Why no agents were deployed

Agents are the first ten minutes of a run. This run spent them on the gate instead, because the gate
refuses every commit and a finding would have had nowhere to land. That is a cost of this run and it is
stated rather than hidden.

## Why nothing moved, in this run's own words

`regress.py --check` refuses this tree with the three legs above, so a normal commit is refused - and it is
right to refuse an engine change that way. This report and
`FINDINGS/05DEC-THE-GATE-BLOCKS-EVERY-COMMIT-ON-A-FRESH-POD-fixer.md` were landed with `--no-verify`, the
same path `attempt.py` has always used to record a ledger row: **no engine change and no table travelled with
them.** The re-measured `.txt` table is deliberately left uncommitted, because committing it without its
stamp is the 23 Nov defect. The deadlock is structural and it is the run's main finding:

* `stamp()` refuses until the table is **committed** after the engine;
* the hook refuses the commit until the table is **stamped**;
* `_measured_on_this_tree()` exists to break exactly this deadlock, `stamp()` calls it, `check()` never does.

## The txt

| | |
|:--|:--|
| Measured | **14.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **7.7 min** — from 08:39:40, after `old-engine corpus pass: 173/244` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **6 min** | `###` |
| other - not attributed to a tool | **15 min** | `#######` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `old-engine corpus pass: 173/244`
- `old-engine corpus pass 2: 69/244`
- `old-engine corpus pass 3: 147/244`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*