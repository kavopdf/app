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

## 5. The LibreOffice leg — measured on the WHOLE corpus, and it does NOT hold

The panel lesson from `rowgap.py` is repeated here, so every one of the 244 documents was measured,
not a sample: the pass applied to a copy of each **already-built** `.docx` (pure XML, no
reconversion) and scored with the pipeline's own LO instrument (`benchmarks/p2w.py measure_doc`)
against the baseline `share5` in `RANKING.csv`. Both forms of the arm, on the same 244 copies:

| arm | documents changed | measured | BETTER | WORSE | IDENTICAL |
|---|---:|---:|---:|---:|---:|
| tier 1 + tier 2 (as built) | 135 | 134 | 25 | **78** | 31 |
| **tier 1 only** (no margin change) | 135 | 134 | 21 | **76** | 37 |

One document could not be measured in each pass; every other changed document has a number. The
worst, none of them marginal, and the two arms make **different** documents worst:

| document | share5 off -> on (tier 1 + 2) | share5 off -> on (tier 1 only) |
|---|---:|---:|
| `371_experience_certificate` | 0.00 -> **79.90** | 0.00 |
| `script-mixed-indian-07` | 13.37 -> **88.87** | 13.37 -> **90.62** |
| `05_round_company_seal_curved_text` | 0.78 -> **54.76** | 0.78 |
| `318_court_summons_form` | 0.00 -> **42.64** | 0.00 |
| `305_vaccination_certificate` | 0.75 -> **41.53** | 0.75 |
| `352_certificate_ornate_border` | 6.32 -> **40.18** | 6.32 |
| `script-devanagari-heavy-08` | — | 1.69 -> **93.04** |
| `script-telugu-03` | — | 3.67 -> **80.54** |
| `411_nested_xobject_transforms` | 0.00 -> **8.58** | 0.00 -> **98.33** |
| `413_tagged_pdf_actualtext` | — | 0.38 -> **98.63** |
| `414_transparency_softmask` | — | 0.00 -> **98.01** |
| `410_form_xobject_reused` | 0.00 -> **3.49** | 0.00 -> **85.50** |

Three things are measured here and none of them is an inference:

1. **Tier 2 is the whole of the certificate and form damage.** Re-run with `pages=None` (tier 1
   only) `371` 79.90 -> 0.00, `318` 42.64 -> 0.00, `305` 41.53 -> 0.75, `352` 40.18 -> 6.32,
   `13_stamp` 17.71 -> 0.01 — every one back to its baseline to two decimals. On pending row 1
   (`05_round_company_seal_curved_text`) the same pair reads 0.78 control / 0.78 tier 1 /
   **54.76** tier 2.
2. **Tier 1 is not neutral either, and it is worst on the scripts and the tagged-PDF forms**:
   `script-devanagari-heavy-08` 1.69 -> 93.04, `script-telugu-03` 3.67 -> 80.54,
   `script-bengali-02` 2.84 -> 83.43, `413_tagged_pdf_actualtext` 0.38 -> 98.63. So removing tier 2
   does not rescue the arm — it trades one set of 30-point losses for another.
3. **The transform's central assumption is wrong.** It was built on "the baseline sits at the box's
   bottom edge, so `before' + L' == before + L` leaves every baseline where it was". That is true in
   Google, which is why the 415 measurement is clean, and it is **not** true in LibreOffice, which is
   why 76 of 134 documents move — by up to 98 points. The one document where the two agree is the one
   the arm was designed on.

So the honest statement is: **the mechanism is real and proven in Google; no form of the arm built
here is LO-neutral, so nothing is enabled.** It is landed dormant and it moves no document.

## 5b. The narrowing was tried and measured: a third form, and the constant it exposes

The 76-of-134 result has a cause that is a **code defect**, not only a wrong premise: the first form
raised the box **unconditionally** and clamped the payment at whatever `before` held. A paragraph with
`before="0"` — every tightly-set body line, and the whole of the Indic scripts — therefore kept the
bigger box and passed the surplus on to everything below it, which is the whole of the 80-to-98-point
losses on `script-devanagari-heavy-08`, `script-telugu-03` and `413_tagged_pdf_actualtext`.

**Third form, measured: raise the box only where `before` can pay the whole surplus, and leave every
other paragraph completely alone.** 112 of 244 documents still change. LO leg, whole corpus:

| form | changed | measured | BETTER | WORSE | IDENTICAL | worst |
|---|---:|---:|---:|---:|---:|---|
| tier 1 + tier 2 | 135 | 134 | 25 | 78 | 31 | 0.00 -> 79.90 |
| tier 1 only, clamped | 135 | 134 | 21 | 76 | 37 | 0.38 -> 98.63 |
| **payable only** | 112 | 111 | 21 | **53** | 37 | 19.50 -> 34.17 |

The catastrophic losses are gone — the worst is now +14.67 rather than +98 — and 21 documents still
improve. It is still not landable, and the residual is one constant.

**Measured, `415_inline_images`, two LibreOffice renders of the same document, `dy.py` against the
source:**

| render | line 1 dy | line 2 dy |
|---|---:|---:|
| control | +3.08 | +3.09 |
| payable-only variant | +3.08 | **+0.69** |

Only line 2 was changed by that form (`w:before` 387 -> 147, `w:line` 13 -> 253, so
`before + line = 400` to the twip). LibreOffice moved it **up by 2.40 pt**, which means it advanced
that line by **205 twips (10.25 pt)**, not the 253 declared — i.e. **LibreOffice clamps an exact line
box to about 0.93 x the font size (the ascent), while Google floors it at 1.15 x**. The two renderers
disagree about the same property, in opposite directions, and one number cannot satisfy both.

That is the quantity the next run must pin per size, and it is a single-document measurement: two LO
renders per size, `dy.py`, one number each. With LO's clamp known, the payment can be split — LO's
part out of `w:before`, Google's extra out of something that moves glyphs rather than the cursor.

## 6. The next move, named

The mechanism is worth keeping and the construct is wrong. What is established:

* **Google charges an exact line box a floor of `1.15 x` the font size.** That number is measured on
  a live render and it is the explanation for a whole family of `18_displacement` losses — it is
  what makes a page laid too LOW accumulate downward, paragraph by paragraph.
* **Raising the box is not the way to pay it.** LibreOffice's exact-line box is not bottom-anchored,
  so every form of "grow the box, shrink the gap" moves the page in the renderer that was correct.

What is left is a construct that leaves the line box **exactly as it is** and moves the ink instead:
`w:position` (a raised/lowered baseline) is the only paragraph property in OOXML that moves a run
inside an unchanged box. The measurement that decides it is the same pair used here — one live
Google render per arm on `415_inline_images` (control 41/42, target 42/42), then 244 copies through
`measure_doc` against `RANKING.csv`. Anything that changes `w:line`, `w:before` or `w:pgMar` has now
been measured and does not work.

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
python3 /scratch/work/lo_measure.py     # tier 1 + 2: 134 measured, 25 better / 78 worse / 31 identical
python3 /scratch/work/lo_measure_t1.py  # tier 1 only: 134 measured, 21 better / 76 worse / 37 identical
python3 /scratch/work/lo_measure_pay.py # payable only: 111 measured, 21 better / 53 worse / 37 identical
```
