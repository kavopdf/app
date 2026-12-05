# `table-across-page-break-repeated-header`: page 2 is not a row drift — the whole page body is 50.5 pt too high in Google

**05 Dec 2026 · relay (fixer slot 07:20) · engine in tree `af10d2fa182a8c04` · outcome: lead, 0 moved**

Measured in **Google**, not LibreOffice. No engine change was made; nothing under `app/` was touched.

## What was done

    bash tools/p2w-bench/pod-prep.sh                       # corpus 244 PDFs, engine built
    ConvertOne corpus/table-across-page-break-repeated-header.pdf -> one/
    bash tools/p2w-bench/probe-docx.sh table-across-page-break-repeated-header \
         --docx /scratch/work/p2w/one/table-across-page-break-repeated-header.docx

Google: **42/47 FAIL** — `04_chars_missing` source=0 render=2, `18_displacement` source=0 render=2,
`27_text_off_page` source=0 render=6, `44_header_footer` source=17 render=16,
`60_text_column_right_edge` source=2 render=0. Probe took 18 s; the Google render is kept at
`/scratch/work/p2w/probe-docx/table-across-page-break-repeated-header.google.pdf`.

Then every text line of the source PDF and of the Google export was read with PyMuPDF and matched by
normalised text within the same page: **460 of 468 lines matched, 8 unmatched.**

| | |
|:--|--:|
| median dy (render − source) | **−49.12 pt** |
| mean dy | −28.24 pt |
| worst single line | **−52.17 pt** |
| best | −0.89 pt |

## The shape: a whole-page shift, not a per-row accumulation

Page 1 of the render is nearly right. Pages 2 and 3 are not, and everything on them moves **together** —
page header, subtitle, and table alike:

| source page 2 (index 1) | source y | Google y | dy |
|:--|--:|--:|--:|
| `NIRVAAN PACKAGING INDUSTRIES` (page header) | 41.15 | **−9.32** | **−50.47** |
| `Page 2 of 3 · continued` | 44.41 | −7.61 | −52.02 |
| `Stock register, April to September 2026` | 61.83 | 10.88 | −50.95 |
| `Continued from the previous page — …` | 78.39 | 26.67 | −51.72 |
| `Sl.` / `Item code` / `Description` (table head) | 96.41 | 44.29 | −52.12 |

Every table row on page 2 sits at **exactly −52.12 pt** — `21 / NPI-1020 / Strapping roll 12 mm / Nos /
1,011` and `22 / NPI-1021 / Void fill paper 70 GSM` both at source 114.81 → render 62.69 and 133.21 → 81.09.
A constant offset on every row is a block shift; a per-row debit would grow down the table and it does not.

The page header lands at **y = −9.32**, i.e. above the top edge of the page. That is what
`27_text_off_page` is reporting (6 runs), and it is why the header is the visible symptom.

## This contradicts the LibreOffice number that named the rung

`FINDINGS/18-ROW-RUNG-DRIFT-ROOT-CAUSED-ON-ONE-DOC-AND-THE-TXT-GATE-RE-SCORED-05DEC-fixer.md`
measured this same document in LibreOffice and reported **−0.50 pt per row, resetting at each page's
header** (row 0 +0.51, row 20 −9.99), and named `ROW_RUNG_UNDER_TW` (`DocxWriter.java:6750`) as the cause.

Google does not show that shape. Google shows **−52.12 pt flat on page 2**, with page 1 at −2.87 to
−3.89. A 0.5 pt-per-row debit over 21 rows is 10.5 pt; the render is out by 52. **The rung cannot be
the whole of this document's displacement, and on the renderer the user opens it is not the shape at all.**

The same file's own caveat applies and is now measured: it said the Google magnitude was unmeasured and
that "no per-row debit measured in any renderer reaches −39 pt". Google's number is −49.12 pt median and
−52.12 pt worst, and it is a block shift.

## Why the rung line is not the place to start

`ROW_RUNG_UNDER_TW = 0` has already been measured on the **full corpus in Google**: **4 better, 63 worse**
(`FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`, table `RANKING-rung0-FULL-CORPUS-28NOV.csv`;
`price-list-2col-dense-right-aligned` 2.69 → 27.89). `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md` and
`61rank-02-SIXTY-ONE-LOSSES-RANKED-BY-CHECK-28NOV-agent.md` record it as closed. It is not re-runnable as a fix.

## What the next run should measure, in order

1. **Where page 2's body y comes from.** Page 1 is −2.87; page 2 is −50.47. Something between the two
   page starts differs by ~48 pt. Read the emitted `sectPr` (`w:pgMar` `w:top`, `w:header`) and the
   `w:br type="page"` / `pageBreakBefore` on the paragraph that starts page 2. A page 2 that begins
   ~50 pt higher than page 1 is a margin or a break defect, not a table defect.
2. **Whether the page header is in the header part or in the body.** The source header at y=41.15 is
   being reproduced as text that lands at −9.32. If the writer emits it as body text with a negative or
   zero space-before, every following element inherits the shift. That single question predicts every
   other document with a repeated page header.
3. **`60_text_column_right_edge` source=2 render=0** on this document is a loss the store does not
   currently list for it — the render has two fewer right edges than the source. Worth its own look.

## What would prove this wrong

A second Google probe of a document that shares this writer path and *passes* `27_text_off_page`, showing
its page-2 body offset is also ~−50 pt. Then the shift is not a defect and the check is measuring a
tolerance. Conversely, if page 2's `w:pgMar w:top` equals page 1's and the break is a plain `w:br`,
the shift must come from the header's own space-before and item 2 is the answer.

## Provenance

