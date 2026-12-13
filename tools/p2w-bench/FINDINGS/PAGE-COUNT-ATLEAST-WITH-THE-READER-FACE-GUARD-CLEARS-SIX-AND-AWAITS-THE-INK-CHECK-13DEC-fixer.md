# PAGE COUNT, 13 DEC, arm 2 — the atLeast construct with the READER-FACE guard clears SIX Google refusals and moves no LibreOffice page count. It still cannot land: the ink check was not run in this slot.

Fixer slot 22:59 IST, 13 Dec 2026. Engine `a8562a56bb5e7cb3` at HEAD. Stage A. Second arm of the
run; the first (the predictor arm) is in
`PAGE-COUNT-THE-13-RE-MEASURED-THE-PREDICTOR-REFUTED-AND-THE-GAP-THAT-GOOGLE-REPEATS-13DEC-fixer.md`.

Patch: `FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch` (261 lines, applies cleanly to
`a8562a56b`). It is `atleast-line-rule-13DEC-fixer.patch` with **`naturalEm` replaced** by a per-family
table of the height the READER lays — the exact fix the 13 Dec finding asked for.

## The change

`lineRule="atLeast"` with the drawn pitch as `w:line` is the one construct both renderers expand to
`max(natural, w:line)`, so where the pitch is at least the reader's own line height, both lay the
pitch and Google's per-line overrun is zero. The guard decides when that is true, and the previous
arm asked the **PDF's font descriptor** — which for Noto Serif Devanagari reads ~1.1–1.2 em while
both readers lay **1.555 em**. This arm asks the family the `w:rFonts` names:

    Indic (devanagari/kannada/telugu/bengali/malayalam/tamil/gujarati/gurmukhi/oriya/odia/sinhala,
    Noto Serif, Noto Sans)          1.555
    Liberation Serif / Times        1.277
    Liberation Sans / Arial / Helvetica / DejaVu   1.164
    anything unmeasured             1.20
    the PDF descriptor is still read, as a FLOOR, never as the answer

## The measurement — 19 refused documents, both legs

Built, converted, LibreOffice-rendered locally, and every document rendered through Drive with a
unique name (`<stem>__al13dec`, branch `gverify-stage-13dec-al`), one round trip each.

**Google, HEAD → arm** (HEAD from the store, re-measured today on the tree engine for 13 of them):

| document | source | Google HEAD | Google arm | |
|---|---:|---:|---:|---|
| 363_warranty_card | 1 | 2 | **1** | CLEARED |
| 59_landscape_mixed_portrait | 2 | 3 | **2** | CLEARED |
| bus-timetable-station-left-times-right | 1 | 2 | **1** | CLEARED |
| price-list-2col-dense-right-aligned | 1 | 2 | **1** | CLEARED |
| price-list-right-aligned-amounts | 1 | 2 | **1** | CLEARED |
| script-devanagari-heavy-08 | 1 | 2 | **1** | CLEARED |
| 300_prescription_rx, 330_cad_drawing_sheet, 401_trifold_brochure, eq-matrix-05, itr-computation-with-slab-table, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline | | 2 | 2 | unchanged |
| 041122-Account_Opening_Form | 9 | 14* | 14 | unchanged |
| Account_Opening_Form_Fillable_filled | 9 | 14* | 14 | unchanged |
| Prakashan_Print_Fidelity_Handbook | 10 | 19* | 19 | unchanged |

\* the store says 12 / 12 / 13 for those three. That is the **stale cache** the 13 Dec finding
documents: a clean build of the tree's engine gives 14 / 14 / 19 (measured by the previous run, and
by this arm). **This run's own HEAD control for those three did not complete** — the Drive upload
returned no file id twice, so the control is the previous run's number and the arm's number agreeing,
not a control this run took. Say so; do not present it as this run's measurement.

**Google: 6 cleared, 13 unchanged, 0 worse.**
**LibreOffice: 0 page-count movements on all 19** — 041122 10, Fillable 10, Prakashan 10,
78_mixed_english_devanagari_line 2, legal-indian-court-03 3, newsletter 2, newspaper 2,
script-tamil-01 2, and every cleared document 1 where the source is 1. Exactly HEAD's seven refusals,
no more and no fewer.

## Why it is not landed

The commit gate is `regress.py --check` on the **full corpus**, and its ink half — `share@5` must not
rise for any document — was not measured in this slot. It is the half that refused the previous arm
(20 documents worse in LibreOffice: script-devanagari 1.69 → 47.62, script-kannada-05 8.47 → 50.81,
script-telugu-03 3.67 → 42.70, script-bengali-02 2.84 → 40.34, script-malayalam-06 5.29 → 34.38,
71_invoice_space_aligned_no_rules 11.19 → 37.76, mutual-fund-statement 19.50 → 32.61).

This arm should fix those: every Indic line whose pitch is below 1.555 em is now blocked and keeps
the hairline. But *should* is not measured, and one document proves the construct still fires
somewhere — `script-devanagari-heavy-08`'s `document.xml` md5 **differs** from HEAD's
(`6a77f84ff57f` HEAD, `78a7396ffc4d` arm), so at least one line of it takes the absolute
declaration. Whether that line's pitch clears 1.555 em (harmless) or not (an ink move) is exactly
what the full-corpus run answers.

**The tree is at HEAD. Nothing is committed but this write-up and the patch.**

## The next run, in order — this is a 40-minute job, not an open question

1. `git apply tools/p2w-bench/FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch`
2. `bash tools/p2w-bench/build-engine.sh`
3. `python3 tools/p2w.py --force --budget 250` until the corpus is complete (the corpus in
   `/scratch/work/p2w/out` is the **release cache**, not a tree build — convert it yourself).
4. `python3 tools/p2w-bench/rank.py` — the ink verdict. If any document's `share@5` rose, read which
   family it is in and move that family's constant up, not the guard's threshold.
5. `python3 tools/p2w-bench/regress.py --check` (it builds its own corpus in 240 s slices — a cold
   pod needs two calls).
6. If it passes: re-measure the 19 through Drive on the committed engine, `google_safe.py
   --corpus --check`, commit, and record in `ATTEMPTS.json` in the same run.

If step 4 shows the Indic families still moving, the constant is wrong for a family this run did not
measure, and the next measurement is that family's line height — not a wider guard.
