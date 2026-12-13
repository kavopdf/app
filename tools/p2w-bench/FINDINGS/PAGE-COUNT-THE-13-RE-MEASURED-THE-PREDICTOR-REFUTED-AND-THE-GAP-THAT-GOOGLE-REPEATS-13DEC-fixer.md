# PAGE COUNT, 13 DEC — the 13 one-page refusals re-measured, the predictor arm REFUTED, and the gap Google repeats at the top of page 2

Fixer slot 22:59 IST, 13 Dec 2026. Engine in the tree `a8562a56bb5e7cb3`. Stage A: Google refused
16, LibreOffice refused 7. Everything below is first-hand measurement on that engine — nothing is
copied from an earlier finding.

## 1. The 13 one-page refusals, re-measured through Drive today

Each .docx was built from the tree engine, pushed to branch `gverify-stage-13dec-pc`, uploaded with
`GOOGLEDRIVE_UPLOAD_FROM_URL`, exported to PDF and counted. **All 13 still render more pages than
the source.** The store's number is current, not stale.

| document | Google | source | LibreOffice | LO bottom vs source |
|---|---:|---:|---:|---|
| 300_prescription_rx | 2 | 1 | 1 | **+35.7 pt too tall** |
| 330_cad_drawing_sheet | 2 | 1 | 1 | -0.2 |
| 363_warranty_card | 2 | 1 | 1 | -0.2 |
| 401_trifold_brochure | 2 | 1 | 1 | +1.4 |
| 59_landscape_mixed_portrait | 3 | 2 | 2 | — |
| bus-timetable-station-left-times-right | 2 | 1 | 1 | **-122.6 pt too short** |
| eq-matrix-05 | 2 | 1 | 1 | -0.2 |
| itr-computation-with-slab-table | 2 | 1 | 1 | **-36.1 pt too short** |
| newsletter-3col-header-footer | 2 | 1 | 2 | (LO refuses) |
| newspaper-2col-fullwidth-headline | 2 | 1 | 2 | (LO refuses) |
| price-list-2col-dense-right-aligned | 2 | 1 | 1 | **-56.6 pt too short** |
| price-list-right-aligned-amounts | 2 | 1 | 1 | +0.9 |
| script-devanagari-heavy-08 | 2 | 1 | 1 | +0.8 |

"LO bottom vs source" is the lowest ink on page 1 of the LibreOffice render minus the same on the
source, both one-page. It says whether the .docx is geometrically right: **for 330, 363, 401,
eq-matrix, price-list-right and script-devanagari the .docx reproduces the source to within 1.4 pt
and Google still makes two sheets.** No gap-shaving arm can clear those six — there is nothing
wrong with the page's geometry to shave. That is the single most important line in this file, and it
is why the class has not moved in 29 arms.

## 2. The predictor arm: BUILT, MEASURED ON BOTH LEGS, REFUTED

`googleLineExcessTw` — the per-line term every recovery arm is aimed with — was

    (GOOGLE_LINE_EM * size - hairline) * 20 twips  =  1.11 * size  twips a line

which is the formula for the OLD `LINE_FACTOR` box (`w:line = 1.15*size`). HEAD no longer writes
that box: a flow line is written `w:line = 1.38*size` twips, and Google's own documented charge is
`before + max((w:line/240) * r * size, 0.069*size)`, so above the floor the excess is *quadratic in
the size* and below it the excess is **zero**. The term was rewritten to that formula with
`GOOGLE_FACE_EM = 1.277` (the widest measured face), built, and measured.

**Model, before → after** (`-Dp2w.debugFlow`):

| document | exact | google (model) | budget | auto rewrite fired? |
|---|---:|---:|---:|---|
| 300_prescription_rx | 16002 | 18753 → 16002 | 16836 | yes → **no** |
| 363_warranty_card | 15681 | 18666 → 15681 | 16836 | yes → **no** |
| newspaper-2col-fullwidth-headline | 16389 | 29252 → 16389 | 16836 | yes → **no** |
| eq-matrix-05 | 8447 | 13007 | 16836 | no (already) |

**LibreOffice leg, HEAD → arm** (bottom of page 1, source in brackets):

    300_prescription_rx          838.2 -> 801.6   [802.5]   big gain, 36 pt of over-charge gone
    bus-timetable-...            686.8 -> 807.7   [809.4]   big gain, 121 pt of under-charge gone
    price-list-2col-dense        755.6 -> 810.5   [812.2]   big gain
    itr-computation-...          806.1 -> 837.0   [842.2]   gain
    newspaper-2col-...           2 pages -> 1 page          LO REFUSAL CLEARED
    price-list-right-aligned     804.7 -> 766.2   [803.8]   LOSS, 38.5 pt

**Google leg, HEAD → arm — 13 documents, one Drive round trip each:**

    cleared            0
    59_landscape_mixed_portrait      3 -> 4 pages   WORSE
    newspaper-2col-fullwidth-headline 2 -> 3 pages  WORSE
    the other 11      unchanged (2 pages)

**VERDICT: REFUTED and reverted.** The arm clears no Google refusal and puts two documents a sheet
further out. It is not committed; the tree is at HEAD.

