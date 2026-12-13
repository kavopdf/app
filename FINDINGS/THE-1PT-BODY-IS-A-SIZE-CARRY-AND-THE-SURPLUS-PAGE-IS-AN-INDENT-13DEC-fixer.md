# Why the two Account_Opening_Form documents render 12 Google pages / 10 LibreOffice pages for a 9-page source

Read-only investigation. Repository at `/scratch/work/CS2` (clone of kavopdf/app), engine built by
`tools/p2w-bench/pod-prep.sh`, engine stamp `a8562a56bb5e7cb3`, corpus at `/scratch/work/p2w/corpus`,
converted output at `/scratch/work/p2w/out`. Nothing under `app/` was modified; no commit, no push.
LibreOffice 7.x `soffice --headless --convert-to pdf` was used for every render. PDFBox-Android
2.0.27.0 (the engine's own dependency) was used for the glyph-level probes.

Documents: `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`.

---

## (a) Verdict

**No — the 1 pt font-size carry is not the cause of the surplus pages; it is a real and separate
defect that *suppresses* the page count (LibreOffice gives 10 pages at 1 pt, 12 at 6 pt and 19 at the
style sizes), and the one surplus LibreOffice page comes from a single table whose cell paragraphs are
indented 230–472 pt inside a 532 pt cell.**

---

## 1. The source PDF

9 pages, A4 (595.28 × 841.89 pt), 47,365 characters in the text layer (`041122`; the Fillable
document is identical except for 85 extra characters on page 1). Character count at each size, from
PyMuPDF spans:

| page | chars | census (size pt : characters) |
|--:|--:|:--|
| 1 | 3,287 | 6.0:2808  7.0:210  8.0:101  10.0:150  5.85:18 |
| 2 | 3,658 | 6.0:2974  8.0:656  7.94:27  10.0:1 |
| 3 | 5,450 | 6.0:4720  8.0:342  5.0:184  9.0:108  10.0:95  3.5:1 |
| 4 | 5,017 | 6.0:4845  8.0:171  10.0:1 |
| 5 | 11,386 | 6.5:11184  6.0:128  8.0:73  10.0:1 |
| 6 | 10,036 | 6.53:10006  8.0:29  10.0:1 |
| 7 | 3,387 | 10.0:3387 |
| 8 | 3,220 | 10.0:3220 |
| 9 | 1,924 | 6.0:1718  7.0:100  8.0:74  5.82:21  10.0:11 |
| **all** | **47,365** | 6.0–6.53:38,383 (81.0%) · 10.0:6,867 (14.5%) · 8.0:1,446 · 7.0:310 · 5.0:184 · 9.0:108 · 7.94:27 · 5.82:21 · 5.85:18 · 3.5:1 |

So "the source is about 6 pt" is true for 81 % of its characters, but pages 7 and 8 are **entirely
10 pt** (6,607 characters) and the titles on page 1 are 10 pt. Source ink reaches y = 23 → 824 on
page 7: every sheet is drawn essentially full height.

## 2. The converted .docx (`word/document.xml`, `word/styles.xml`)

`041122-Account_Opening_Form.docx`: 430 top-level body children (paragraphs and tables), **4,069
runs**, 57,037 characters in `w:t`.

| what a run carries | runs | characters |
|:--|--:|--:|
| `<w:sz w:val="2"/>` (1 pt) | 1,211 (29.8 %) | 46,887 (82.2 %) |
| no `w:sz` at all | 2,858 | 10,150 |
| any other `w:sz` | **0** | **0** |

By location: body paragraphs 537 runs / 33,395 chars at 1 pt plus 2,834 runs / 6,962 chars with no
size (almost all of them a `' '` + `<w:tab/>` separator); table cells 485 runs / 6,703 chars at 1 pt
plus **24 runs / 3,188 chars with no size**; text boxes 189 runs / 6,789 chars at 1 pt.

`word/styles.xml`:

| style | type | `w:sz` | = |
|:--|:--|--:|--:|
| docDefaults rPrDefault | — | 22 | 11 pt |
| Normal | paragraph | — | inherits 11 pt |
| Heading1 / Heading2 / Heading3 | paragraph | 32 / 28 / 24 | 16 / 14 / 12 pt |
| TableText | paragraph | **20** | **10 pt** |
| TableNormal, KavoTable | table | — | — |

**No run anywhere carries the size the page drew.** The only explicit size in the file is 2. The
title `ACCOUNT OPENING FORM FOR RESIDENT INDIVIDUAL (PART -I)`, which the page draws at **10.00 pt**,
is written 1 pt exactly like the 6 pt body text.

The run that should be 6 pt and is written 1 pt exists, and there are 1,211 of them. One, verbatim
(source: 6.00 pt at (71.3, 341.2) on page 1; document paragraph index 40):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0"
 w:afterAutospacing="0" w:before="89" w:after="0" w:line="240" w:lineRule="auto"/>
 <w:ind w:left="1427" w:right="0" w:firstLine="0"/></w:pPr>
 <w:r><w:rPr><w:rFonts w:ascii="Effra" w:hAnsi="Effra" w:cs="Effra"/>
 <w:color w:val="2A2076"/><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>
 <w:t xml:space="preserve">(Father Name is mandatory, if PAN is not provided)</w:t></w:r></w:p>
```

`Account_Opening_Form_Fillable_filled.docx` is the same file plus form values: 4,093 runs, 57,133
characters, 1,204 runs / 46,880 characters at `w:sz=2`, and 17 runs / 82 characters at `w:sz=14`
(7 pt) and 5 runs / 5 characters at `w:sz=20` (10 pt) — the field appearances, written by a different
path, which is why they are the only correct sizes in either file.

### The previous investigation's claim, checked line by line

| claim | verdict |
|:--|:--|
| "1,211 of 1,408 text runs carry `<w:sz w:val="2"/>`" | the **1,211 reproduces exactly**; the denominator does not — the file has **4,069** runs |
| "for 123,192 of 126,553 characters" | **refuted**: 46,887 of 57,037. The source PDF itself holds only 47,365 characters, so 126,553 is not this document's character count (it is about 2.2× the real total) |
| "table text inherits 10 pt from a `TableText` style" | **confirmed**: `TableText` sets `w:sz=20`; the 24 table runs with no explicit size are exactly the 3,180 characters that render at 10.0 pt. But 1,187 of the 1,211 size-2 runs sit in table cells and override that style |
| "the source is about 6 pt" | **confirmed for 81 % of characters** (38,383 of 47,365 at 6.0–6.53 pt); pages 7–8 are 10 pt throughout |

## 3. LibreOffice's own render of the .docx

10 pages for both documents. Size census of the render:

| page | text at 1.0 pt | text at 10.0 pt | last text y (of 842) |
|--:|--:|--:|--:|
| 1 | 3,316 | 0 | 260 |
| 2 | 3,611 | 0 | 339 |
| 3 | 5,438 | 0 | 839 |
| 4 | 4,996 | 0 | 642 |
| 5 | 11,381 | 0 | 121 |
| 6 | 10,036 | 0 | 103 |
| 7 | 1,518 | 1,593 | 747 |
| 8 | 1,567 | 1,587 | 332 |
| 9 | 3,094 | 0 | 800 |
| 10 | 1,922 | 0 | 839 |

(Identical for both documents except page 1 of the Fillable version, which ends at y = 408 because
its 7 pt form values are readable.)

**Is the 1 pt text visible, or a shadow copy of readable text?**

* On **pages 1–6 and 9–10 it is the only copy.** Every span is 1.0 pt; there is no second copy at any
  readable size. The body of this document renders invisible. That is a defect, not a marker.
* On **pages 7–8 it is a duplicate.** The same strings appear twice on the same page: at 10.0 pt in
  x = 41…572 and again at 1.0 pt in x = 573…595. Example from page 7: `'Annexure-1'` at 10.00 pt
  bbox (514,23,571,33) and `'Annexure-1'` at 1.00 pt bbox (573,24,579,25); `'17 If applied for PAN
  and it is not yet generated'` at 10 pt (41,606) and at 1 pt (573,606). The 1 pt copy there *is* a
  shadow of readable text — and it comes from a third, 456-twip (23 pt) table column that repeats
  the wide column's text.

Character accounting confirms one copy, not two: render pages 1–6 carry 3,316 / 3,611 / 5,438 /
4,996 / 11,381 / 10,036 characters against the source's 3,287 / 3,658 / 5,450 / 5,017 / 11,386 /
10,036 — a 1:1 mapping. The docx's 57,037 characters exceed the render's 46,059 only by the
whitespace runs (`' '` + `<w:tab/>`), which do not extract as text.

Contrast worth keeping: `w:sz=2` **is** a deliberate invisible marker elsewhere in this corpus —
`FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` §2 M2 describes `05_round_company_seal` and
`60_page_border`, where every letter is its own paragraph written `w:before="0" w:line="1"
w:lineRule="exact"` with `w:sz=2`, i.e. a 0.05 pt line box used as page furniture. In 041122 the same
construct carries the body text, which is why the defect is invisible to a page-count check.

## 4. Where the surplus pages come from

The file contains **8 hard page breaks** (`<w:br w:type="page"/>`, in body paragraphs 89, 149, 164,
230, 322, 399, 403, 409) — so 9 forced sections for a 9-page source. The trailing `sectPr` sets all
four margins to 0, so the text column is the whole 842 pt sheet.

Matching sections to pages by character count, LibreOffice pages 1–6 are sections 1–6 exactly. Section
7 is **paragraph 400 alone: a 24-row, 3-column table of 6,281 characters** (the `FORM NO.60`
annexure). It does not fit:

* the table's first row top is **y = 23.4 on LO page 7**; its last row bottom is **y = 290.5 on LO
  page 8** — about **1,070 pt of table for an 842 pt page**;
* the horizontal rules extracted from the render give the row heights on page 7:
  `23.4 → 303.6` (row 1, **280.2 pt**), then 17.5 pt rows to `759.1`;
* the last row spans **y = 759.1 on page 7 → y = 290.5 on page 8 ≈ 373 pt**.

Two rows carry the whole overrun, and both are the same fault — an indent measured from a source span
that sits far to the right, applied to a paragraph that also holds the rest of the line:

| row | text | declared height | rendered | why |
|:--|--:|--:|--:|:--|
| 1 (header) | 271 chars | `trHeight 1682 atLeast` = 84.1 pt | **280.2 pt** (source equivalent ≈ 77 pt) | cell is 10,636 twips (531.8 pt) wide, its paragraph has `w:ind w:left="9452"` (472.6 pt) → **59.2 pt of text width** at `w:line="200" exact`; 271 characters wrap to ~25 lines |
| 22 (Verification) | 1,587 chars | `trHeight 4630 atLeast` = 231.5 pt | **≈ 373 pt** | `w:ind w:left="4610"` (230.5 pt) → 301 pt of width |

So the break after section 7 is the **only break in the file that is not a hard break**: content
overflow. The hard break in paragraph 403 then starts section 8 on LO page 9, and the file totals
**10 pages** with LO page 8 carrying only 332 pt of 842 (61 % blank).

Which breaks are forced, and which are not:

| transition | last text y | forced by | verdict |
|:--|--:|:--|:--|
| p1→p2 | 260 | `w:br` in para 89 | forced, 69 % of the page empty |
| p2→p3 | 339 | `w:br` in para 149 | forced |
| p3→p4 | 839 | `w:br` in para 164 | forced, 3 pt of room left |
| p4→p5 | 642 | `w:br` in para 230 | forced |
| p5→p6 | 121 | `w:br` in para 322 | forced, 86 % empty |
| p6→p7 | 103 | `w:br` in para 399 | forced, 88 % empty |
| **p7→p8** | **747** | **content overflow (the Form NO.60 table)** | **the surplus page** |
| p8→p9 | 332 | `w:br` in para 403 | forced |
| p9→p10 | 800 | `w:br` in para 409 | forced |

**Anchored drawings force nothing.** The file has 2,653 anchored shapes (2,249 of them 13×13 pt
checkbox rectangles, 24 full-width 570×13 pt rules, 13 full-page 595×842 pt rectangles), all
`behindDoc="1"`, `wrapNone`, positioned `relativeFrom="page"` at (0,0). Because they are
`behindDoc`/`wrapNone` they consume no flow, and because a full-page rectangle is anchored on every
page, "drawings reach y = 842" is true on all ten pages and is useless as an overflow signal — text
extent is the only reliable measure here.

**Control experiment.** Deleting the duplicate 456-twip 1 pt column from the table (a copy of the
docx, not the repository) still renders **10 pages**, with page 7 ending at 677 instead of 747. The
duplicate column costs ~70 pt; it is not the cause.

### Is the size carry the cause? Three renders of the same file

| variant (my copies in `/scratch/work/exp/`) | LO pages |
|:--|--:|
| as shipped: every explicit `w:sz` = 2 (1 pt) | **10** |
| every `w:sz` 2 → 12 (6 pt) | **12** |
| every run-level `w:sz` deleted (styles govern: 10/11 pt) | **19** |

Page count is monotone in the size. The 1 pt carry is the only thing holding this file near 9 pages;
correcting it makes the render **worse**, because the content then overflows the very sections the
1 pt carry was hiding. The two refusals are independent.

### Why the size is 1 pt (code and glyph measurement)

The extractor holds two size fields per glyph and writes `w:sz` from the wrong one:

* `PdfToWord.processTextPosition` (~line 2230):
  `g.sizePt = tp.getFontSizeInPt()` → **6.0**, and `g.size = tp.getFontSize()` → **1.0**;
* `PdfToWord` (~line 5894) builds the run from `float size = first.size;` — the `g.size` field;
* `DocxWriter.runXml` (~line 6794) writes `halfPointsDown(run.sizePt)` = `max(2, floor(1.0 × 2))` = **2**.

These two PDFs draw text as `/TT0 1 Tf` with `6 0 0 6 … Tm`: the Tf operand is 1 and the real size
lives in the text matrix. A probe using the engine's own PDFBox 2.0.27.0 over **all 244 corpus PDFs,
all pages** returns `getFontSizeInPt() > getFontSize()` for **exactly two files** — these two
(`inPt=6.00 fs=1.00`). Every other document has `inPt ≤ fs` (e.g. `11.00/11.00`, `6.80/6.00`,
`7.20/7.00`), which is why `w:sz=2` occurs in **3 of 244** converted documents and every other one
carries sensible sizes (12, 13, 14, 22, 26…).

## (d) The one engine change to test first

> **A run's `w:sz` is the largest size the extractor holds for the glyph — the point size the page
> draws it at (font size × text-matrix scale) and the `Tf` operand, whichever is larger — and it is
> never smaller than the size that run's own line box is solved at.**

Concretely, the run must be built from `Glyph.sizePt`, or `Run` must be built from
`Math.max(g.sizePt, g.size)`; `DocxWriter` keeps writing `halfPointsDown(...)` unchanged.

Why this rule and not "use `getFontSizeInPt()`": taking the point size unconditionally would *change
242 documents* — `table-with-merged-cells` draws at 6.00 pt with a `Tf` operand of 6.80, and 6.80 is
what currently keeps its substituted face as wide as the page's, per the comment above
`halfPointsDown`. `max()` is the formulation that fires only where the two fields disagree in the
direction that produced this defect, and the probe above shows that is exactly 2 of 244 files.

What to measure when it is tested: (i) these two documents' `w:sz` becomes 12 for the 6 pt body and 20
for the 10 pt title; (ii) the `word/document.xml` of the other 242 converted documents is unchanged
(the `max()` argument proves it for the size field; the diff is the cheap check); (iii) the predicted
cost — the two documents go from 10 to 12 LibreOffice pages, so their page-count refusal does **not**
close and moves to the table indent in §4. That cost is the reason not to expect this change to buy a
refusal.

## 5. What `FINDINGS/` already measured

Both documents appear in 98 files; these are the ones that measure them.

* `FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` — engine `2d7332b40254490c`:
  "`041122-Account_Opening_Form | 9 | **10** | **11**`" and
  "`Account_Opening_Form_Fillable_filled | 9 | **11** | **11**`". Its M1 reads: "The writer emits no
  page break at all: zero `w:br w:type="page"` and zero `nextPage` sections". That is no longer true
  of the shipped engine — the file now has 8, written by `DocxWriter.breakPage` (~line 1465) — which
  is why the Fillable document has come down from 11 to 10 LibreOffice pages. Its arithmetic for the
  source is still right: "041122's lowest text bottom is 843.4 pt — 1.5 pt *below* the page box".
* `FINDINGS/pageB-01-PAGECOUNT-MISMATCH-8-DOCS-CENSUS-02DEC-agentB.md` — "`041122-Account_Opening_Form`
  | 1 | `content-loss` | `content-missing-partly-replaced` | 9 | 9" and "G1 — flow overruns the page
  with no page break at all (3 docs: `041122` +2, `Fillable_filled` +2…)".
* `FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC-ExplA-01-fixer.md` — the
  "463 pt / two EMPTY sheets" claim: "`Google page 1 words 681 y 66.4 .. 529.4 (463.0 pt of
  content) <- breaks early` … `Google page 5 EMPTY` … `Google page 6 EMPTY`". **It does not
  reproduce on the shipped engine.** It was measured on an experimental auto-line-box arm whose
  export was **15 pages** ("`gmeasure.py --analyze` on the exported render … (autoflow, 15 pages)"),
  not the 10-page shipped render, and in LibreOffice on the shipped engine no page is empty (page 1
  ends at y = 260, page 8 at 332).
* `FINDINGS/THE-NAMED-BODY-GAP-ARM-CANNOT-FIRE-AND-THE-FLOOR-UNIT-ARM-IS-A-TRADE-13DEC-fixer.md` —
  the hand-off this work answers: "The two `Account_Opening_Form` documents are the largest single
  block left on BOTH renderers (Google 12 pages for 9, LibreOffice 10 for 9, and the 041122 export
  emits two EMPTY sheets). They are one mechanism, not four defects, and nothing in `FINDINGS/` has
  measured their font-size carry." The last clause is now false; the "one mechanism" claim is
  **refuted**: the size carry and the table overflow are two, and they push in opposite directions.

## (e) What I could not determine

* **Google's 12 pages.** There is no Google Docs renderer in this sandbox (the `googledocs`
  integration is not authorised and the repo's route is a Drive upload-and-export). Every Google
  number in this report is quoted from the task and from `FINDINGS/`, never measured here. In
  particular I cannot say whether Google honours the 1 pt at all, which is the one fact that would
  decide whether Google's surplus is a size effect.
* **Why Google adds exactly 2 pages.** I can bound one hypothesis and only that: 598 paragraphs in
  this file carry an exact line box below 1 pt; if Google rewrote every one to the 14.4 pt it uses in
  its own re-export (the mechanism `00_pA-01` M2 documents on `05_round_company_seal`), the flow would
  grow by 8,581 pt ≈ 10.2 pages. Google adds 2. So "Google ignores `w:lineRule="exact"`" cannot be the
  whole story on this file; the partial rule it actually applies is not determined.
* **Why the Form NO.60 text is emitted twice** — once without `w:sz` in the 10,636-twip cell (10 pt)
  and once with `w:sz=2` in a 456-twip cell (1 pt). Measured, not explained; I did not trace the
  column-assignment code.
* **Whether `w:ind w:left="9452"` on that header cell is the intended rule** (place the line at the
  source x of its first span) or an artefact of merging several spans into one paragraph. The
  measured consequence is unambiguous; the intent is not stated in the code I read.
* **Word's own render.** Word is not available here, so "12 Google / 10 LibreOffice" is verified for
  LibreOffice only.
