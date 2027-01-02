# 18_displacement — the no-`rPr` / inherited-11-pt line box: census, effect, verdict

**Date:** 02 Jan 2027 · **Engine in tree:** `67b6838169db6e7a` · **Corpus:** 244 documents built by
`tools/p2w-bench/corpus-convert.py --all` into `/scratch/work/p2w/out` · **Verdicts:**
`benchmarks/gverify/<name>.json` (244 files). Read-only: nothing was modified, committed or pushed.

---

## 0. The construct, verified in the built file

`365_recipe_card.docx`, `word/document.xml`, numbered-list METHOD item 1 (verbatim, runs in order):

```xml
<w:p><w:pPr><w:tabs><w:tab w:val="left" w:pos="1080"/></w:tabs><w:snapToGrid w:val="0"/>
<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="85" w:after="0"
           w:line="240" w:lineRule="auto"/>
<w:ind w:left="800" w:right="0" w:firstLine="0"/></w:pPr>
<w:r><w:rPr><w:rFonts w:ascii="DejaVuSans" .../><w:b/><w:sz w:val="17"/><w:szCs w:val="17"/></w:rPr>
     <w:t xml:space="preserve">1.</w:t></w:r>
<w:r><w:t xml:space="preserve"> </w:t><w:tab/></w:r>   <!-- NO <w:rPr> -->
<w:r><w:rPr><w:rFonts w:ascii="DejaVuSerif" .../><w:sz w:val="17"/></w:rPr>
     <w:t xml:space="preserve">Mix the grated paneer, ...</w:t></w:r></w:p>
```

`word/styles.xml` docDefaults: `<w:rFonts w:ascii="Calibri"/><w:sz w:val="22"/>` — **11 pt**, in
**all 244** built documents (the only docDefaults size the corpus carries).

So on the line Google lays:

| quantity | value |
|---|---|
| largest run size on the line (the rPr-less run, inherited) | 11 pt |
| Google line box the paragraph actually gets | 11 x 1.1499 = **12.65 pt** |
| line box the engine solved `w:before` against (declared 8.5 pt) | 8.5 x 1.1499 = **9.77 pt** |
| over-advance | **2.875 pt / affected line** |

Checked against the real Google render in
`tools/p2w-bench/FINDINGS/18_dd365-render-01-REAL-GOOGLE-RENDER-OF-365-RECIPE-CARD-02JAN-agent.md`:
the ten METHOD baselines pitch 12.66 pt in the render against 11.47 pt in the source, the extra
2.98 pt landing once per numbered item (model 2.875, +3.7 %). The model used below is the
measured step of 2.875 pt per affected paragraph, charged to that paragraph's own line and to
every line below it.

---

## 1. CENSUS — 30 of 244 documents, 55 paragraphs

Definition applied (literal, as asked): a `<w:p>` whose `w:spacing` carries
`w:lineRule="auto"`, containing **at least one `<w:r>` with no `<w:rPr>` at all**, where the
docDefaults size (11 pt) is **greater than every `w:sz` declared anywhere in that paragraph**
(pPr `rPr` and all run `rPr`).

| corpus | count |
|---|---|
| documents scanned | 244 |
| `lineRule="auto"` paragraphs, corpus total | 4 583 |
| ... containing at least one rPr-less run | 202 |
| ... of those, where the inherited 11 pt is larger than every declared size | **55** |
| **documents carrying >= 1 such paragraph** | **30** |

A broader reading (any run with no `w:sz`, rPr present or not) gives **the same 55 paragraphs /
30 documents** — in this corpus every run that lacks `w:sz` also lacks `w:rPr` entirely.

### 1.1 The 55 paragraphs are two different things

| what the rPr-less run contains | paragraphs | documents |
|---|---|---|
| text (a space, optionally + `<w:tab/>`) — **the construct** | **15** | **9** |
| a floating `<w:drawing><wp:anchor .../>` and no text | 40 | 22 |

Only the first is a line box. An anchored drawing sits out of the text flow: it lays no baseline
and no line height, so the 11 pt it inherits cannot enlarge a line. Scope **A** below is the
literal census (55 paragraphs, 30 documents); scope **B** is the construct that can move a line
(15 paragraphs, 9 documents). Both are carried through the effect analysis so the verdict does
not depend on that judgement.

### 1.2 Per-document census

