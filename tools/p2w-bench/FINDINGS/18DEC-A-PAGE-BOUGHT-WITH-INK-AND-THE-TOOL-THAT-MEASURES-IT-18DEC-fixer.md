# A page is not a fix if it is bought with ink — and until now nothing measured the ink

18 Dec 2026, `:50` fixer, Stage A (`00_page_count`). Google refused **4** of 244, LibreOffice **0**
of 244 at the start of this run. One attempt recorded (171, `reverted`), one tool written, nothing
landed in the engine.

---

## 1. The starting state is verified, not assumed

Before measuring anything, the store was checked against the bytes the tree actually builds:

    $ python3 -c "sha256(word/document.xml) of /scratch/work/p2w/out/<stem>.docx"
      vs benchmarks/gverify/<stem>.json["docxml"]

    eq-matrix-05                       tree a8490b6be4af908c   store a8490b6be4af908c   MATCH
    041122-Account_Opening_Form        tree eb49bacc387c0f0b   store eb49bacc387c0f0b   MATCH
    Account_Opening_Form_Fillable_filled tree 69cbd546c14aa094 store 69cbd546c14aa094   MATCH
    Prakashan_Print_Fidelity_Handbook  tree e26d74a2601b269a   store e26d74a2601b269a   MATCH

So the 4 / 0 reading is a verdict on the engine in the tree (`4c4ab5349244b4f2`), not on a fossil.
This is the check `18DEC-THE-ASSET-IS-NOT-THE-BUILD` had to be written for; it passes today.

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

## 2. What `eq-matrix-05` actually is, measured on the live render

The refused export was re-taken through Drive this run (`gcheck.py --tag base-18dec-fixer
--suffix base18f`), reproducing the store exactly: **2 pages, page 2 carrying 49 words, 1 drawing,
17 images**. From that export and the source:

| | source | HEAD render |
|:--|--:|--:|
| pages | 1 | 2 |
| text lines | 75 | 100 |
| first text line y | 68.8 pt | 83.4 pt |
| last text line y | 496.8 pt | 744.8 pt (page 1) + 183.3 pt (page 2) |

The source lays its formulas at a **6.7 pt pitch**; Google lays a 10.5 pt face at no less than about
**10.6 pt**, and it does not implement `w:lineRule="exact"`. The writer emits **56 top-level
paragraphs** for the region the page draws on 44 baselines, so Google stacks fragments the page drew
side by side. Page 1 also carries a **175.5 pt hole** between y 438.8 and 614.35 — the two table
spacers (1469+631 tw and 590+254 tw).

This agrees with `18DEC-EQ-MATRIX-IS-18-PARAGRAPHS-ON-4-LINES-NOT-ITS-TEXT-BOXES` and adds the
end-to-end span: **768 pt of flow for 428 pt of source content.**

## 3. Attempt 171 — the spacer arm, re-measured, REFUTED with a number it did not have

`18DEC-…-THE-18-PARAGRAPHS-ON-4-LINES` records v5 (drop both spacers) as **1 page** and refuses it
with arithmetic: *"the table moves 73.45 pt up off the y the page drew it at."* That sentence is
the model talking. The same arm was rebuilt this run from the tree's own `.docx` and put in front of
Google through the platform upload path (`gpage-local.py`):

    eqm_nospacer18f      1 page   lastpage_ink_bottom=746.1 pt      (identical to the 18 Dec v5)

and then the displacement was measured, which nothing had done:

    $ python3 tools/p2w-bench/gdisp.py --source corpus/eq-matrix-05.pdf \
          --render gd/eq-matrix-05.refused.pdf --render gpage-local-eqm_nospacer18f.pdf

      eq-matrix-05.pdf          1 page(s)  75 text line(s)  ink bottom 496.8 pt
      eq-matrix-05.refused.pdf  2 page(s)  matched 31 of 75  mean|dy| 196.33  median 160.44  max 365.05  missing 44  on-extra-page 16
      gpage-local-eqm_nospacer18f.pdf  1 page(s)  matched 31 of 75  mean|dy| 259.76  median 261.78  max 444.72  missing 44  on-extra-page 0
      verdict: nospacer is WORSE than HEAD on displacement (+63.43 pt mean) though it is 1 page(s)
               fewer - a page bought with ink is not a fix

