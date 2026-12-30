# 18_displacement attempt 75 — arm 15 on `303_discharge_summary`: the ruled-row charge is real and is 3 of the 15 pt

**30 Dec 2026, fixer slot 18:19 IST, Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244,
GATE-SNAPSHOT CLEAR, Google clean 40 of 244, LibreOffice clean 76 of 244, txt 243 of 244).

## Why this document

`HYPOTHESES.md` §18 names `303_discharge_summary` as the proof case for the ruled-row charge:

> `303_discharge_summary` fails 18_displacement and nothing else; its last table row's four cells
> read dy = +2.80 exactly, and 2.80 = 4 rows x 0.70.

It is one of the 50 documents that fail `18_displacement` and nothing else (classpick --leverage:
`18_displacement` alone -> clean 50, every other check 0). Attempt 44 measured arm 15 (the
horizontal rule moved off `w:tblBorders/insideH` onto a per-cell `w:pBdr/w:bottom`) on five other
solo-18 documents and found it **inert on all five**. It had never been measured on the document
the hypothesis is stated on.

## What was run

A byte edit on the HEAD build (`/scratch/work/p2w/out/303_discharge_summary.docx`, engine
`617f6a1e08ffe11c`), script `/scratch/work/a15/arm15.py`:

* `w:tblBorders/w:insideH w:val="single"` -> `w:val="none"` (1 occurrence)
* every `w:tc` of every `w:tr` but the last gets
  `<w:pBdr><w:bottom w:val="single" w:sz="3" w:space="0" w:color="000000"/></w:pBdr>` inside its
  last `w:p`'s `w:pPr`, inserted at the schema position (before `shd`/`tabs`/`spacing`/...).
  4 rows, 32 `w:pBdr` written.

Release `p2w-att75-arm15probe-30dec`, suffix `att75arm15probe`, one live Google render:

    python3 tools/p2w-bench/gcheck.py --tag p2w-att75-arm15probe-30dec \
        --suffix att75arm15probe --stems "303_discharge_summary" --jobs 1 --allow-foreign

## The measurement

| | HEAD (store) | arm 15 probe |
|---|---:|---:|
| Google | 46/47 fail `18_displacement` | 46/47 fail `18_displacement` |
| LibreOffice | 47/47 | 47/47 |
| `n_out` / budget | 37 / 3 | **37 / 3** |
| `med_dy` | 15.0 pt | **12.0 pt** |
| `worst_dy` | 15.6 pt | **15.0 pt** |
| `runs_matched` | 45 | 45 |

`med_dy` fell by **exactly 3.0 pt = 4 rows x 0.75**. The ruled-row charge is real, it is 0.75 pt per
ruled row, and on this document it is **3 pt of the 15 pt** the document carries.

## What the residual is, and it is not in the table

The probe's `out_runs` start at the table header:

    +14.96  Medicine / Dose / Frequency / Duration   (the table's own header row)
    +14.21  Formoterol + Budesonide inhaler / 6 mcg/200 mcg / 2 puffs twice daily / 30 days

The header row is 14.96 pt out — 3 pt more than the rows below it, which is the staircase — so the
**12 pt is already there at the top of the table**. In the `.docx` the last paragraph before the
table is the engine's spacer:

    <w:spacing w:before="158" w:after="0" w:line="69" w:lineRule="exact"/>   (empty paragraph)

7.9 pt of `w:before` + 3.45 pt of exact line = **11.35 pt**, and the document carries 12.0 pt.
The `w:pgMar w:top` is 144 tw (7.2 pt) and `w:left/right/bottom` are 0 — this document's top
margin is already shaved to nothing, so the 12 pt is not margin.

`HYPOTHESES.md` §18's `next:` line (and attempt reason 19, "table-top deficit") addresses the
opposite sign: a table whose top is ABOVE the flow's cursor. Here the spacer is +158 tw, a positive
gap, so that arm cannot fire on this document.

## Verdict

* **arm 15 is refuted on the document it was hypothesised on**, not just on the five attempt 44
  measured: it removes 3.0 pt of a 15.0 pt displacement and moves `n_out` by zero.
* The ruled-row charge is **not** the dominant term of `18_displacement` on 303. The dominant term
  is the spacer above the table (+11.35 pt), which is emitted by the engine's flow cursor and is
  therefore a table-top/flow-cursor question, not a borders question.
* Nothing was landed. No engine file was changed, the build in the tree is unchanged
  (`617f6a1e08ffe11c`), and `benchmarks/gverify/303_discharge_summary.json` was restored to HEAD
  after the probe so the store still describes the bytes this tree emits.
* Recorded as attempt 75 in `ATTEMPTS.json` (`18_displacement`).

## Next, if a run takes this again

Measure the spacer: is 11.35 pt what the source PDF actually has between the end of
"MEDICATION ON DISCHARGE" and the table's top rule? If the source gap is smaller, the spacer is
over-charged and the arm is a **spacer dose** question — which attempt reasons 23-27 measured on
`362_price_list_dense` (dose 0.70 -> 1.00 moved med_dy 7.7 -> 4.4, no document clean) but never on
a document whose entire displacement is the spacer.

## The source gap, measured (the next run's starting number)

`fitz` on `303_discharge_summary.pdf` page 1:

    MEDICATION ON DISCHARGE   bbox y 256.06 .. 263.06
    Medicine / Dose / Frequency / Duration   bbox y 277.80 .. 285.80

The source gap from the heading's bottom to the table header's text top is **14.74 pt**. The engine's
own numbers add up to the same 14.74: spacer `w:before` 158 tw (7.9 pt) + `w:line` 69 exact
(3.45 pt) = 11.35 pt, plus the first row's cell paragraph `w:before` 67 tw (3.35 pt) = 14.70 pt.
The spacer paragraph already carries `<w:rPr><w:sz w:val="2"/></w:rPr>` (a 1 pt paragraph mark) and
`w:trHeight w:val="290" w:hRule="atLeast"` on the first row.

So the engine's arithmetic matches the source and Google still lays **+14.96 pt** at the table
header (runs above the table are inside the 2.8 pt tolerance for 8 pt text, so the whole of it is
charged between the heading and the table header). That is the next question: what does Google lay
for `w:before=158` + `w:line=69 w:lineRule="exact"` on an empty paragraph, and does it lay the
`w:trHeight atLeast 290` row taller than 14.5 pt. One byte edit on the spacer's `w:before`/`w:line`
answers it.
