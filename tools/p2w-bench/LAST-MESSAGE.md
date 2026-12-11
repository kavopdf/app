**11 Dec 2026 · slot 04:59 -> running IST · 38 min**

# STAGE A — three attempts on a page-count row, all three REFUTED and reverted

## Which stage, and the two numbers that decide it

**STAGE A.** Google refuses **28** of 244 and LibreOffice refuses **8** of 244, so the only row I was
allowed to take was a `[page-count]` row. Nothing else was started.

## Clean counts, side by side

| | Google (PRIMARY) | LibreOffice (secondary) |
|:--|--:|--:|
| pass every check offered | **13 of 244** | **64 of the 216 pairs compared** |
| refused on page count | **28** | **8** |

`gverify.py --report`: `244 verified | 13 pass every check offered | 203 fail at least one | 28
refused (page count)`. `gverify.py --matrix`: LibreOffice 64 pass every check offered, Google Docs
13, both halves on the tree engine `689aeca8027c0078`. `benchmarks/gverify-lo/`: 244 results, 236
`ok`, 8 `page_count_refused`.

## Patches in hand, and which one landed

**Three patches in hand, none landed.** All three widen the auto-construct trigger from one face's
line box (`GOOGLE_LINE_EM = 1.18`) to the widest calibrated face (`1.277`). Each was built, **244 of
244 converted** and **243 of 243 measured** in LibreOffice. `regress.py --check` refused every one:

| attempt | change | what the gate said |
|:--|:--|:--|
| 2 | widen `googleLineExcessTw` to 1.277 | `76_devanagari_table` 12.47 -> 13.30 **and** `317_rti_response` 0.65 -> 0.71 |
| 3 | widen only the trigger via a separate accumulator; cell charge and shave keep 1.18 | `317_rti_response` 0.65 -> 0.71 **alone** — `76` byte-identical and fixed |
| 4 | attempt 3 plus: withhold the footer shave from a page only the widest face refuses | `317_rti_response` 0.65 -> 0.71 — **identical to the digit** |

All three reverted. `regress.py --check` on the reverted tree: **PASS — nothing got worse in both
formats, and the table matches this engine.** Pushed as `25cb9c36b` and `32c25a6fd`, which carry the
findings, not the patches.

## Rows closed

**0.** Three attempts recorded, none of the 28 refusals cleared.

## Attempts, and on which rows

**3 attempts — `defect-group-big:page-count`, now 4 of 10.** Each differs from the last, each was
built, measured before and after, compared against HEAD, and has one line saying why it failed.

What they proved, in order:

1. `370_offer_letter` and `52_one_cm_margin_wide_body` are refused with **zero** paragraphs in the
   auto construct — the trigger never fires. Measured through Drive, `370`'s flow ends at 827.2 pt
   of an 842 pt sheet with 250.9 pt of accumulated drift and its signature line on page two at
   y=63.1, while the 1.18 model called that page 322 tw inside the paper. `GOOGLE_LINE_EM = 1.18`
   is one face on one document and is short on a wider one.
2. Widening the *cell charge* moves `76_devanagari_table` — exactly what the field javadoc at
   `:1260` already records. So the cell charge must stay at 1.18.
3. **The auto construct is not unconditionally pitch-preserving in LibreOffice.** 08 Dec measured
   121 documents carrying it with 0 of 243 moving; `317_rti_response` moves 0.65 -> 0.71 from the
   construct alone, with the shave withheld. That is the first counter-example on record, and it is
   the whole reason this cannot land.
4. There is no constant and no scope that separates the two: `370` needs `1.277`, `317` fires from
   `1.25`, and both are one-page documents.

## What remains

Google **28** refusals, LibreOffice **8**, pending list **253**. The widening is closed — a fourth
angle on that constant is not worth a slot. The next attempt on this row should carry the **face's
own line height** from the PDF font descriptor onto the line and predict `lineHeight - hairline`,
instead of one global em; `PdfToWord.Box` exposes only `size`, `y` and `bottom` today, and
`bottom - y` measured 1.000 em on `370`, `317` and `76`, so the drawn glyph box cannot stand in for
it. The other open question the run leaves behind is *why* the construct moves `317_rti_response`
in LibreOffice — that is now the single gate on this whole family of fixes.

## The txt

| | |
|:--|:--|
| Measured | **20 min ago** |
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
| Slot window | 04:59 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Longest silence | **8.8 min** — from 05:28:44, after `gverify: writing capability table (classify stage)` |
| Silences over 2 min | 2 |
| Time with no tool call | **15 min of 15 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `###################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `gverify: writing capability table (classify stage)`