| document | affected paras (all) | of which space-run (scope B) | of which anchor-run | inherited pt | declared pt | Delta pt/line | total Delta pt |
|---|---|---|---|---|---|---|---|
| `041122-Account_Opening_Form` | 7 | 1 | 6 | 11.0 | 1.0 | 11.499 | 80.49 |
| `Account_Opening_Form_Fillable_filled` | 7 | 1 | 6 | 11.0 | 1.0 | 11.499 | 80.49 |
| `Prakashan_Print_Fidelity_Handbook` | 5 | 1 | 4 | 11.0 | 6.5, 7.0 | 4.6, 5.175 | 23.57 |
| `mutual-fund-statement` | 2 | 0 | 2 | 11.0 | 10.5 | 0.575 | 1.15 |
| `electricity-bill` | 1 | 0 | 1 | 11.0 | 10.5 | 0.575 | 0.57 |
| `eq-mixed-06` | 1 | 1 | 0 | 11.0 | 10.5 | 0.575 | 0.57 |
| `350_question_paper` | 1 | 0 | 1 | 11.0 | 10.0 | 1.15 | 1.15 |
| `landscape-page-inside-portrait-document` | 1 | 0 | 1 | 11.0 | 10.0 | 1.15 | 1.15 |
| `academic-paper-ieee-2col-abstract` | 2 | 1 | 1 | 11.0 | 7.0, 7.5 | 4.025, 4.6 | 8.62 |
| `eq-integral-04` | 3 | 3 | 0 | 11.0 | 10.5 | 0.144, 0.355, 0.359 | 0.86 |
| `eq-fraction-03` | 1 | 1 | 0 | 11.0 | 10.5 | 0.359 | 0.36 |
| `eq-display-02` | 1 | 1 | 0 | 11.0 | 10.5 | 0.575 | 0.57 |
| `journal-2col-with-footnotes` | 1 | 0 | 1 | 11.0 | 8.0 | 3.45 | 3.45 |
| `351_omr_answer_sheet` | 1 | 0 | 1 | 11.0 | 10.0 | 1.15 | 1.15 |
| `332_bom_on_drawing` | 1 | 0 | 1 | 11.0 | 8.0 | 3.45 | 3.45 |
| `330_cad_drawing_sheet` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `legal-pleading-us-02` | 1 | 0 | 1 | 11.0 | 10.0 | 1.15 | 1.15 |
| `382_architecture_diagram` | 1 | 0 | 1 | 11.0 | 8.0 | 3.45 | 3.45 |
| `406_passport_mrz_page` | 1 | 0 | 1 | 11.0 | 10.0 | 1.15 | 1.15 |
| `403_crossword_puzzle` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `script-tamil-01` | 1 | 0 | 1 | 11.0 | 10.5 | 0.575 | 0.57 |
| `312_affidavit_stamp_paper` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `318_court_summons_form` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `365_recipe_card` | 5 | 5 | 0 | 11.0 | 8.5 | 2.875 | 14.38 |
| `table-of-contents-dot-leaders` | 1 | 0 | 1 | 11.0 | 7.5 | 4.025 | 4.03 |
| `394_map_with_legend` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `30_mixed_font_sizes_one_baseline_txtpos` | 1 | 0 | 1 | 11.0 | 9.0 | 2.3 | 2.30 |
| `58_header_rule_footer_rule` | 2 | 0 | 2 | 11.0 | 8.0 | 3.45 | 6.90 |
| `12_stamp_across_page_break` | 1 | 0 | 1 | 11.0 | 8.0 | 3.45 | 3.45 |
| `334_patent_document` | 1 | 0 | 1 | 11.0 | 8.0 | 3.45 | 3.45 |

Delta = (11.0 - declared) x 1.1499, times `w:line`/240 where the paragraph is in the floor branch
(`w:line` 150/148 on `eq-fraction-03` / `eq-integral-04`, which is why their Delta is 0.36/0.14-0.36
rather than 0.575).

---

## 2. EFFECT on 18_displacement

Method: every stored `out_runs` entry (`dy`, `size`, `text`) was mapped back to its `<w:p>` in
`word/document.xml` by text (ambiguous repeats resolved by monotone `dy` order), the cumulative
Delta of the affected paragraphs at or above it was subtracted from `dy`, and the run re-scored
against `18_displacement`'s own rule (`verify_google.py:6512-6555`): tolerance
`min(max(0.35*size,1.5),4.5)`, page fails if `n_out > max(2, ceil(0.05*runs))` or `n_out == runs`
or `max|dy|/tol > 2.0`.