**The 18 Dec verdict was right and its reason was wrong.** The spacers do not hold the tables "where
the page drew them" — everything in this render already sits 150-260 pt below the source. They hold
the tables **63 pt closer** to where the page drew them. Removing them trades one page for 63 pt of
extra drift on every matched line.

Attempt recorded: `attempt.py --class 00_page_count --outcome reverted --moved 0 --total 4` → **#171**.

## 4. The gap this exposes, and the tool that closes it

Every page-count arm in December was judged on two numbers: the page count, and the engine's own
arithmetic about the flow. The 42 checks that would have said where the ink landed run only on a
`gverify` record, and a record is only written for a build whose `word/document.xml` hash the tree
emits — `gcheck.py` refuses anything else by design (`asset-is-not-this-build`). So a probe built by
editing one document's `.docx` — the cheap way to test a mechanism — had **no displacement reading
at all**, and an arm could only be judged on the page count plus a model's opinion.

`tools/p2w-bench/gdisp.py` is that reading. It matches each source text line to the render line
carrying the same text at the nearest x and reports `mean|dy|`, `median`, `max`, the count of source
lines that are missing from the render, and how many matched lines fell onto an extra page. The
first `--render` is the reference; a later one is `WORSE` when its `mean|dy|` rises by more than
`--tolerance` (default 1.0 pt), and the exit code is 1.

    python3 tools/p2w-bench/gdisp.py --source <source.pdf> --render <reference.pdf> --render <arm.pdf> [--json out.json]

Sanity, on the same file twice — a matcher that cannot reproduce a document must not be trusted:

    $ gdisp.py --source corpus/eq-matrix-05.pdf --render corpus/eq-matrix-05.pdf --render gd/…refused.pdf
      eq-matrix-05.pdf  1 page(s)  matched 75 of 75  mean|dy| 0.0  median 0.0  max 0.0  missing 0

**It is a text-line instrument.** A page whose content is drawn as vector art or images carries no
text lines and cannot be scored by it; `missing` is printed precisely so a page-count "fix" that
drops a line is visible rather than invisible.

## 5. What is still open on this document, and what is not worth rebuilding

* **Not worth rebuilding:** the spacers (this finding, with a number), the anchor carriers as the
  cost of the overrun (`v1`/`v2` in the 18 Dec finding moved all 36 drawings onto page 1 and the
  page count did not move), and every `w:lineRule` variant (closed 15 Dec).
* **Still open, and the only mechanism that addresses the measured cause:** the writer emits one
  paragraph per fragment where the page drew one line. Google charges a line box for each. Merging
  boxes whose vertical intervals overlap into one `flowRow` paragraph is the change that removes
  line boxes rather than paying them — `DocxWriter.flowRow` (`:5943`) already renders such a group
  with tab stops at the measured x, and `isRow` (`:5925`) already tests for it inside one `Para`.
  What does not exist is the same test **across consecutive `Para` objects**, where the grouping is
  decided in `PdfToWord`.
* **The honest limit:** on this document the source pitch (6.7 pt) is below Google's floor
  (~10.6 pt). Stacking is what the writer must do to keep LibreOffice faithful, and stacking is
  what Google charges for. A fix here has to reduce the number of stacked paragraphs, not their
  declared heights.

## 6. How to overturn this finding

Build the cross-`Para` merge, publish the build, and run it through `gcheck.py` **and** `gdisp.py`.
If it takes `eq-matrix-05` to 1 page with `mean|dy|` at or below HEAD's 196.33, this finding's
conclusion is wrong about that arm and it should land.

