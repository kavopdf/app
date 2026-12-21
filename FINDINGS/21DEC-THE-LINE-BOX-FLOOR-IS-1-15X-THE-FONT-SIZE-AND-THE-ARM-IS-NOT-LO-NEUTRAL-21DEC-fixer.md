# 21DEC — GOOGLE CHARGES AN EXACT LINE BOX A FLOOR OF 1.15 × THE FONT SIZE, AND PAYING IT OUT OF `w:before` CLEARS `18_displacement` ON ONE DOCUMENT (41/42 → 42/42). AT CORPUS SCALE THE PASS IS NOT LO-NEUTRAL, SO IT LANDS DORMANT.

**Run:** fixer slot, 21 Dec 2026, 21:55 IST. **Engine in the tree:** `bd92cc904b0c3beb`.
**Status: LANDED DORMANT.** `tools/p2w-bench/linebox.py`, wired into `corpus-convert.py` at all three
conversion paths and into `measure1.py`, listed in `regress.py`'s `BUILD_INPUTS`. It runs only when
`P2W_LINEBOX=1`; unset, every document is byte-identical to the engine's own output and
`regress.py --check` prints **PASS**.

---

## 0. What this run found before it found the arm

The pod cloned with **59 of 244 verdicts carrying a `word/document.xml` hash whose `.docx` was not
built here**, so `--report` answered over 199 documents and `pending.py` printed 185 rows with 128
"closeable by a patch" and 57 "with no verdict". `corpus-convert.py --ensure -j 6` built the corpus
for the tree engine (244 converted in 3.0 min). The numbers then read:

| | before the build | after |
|---|---:|---:|
| Google verified | 199 of 244 | **244 of 244** |
| Pending | 185 | **177** |
| closeable by a patch | 128 | **152** |
| with no verdict | 57 | **25** |

That is a measurement gap closed, not a document fixed, and it is the reason every number below is
read off a whole corpus rather than off a sample.

## 1. The target, restated from the tools

    Google clean, every check      21 of 244
    LibreOffice clean, every check 70 of 244
    refused (page count)           google 0 of 244, libreoffice 0 of 244
    pending                        177

`18_displacement` is failed by 157 documents and **47 fail nothing else** — the arithmetic is 21 → 68
clean from that one check. Twelve of those 47 are in `pending.py`'s own list failing exactly one
check at 41/42 (`22_invoice_four_columns_txtpos`, `checkbox-mixed-07`, `legal-pleading-us-01`,
`334_patent_document`, `annual-review-2col-uneven-columns`, `61_two_col_abstract_spanning`,
`53_single_space_body_15_headings`, `27_two_column_left_short_txtpos`,
`46_chart_coloured_labels_body_text`, `315_gazette_notification`, `316_contract_with_schedules`,
`73_marksheet_subject_marks_grade`).

The two arms already in the tree for this class were read first, not re-attempted: `rowgap.py` is
closed at corpus scale (25 documents worse, `FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-…`),
and the row-height hypothesis is refuted (no document's `w:trHeight` is taller than its source
pitch). Both move a table. This arm moves neither.

## 2. The mechanism, measured on a live Google render

The emitter writes each text line as a paragraph with an **exact line box whose height is a
residual**, and `before + line` is the source baseline pitch:

```xml
<w:spacing w:before="387" w:after="0" w:line="13" w:lineRule="exact"/>
```

`415_inline_images`, source page 1: image at y 102–222, text baselines at **262.00** and **282.00**
(pt), i.e. a 20.00 pt pitch. The `.docx` carries `w:pgMar w:top="5230"` (261.5 pt), the first
paragraph `before="0" line="13"` and the second `before="387" line="13"` — `387 + 13 = 400 tw =
20.0 pt`, exact.

LibreOffice and Word honour `w:line` to the twip, which is why the document is **clean** in
LibreOffice. **Google charges the box a floor.** One live render of the tree's own `.docx` through
Drive, scored by `dy.py`:

| | line 1 dy | line 2 dy | rendered pitch |
|---|---:|---:|---:|
| control (the tree) | **+11.68** | **+23.69** | 32.01 pt (source 20.00) |

`12.66 pt` is what Google laid the 0.65 pt box as, and `12.66 = 1.15 × 11 pt` — the same factor that
gives 12.65 pt for an 11 pt line. The floor is **`F_tw = 11.5 × size_halfpoints`**, read off the
render, not assumed.

## 3. The transform

For every paragraph that carries text and whose exact box `L` is below `F`:

    L'      = F                     the box Google will not floor
    before' = before - (F - L)      the surplus is paid out of the gap above

`before' + L' == before + L`, so the box's **bottom edge does not move** and no baseline in a
renderer that honours `w:line` exactly moves with it. A paragraph whose `before` is smaller than the
surplus cannot pay it — the box would have to start above the flow cursor — so there are two tiers:

* **tier 1** `before >= surplus` — always applied;
* **tier 2** the first edited paragraph, `before < surplus`, **and the source is one page** — the
  remainder comes off `w:pgMar/@w:top`. Limited to single-page sources because the top margin is a
  SECTION property: on a multi-page document it moves every page up while only page 1 pays it back.

