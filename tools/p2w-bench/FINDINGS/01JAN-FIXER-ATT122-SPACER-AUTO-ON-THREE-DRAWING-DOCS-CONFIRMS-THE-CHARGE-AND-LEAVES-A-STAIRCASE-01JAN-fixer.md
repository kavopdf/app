# Attempt 122 - the pre-table spacer's AUTO line on three drawing-carrying solo-18 documents

**1 Jan 2027, fixer run.** Stage C, class `18_displacement`. Outcome **reverted**.

## What was changed

The landed spacer-auto construct (attempt 112/114) writes the body-level empty paragraph that
carries `w:lineRule="exact"` as an AUTO line: `before' = (before+line) - 27`, `line' = 27`,
`lineRule="auto"`. Its document scope is `!w:drawing && !w:pict` (DocxWriter.java:2679), so **44 of
the 45 solo-18 documents never take it** - they all carry a `w:drawing` (417 is the only one that
does not). The arm measured here is that same construct applied, as a post-pass on the built
`.docx`, to three of those documents, with the exact-line-box pass (`linebox.py`) composed in
(measured: it rewrites **0** paragraphs on all three - their flow paragraphs are `lineRule="auto"`,
so the line-box floor is not the term here).

Three documents, one Google render each, release `p2w-att122-combo-01jan`, suffix `att122combo`,
`gcheck.py --build-from /scratch/work/arm1/out`. The arm's own records are kept at
`tools/p2w-bench/ATT122-ARM/<name>.arm.json`; the store was restored to HEAD afterwards.

| document | HEAD Google | ARM Google | HEAD med_dy | ARM med_dy | delta | predicted |
|---|---|---|---:|---:|---:|---:|
| 303_discharge_summary | 46/47, 18_displacement | 46/47, 18_displacement | 15.0 | **9.5** | -5.5 | -5.50 |
| 302_radiology_report | 41/42, 18_displacement | 41/42, 18_displacement | 12.6 | **7.7** | -4.9 | -4.92 |
| 342_packing_list | 46/47, 18_displacement | **45/47, 18_displacement + 59_shape_anchor** | 17.4 | 13.4 | -4.0 | -5.4 |

LibreOffice: 303 unchanged 47/47, 302 unchanged, **342 also loses 59_shape_anchor in LO** (45/47).

## What it proves

1. **Google's exact-line charge is `max(2.65 pt, 2.29 x declared)` on a real corpus document, to
   0.05 pt.** The predicted drop was 15.80 - 10.30 = 5.50 pt on 303 (measured 5.5) and
   13.72 - 8.80 = 4.92 pt on 302 (measured 4.9). That is the first corpus-document confirmation of
   attempt 94's synthetic probe on the law the class has been argued about.
2. **It does not clear a document.** The spacer is ~5 pt of a 12-15 pt displacement. No document
   gained a check; one lost one. Reverted - no document gets worse.
3. **59_shape_anchor is the rock again** (attempt 112 lost 21 documents to it). 342 carries 37
   anchored shapes and its error is a near-constant shift (slope -0.003 on y, R2 0.10), which is
   why moving its flow text as a block against its shapes convicts the anchor check while 303/302
   (a staircase, slope 1.04-1.09) lose nothing.

## The residual - sub-agent reading (`01JAN-ATT122-RESIDUAL-01JAN-agent.md`)

After the arm, 303 still reads 37 of 45 runs out (dy 2.75 -> 10.16 pt, monotone in page position)
and 302 reads 30 of 33 out (4.16 -> 16.06 pt). **It is a staircase, not a block shift**, and the
regression of dy on the accumulated per-face line-box excess has slope 1.038/1.056 (303) and 1.094
(302) with R2 0.974-0.992. Google lays a text line at `FACE_EM x size` (DejaVuSans 1.2153,
DejaVuSerif 1.2000) while the engine's auto construct writes `w:before = pitch - 1.15 x size`, so
every flow line is short by `(r_face - 1.15) x size` and it accumulates down the page. **No declared
vertical quantity in `word/document.xml` equals the residual** - the only term within 1 pt is the
arm's own new `w:before`, and it is refuted three ways.

The engine already contains the construct that removes it - `autoBoxFaceEm()` /
`boxExactExactEm()` (DocxWriter.java:605-795, attempts 55/64/95/113), which writes
`w:before = pitch - r_face x size`, `w:line = r_face x size` - but it is **out of scope on exactly
these documents** (`boxExactDocOk` requires no `wps:wsp`, :2649) and the auto branch returns 0 for
DejaVuSerif (:790, it cost 315_gazette_notification at attempt 113).

## The lead this leaves

The pitch-exact face box over every flow paragraph whose declared advance already equals the source
pitch, with **both** DejaVu faces in the table (1.2153 and 1.2000 - the one attempt 113 left out),
and a scope that admits an anchored document. On 303 it removes 2.481 pt at DIAGNOSIS and 8.389 pt
at the signature line. **Measure it on 302_radiology_report first** (2 anchors, 30 of 33 runs out,
worst/tol 7.06) - the cost to watch is the one the scope exists to prevent: every paragraph top
moves by `(r_face - 1.15) x size` against the anchored shapes, which is the 59_shape_anchor rock.

## Also refuted this run

- The in-cell empty `w:lineRule="exact"` paragraph (1103 of them across 61 documents, 1094 the sole
  paragraph of their cell) is **not** the carrier: correlation with the stored med_dy over the 45
  solo documents is **-0.128**.
- The claim that 303 and 417's stored `docxml` is not the tree's build is **false**: all 244 store
  hashes equal the built `.docx` (checked this run, 0 mismatches).