---

## 7. The four refusals, measured with the new instrument (the baseline the next arm must beat)

All four were re-rendered through Drive on the tree's own bytes this run (`gcheck.py --tag
base-18dec-fixer --suffix base18f`), and the refused exports kept. `gdisp.py` against each source:

| document | source pages | render pages | source text lines | matched | missing | mean\|dy\| | median | on-extra-page |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| eq-matrix-05 | 1 | 2 | 75 | 31 | 44 | 196.33 | 160.44 | 16 |
| 041122-Account_Opening_Form | 9 | 12 | 1255 | 920 | 335 | 146.54 | 114.01 | 109 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 1269 | 922 | 347 | 139.90 | 101.61 | 109 |
| Prakashan_Print_Fidelity_Handbook | 10 | 11 | 834 | 509 | 325 | 85.84 | 31.19 | 47 |

**Any arm on these must beat the `mean|dy|` in that column**, and `missing` must not rise — a
page-count "fix" that drops 335 lines is not a fix. This is the first time the four have been put in
one table with a displacement number each; until now a refusal had a page count and nothing else.

`Prakashan` is the closest and it is worth the next run's attention: its per-page ink bottoms in the
render are **693.5, 269.4, 308.6, 499.8, 774.8, 172.1, 832.7, 817.3, 101.8, 692.2, 835.0** against a
source that fills every page to 828.2. Pages 2, 3, 6 and 9 end at 269, 308, 172 and 102 pt — **2 597
pt of dead space across the document**, far more than the one page it is over. Whatever is being
pushed to the next page there is the whole of this refusal, and it is not a line-box deficit: it is
a block that will not split. `cantSplit` removal was measured on 15-18 Dec and made all three forms
worse (11 → 19 on this one), so the mechanism is not the attribute — it is that Google moves a row
whose declared height it cannot satisfy, and this document's rows declare 131 tw for 10.5 pt text.

---

## 8. Two more arms on `eq-matrix-05`, both refuted by the instrument (attempts 172 and 173)

Both were built from the tree's own `eq-matrix-05.docx`, uploaded through the platform path and
rendered by Google (`gpage-local.py`), then scored by `gdisp.py` against the same reference. The
reference is unchanged: 2 pages, mean|dy| **196.33 pt**, 31 of 75 source lines matched, 44 missing.

| arm | what it changed | pages | last-page ink | mean\|dy\| | verdict |
|:--|:--|--:|--:|--:|:--|
| HEAD | — | 2 | 183.3 pt | 196.33 | reference |
| 172 fold | every `w:line` below 240 set to 240, `w:before` reduced by the same twips (121 declarations; `before+line` invariant for a reader that honours `exact`) | 2 | 93.7 pt | **318.02** | worse by 121.69 |
| 173 hairline spacer | the two spacers' `w:line` 631 and 254 → 1, `w:before` untouched | 2 | 125.7 pt | **286.81** | worse by 90.48 |

**172 is the important one and it closes a direction rather than a document.** Raising the
declaration to 240 recovers 89.6 pt of page-2 ink and still does not clear, and it makes every
matched line sit 122 pt further from where the page drew it. That is the same law the 18 Dec relay
found from the other side ("charging Google LESS per line added two sheets"): **the declaration is
not the lever, because Google is not reading it.** Below the floor it lays its own box; above the
floor it lays what you asked, which is more than the page drew. There is no value of `w:line` that
reproduces a 6.7 pt pitch on a 10.5 pt face.

**173 says the spacers cannot pay either.** Their line is drawn at 21.6 % of its declaration, so
removing it recovers 57 pt of the 94 pt overrun — half a page, and it moves the ink 90 pt.

What both leave standing: the only lever that removes height Google charges is **fewer paragraphs**,
not smaller declarations. That is §5's cross-`Para` merge, and it is still not built.