## 4. The Google leg — a real clear, measured

Same source, same engine, same instrument, one live Google round trip per arm:

| arm | line 1 dy | line 2 dy | `18_displacement` | `verify_google.py --docx` |
|---|---:|---:|---|---|
| control (the tree) | +11.68 | +23.69 | FAIL, 2 of 2 runs out | **41/42 FAIL** |
| this pass | **-0.32** | **-0.31** | **PASS, 0 of 2** | **42/42 PASS** |

The rendered pitch went 32.01 → 20.01 pt against a 20.00 pt source. This is the first arm this
class has had that clears a document in Google without moving a table.

## 5. The LibreOffice leg — measured corpus-wide, and it does NOT hold

The panel lesson from `rowgap.py` is repeated here, so the whole corpus was measured: the pass applied
to a copy of each **already-built** `.docx` (pure XML, no reconversion) and scored with the
pipeline's own LO instrument (`benchmarks/p2w.py measure_doc`) against the baseline `share5` in
`RANKING.csv`. **114 documents measured, 135 are changed by the pass:**

    BETTER      11
    WORSE       32
    IDENTICAL   19

The worst, none of them marginal:

| document | share5 off -> on | with tier 1 only |
|---|---:|---:|
| `371_experience_certificate` | 0.00 -> **79.90** | **0.00** |
| `05_round_company_seal_curved_text` | 0.78 -> **54.76** | — |
| `318_court_summons_form` | 0.00 -> **42.64** | **0.00** |
| `305_vaccination_certificate` | 0.75 -> **41.53** | **0.75** |
| `352_certificate_ornate_border` | 6.32 -> **40.18** | **6.32** |
| `13_stamp_non_english` | 0.01 -> **17.71** | **0.01** |
| `410_form_xobject_reused` | 0.00 -> **3.49** | **85.50** |
| `411_nested_xobject_transforms` | 0.00 -> **8.58** | **98.33** |

Two attributions, both measured on the same copies:

1. **Tier 2 is the whole of the certificate and form damage.** Re-run with `pages=None` (tier 1
   only) those five documents return to their baseline share5 to two decimals — `371` 79.90 -> 0.00,
   `318` 42.64 -> 0.00, `305` 41.53 -> 0.75, `352` 40.18 -> 6.32, `13_stamp` 17.71 -> 0.01. The
   model that made tier 2 look free — "the baseline sits at the box's bottom edge, so raising the box
   and lowering the margin cancels" — is **wrong for a large font size**: on a certificate the title
   line is 30–50 pt, `F` is 700–1150 twips, and the surplus taken off the section's top margin moves
   the page by a third of the sheet.
2. **Tier 1 alone is still not neutral on two documents**, and they are the two whose text is
   positioned by a drawn form: `410_form_xobject_reused` 0.00 -> 85.50 and
   `411_nested_xobject_transforms` 0.00 -> 98.33. Neither is on the 47, and neither is a document a
   row height or a table gap touches.

So the honest statement is: **the mechanism is real and proven in Google; the arm as built is not
LO-neutral and cannot be enabled.** It is landed dormant, and it moves no document.

## 6. The next move, named

A scoped arm, tier 1 only, with two exclusions read off the measurement above:

* **no tier 2 at all** — a page's first line cannot be repaired this way without moving the page;
* **exclude a paragraph whose box is inside or beside a `wps:txbx` / VML / `v:shape` carrier**, which
  is `410`/`411`'s construct, and the two documents that pay 85 and 98 points for it.

On that scope the certificate family returns to baseline and the mechanism still applies to the
mid-page body lines that carry the accumulating `med_dy` (median +10.10 pt, 40 of 47 laid too low).
The measurement that decides it is the same one used here — 244 copies, `measure_doc`, diff against
`RANKING.csv` — and it costs one run.

## 7. Reproducing every number here

```bash
python3 tools/p2w-bench/corpus-convert.py --ensure -j 6      # 244 converted, 3.0 min
python3 tools/p2w-bench/gverify.py --report                 # 244 verified, 21 clean, 0 refused
python3 tools/p2w-bench/pending.py                          # 177

# the Google leg, one live round trip per arm
python3 tools/p2w-bench/gmeasure.py --drive <control.docx> <s3key> --as 415_inline_images
P2W_LINEBOX=1 python3 tools/p2w-bench/linebox.py <variant.docx>
python3 tools/p2w-bench/gmeasure.py --drive <variant.docx> <s3key> --as 415_inline_images
python3 tools/p2w-bench/dy.py p2w/corpus/415_inline_images.pdf p2w/exp/<render>.pdf
python3 tools/p2w-bench/verify_google.py p2w/corpus/415_inline_images.pdf <render> --docx <arm.docx>

# the LibreOffice leg, corpus-wide
python3 /scratch/work/lo_measure.py     # 114 measured, 11 better / 32 worse / 19 identical
```
