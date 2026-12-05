# Word placement: both named blockers are fixed, and it moves no check

Attempt 1 of the reopened `TXT_WORD_PLACEMENT` row, 06 Dec. The two blockers the 05 Dec finding named
are both real, both fixed, both measured. The fix is then measured against the corpus and it changes
**zero** charged checks, so it was **not landed**.

## What was built

`PdfToWord.convert` now reads the document twice. Pass 1 reads it with no grid and exists only to
compute the cell; `docCharWidth(Result)` is a byte-for-byte port of `TxtWriter.documentCharWidth` -
weighted median of `lineSize`, each line weighted by its trimmed length, table cells weighted by their
own. `TXT_CHARW` is set to that number and pass 2 re-reads the same document, with `textOf` padding
each WORD START to `round((g.x - firstX) / TXT_CHARW)`. `cellOf` calls `textOf(glyphs, false)` so a
table cell's own text is not moved off the column the table put it at. Compiles clean.

**Blocker 1 is solved.** `406_passport_mrz_page` now measures `charW = 3.6`, the document's cell, not
6.0. `txt-position.py` reports `charW: 3.6` on both sides.

**Blocker 2 is solved.** The trigger is `endsWithSpace(sb)` - the space glyph - not `gap > gs*0.18`.
Measured effect on the line the arithmetic was done for: `REPUBLIC        OF   INDIA`, with OF at
column 27, which is the expected value in the finding.

## What it measures

| | before | after |
|---|---:|---:|
| .txt files changed | - | **214 of 244** |
| non-space content identical | - | **244 of 244** |
| structure fails (txt-structure.py) | **33** | **33** |
| `t15_page_width` | **22** | **22** |
| `t16` / `t17` / `t18` | 7 / 5 / 2 | 7 / 5 / 2 |
| documents that became clean | - | **0** |

`txt-position.py`, displaced > 3 columns, before -> after:

    ​406_passport_mrz_page            17 -> 15    (max 11 -> 11)
    ​18_centred_heading_left_body     168 -> 164
    ​table-of-contents-dot-leaders     46 -> 44
    ​electricity-bill                  70 -> 65
    ​364_event_ticket                  37 -> 40   WORSE on the count, better on p90 (20 -> 16) and max (41 -> 32)

## Why it does not move a check, and what that proves

The placement only ever pads FORWARD. Where the page's advance is narrower than the cell - 4.33 pt
against a 6.0 pt cell on `18_centred_heading_left_body_txtpos` - the text already runs AHEAD of the
grid, `target < sb.length()` on every word, and nothing moves. That is the majority of the 22
`t15` documents: their line is long because 135 page characters cannot be squeezed into 90 cells
without deleting characters, and the .txt is required to carry all 135.

So `t15` is not measuring a displacement the writer can remove by placing words. It is measuring the
mismatch between the page's own advance and the writer's cell, and on these documents the .txt line
is legitimately wider in columns than the page is in its own advance - which is the same trap
`txt-position.py` recorded on 05 Dec: *a ruler that is not the writer's ruler measures the probe, not
the document.* `t15` divides page width by the PDF's median WORD advance; the .txt is laid out at
`0.6 x dominant size`. Those are two different rulers on the same document.

## Not landed, and why

The charter's test is "if this works, which documents become CLEAN?" - **none**. It also doubles
conversion time (1.8 min -> 3.5 min for the corpus, 6 workers) because of the second read. A change
that costs every future run time and moves no document is a net loss, so the tree is back at HEAD and
the engine rebuilt.

**What attempt 2 must attack instead:** the `t15` failure is a RULER disagreement, not a placement
one. Either the writer's cell must be `min(0.6 x dominant, page median advance)` - which compresses
the .txt and is the only way a 135-character page line fits in a narrower column count - or `t15`
must be given the writer's ruler. Attempt 1 proved the placement mechanism works and is safe
(244 of 244 documents non-space-identical), so it is available if a check ever charges displacement.
