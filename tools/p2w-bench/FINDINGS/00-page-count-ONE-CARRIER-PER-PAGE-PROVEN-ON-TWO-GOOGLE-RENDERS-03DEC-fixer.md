# 00_page_count — the phantom page is the per-shape carrier paragraph, and it is PROVEN in Google

**Class:** `00_page_count` (leverage 8.0, the highest of the 30 checks the store knows)
**Status:** mechanism MEASURED and the fix MEASURED, on two documents, in the renderer the user opens.
The engine change is **not written** — the run that measured this had ~30 min left, less than the
corpus pass the gate demands. The recipe is below and it is mechanical.

---

## 1. The symptom

Eight documents are not scored in Google at all. `benchmarks/gverify/<name>.json` carries
`status: "page_count_refused"` and `gverify` refuses to compare a render whose page count is wrong.
Five of them are one page short:

| document | Google pages | wanted | extra pages |
|:--|--:|--:|:--|
| `60_page_border` | 2 | 1 | [2] |
| `05_round_company_seal_curved_text` | 2 | 1 | [2] |
| `350_question_paper` | 2 | 1 | [2] |
| `401_trifold_brochure` | 2 | 1 | [2] |
| `itr-computation-with-slab-table` | 2 | 1 | [2] |
| `041122-Account_Opening_Form` | 11 | 9 | [10, 11] |
| `Account_Opening_Form_Fillable_filled` | 11 | 9 | [10, 11] |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 10 | [11] |

The extra page is **blank**: the exported Google PDF for `60_page_border` is
`pages 2, chars [689, 0], drawings [1, 1]`. Nothing is lost — the whole document is on page 1 and
page 2 carries only the page border. This is not content overflow in the sense of "too much text";
it is flow the model never budgeted for.

## 2. The mechanism, measured

`DocxWriter.anchorShape()` (:5643) writes **one `<w:p>` per anchored text box**:

```
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing ... w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
  <w:r><w:drawing>...<wp:anchor ... relativeFrom="page" ... wrapNone/>...</w:drawing></w:r></w:p>
```

The box is anchored to the **paper** (`wp:positionH/V relativeFrom="page"`, `wp:wrapNone`), so the
paragraph buys nothing visually. The writer already knows Google bills it anyway — the comment at
:905 says so in the engine's own words: *"Google Docs rasterises the shape, keeps the paragraph,
and bills it the line box of its own `sz=2` run (~0.83 pt, `w:line="1" exact` is not honoured)."*
The same rule is already applied to the shapes that come out of a **table** pass (they share one
carrier, `Ctx.shapeCarrier`, :899-914) and to the shapes `shapeRun()` writes from the page body
(:1414-1455). It was never applied to the ones `anchorShape()` writes.

**The arithmetic on `60_page_border`, and it closes to 0.8 pt:**

| quantity | value |
|:--|--:|
| declared flow, summed off the XML (`w:before` + `w:line`, twips/20) | **804.25 pt** |
| paper | 841.90 pt |
| model headroom | **+37.6 pt** — so the engine's budget guard correctly does not shave |
| carrier paragraphs on the page | **47** |
| what Google bills each one | ~0.83 pt |
| Google's real flow | 804.25 + 39.0 = **843.3 pt** |
| paper | 841.90 pt → **over by 1.4 pt → one blank page** |

`LibreOffice` renders 1 page for this document both before and after — it honours the hairline — which
is exactly why a LibreOffice-only measurement can never see this defect. **Google is the truth.**

## 3. The fix, and the proof

**The transformation:** merge every run of consecutive `anchorShape()` carrier paragraphs on a page
into the FIRST of them, so the page pays one 0.83 pt line box instead of N.

Measured as a pure `.docx` edit (no engine change), so the renderer is the only variable:

| document | carriers merged | LibreOffice pages | **Google pages** | characters on page 1 |
|:--|--:|--:|--:|--:|
| `60_page_border` — HEAD | — | 1 | **2** | 689 (page 2: 0) |
| `60_page_border` — merged | 47 → 1 | 1 | **1** | **689** |
| `05_round_company_seal_curved_text` — merged | 63 → 1 | 1 | **1** | **1106** |

Both documents keep every character. Nothing is deleted, nothing is re-laid-out: the 47 runs are
moved into one paragraph, in the same order, so z-order (`relativeHeight`) and position
(`posOffset`) are unchanged. The Google Doc for each probe was deleted by exact file id after the
export; the probe `.docx` files were removed from `/scratch/output`.