What it proves, which is worth more than the arm:

* **The auto rewrite is load-bearing in Google.** Removing it from 59 and newspaper made Google
  *worse*, and on 300 it moved page 1's last ink from 836.4 to 495.5 — a different page, not a
  shorter one. So the model's over-statement is not uniformly wrong; the rewrite is doing real work
  on some pages and the wrong work on others, and a single per-line constant cannot tell them apart.
* **`carriesRtlText(pg)` gates the only even-shave arm that has ever worked** (`shaveEvenly`, proven
  12 Dec on 77_arabic_rtl_document). The mechanism — a page whose Google height exceeds the sheet
  pays the debt out of its own gaps — has nothing to do with RTL; the gate exists because the one
  document it was proven on was Arabic. That is a rule written for one specific document, which
  `OWNERSHIP.md` forbids. **Do not simply widen it:** with the predictor over-stating by up to 10x
  (300: model 2751 twips of debt, live render one line ≈ 280 twips) a widened arm would shave 96 pt
  off a page that needs 14 pt, and pay for the sheet with ink. Fix the term first.

## 3. 363_warranty_card: the gap Google repeats at the top of page 2

The .docx places the last block with `w:before = 7505` twips = **375.25 pt** on one paragraph
("Customer care: 1800-123-4471 …"). LibreOffice renders the page exactly (785.3 against the source's
785.5). Google puts that paragraph on page 2 at y = **418.73**, and

    418.73 - 375.25 = 43.48 pt  =  the section's top margin (904 twips = 45.2 pt)

so Google pushed the paragraph to the next sheet **and then applied the whole 375 pt space-before at
the top of it**. Word does this too; LibreOffice suppresses it. Google wins. The page is only ~2 pt
over, so a 375 pt gap is the difference between one sheet and two.

Same shape elsewhere: 300_prescription_rx carries `w:before = 7754`, 59_landscape `4733` and `4081`,
newspaper `3821` twice, 330_cad_drawing_sheet `2015`. Every document in the +1 cluster that carries
an outlier space-before is one where a reader that repeats space-before at a page break loses a
sheet and a reader that does not loses nothing.

The 7505 gap is not a bug on its own — it is how the writer places a block absolutely, and LO's
exactness says the placement is right. What is missing is a rule that **a space-before which cannot
fit on the page is not space-before**: the part that fits belongs on this sheet and the remainder
belongs in the sheet break, so a reader that repeats the gap has nothing to repeat.

## 4. eq-matrix-05 and script-devanagari-heavy-08: the model says they FIT

    eq-matrix-05            model google=13007  budget=16836  -> 3829 twips of SLACK, no rewrite
                            live Google: page 1 full at 841.2 of 842, 249 chars on page 2
                            source: content ends at 496.8 of 842 — 345 pt of slack
    script-devanagari-08    no AUTOPAGE line at all — the model never sees an excess
                            source bottom 641.6, LO 642.4, live Google page 1 bottom 812.8

Both are pages the writer believes have 190–345 pt of room and Google fills. **No recovery arm can
fire on a page the model says fits**, so neither can be cleared by any existing arm however it is
scoped. eq-matrix is the harder fact: the source page is two-thirds empty and Google still needs a
second sheet, which means Google is laying that table at roughly twice the height the page drew, not
a line taller. Shaving gaps cannot fix a 2x.

script-devanagari is consistent with a substitute face whose line-height ratio is ~1.555 em against
the 1.15 the writer assumes (`GOOGLE_LINE_EM` is 1.18): 40 lines x 0.4 em at ~10 pt ≈ 170 pt, which
is the 171 pt overrun measured. A Latin constant cannot describe a Devanagari face, and the two
readers substitute different faces, so no single `w:line` satisfies both.

## 5. What to do next, in the order the evidence supports

1. **Do not touch the auto rewrite again without a per-face ratio.** One constant cannot serve a
   Latin face at 1.15 and a Devanagari face at 1.555; today the constant favours LibreOffice and
   Google pays.
2. **Split a space-before that cannot fit** (§3). This is the only mechanism found today that is
   general, cheap to implement, and aimed at a number that is real: 2 pt of overrun against a
   375 pt gap. Measure it on 363 first — one document, both legs, one Drive round trip.
3. **Make the model able to SEE an overrun on a page it currently calls slack** (§4). Until
   eq-matrix and script-devanagari report a debt, every arm is blind to them.
4. **`carriesRtlText` is a one-document rule** (§2). Widen it only after (3), or it will shave 96 pt
   where 14 pt is owed.

## 6. Reproduction

    bash tools/p2w-bench/build-engine.sh
    cd tools/engine-verify && java -cp "out:libs/aar/classes.jar:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        ConvertOne /scratch/work/p2w/corpus/363_warranty_card.pdf <outdir>
    soffice --headless --convert-to pdf --outdir <lo> <outdir>/363_warranty_card.docx
    # Google: push the .docx to a branch, GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_DOWNLOAD_FILE
    #         (mime_type=application/pdf), count pages with PyMuPDF.
    # The arm of §2 is on branch gverify-stage-13dec-pc2 (staging only — the engine change is NOT
    # committed there; the branch holds the 13 .docx it produced).
