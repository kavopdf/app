# The declaration dither: 59 documents carry the grid, 16 moved, Google gained 0 and lost 1

**23 Dec 2026 · fixer slot 18:01 IST · `DocxWriter.java` row loop · engine `1612f133a194a757` · REFUTED**

Stage B, frozen row `defect-group-big:text-position` (the `18_displacement` group), attempt 3.

## Why this arm was taken

`18_displacement` is the only check that appears as a SOLE failure in the store. Measured from
`benchmarks/gverify/*.json` this run: 244 documents, 208 fail `18_displacement`, 45 fail exactly one
check, and **44 of those 45 fail only `18_displacement`**. There is no other single check whose
removal makes a document clean. So every clean document past 28 has to come through this class.

`FINDINGS/18-displacement-STEP-IS-0.50PT-PER-ROW-EXACT-01DEC-fixer.md` measured the step as exactly
+0.50 pt per table row on `341_shipping_manifest` and left one question open: the pitch-bound −10
twip rung was not in the output, and either the exclusion was catching the table or `rowCapTw` was 0.

## What the measurement says now

Measured this run on the built corpus and the source PDF:

| quantity | value | from |
|---|---:|---|
| `341_shipping_manifest` rows | 25, every `w:trHeight w:val="260"` | built `word/document.xml` |
| source page-1 row pitch | **13.0 pt, 24 of 24 gaps** | `pymupdf`, same PDF |
| Google's laid height for 260 | `laidTw(260) = 270` (13.5 pt) | `DocxWriter.laidTw` |
| Google's laid height for 250 (the −10 rung) | **270 — the same bucket** | same |
| documents whose uniform `w:trHeight` grid is laid OFF its declaration | **59**, and **all 59 fail `18_displacement`** | built `.docx` × store |

Two answers to the 01DEC question, both arithmetic:

1. **The exclusion is `ROW_RUNG_MAX_ROWS = 10`** — 341 has 25 rows, so the rung is refused by the row
   count before `rungRepairs()` is ever consulted.
2. **Even without the cap the fixed 10-twip rung cannot fire here.** `laidTw(260) = 270` and
   `laidTw(250) = 270` are the same member of the 0.75 pt staircase, so
   `laidTw(rowH - RUNG) <= pitchTw` is false and `rungRepairs()` declines. A 10-twip reduction
   cannot cross a 15-twip bucket when the declaration sits near the top of its own.

## The arm

Google cannot be asked for a height between two buckets, but it can be asked for two different
heights on different rows: 255, 270, 255 averages exactly 260. Each row therefore takes the bucket
BELOW or ABOVE the page's pitch, whichever keeps the running sum nearer the page's own, and the foot
of the table lands on the pitch instead of 0.5 pt per row past it. On 341 that is eight cycles of
(255, 270, 255) plus one row: 25 rows lay at 6500 tw against the page's 6500.

Scoped to what the existing rung refuses: `rungGridRows && keepRows > ROW_RUNG_MAX_ROWS && pitchBinds
&& rowCapTw <= 0 && squeeze == 1 && !recut && laidTw(rowH) != rowH`. `w:hRule="atLeast"` is the
backstop — a declaration under the row's content grows back to the content.

## Measured, before and after

    engine        f4e0d0b33f6d2398 -> 1612f133a194a757   (javac, 8 s)
    corpus        244 of 244 converted, 4.2 min
    blast radius  16 of 244 word/document.xml moved

All 16 measured in Google through release `dither23dec` (`gcheck.py`, 15 of 16 scored):

| | HEAD | arm |
|---|---:|---:|
| Google clean | 28 | **28** |
| documents made clean / broken clean | — | **0 / 0** |
| `table-across-page-break-repeated-header` | 45/47 | **44/47** (new failure) |
| Google page-count refusals | 0 | 0 |

## Why it moved nothing, and it is not the scope

(A clean count that did not move is not the same as nothing lost: one document lost a CHECK - see the
row above - and this file's own table said 0/0 against its own prose until the sub-agent that read it
caught the difference. Both numbers are now named.)

On 341 the arm declares **262** on every row, not 247 — so the "below" bucket was never taken. The
reason is the content floor: `dBelow = 247` is under the row's own line floor, `okBelow` is false, and
every row falls to `dAbove = 262`. And **`laidTw(262) = 270`, which is exactly what `laidTw(260) = 270`
already was.** The declaration moved by two twips inside one bucket; the laid height did not move at
all. A construct that changes the DECLARATION cannot fix a row whose content fills it — the next one
has to lower the row's content line, not the declaration.

## Reverted, and the store restored

`git checkout -- app/`, engine rebuilt, corpus reconverted at HEAD `f4e0d0b33f6d2398`, and the 16
re-measured at HEAD through release `dither23dec-head` (16 of 16 scored). Store now:

    google      244 of 244 current, 0 refused, 28 clean
    libreoffice 244 of 244 current, 0 refused, 70 clean

## What the next run should not repeat

* Do not lower the declaration on a content-filled grid — the floor absorbs it and the laid height
  does not move (this file).
* Do not expect `ROW_RUNG_MAX_ROWS` to be the only reason the rung is absent on a 260-twip row: the
  bucket arithmetic refuses it independently (measured above).
* The population is worth naming: **59 documents** carry a uniform `w:trHeight` grid that Google lays
  off the declaration, and all 59 fail `18_displacement`. That is the whole class in one list, and it
  is the cheapest place to aim the next construct.
