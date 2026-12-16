# 16 DEC (fixer, 15:57 IST) — THE EMPTY-CELL PARAGRAPH MARK IS INERT IN GOOGLE (74 PARAGRAPHS, 8 DRIVE ROUND TRIPS, ZERO PAGE MOVED), AND THE SURPLUS SHEET IS THE FLOW RUNNING 1.75x THE SOURCE

**Stage:** A, `[page-count]` — the only legal row. **Engine in the tree:** `19282927258e6ed6`.
Read from the tools at the claim, copied, not remembered:

```
gverify.py --report : 241 verified | 13 pass every check offered | 219 fail at least one | 9 refused (page count)
                      current against the engine in the tree (19282927258e6ed6): google 241 of 241, libreoffice 241 of 244
                      refused (page count), both gates: google 9 of 241, libreoffice 0 of 244
pending.py          : PENDING (158)
classpick.py        : suggest 00_page_count - STAGE A
```

All nine refusals were checked against `_record_current()` in `gverify.py`: **9 of 9 are current** —
`word/document.xml` of the tree's build is byte-identical to the bytes that were refused, so no
re-measurement was owed before working on them.

    refused doc                                   source  Google  surplus sheet
    041122-Account_Opening_Form                       9      12   3 sheets
    Account_Opening_Form_Fillable_filled              9      12   3 sheets
    Prakashan_Print_Fidelity_Handbook                10      12   2 sheets
    300_prescription_rx                               1       2   23 words + 1 image
    330_cad_drawing_sheet                             1       2   14 words + 11 drawings
    eq-matrix-05                                      1       2   49 words + 17 images
    itr-computation-with-slab-table                   1       2   24 words + 7 drawings
    price-list-right-aligned-amounts                  1       2   24 words + 1 drawing
    script-devanagari-heavy-08                        1       2   13 words + 1 drawing

---

## 1. The census that produced the arm

`word/document.xml` was walked with `lxml` and every `<w:p>` with **no `<w:r>`** was counted, split by
whether it sits inside a `<w:tc>`:

| document | empty paragraphs | inside a cell, `w:line <= 2` |
|---|---:|---:|
| eq-matrix-05 | 40 | **38** |
| itr-computation-with-slab-table | 30 | **25** |
| 330_cad_drawing_sheet | 10 | **8** |
| 300_prescription_rx | 5 | **3** |
| price-list-right-aligned-amounts | 1 | 0 |
| script-devanagari-heavy-08 | 1 | 0 |

The 38 of `eq-matrix-05` are one identical string, and `DocxWriter.java:10098-10104` is what writes it:
an **empty cell** gets `cellBoxTw = 1`, `cellBeforeTw = 0` (the branch at `:9996`), so
`spacing(0, 1, 0, …)` emits

```xml
<w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
             w:line="1" w:lineRule="exact"/></w:pPr></w:p>
```

A 1-twip line box. LibreOffice honours `lineRule="exact"` and lays it 0.05 pt tall; Google does not
implement `exact` (`DocxWriter.java:185-192`), so the hypothesis was that Google charges the paragraph
a full line — 38 rows growing by one line each, the table growing past the sheet, the surplus page.

## 2. The arm, and the measurement that refutes it

The engine already knows a paragraph's natural line height follows the paragraph mark
(`DocxWriter.java` writes `<w:pPr><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>` on the anchor
carrier paragraph — `eq-matrix-05` body paragraph 20 carries exactly that). So the arm was: give every
empty-cell paragraph the same 1 pt paragraph mark, which would make Google lay 1.18 × 1 pt ≈ 1.2 pt
instead of 1.18 × 10 pt ≈ 11.8 pt. **74 paragraphs across the four documents** got it.

Both legs were built and measured on this pod, in the same harness, in the same session:

```
document                                 source  HEAD Google  arm Google   HEAD LO  arm LO
eq-matrix-05                                  1            2           2         1       1
itr-computation-with-slab-table               1            2           2         1       1
330_cad_drawing_sheet                         1            2           2         1       1
300_prescription_rx                           1            2           2         1       1
```

Google page counts from `tools/p2w-bench/gpage-local.py` (platform `upload` → Drive → copy-to-Doc →
export → PyMuPDF), tags `h16*`/`a16*`, 8 Drive round trips, exports kept in `/scratch/work`.
LibreOffice page counts from `soffice --headless --convert-to pdf` on the same 8 files.