**Why these two are worth the pass:** in the LibreOffice ranking both are already `signature: clean,
problem: none`, `median_pt 0.96`, `text_recall 100.0`, `chars_missing 0` (ranks 144 and 152). Their
content is right and only the page count is wrong. The prediction the next run has to test is that
**both become CLEAN in Google**, not merely scorable.

`401_trifold_brochure` is `clean` in LibreOffice too (rank 156) and is the third candidate, but it
carries only 6 `line="1"` carriers and 119 pt of model headroom, so this mechanism is **not** its
cause. `350_question_paper` has 1 carrier and 4.9 pt of headroom — also a different cause, probably a
genuine near-fit. Do not expect the same patch to move those two; measure them separately.

## 4. The recipe, for the run that lands it

1. Add to `DocxWriter` a `mergeAnchorCarriers(StringBuilder pg)` that scans a page's XML, and where
   **two or more consecutive `<w:p>` elements** each match
   `prefix = <w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing ... w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>`
   and whose body is **only** `<w:r><w:drawing>…</w:drawing></w:r>` runs, moves every run of the
   2nd..Nth into the first and deletes the empty ones.
   * Count `<w:p` / `</w:p>` depth — the box's `w:txbxContent` contains its own `<w:p>` elements, so
     a non-greedy regex truncates the paragraph at the first inner `</w:p>` and corrupts the file.
     The lxml version of this scan is the one that was measured.
   * **Consecutive only.** Merging across an intervening text paragraph would move an anchor's host
     and is a different change; the two documents measured here have their carriers consecutive.
2. Call it at the **end of `pageBody`** (both return points, including the `columnPage` early return
   at :1409), not in `documentXml` — the budget guard reads `spacingTw(pg)` and `shaveToFit` off the
   page string, and it must see the merged (cheaper) page so it does not shave gaps it no longer
   needs to.
3. Convert `60_page_border` and `05_round_company_seal_curved_text`, render both in Google, and
   require **1 page and the same character count** — the measurement in §3 is the target.
4. Corpus pass, `regress.py --check`, then commit.

## 5. What this run could NOT do

The corpus pass (convert ~8 min at 6 workers, score 4 slices ~16 min, rank, stamp, check) does not
fit in the ~30 minutes that were left when the mechanism was proven, and an engine change may not be
committed without it. So `app/` is untouched and at HEAD, and this is recorded as a **lead**, not a
kept attempt. The two Google renders above are the evidence it carries forward.

## 6. The guard patch this run was told to verify — REFUTED, do not compile it

`patches/18-row-charge-NARROW-GUARD-03DEC-UNVERIFIED.patch` was tested by an independent
source-PDF census (PyMuPDF over all 214 PDFs, `get_drawings()` + span baselines, no engine involved):

* **It does not fire on the document it was written for.** `bus-timetable-station-left-times-right`
  draws 32 horizontal rules at 0.30 pt, one per interior row edge. `szOf(0.30) = 2` and
  `szRuleInside = 0`, so `sepFreeTable = false` and the charge never applies. The patch's own note
  says the test "must be on the stroke's WEIGHT" — the weight test is the one that refuses it. The
  note and the code contradict each other.
* **It fires on 7 documents that are currently CLEAN** (`17_three_column_widths_txtpos`,
  `29_dot_leaders_txtpos`, `362_price_list_dense`, `73_marksheet_subject_marks_grade`, and three
  two-column bodies the census cannot separate from tables). On `362_price_list_dense` the charge's
  cumulative 2.8 pt **is** that clean document's entire existing `worst_dy` of 2.8 pt.
* All three documents the broad patch broke (`341_shipping_manifest`, `324_loan_amortisation_schedule`,
  `330_cad_drawing_sheet`) are correctly excluded.
* Only **4 of the 20** solo-`18_displacement` documents have the ruleless / even-pitch / ≥8-row table
  shape at all; 10 are drawn with interior rules and 6 have no ≥8-row even-pitch run. **The class is
  not one construct** and the row-charge cannot be its fix.

A narrowed predicate that does measure clean — "a horizontal rule at every interior row edge, all one
weight, no vertical rule, and ≥20 rows" — admits exactly 2 documents (`bus-timetable`,
`price-list-right-aligned-amounts`) and **zero clean ones**. That is the shape of the only version of
this patch worth compiling: worth 2 documents, not 19.