| document | n_out now | listed out_runs | budget (min over failing pages) | out after, scope A | out after, scope B | cleared B | verdict after fix (scope B) |
|---|---|---|---|---|---|---|---|
| `041122-Account_Opening_Form` | 837 (top-40 only) | 40 | 2 | 40 | 40 | 0 | fails (unchanged) |
| `Account_Opening_Form_Fillable_filled` | 827 (top-40 only) | 40 | 2 | 40 | 40 | 0 | fails (unchanged) |
| `Prakashan_Print_Fidelity_Handbook` | 611 (top-40 only) | 40 | 2 | 40 | 40 | 0 | fails (unchanged) |
| `mutual-fund-statement` | 249 (top-40 only) | 40 | 5 | 40 | 40 | 0 | fails (unchanged) |
| `electricity-bill` | 118 (top-40 only) | 40 | 7 | 40 | 40 | 0 | fails (unchanged) |
| `eq-mixed-06` | 109 (top-40 only) | 40 | 10 | 40 | 40 | 0 | fails (unchanged) |
| `350_question_paper` | 95 (top-40 only) | 40 | 5 | 40 | 40 | 0 | fails (unchanged) |
| `landscape-page-inside-portrait-document` | 92 (top-40 only) | 40 | 2 | 40 | 40 | 0 | fails (unchanged) |
| `academic-paper-ieee-2col-abstract` | 83 (top-40 only) | 40 | 2 | 40 | 40 | 0 | fails (unchanged) |
| `eq-integral-04` | 80 (top-40 only) | 40 | 9 | 40 | 40 | 0 | fails (unchanged) |
| `eq-fraction-03` | 74 (top-40 only) | 40 | 7 | 40 | 40 | 0 | fails (unchanged) |
| `eq-display-02` | 69 (top-40 only) | 40 | 8 | 40 | 40 | 0 | fails (unchanged) |
| `journal-2col-with-footnotes` | 66 (top-40 only) | 40 | 4 | 40 | 40 | 0 | fails (unchanged) |
| `351_omr_answer_sheet` | 65 (top-40 only) | 40 | 4 | 40 | 40 | 0 | fails (unchanged) |
| `332_bom_on_drawing` | 48 (top-40 only) | 40 | 3 | 40 | 40 | 0 | fails (unchanged) |
| `330_cad_drawing_sheet` | 37 | 37 | 2 | 37 | 37 | 0 | fails (unchanged) |
| `legal-pleading-us-02` | 33 | 34 | 2 | 33 | 34 | 0 | fails (unchanged) |
| `382_architecture_diagram` | 28 | 28 | 2 | 28 | 28 | 0 | fails (unchanged) |
| `406_passport_mrz_page` | 28 | 28 | 2 | 28 | 28 | 0 | fails (unchanged) |
| `403_crossword_puzzle` | 23 | 23 | 2 | 23 | 23 | 0 | fails (unchanged) |
| `script-tamil-01` | 23 | 23 | 2 | 23 | 23 | 0 | fails (unchanged) |
| `312_affidavit_stamp_paper` | 22 | 22 | 2 | 22 | 22 | 0 | fails (unchanged) |
| `318_court_summons_form` | 22 | 22 | 2 | 21 | 22 | 0 | fails (unchanged) |
| `365_recipe_card` | 17 | 17 | 3 | 6 | 6 | 11 | fails (unchanged) |
| `table-of-contents-dot-leaders` | 17 | 17 | 4 | 0 | 17 | 0 | fails (unchanged) |
| `394_map_with_legend` | 14 | 14 | 2 | 14 | 14 | 0 | fails (unchanged) |
| `30_mixed_font_sizes_one_baseline_txtpos` | 13 | 13 | 2 | 6 | 13 | 0 | fails (unchanged) |
| `58_header_rule_footer_rule` | 11 | 11 | 2 | 11 | 11 | 0 | fails (unchanged) |
| `12_stamp_across_page_break` | 0 | 2 | - | 0 | 2 | 0 | no failing page |
| `334_patent_document` | 0 | 1 | - | 0 | 1 | 0 | no failing page |

`listed out_runs` is capped at 40 per document by the instrument (`out_runs = [...][:40]`), so
for the 15 documents with `n_out > 40` the recompute covers only the 40 largest displacements;
their `n_out` stays far above budget either way.

### 2.1 Does ANY document go clean? No.

