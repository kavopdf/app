# 25 DEC — the `margin` border-inset subtraction extended to `w:sz` 1-7 with a NO-REWRAP GUARD: 79 documents moved, Google 0 gained / 0 lost, LibreOffice +1. REVERTED.

25 Dec 2026, fixer (23:0x IST slot). Stage B, frozen row `defect-group-big:margin`, **attempt 4 of 10**.

## What was attempted, and what attempt 3 left open

Attempt 3 (16:23 slot) landed the border-inset subtraction SCOPED TO `w:sz >= 8`
(`leftBorderTw = lbSz >= 8 ? lbSz * 5 / 2 : 0`, `indTw = max(0, insetTw - leftBorderTw)`).
Attempt 2 had applied it unconditionally and lost `23_line_pitch` on `table-with-merged-cells`
(`w:sz=4`, a 10-twip shift that re-wrapped one cell). Its finding named the next lever:
**the same subtraction for `w:sz` 1-7, guarded so the text is not re-wrapped.**

## The change (one file, `DocxWriter.table()`)

After the landed `lbSz >= 8` line:

```
int borderSubTw = leftBorderTw;
if (borderSubTw == 0 && lbSz > 0) {
    int candTw = Math.max(0, insetTw - lbSz * 5 / 2);
    if (wrapLinesOf(cell, cellSz, spanTw - candTw)
            == wrapLinesOf(cell, cellSz, spanTw - insetTw)) {
        borderSubTw = insetTw - candTw;
    }
}
indTw = Math.max(0, insetTw - borderSubTw);
```

and `pIndA[q]` (the multi-paragraph path) subtracts `borderSubTw` instead of `leftBorderTw`.

The guard is the same 0.5-em arithmetic `clampWrapInset` asks: if the reduced measure yields the
same line count, the subtraction cannot re-wrap anything; if it would add a line, the cell is left
exactly alone.

## Measured — the changed set

Engine built (7 s, `2594a7176c06eea0`), corpus reconverted 244/244 in 1.7 min (4 workers).
`word/document.xml` sha256 vs the HEAD manifest (`benchmarks/DOCX-HASHES.json`, 18:29):
**79 of 244 moved**, 165 byte-identical.

## Measured — Google (primary), all 79 changed documents, `gcheck.py`

Release `p2w-margininset-sz4-25dec`, suffix `msz4a`, jobs 6; **79 of 79 measured, 0 refused**.

All 79 HEAD store rows carried a `docxml` equal to HEAD's own manifest hash, so this is a clean
A/B against HEAD's bytes:

    GOOGLE     checks gained 0, checks lost 0, documents became clean 0
               clean 28 -> 28   refused 0/244 -> 0/244
               every one of the 79 failed lists identical to HEAD

## Measured — LibreOffice (secondary), the same 79 documents

    LibreOffice  gained 1: 76_devanagari_table gains 47_margins
                 lost 0; 78 unchanged

## Why it is reverted

Google (primary) is FLAT: 79 documents changed bytes and not one check moved. OWNERSHIP 4t:
"Google flat or worse: revert the arm, whatever LibreOffice did." A LibreOffice gain on one
document is not a reason to keep a change that moves nothing the user's phone shows.

Reverted; engine back at `108b18688a15b3fc`, corpus reconverted 244/244, the store restored to
HEAD (the verdicts are identical, so the HEAD rows still describe HEAD's bytes),
`regress.py --check`: **PASS - nothing got worse in both formats, and the table matches this engine.**

## What this proves about the row

`defect-group-big:margin` is now **4/10**. The `w:sz` 1-7 lever is spent: it moves 79 documents and
clears nothing in Google. Combined with attempt 3's `sz >= 8` landing (the only lever that ever
gained a check here), the border-inset family is exhausted for this row.

## Artifacts

    release   p2w-margininset-sz4-25dec  (79 .docx)
    Google    gcheck --tag p2w-margininset-sz4-25dec --suffix msz4a
    ledger    ATTEMPTS.json defect-group-big:margin attempt 4/10, outcome reverted