**The two arms are indistinguishable, and not just in page count.** The surplus sheet's last ink is
identical to a tenth of a point on every pair:

    eq-matrix-05                  205.5 pt  ->  205.5 pt
    itr-computation-with-slab-table 53.6 pt  ->  53.6 pt
    330_cad_drawing_sheet         106.7 pt  -> 106.7 pt
    300_prescription_rx            41.8 pt  ->  41.8 pt

A 74-paragraph change that moves Google's own export by 0.0 pt is not a small effect. **Google does not
read the paragraph mark's `w:sz` when it lays an empty paragraph.** The arm is refuted, and it is
refuted on the renderer that decides the class.

## 2b. Second arm, different approach: an EMPTY 1 pt RUN instead of the paragraph mark

If Google reads the tallest *run* rather than the paragraph mark, an empty `<w:r>` carrying
`<w:rPr><w:sz w:val="2"/></w:rPr>` would do what the paragraph mark did not. Built the same way on the
same 38 paragraphs of `eq-matrix-05`, one Drive round trip (`a16eqmr2`):

```
eq-matrix-05  source 1  HEAD 2  arm-pPr 2  arm-empty-run 2   surplus-sheet ink 205.5 / 205.5 / 205.5 pt
LibreOffice   1 page in all three builds
```

Identical again. **So Google charges an empty paragraph nothing at all, in either construct** — the
empty-cell paragraphs are neutral to Google's page count and were never the surplus sheet. That is a
result worth having: two of the four candidates this class has been attacked with are now excluded by
measurement rather than by argument, and neither arm moved LibreOffice.

## 3. What the Google export actually says the cause is

`gpage-local.py` keeps the export, so the geometry is not inferred. `eq-matrix-05`, page 1:

| | last content block bottom | page height |
|---|---:|---:|
| the **source** PDF | **496.8 pt** | 841.9 pt |
| **Google's** render of the .docx | **755.3 pt** | 842.0 pt |

The same content that the source draws down to 496.8 pt, Google lays down to 755.3 pt — **1.52x**. The
final equation block is 116 pt tall (y 89.4 → 205.5 on the surplus sheet) and page 1 has 842 − 755.3 =
86.7 pt left, so it cannot fit and the sheet is added. The engine's own model puts the page's flow at
420.8 pt, which is why the writer believes the page is 50 % empty and never asks for a rewrite.

This is the same sentence the 15 Dec finding wrote and the 16 Dec `041122` audit re-derived with
per-page arithmetic — *"the writer lays a page's flow 1.5-1.8x taller than the source drew it"* — and it
is now confirmed from **Google's own export**, not from the model and not from LibreOffice. The cause is
in the flow's pitch, not in an empty paragraph, not in a cell box and not in a reserve: 78 distinct
baselines of the source become 91 paragraphs at `w:line="240" exact`, and every paragraph charges a
whole box whether the source drew a line there or not.

## 4. What this run did not do, said plainly

* It did not land a page-count fix. Google still refuses 9, LibreOffice 0, at the end of the run as at
  the start.
* It did not lower a refusal count, and it does not claim to have.
* It did not re-score the corpus, so no `share@5` number here is about a new build.
* The one arm it measured is recorded in `ATTEMPTS.json` as a `00_page_count` attempt that did not
  close, with the numbers above.
* `price-list-right-aligned-amounts` and `script-devanagari-heavy-08` carry **zero** empty-cell
  paragraphs, so this mechanism was never available to them; they are the cell-growth class the
  15 Dec arm at `DocxWriter.java:9983` addresses.

## 5. The next run's cheapest question, fully specified

The lever that is left is the one the model is wrong about: **a paragraph is written for every line of
the page, and the page drew some lines closer together than one box.** Concretely, for `eq-matrix-05`
the measured gap is 258.5 pt over 78 baselines ≈ 3.3 pt per baseline, and the 38 empty-cell paragraphs
are 38 baselines the source drew nothing on. Grouping flow items that share one baseline into one
paragraph is the change that closes it, and it is an engine change, not a patch — which is why this run
measured the mechanism instead of pretending to have fixed it.