Every Google number above is a `probe-docx.sh` run made by this run. Every source and render y is a
PyMuPDF read of `/scratch/work/p2w/corpus/table-across-page-break-repeated-header.pdf` and
`/scratch/work/p2w/probe-docx/table-across-page-break-repeated-header.google.pdf`. No LibreOffice number
is quoted. The 42/47 is this run's probe; the store's record for this document lists 43/47, so the store
row is one check behind this engine.

---

## Addendum, same run: the mechanism is in the XML, and it is not the margin or the break

Read out of `word/document.xml` of the .docx this run converted:

    <w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
      <w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr>

There is **no `word/header1.xml` and no `w:headerReference`** — the page header is body text. There is no
`pageBreakBefore`; the two page breaks are `<w:br w:type="page"/>`. The document's top margin is **zero**,
and every element is positioned by absolute `w:spacing w:before` from the top of the page.

Now the two header paragraphs, page 1 and page 2, are **byte-identical in their declared offset**:

| | paragraph | `w:before` |
|:--|:--|--:|
| page 1 header | `p0` `NIRVAAN PACKAGING INDUSTRIES Page 1 of 3` | **983** |
| page 2 header | `p215` `NIRVAAN PACKAGING INDUSTRIES Page 2 of 3` | **983** |

983 twips = **49.15 pt**. Google lays page 1's header at y = 41.54 and page 2's at y = −9.32. The
difference is **50.86 pt**, and the only thing that can produce it is that the 49.15 pt of space-before is
applied on page 1 and **suppressed at the top of page 2**.

**Mechanism: the writer encodes each page's top offset as `w:spacing w:before` on the first paragraph of
that page, with `w:pgMar w:top="0"`. Google — like Word — suppresses space-before at the top of a page, so
page 1 is placed correctly and every page after it starts at y = 0.** It predicts every multi-page document
whose first paragraph on pages 2+ carries the page's top offset: page 1 right, pages 2+ short by exactly
that offset, and the page header off the page whenever the offset exceeds the header's own y.

**The falsifier is met in the strongest form available**: two paragraphs with the same declared 983 tw
space-before cannot be 50.86 pt apart in a renderer that honours both. It does not honour both. No build
is needed to establish this — the declaration and the render are the two independent sources.

**The fix, for the next run.** Move the page's top offset out of paragraph space-before and into
`w:pgMar w:top` (`DocxWriter.java:2491`, `sectPrXml`), and subtract it from the first paragraph of page 1
only, so page 1 does not get it twice. It is a per-page value in this writer and a document-level value in
`sectPr`, so a document whose pages carry different top offsets needs either one section per page or the
largest offset plus a per-page correction. **This needs the full 244-document corpus pass before it can be
committed — `regress.py --check` will refuse anything less, and the risk is real: 4.5 pt of top offset
moved on every page 2+ of 244 documents.**

`ROW_RUNG_UNDER_TW` is untouched by this and remains refuted at 4 better / 63 worse.

---

## The probe that proves it: `w:pgMar w:top` on, and nothing else

Engine built with the one edit `sectPrXml` `w:pgMar w:top="0"` → `"983"`, converted, probed in Google.
Nothing else touched. Reverted immediately; `app/` is clean.

| page | header y, tree | header y, `top=983` | source |
|:--|--:|--:|--:|
| 1 | 41.54 | **88.98** | 41.15 |
| 2 | **−9.32** | **39.83** | 41.15 |
| 3 | −7.61 (subtitle) | **39.83** | 41.15 |
| 4 | — (no page) | 39.83 | — |

Two things are proven at once and they agree with each other:

* **Pages 2+ were short by exactly the margin.** 39.83 − (−9.32) = **49.15 pt** = 983 tw, the value the
  header paragraph already declared as `w:before` and Google was discarding. With the margin present the
  page-2 header lands at **39.83 against the source's 41.15 — 1.32 pt out, inside tolerance.**
* **Page 1 honours both.** 88.98 − 41.54 = **47.44 pt**, the same margin, stacked on top of the space-before
  it was already getting. Page 1 is the only page where the space-before survives, so it is the only page
  that must lose it.

**So the fix is exactly two edits, not one**: `w:pgMar w:top` = the page's top offset, **and** the first
paragraph of page 1's `w:before` reduced by that same offset.

**The naive one-edit version is measured and refused**, and the cost is in Google, not in a proxy:

| | tree | `top=983` only |
|:--|--:|--:|
| `01_page_count` | 3 / 3 | **3 / 4** — a fourth page |
| `17_matched_runs` | 468 / 230 | 468 / 230 → **halved** |
| `18_displacement` | 0 / 2 | 0 / 3 |
| `32_stroke_lines` | 6 / 2 | 6 / 2 |
| `44_header_footer` | 17 / 16 | 17 / **8** |
| `47_margins` | 0.7 / 0 | 0.7 / **0** |
| `59_shape_anchor` | 450 / 224 | 450 / 224 |
| `60_text_column_right_edge` | 2 / 0 | 1 / 0 |

Page 1 overflowing by 47 pt is what creates the fourth page; that is the double-charge, and it disappears
when page 1's own `w:before` drops by the same 983.

**What the next run must do**: make the two edits together, convert the corpus, and score it. This is a
document-level `sectPr` value against a per-page offset in this writer, so check first whether any corpus
document carries **different** top offsets on different pages — if one does, it needs one section per page
and that is a bigger change than this. Expected reach: every multi-page document whose page-2+ first
paragraph carries the page's top offset, which is the shape of this writer's whole layout model
(`w:pgMar` all zero, absolute `w:before` everywhere).
