# 18_displacement — the `lineRule="exact"` hairline is charged as a full line box by Google, measured on 413 / 414 / 415

**23 Dec 2026, fixer run.** Every number below was read from a committed artifact or from the
corpus this run, and the command that produced it is named. Nothing here is carried from an
earlier note.

## Why these three documents, out of the 44

`benchmarks/gverify/*.json`, filtered to `failed == ["18_displacement"]`, gives **44** documents
(measured this run; `18disp_rank1.py` prints the same 44). Three of them are the smallest in the
class and share an *identical* displacement signature:

| document | med_dy | worst_dy | runs matched | n_out | budget | every_run_out |
|---|---:|---:|---:|---:|---:|---|
| `413_tagged_pdf_actualtext`   | 15.8 | 21.82 | 2 | 2 | 2 | **true** |
| `414_transparency_softmask`   | 15.8 | 21.82 | 2 | 2 | 2 | **true** |
| `415_inline_images`           | 15.8 | 21.82 | 2 | 2 | 2 | **true** |

Source: `benchmarks/gverify/{413_tagged_pdf_actualtext,414_transparency_softmask,415_inline_images}.json`,
`engine = 64b0ff96fafdab9b` — the engine in the tree this run. Two runs matched, both out, so the
page fails the `every_run_out` clause whatever the budget is.

`415_inline_images` was taken as the representative because its source PDF is in the corpus and its
text is unambiguous.

## The source, measured

`/scratch/work/p2w/corpus/415_inline_images.pdf`, PyMuPDF, page 1 (595 × 842):

| object | y extent |
|---|---|
| inline image (the checkerboard) | **102.0 → 222.0** (120.0 pt tall) |
| text line 1 "The checkerboard above is an inline image …" | bbox top **250.18** |
| text line 2 "It has no object number and lives inside …" | bbox top **270.17** |

So the source's own line pitch is **19.99 pt** and its first text line sits **28.18 pt below** the
image's bottom edge.

## The .docx this tree emits, measured

`/scratch/work/p2w/out/415_inline_images.docx`, `word/document.xml`:

```
<w:pgSz  w:w="11900" w:h="16840"/>                    page 595 × 842 pt
<w:pgMar w:top="5230" w:right="0" w:bottom="0" .../>   top margin 261.5 pt
paragraph 1 (line 1): <w:spacing w:before="0"   w:line="13" w:lineRule="exact"/>
paragraph 2 (line 2): <w:spacing w:before="387" w:line="13" w:lineRule="exact"/>
image: <wp:anchor behindDoc="1">, <wp:extent cx="1524000" cy="1524000"/> = 120 pt tall  ✓ correct size
```

`w:line="13"` twips is the **hairline** — `DocxWriter.hairlinePt(size)` = 0.6485 pt at 11 pt
(`DocxWriter.java:6679-6690`). The writer's contract is `before + hairline = pitch`:

    0.65 pt (hairline) + 19.35 pt (before 387 tw) = 20.00 pt   = the source's 19.99 pt  ✓

That is correct **for a reader that honours `lineRule="exact"`**. Word does. LibreOffice does.

## What Google actually lays

From the committed verdict (`benchmarks/gverify/415_inline_images.json`, engine in the tree):

    dy(line 1) = 9.82     dy(line 2) = 21.82     →  render gap = 31.99 pt

The render gap is **31.99 pt where the declaration says 20.00 pt** — 12.0 pt of uncharged line box,
once. Solving for the box Google laid:

    31.99 − 19.35 (before) = 12.64 pt = 1.149 em at 11 pt

against the **0.6485 pt** the writer charged. Google lays a full line box; the writer paid a
hairline. This is the same mechanism the tree already documents for `w:line` in general
(`DocxWriter.java:256-290`: *"Word (and LibreOffice) advance by `w:before + w:line/20`. Google
advances by `w:before + max((w:line/240) * lineHeight(face, size), 0.069 * size)`"*) and it is the
reason `FINDINGS/20DEC-362-RESIDUAL-7.67-…-agent.md` §2 R1 records that **0 of 308**
`lineRule="exact"` paragraphs survive import as `exact`.

So the error is **not** the 0.17 pt/line face mismatch of the `w:line="240"` case: on an
`exact`-rule hairline flow line it is **≈ 11.8 pt on the first line and ≈ 12.0 pt on every line
after it** — roughly **70× larger per line**.

## The second, independent defect on the same page

Line 1's dy is **9.82 pt even before the pitch error is applied** (the pitch error accounts for
line 2's extra 12.0 pt, not line 1's 9.82). It is the top margin:

    w:pgMar w:top = 5230 tw = 261.5 pt   vs   the source's first text top = 250.18 pt
    261.5 − 250.18 = 11.32 pt

`before = 0` on paragraph 1, so the first line is laid at the margin and nowhere else. Both
renderers fail this document partly for this reason — the LO record
(`benchmarks/gverify-lo/415_inline_images.json`) also fails `18_displacement`, and a constant
11.3 pt offset puts **2 of 2** runs out on either renderer.

## What this proves, and what it does not

**Proved.** Three of the 44 solo `18_displacement` documents are 2-line pages whose only fault is
(a) a top margin 11.32 pt below the source's first text top and (b) a hairline `w:line` on an
`exact`-rule paragraph that Google charges as a full 1.149 em box. Both quantities are measured,
not inferred.

**Not proved, and not claimed.** That a change to either quantity improves any document, because
neither leg was rendered this run:

* **Google was not re-measured.** No Drive round trip was spent in this slot. The
  `benchmarks/gverify` record above is today's (`at = 2026-12-23T01:29:26`, engine
  `64b0ff96fafdab9b` = the engine in the tree), so it is a valid *before*, but there is no *after*.
* **LibreOffice was not re-rendered** either; its verdict is the committed one.

Landing an engine change on the primary renderer with no Google measurement of it is exactly the
failure mode this pipeline has already paid for, so **no engine change was landed this run.**

## The one measurement that decides it, and its cost

Both candidate changes are `w:line`/`w:before` declarations, which is why they cannot be judged
from the XML alone — the whole question is what the reader does with them.

1. **Cheapest, and it settles (b) for every document in the class.** On `415_inline_images` only,
   change the two flow paragraphs' `w:line` from `13` to `240` with `w:lineRule="auto"` and set
   `w:before = pitch − 1.149·size` (line 1: 28.18 − 12.64 = 15.54 pt = 311 tw; line 2:
   19.99 − 12.64 = 7.35 pt = 147 tw). One `.docx`, no engine build, no corpus conversion, then one
   Google round trip and one `soffice` render. **Falsifier:** if Google's render gap stays 31.99 pt,
   the box is not driven by `w:line` on this construct and the class needs a different carrier —
   which would be the fourth carrier refuted for `18_displacement` and should be written down as
   such rather than tried again.
2. **Only if (1) confirms.** The same substitution in `DocxWriter` on the flow-line arm, then the
   full-corpus `.docx` re-measure (`gverify.py --plan 0 --restamp`) — because it moves every flow
   line on every page and cannot be judged on one document.

`415`, `413` and `414` are the right probes precisely because they are 2-line pages: a change that
moves a line box shows up as a changed `dy` with nothing else in the way.
