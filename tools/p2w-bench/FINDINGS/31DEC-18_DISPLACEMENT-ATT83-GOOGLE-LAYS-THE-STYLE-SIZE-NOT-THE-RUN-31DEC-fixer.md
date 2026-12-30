# 18_displacement, attempt 83 (31 Dec 2026): Google sizes a styled paragraph's line box from the STYLE's `w:sz`, not the run's

Read-only on the engine; seven one-document Google renders; nothing landed. Repo HEAD at the start of
the run: `c7ecf3ba9` (claim), engine in the tree `49ac8ef1d5b9c21b`.

## Method

One document, `342_packing_list` (41/42 in Google, its ONLY failing check is `18_displacement`,
`med_dy` +17.4, `n_out` 50 of 51 matched runs, budget 3). Every variant is a single byte edit of the
built `out/342_packing_list.docx`, published as its own GitHub release, put through Google with
`gone.py --no-collect --allow-foreign` (render kept under `/scratch/work/exp/342_packing_list__<suffix>.pdf`),
and measured with `gdisp.py` against `corpus/342_packing_list.pdf`. `gdisp.py` is line-based and the
same instrument on both sides of every row, so the numbers compare with each other.

## The measurement

| # | edit to the built docx | median dy (pt) | vs HEAD |
|---:|---|---:|---:|
| — | HEAD control (`att83head`) | **14.82** | — |
| a | docDefaults `rPrDefault` `w:sz` 22 -> 2 | 15.32 | +0.50, **no effect** |
| b | `<w:rPr><w:sz w:val="26"/></w:rPr>` added inside the `<w:pPr>` of all 39 styled paragraphs (the paragraph mark's own size) | 15.28 | +0.46, **no effect** |
| c | every `<w:pStyle .../>` deleted (all 39) | 10.86 | −3.96 |
| d | only the FIRST paragraph's `<w:pStyle w:val="Heading1"/>` deleted | 11.11 | −3.71 |
| e | `Heading1` style `w:sz` 32 -> 26 (16 pt -> 13 pt, the run's own size) | 11.61 | −3.21 |
| f | `Heading1`/`Heading2`/`Heading3` style `w:sz` all -> 2 | 11.51 | −3.31 |
| g | every `w:line` on a `w:lineRule="exact"` paragraph doubled (36 paragraphs) | 46.49 | +31.67 |

## What it says

1. **Google lays a styled paragraph's line box from the style's `w:sz`, not from the run's.** (e) and
   (f) move the same 3.3 pt as (c) and (d), and (a) and (b) move nothing: the size Google reads is the
   one on the paragraph style. `stylesXml()` in `DocxWriter.java` (line 12840) declares `Heading1` 32,
   `Heading2` 28, `Heading3` 24, while the runs the engine writes under them are the page's own sizes
   (26, 17, 16 on this document). 342's four exposed paragraphs are Heading1 32/run 26 and
   Heading3 24/run 17, 24/17, 24/16 — all `w:lineRule="auto"`, so the style's size is what the line box
   is built from.
2. **It is worth only 3.3 pt here, not the 17.0 pt the four paragraphs predict.** Changing all three
   heading styles to size 2 gives 11.51, the same as fixing Heading1 alone. Only the first paragraph's
   Heading1 contributes; the three Heading3 paragraphs contribute nothing measurable.
3. **Google HONOURS `w:lineRule="exact"`** — (g) doubles 36 paragraphs' `w:line` and the median
   displacement goes 14.82 -> 46.49. The sub-agent's exact-line lead (below) is therefore closed as a
   mechanism: the engine's exact line values are not being ignored.
4. **NOT LANDED.** No document became clean. A corpus-wide version of the edit (remove `w:sz` from the
   Heading1/2/3 styles) is a mixed-sign change: the sub-agent's census over the 244 repo `.docx`
   (`tools/engine-verify/--help/*.docx`) found 148 documents carrying the construct, **103 whose
   `med_dy` would move toward zero and 42 whose `med_dy` would move away**, with no docx-visible
   predicate separating them (best single feature `hits/pStyle <= 0.273` at 121/148 = 82 %). That is
   the same mixed-sign failure mode as attempts 67 and 80, and `regress.py` gates on LibreOffice, which
   this edit also changes. Tree unchanged, engine unchanged, store unchanged, 0 of 244
   `word/document.xml` moved.

## The two sub-agents this run deployed

**A — heading-style exposure census.** 148 of 244 documents carry a paragraph whose `w:pStyle` resolves
to a style `w:sz` larger than its first run's `w:sz` with `w:lineRule="auto"` (all Heading1/2/3, zero
`TableText`); 103 improve / 42 worsen / 3 neutral against the store's `med_dy`; no predicate.
Store-only fallback: of the 194 documents failing `18_displacement`, 151 have positive `med_dy`, 43
negative, quartiles −110.9 / +1.2 / +9.45 / +18.95 / +190.8. Deliverable
`heading_style_sz_corpus_148.csv`.

**B — a discriminant search over the 244 `.docx` files, 50 solo-18 vs 41 clean, 131 features.** The
separation is a **corpus-composition artefact, not a mechanism**: the top twelve features (`n_tr`,
`n_trHeight`, `n_cantSplit`, `n_tc`, `n_gridCol`, `n_tbl`, `n_insideH`, ...) are all one variable —
"this document contains a data table" — and `n_tr > 1.5` alone reaches 86/91 = 0.945 accuracy, AUC
0.966. Three direct tests kill the table mechanism:

* **the displacement is not localised to the table.** In the 34 documents that carry displaced runs
  both inside and outside cells, table-cell median |dy| 13.93 pt and body median |dy| 16.66 pt, same
  sign in **34 of 34**, median difference 2.63 pt. A row-height error would move cell content and
  leave body text alone.
* **it is a page-wide offset, not an accumulation.** Median (median − min) spread of `abs_pt` is
  3.0 pt; correlation of paragraph index in document order against |dy| is positive in only 30 of 49
  documents (median r = +0.140).
* **nothing in the row structure predicts magnitude.** Partial correlation with `med_dy` controlling
  for `n_para` and `n_tr`: `n_tr` +0.244, `n_tc` +0.279, `n_insideH` +0.135, `trHeight_sum` raw −0.166.

The one mechanism-shaped candidate it named was `fsp_exact` (fraction of paragraphs with
`lineRule="exact"`), partial r = +0.583 with `med_dy`; refuted above by measurement (g).

## Files

* renders: `/scratch/work/exp/342_packing_list__att83{head,noanchor,nodocgrid,nopstyle,noheading,sz26,h1nospace,prpr,docdef2,hsz2,line2x}.pdf`
* releases: `p2w-att83{head,noanchor,nodocgrid,nopstyle,noheading,sz26,h1nospace,prpr,docdef2,hsz2,line2x}-31dec`
* sub-agent deliverables: `heading_style_sz_corpus_148.csv`, `docx_discriminant_features.csv`,
  `docx_discriminant_report.md`
