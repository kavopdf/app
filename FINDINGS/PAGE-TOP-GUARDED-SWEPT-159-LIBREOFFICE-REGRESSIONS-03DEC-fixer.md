# The page-top carrier, swept: 159 LibreOffice regressions, and the proxy cannot see the defect it fixes

**03 Dec 2026 · fixer · engine `e2e92d44fae74de4` → `b4732e49b5588163`, txt `6c932780c45671c4` → `9769e114727c6720`**

This is the regression sweep the 03 Dec 00:18 run left unmeasured. It said, in its own words:
"**No regression sweep.** `score-slice.py` is ~43 min and `regress.py --stamp --only docx` needs it; the
slot ended first. Two documents clean is measured; 'no document got worse' is **not**." It is measured
now, and the answer is no: the guarded carrier may not land.

## What was done

    git apply PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch     # 95 insertions, 11 deletions, DocxWriter only
    bash tools/p2w-bench/pod-prep.sh                          # engine rebuilt, 244/244 converted
    python3 tools/p2w-bench/score-slice.py --until-done ...    # 7 slices, 243/243 scored
    python3 tools/p2w-bench/rank.py
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

The patch is live in the output, not just in the source: `412_page_labels_roman.docx` at HEAD has
`<w:pgMar w:top="0" .../>`; on the patched engine it has `<w:pgMar w:top="1227" .../>` (1227 twips =
61.35 pt, and the store's `med_dy` for that document is **-61.0**). The page-top gap moved out of the
first paragraph's `w:before` (`w:before="0"` there now) and into the section margin, which is what the
patch claims to do.

## The blast radius is the whole corpus, not two documents

Every one of the 244 converted `.docx` was read back and its `w:pgMar w:top` collected:

| `w:pgMar w:top` | documents |
|:--|--:|
| `"0"` (untouched by the patch) | **18** |
| non-zero (patch fires) | **226** |

So the two documents the patch was claimed for are not the population. The gap is document-wide and
almost every PDF in the corpus has one. A change that rewrites the top margin of 226 documents is not a
two-document change and cannot be signed off by measuring two documents - which is exactly why the sweep
was needed rather than argued.

## The measurement

`regress.py --check` on the patched engine, full corpus:

    docx: 159 REGRESSION(S)
    txt : no document worse than baseline
    REFUSED. This commit would land a regression or an unmeasured engine.

Eight of the 159, as `share@5` before → after, read from `benchmarks/RANKING.csv`:

| document | before | after |
|:--|--:|--:|
| `41_coloured_headings_white_bg` | 2.16 | **96.30** |
| `marksheet-subject-left-marks-right` | 2.15 | **43.82** |
| `74_balance_sheet_indented_subitems` | 4.80 | **63.97** |
| `salary-slip-factory-wages` | 35.15 | **73.05** |
| `56_table_indented_from_margin` | 4.13 | **35.93** |
| `38_faux_bold_italic_synthesised` | 1.86 | **26.54** |
| `318_court_summons_form` | 0.00 | **26.90** |
| `300_prescription_rx` | 0.51 | **7.52** |

159 of 243 documents got worse on the proxy. Non-negotiable 3 has no override, so the patch was reverted,
`app/` and `benchmarks/` returned to HEAD, the corpus re-converted on `e2e92d44fae74de4`, and
`regress.py --check` re-run to confirm **PASS - nothing got worse in both formats, and the table matches
this engine.**

## The part that matters more than the refusal

**The LibreOffice leg cannot see the defect this patch fixes, and it is the leg that refuses it.**

- In **Google**, the 00:18 run measured `412_page_labels_roman` and `416_many_tiny_pages` going
  **40/42 → 42/42**, with `18_displacement` and `27_text_off_page` clearing. That is the renderer the
  user opens.
- In the **LibreOffice** store, `412_page_labels_roman` is **`clean`, `share@5` 0.0, `share@1` 0.0** both
  before and after the patch. The proxy scores a 61 pt page-top gap as a perfect document, on both sides
  of the change.

So on this construct the two renderers disagree about whether the document is broken at all, and the one
that cannot see the defect is the one with a veto. That is not a bug in the gate's arithmetic - it is the
gate being asked to referee a defect outside its field of view, and it is the actual blocker. Until that
is resolved, no page-top fix can land however well it renders in Google.

## What the next run gets

1. **The number it did not have:** the guarded carrier costs 159 LibreOffice documents and buys 2 Google
   documents. Both measured, not argued.
2. **A falsifiable next question:** is `41_coloured_headings_white_bg` 2.16 → 96.30 a *real* LO
   regression (the section margin pushing content down in Word too) or an artefact of how the proxy
   places a section margin? Render that one document in Google on the patched engine and compare. If
   Google also moves it, the carrier is genuinely wrong and the class is closed. If Google keeps it at
   42/42 while LO says 96.30, the LO leg must stop gating the `w:pgMar` carrier - and that decision needs
   the user's rule, not a fixer's.
3. **`18_displacement`'s real reach, from the agent RCA in this run:** of the 122 documents failing it,
   only **6** fail geometry alone with faces Google actually carries (`22_invoice_four_columns_txtpos`,
   `23_timetable_grid_txtpos`, `30_mixed_font_sizes_one_baseline_txtpos`,
   `42_table_coloured_header_alternating_rows`, `35_four_typefaces_one_page`, and `412`). The other 15
   geometry-only documents are DejaVu-set and the offset is the substitute face, not the engine's pitch.
   The class's 51.8-document leverage is not reachable; its reachable population is 6.
4. **The 82 "regressions" in `report.py` are not a regression set.** They are LibreOffice-only, against a
   15 Nov baseline that records no engine, and `regress.py` already freezes them as debt (84 frozen).
   Across the 82: 20 gained a Google check, 31 cleared, 12 are Google-clean today - net **-31**
   check-instances. They should not be quoted as documents that got worse.