| solo-18 document in the touched set | n_out now | budget | n_out after (scope B) | still fails 18_displacement? |
|---|---|---|---|---|
| `365_recipe_card` | 17 | 3 | 6 | **yes** |
| `electricity-bill` | 118 | 7 | 118 | **yes** |
| `landscape-page-inside-portrait-document` | 92 | 5 | 92 | **yes** |

3 of the corpus's **44** solo-18 documents are touched at all; none of the three moves to clean,
and 0 of the 244 documents change their `18_displacement` verdict in scope B.

The one document that moves is `365_recipe_card`: 17 out -> 6 out (11 cleared), against a budget
of 3. The six that remain are four unaffected ingredient-table runs (dy +4.03, +4.03, +3.31,
+3.31), the `METHOD` heading (dy -3.09, above the first affected paragraph, shift 0) and the
last line `minutes. Serve hot with naan.` at +3.05 — 0.07 pt outside its 2.975 pt tolerance.

Under scope A one document would gain the check outright: `table-of-contents-dot-leaders`
17 -> 0 out against a budget of 4, its worst run landing at ratio 0.48. It still fails
`47_margins`, so it does not go clean — and the mechanism it would need (a floating
`<wp:anchor>` run setting an 11 pt line box) is exactly the one I do not believe holds.

### 2.2 Does any CLEAN document gain a failing check? No (on everything that is observable).

48 documents are clean (`failed == []`). Exactly **one** of them is in the touched set:
`334_patent_document` (1 affected paragraph, an anchor-run, Delta 3.45 in scope A, 0 in scope B).
Its single stored out-run (on a page that already passes) sits at dy +3.97 and moves to +0.52 in
scope A — still inside tolerance, ratio 0.21 -> 1.20 is not reached; in scope B nothing moves at
all. `12_stamp_across_page_break` (fails 2 other checks, n_out 0) also clears its 2 listed runs
and gains nothing.

The residual risk that the stored verdicts cannot close: `out_runs` lists only runs **already**
out. A run at, say, dy -1.5 (inside its 2.975 pt tolerance) is invisible, and after a shift of
Delta it lands at -(1.5 + Delta). For `365_recipe_card` this is not hypothetical — the item-1
line `1. Mix the grated paneer, ...` is at dy **-0.42** in the real render, is not in `out_runs`,
and lands at **-3.30** after the fix: a newly failing run the instrument cannot see.

---

## 3. SAFETY — the fix over-corrects

The engine's compensation is `w:before = (before + line) - boxTw` with `boxTw = 1.1499 x 8.5`
= 9.77 pt (`DocxWriter.java:880-1054`). Correcting the *construct* by giving the rPr-less run an
explicit `<w:sz w:val="17"/>` shrinks Google's box to 9.77 pt and therefore removes the whole
2.875 pt — but the page drew that line at **11.47 pt**, not at 9.77. The predicted dy goes
negative.

`365_recipe_card`, predicted dy per METHOD line from the real render baselines (render - source),
after subtracting the cumulative Delta (2.875 per affected item):

| line | source y | render y | dy now | shift | dy after fix | out after? |
|---|---|---|---|---|---|---|
| 1. Mix the grated paneer, ... | 354.00 | 353.58 | -0.42 | 2.875 | **-3.29** | **yes** |
| ginger-garlic paste. Knead into ... | 365.47 | 366.24 | +0.77 | 2.875 | **-2.10** | no |
| 2. Deep fry the balls ... | 382.95 | 386.70 | +3.75 | 5.750 | **-2.00** | no |
| paper. | 394.42 | 399.36 | +4.94 | 5.750 | **-0.81** | no |
| 3. For the gravy, heat oil ... | 411.90 | 419.83 | +7.93 | 8.625 | **-0.70** | no |
| cook for 6 minutes. | 423.37 | 432.49 | +9.12 | 8.625 | **+0.49** | no |
| 4. Add cream, garam masala ... | 440.85 | 452.96 | +12.11 | 11.500 | **+0.61** | no |
| minutes. | 452.32 | 465.62 | +13.30 | 11.500 | **+1.80** | no |
| 5. Add the koftas, ... | 469.80 | 486.09 | +16.29 | 14.375 | **+1.91** | no |
| minutes. Serve hot with naan. | 481.27 | 498.75 | +17.48 | 14.375 | **+3.11** | **yes** |

