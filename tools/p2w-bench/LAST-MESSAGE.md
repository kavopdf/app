**11 Dec 2026 · slot 04:02 -> running IST · 1h 20m**

# STAGE A — one attempt on a page-count row, REFUTED and reverted

## Which stage, and the two numbers that decide it

**STAGE A.** Google refuses **28** of 244 and LibreOffice refuses **8** of 244, so the only row I
was allowed to take was a `[page-count]` row and nothing else was started.

## Clean counts, side by side

| | Google (PRIMARY) | LibreOffice (secondary) |
|:--|--:|--:|
| pass every check offered | **13 of 244** | **64 of the 216 pairs compared** |
| refused on page count | **28** | **8** |

`gverify.py --report`: `244 verified | 13 pass every check offered | 203 fail at least one | 28
refused (page count)`. `gverify.py --matrix`: LibreOffice 64 pass every check offered, Google Docs 13, both halves on
the tree engine `689aeca8027c0078`.
`benchmarks/gverify-lo/`: 244 results, 236 `ok`, 8 `page_count_refused`.

## Patches in hand, and which one landed

**One patch in hand, none landed.** I widened the auto-construct trigger's line-box prediction from
`GOOGLE_LINE_EM = 1.18` to the widest calibrated face ratio `1.277` (`DocxWriter.java:192`,
`:5136`), built it, converted **244 of 244** and measured **243 of 243** in LibreOffice.
`regress.py --check` **REFUSED** it:

```
docx: 2 REGRESSION(S)
    317_rti_response        0.65 -> 0.71
    76_devanagari_table    12.47 -> 13.30
REFUSED. There is no override.
```

I reverted it and re-ran the gate on the reverted tree: **PASS — nothing got worse in both formats,
and the table matches this engine.** Pushed as `25cb9c36b`, which carries the finding, not the patch.

## Rows closed

**0.** One attempt recorded, none of the 28 refusals cleared.

## Attempts, and on which rows

**1 attempt — `defect-group-big:page-count`, now 2 of 10.** All five parts were done: a change
differing from HEAD, built, measured before and after, compared against HEAD, and one line saying
why it failed.

What it proved: the trigger at `:1726` compares `writtenTw + googleExtraTw` against the sheet, and
`googleExtraTw` is predicted with **one face's constant**. `370_offer_letter` and
`52_one_cm_margin_wide_body` are refused with **zero** paragraphs in the auto construct — their
trigger never fires. Measured through Drive, `370`'s flow ends at 827.2 pt of an 842 pt sheet with
250.9 pt of accumulated drift, and the signature line lands on page two at y=63.1. The 1.18 model
called that page 322 tw (16 pt) inside the paper.

Why it failed: `370` needs `1.277` to fire and `317_rti_response` — not refused, `status: ok` —
already fires at `1.25`, so the construct rewrote a page Google was happy with and moved it
0.65 -> 0.71. `76_devanagari_table` never fires the trigger at any value tried; its movement came
through `cellGrowTw`, which shares the same function and which the field javadoc at `:1260` already
fences for that exact document. There is no value that catches 370 and spares 317, so the widening
is not tunable into a fix.

## What remains

Google **28** refusals, LibreOffice **8**, pending list **253**. The 25 "2 pages for 1" refusals
split into at least two mechanisms; the table-driven ones (`300_prescription_rx`,
`320_balance_sheet_statutory`, `341_shipping_manifest`, `price-list-*`) already carry the construct
and are refused anyway, so the line box is not their lever. The real fix recorded in the finding is
to carry the **face's own line height** from the PDF font descriptor onto the line and predict
`lineHeight - hairline`, instead of one global em — `PdfToWord.Box` exposes `size`, `y` and `bottom`
today and `bottom - y` measured 1.000 em on `370`, `317` and `76`, so the drawn glyph box cannot
stand in for it.

## How long the run took

About **70 minutes** from clone to report, of which roughly 12 were the full-corpus conversion and
LibreOffice measurement that the refuted patch needed.

## The txt

| | |
|:--|:--|
| Measured | **5 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 04:02 → running · 1h 20m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **37.7 min** — from 04:44:36, after `classifier claimed the slot` |
| Silences over 2 min | 1 |
| Time with no tool call | **37 min of 39 = 96%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `#####################` |
