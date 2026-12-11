**11 Dec 2026 · slot 06:12 → running IST · 28 min**

# STAGE A — a page-count refusal cleared in Google, and the LibreOffice proxy refused the patch that cleared it

## Which stage, and the two numbers that decide it

**STAGE A.** Google refuses **28** of 244 and LibreOffice refuses **8** of 244, so the only row I was
allowed to take was a `[page-count]` row. Nothing else was started.

## Clean counts, side by side

| | Google (PRIMARY) | LibreOffice (secondary) |
|:--|--:|--:|
| pass every check offered | **13 of 244** | **64 of the 216 pairs compared** |
| refused on page count | **28** | **8** |

`gverify.py --report`: `244 verified | 13 pass every check offered | 203 fail at least one | 28
refused (page count)`. `gverify.py --matrix`: LibreOffice 64 pass every check offered, Google 13,
both halves on the tree engine `689aeca8027c0078`.

## Patches in hand, and which one landed

**One patch in hand, none landed.** `PATCHES/CELL-NAT-LINE-BOX-11DEC-unlanded.patch`, 64 lines, one
file, `DocxWriter.java`. The source is reverted; `regress.py --check` on the reverted tree prints
**PASS - nothing got worse in both formats, and the table matches this engine.**

It was built, 244 documents were reconverted, all 244 LibreOffice results were re-measured, 243 were
scored and the table was published. The gate then refused it:

    rank.py: STATE.json verdict 'REGRESSION: 24 document(s) worse than baseline'
    rank.py: do not commit - the table got worse and the gate will refuse it.
    regress.py --check: REFUSED. This commit would land a regression or an unmeasured engine.
                        There is no override.

## What the patch is

Google Docs does not implement `lineRule="exact"`. In a table cell it lays the run's own line box —
measured **1.30 em** on DejaVuSans from the export — whatever `w:line` says, and it drops
`w:trHeight`: the row IS the cell's content height. The engine writes the pitch as `w:before` plus a
hairline `w:line` (0.069 em), so Google charges `before + 1.30 em` where the engine meant `before +
0.069 em`, on every row, and it accumulates down the sheet.

The patch splits the same pitch differently: `before' = before + line − natural`, `line' = natural`.

## Measured in Google — and one refusal cleared

`bash tools/p2w-bench/probe-docx.sh`, live Google render, 47 checks:

| document | at HEAD | with the patch |
|:--|:--|:--|
| `300_prescription_rx` | 40/47, 1 → 2 pages | **41/47**, row pitch 21.5 → 18.0 against the source's 17.0, drift 114.1 → 77.0 pt |
| `370_offer_letter` | refused, 1 → 2 pages | **45/47, ONE page — the refusal is GONE** |
| `320_balance_sheet_statutory` | refused, 1 → 2 pages | 42/47, still 2 pages |
| `itr-computation-with-slab-table` | refused, 1 → 2 pages | 40/47, still 2 pages |

`370_offer_letter` is a page-count refusal that clears in Google under this patch.

## Measured in LibreOffice — and this is why it is a finding, not a commit

244 reconverted, `gverify.py --lo-stale` 244 of 244 (0 failed), `score-slice.py` × 3, `rank.py`:
**24 documents worse than baseline.**

| document | HEAD | patched |
|:--|--:|--:|
| electricity-bill | 28.83 | **46.47** |
| mobile-bill | 29.56 | **45.52** |
| property-tax-receipt | 32.49 | **44.88** |
| mutual-fund-statement | 19.50 | **36.49** |
| purchase-order | 18.44 | **31.50** |
| 370_offer_letter | 8.58 | **21.04** |

The patch was written to be LibreOffice-neutral and it is not, and the 244-document re-measure is
what refutes it: LibreOffice does not put the baseline at the foot of an `exact` line box, so
growing the box by `natural − hairline` while shrinking `before` by the same keeps the advance and
moves the glyph. The Google win is real and the proxy loss is real; the gate measures the proxy, and
the gate won.

## Rows closed

**0 of the 28.** One attempt recorded as `reverted`. One Google refusal (`370_offer_letter`) is
measured clear under a patch the gate will not take — that is the state of the row, not a closed row.

## Attempts, and on which rows

**1 attempt — `00_page_count`, ledger attempt 18.** It differs from the four before it: those
widened a line-box *constant* in the flow (`GOOGLE_LINE_EM` 1.18 → 1.277). This one is the split of
the pitch between `w:before` and `w:line` inside a table cell, measured on both renderers over the
whole corpus.

What it proved, in order:

1. The cell's `w:line` is the term Google charges and LibreOffice does not: 4.5 pt a row, 37 pt of
   drift on `300`, and `23_line_pitch` FAIL → pass.
2. It clears a whole refusal: `370_offer_letter` renders one page in Google.
3. It costs 24 documents on the LibreOffice proxy, and the gate refuses it. The next run must not
   re-apply it blind; the number it needs is **where LibreOffice puts the baseline inside an
   `exact` line box**, and `300_prescription_rx` already has all 17 of its source lines tabulated in
   the finding.

## What remains

Google **28** refusals, LibreOffice **8**, pending list **252**. Two things this run leaves measured
and unwritten-down anywhere else:

* A cell whose leading is tighter than one natural line box cannot be laid by any declaration
  Google honours. `300`'s table 0 puts two lines 13.9 pt apart where one 7 pt line box is already
  9.1 pt; no number closes that gap, it needs a different construct.
* LibreOffice's 8 refusals overlap Google's 28 only 5 times — `legal-indian-court-03`,
  `78_mixed_english_devanagari_line` and `script-tamil-01` are LibreOffice-only, so a Google-keyed
  fix leaves three standing.

## Two agents, both returned

* **Refusal characterisation.** All 28 Google refusals render **MORE** pages, never fewer; 24 are
  one-page documents, and the extra pages carry spilled text, not a pushed empty footer. The footer
  space-before story does not separate them (`max w:before > 1000 tw`: 22 of 28 refused, 11 of 20
  control; the corpus's largest, 12825 tw, is on a document Google renders correctly).
* **Code path.** `DocxWriter.java:8779` and `:9165` are the two cell emission sites, `:284` is the
  only writer of `w:spacing`, `:3265` writes `w:trHeight hRule="exact"` on the column path and
  `:8346` `hRule="atLeast"` on the table path.

## The txt

| | |
|:--|:--|
| Measured | **1.4 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:12 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 197 |
| Longest silence | **7.8 min** — from 06:17:19, after `corpus-slice: 228 of 228 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **13 min of 28 = 46%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