- Before the fix 8 of these 10 lines are out; after it **2** are out, on *opposite* sides: the
  first METHOD item goes to **-3.29** (0.2 pt past the page's own -3.09 METHOD-heading offset)
  and the last line stays out at **+3.11** (+3.05 on the stored verdict's rounded 17.42).
- Delta 2.875 sits just inside the run's own tolerance (2.975) at 8.5 pt type, which is why the
  over-correction there is marginal (-3.29 against 2.975: 0.3 pt out). At the smaller declared
  sizes in scope B the Delta exceeds the tolerance outright: `Prakashan` 5.18 vs 2.27,
  `academic-paper` 4.02 vs 2.62, `041122` 11.50 vs 1.50. Any such line that is currently within
  tolerance is pushed straight out the other side.
- The page-level offset the fix does not touch: the `METHOD` heading already sits at dy -3.09
  with shift 0. Removing the construct lands the items on that same offset, not on the source.

**The construct is a real 2.88 pt/line over-advance, and correcting the pitch the way the brief
describes (drop to 8.5 x 1.1499) is a wash: it buys 11 of 17 out-runs on one document and costs
the same document its first item line, because the page's pitch is 11.47 pt and 9.77 pt is 1.70 pt
short. The exact repair, if this is ever built, is the other direction: solve `w:before` against
the box the reader will actually lay (1.1499 x 11 = 12.65 pt, i.e. the inherited size), not
against the declared 8.5 pt — that keeps `advance == before + line` to the twip with no
over-correction. That is an engine change in `DocxWriter.spacing()`, not an `rPr` patch.**

---

## 4. Verdict: **DO NOT BUILD**

| test | result |
|---|---|
| construct verified in the built .docx | yes — 365_recipe_card item 1, and 54 more |
| documents touched (literal census) | **30 of 244** |
| paragraphs touched | **55** |
| documents touched where the rPr-less run is text and can set a line box | **9 of 244** (15 paragraphs) |
| solo-18 documents cleared | **0** (3 touched: 365_recipe_card, electricity-bill, landscape-page-inside-portrait-document — all still fail) |
| any document's 18_displacement verdict flipped | **0 of 244** |
| clean documents (48) that gain a failing check | **0** (only `334_patent_document` is touched and it stays clean) |
| best single-document gain | 365_recipe_card 17 -> 6 out, budget 3 — still fails, and 1 unseen run goes out |
| over-correction | yes: predicted dy goes negative (365 item 1: -0.42 -> -3.30) because 9.77 pt against a source 11.47 pt is 1.70 pt short |

**Do not build it.** The construct is real and correctly measured, but its blast radius is 9
documents, its largest single effect leaves the only mover still failing (6 out against a budget
of 3), it clears no solo-18 document, and the stated repair over-corrects by construction: the
engine's `w:before` was solved against a 9.77 pt box while the page's own pitch is 11.47 pt.
Spending a rung on an rPr patch buys a partial correction on one document and adds a new
failure mode (lines pushed above their source baseline) to every document whose Delta exceeds
the run tolerance — 5 of the 9 in scope B. If the class is to be worked at all, the entry point
is the `w:before` solve, not the run properties.

---

## 5. What is measured and what is not

- **Measured:** the census over all 244 built `word/document.xml` + `word/styles.xml`; the
  per-paragraph Delta and its scope; the recompute of `18_displacement` from the stored
  `out_runs` under the stated Delta model; the predicted dy of the 10 METHOD lines of
  365_recipe_card from the real Google render baselines recorded on 02 Jan.
- **Not measured:** the fix was never rendered in Google — this is a recompute from stored
  verdicts, not a new Google render, so no verdict here is a Google-measured one.
- **Not measurable from the store:** runs that are inside tolerance today (they are not in
  `out_runs`), so the newly-failing count is a lower bound wherever a shift is applied. The one
  such run that the real render exposes (365 item 1) does go out.
- **Instrument cap:** `out_runs` holds at most 40 entries per document, so the 15 documents with
  `n_out > 40` are recomputed on their 40 largest displacements only.
- **Judgement, stated as such:** treating a floating `<wp:anchor>` run as not laying a line box
  is my reading of OOXML/Google behaviour, not a measurement. It is why scope B exists beside
  scope A; under scope A two more documents move (`table-of-contents-dot-leaders` 17 -> 0 out,
  `30_mixed_font_sizes_one_baseline_txtpos` 13 -> 6) and neither changes a verdict either.

