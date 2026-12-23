# eq-inline-01: 11 of its 19 lost words are dropped in the MODEL, before either writer

**23 Dec 2026 · fixer slot 09:59 IST · engine `64b0ff96fafdab9b` · frozen row `txt:eq-inline-01` ·
diagnosis by sub-agent, numbers re-checked against the corpus by this run**

`eq-inline-01` fails `t01_word_accuracy` at **92.3** (248 source tokens, 19 lost, 100 needed). The
document is one column of prose with inline equations, and the .txt fragments single lines into
several indented ones. Neither of the two obvious suspects is the cause.

## What it is not

| suspect | killed by |
|:--|:--|
| `PdfToWord.Table` + `TxtWriter.forwardRow` | `pageOrderByColumn` returns `natural` at `TxtWriter.java:788` the moment any block is a Table, **before** the gutter maths; the model dump for this page has `blocks=33`, **0 Table**, 28 `Para`, 5 `DocxWriter$Shape` |
| `pageOrderByColumn` reordering | `[G547] se=1 rp=9` prints at `:862`, then **no** `[G549]`/`[RL]`/`[NUM]`: `rp=9 >= 4` and the modal right edge accounts for `bestCount < 0.8*rightParas`, so `return natural` at `:879` |
| `hoistLastPara` | `:744` needs the last block to be a `Para`; it is a `Shape` |
| `mergeBareDelims` | it welds only a line that is exactly one of `/:-.,`; no line here is |
| the two `U+001B` characters (`TxtWriter.java:239` turns them into a space) | `glyph_truth`'s own source text reads `sti\x1bness` too, and `verify_txt._CTL` strips it on **both** sides, so it costs characters and not one t01 word |

## What it is

**`PdfToWord.toParagraphs` orphans row mates whose owner never started a paragraph.** Measured with
the model instrumented:

    [MATE] owner y=179.43799 x=71.99997 |time t is s = ut +|  mate … |= u2|
    [MATE] owner y=179.43799 x=71.99997 |time t is s = ut +|  mate … |+ 2as, which is|
    [MATE] owner y=278.66602 x=71.99997 |is U|                   mate … |m/k, so a sti\x1ber|
    [ADDMATES] groupSize=1 owner x=71.99997 |depends only on the radius…is V| mates=1

Both owners were joined as *continuations* (`sameParagraph`, y=179.44 and y=278.67), so they never
started a group; `addRowMates` is called only for a group's first line (`:5866`, guard
`if (group.size() != 1 || line.rowMates == null) return;`), so it never ran for them, and the loop's
`if (line.mate) continue;` at **`:5796`** silently skipped the mates. They are present in `lines`
immediately before `toParagraphs` and absent from `page.blocks`.

Accounting of the 19 lost tokens:

* **11 tokens / all 27 missing characters** — dropped by the model at `:5796` (`= u2 + 2as, which is`
  and `m/k, so a sti er`).
* **8 tokens** — regrouped by the fragmentation, every character still present (`3πr3` → `πr3` + `3`,
  `Us` → `U` + `s`, `2kx2.` → `= 1` / `kx2.` / `2`).
* **0** from the `U+001B` substitution.

The fragmentation itself is upstream of both writers: `toLines` cuts one drawn baseline at
`outlier = Math.max(6f, median * 0.85f)` (`:4444`), so **every inline-equation gap (6.1–13.0 pt here)
cuts the line** — 19 cuts on this page. The .docx has the identical damage: 0 `<w:tbl>`, 32 `w:p`,
the fragments as separate paragraphs with their own `w:ind`, and the same 27 characters missing. It
is not a .txt-only fault, and a .txt-only weld would make the two products disagree.

## The narrowest change, for the next run to take

Record the mates `addRowMates` actually attaches (an identity set) and make `:5796` skip a line only
when it is in that set. It can only ever **add back** lines that are dropped today, so no paragraph
that exists now can move, merge or be restyled; it touches no tuned constant; and on this document it
recovers 11 tokens and all 27 characters (t01 92.3 → about 96.8). It does not fix the fragmentation —
that is the `:4444` arm, and it should be taken model-side, not in the writer.

Not attempted this run: it is a `PdfToWord.java` change, which moves the **docx** engine stamp, and
the docx table then has to be re-measured in Google across 244 documents before it can be committed.
That measurement is the whole cost of this arm and it was not affordable in this slot. Recorded here
with its numbers so the next run starts from a measurement rather than from a search.
