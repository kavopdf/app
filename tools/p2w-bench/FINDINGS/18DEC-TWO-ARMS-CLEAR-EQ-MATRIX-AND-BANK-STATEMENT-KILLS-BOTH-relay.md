# 18 Dec — two different arms clear `eq-matrix-05`, and the same one document kills both

Relay slot, 18 Dec 2026 (claimed 05:20 IST). Stage A (`00_page_count`). Attempts **140** and **141**.

## What the live tools said at claim time, copied

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (d68eac4fcd2fedff): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244
        041122-Account_Opening_Form            renders 12, source 9
        Account_Opening_Form_Fillable_filled   renders 12, source 9
        Prakashan_Print_Fidelity_Handbook      renders 12, source 10
        eq-matrix-05                           renders 2, source 1

    python3 tools/p2w-bench/classpick.py | head -1
      suggest : 00_page_count

So STAGE A: **Google 4 refused, LibreOffice 0.**

## The instrument: 244 Google page counts in four calls

The 17 Dec finding said the Google leg needs "244 Drive exports (a platform `upload` call per file —
244 tool calls this run cannot make)". **That is not true of `gpage.py`.** It measures a document by
uploading a *published release asset* through `GOOGLEDRIVE_UPLOAD_FROM_URL`, so one `gh release
upload` covers the whole corpus and the measurement is four `gpage.py` calls of ~62 stems each:

    gh release create <tag> && gh release upload <tag> /scratch/work/p2w/out/*.docx
    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix <label> --stems-from <chunk> --jobs 6 --json p<N>.json

Measured this run: **244 of 244 documents, four calls, 62/62/62/58, about 22 minutes at `--jobs 6`**,
each call writing a provenance file of the docx sha256 it measured. Every page-count verdict below
comes from that path, not from the store and not from LibreOffice.

## Arm 140 — `autoBox=advance` on the 17 Dec auto arm. REFUTED: 4 → 20.

    P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.autoScope=single -Dp2w.autoBox=advance"

The advance box makes the auto construct's identity exact (the box taken out of `w:before` is the
240 tw that `w:line="240"` puts back), and it clears the two documents the 17 Dec arm could not:
`eq-matrix-05` 2 → 1 and `bank-statement-horizontal-rules-only` stays at 1 page.

Measured on all 244 through Drive: **20 refused against 4 at HEAD.** Seventeen documents newly
refused at 2 pages for 1 — `07_stamp_over_table`, `25_signature_block_underscores_txtpos`,
`300_prescription_rx`, `301_lab_report_panel`, `320_balance_sheet_statutory`,
`330_cad_drawing_sheet`, `341_shipping_manifest`, `351_omr_answer_sheet`, `360_restaurant_menu`,
`390_wide_data_appendix`, `40_devanagari_shaping_font`, `bus-timetable-station-left-times-right`,
`itr-computation-with-slab-table`, `newsletter-3col-header-footer`,
`payslip-label-left-amount-right`, `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts`.

**Why, in one sentence.** The exact construct charges Google `before + r*size`, where `before =
pitch - 1.38*size` and `r` is about 1.15 — so on a normal line HEAD *under*-charges Google by about
`0.23 em` a line, and the auto construct charges the true pitch. Auto is therefore **looser** on
every normal line, and it can only win where the quadratic `1.38*size` term dominates, which is the
degenerate fragment. This is the mechanism behind the 17 documents and it is why the family keeps
coming back: the arm is not wrong by a dose, it is wrong by direction on 210 of 244 documents.

## Arm 141 — the floored fragment only. REFUTED: 4 → 5, and three documents much worse.

    P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.autoScope=single -Dp2w.autoFloorOnly=1"

New flag `p2w.autoFloorOnly=1` in `DocxWriter.spacing()`: write the auto construct only when
`before + line < 1.15 em` (the paragraph's whole pitch is under one line box, which is exactly where
the floor fires) and keep HEAD's exact construct everywhere else. It is committed and **defaults
off**; the default build is byte-identical to HEAD on 244 of 244 (verified against the recorded
stamp, engine `e709fa37b2e3c113`).

Footprint: 8 of 244 `document.xml` change. Measured through Drive, all 8:

| document | HEAD | arm 141 |
|:--|--:|--:|
| eq-matrix-05 | 2 | **1** — cleared |
| bank-statement-horizontal-rules-only | 1 | **2** — newly refused |
| script-devanagari-heavy-08 | 2 | 2 |
| itr-computation-with-slab-table | 2 | 2 |
| 330_cad_drawing_sheet | 2 | 2 |
| 041122-Account_Opening_Form | 12 | **17** |
| Account_Opening_Form_Fillable_filled | 12 | **17** |
| Prakashan_Print_Fidelity_Handbook | 12 | **15** |

**Why.** The selection does not select degenerate fragments. A form's *normal* 11 pt body line at a
12 pt pitch is 240 tw, which is already under one 1.15 em box (253 tw), so "only the floored
fragment" takes most of a dense form's body — and on those paragraphs the auto form drops the
`w:before` the exact form was charging.

## What the two arms together prove

Both arms clear `eq-matrix-05` (2 → 1) and both are killed by **the same document**:
`bank-statement-horizontal-rules-only`, a sheet whose every body paragraph is a floored fragment.
It is the one page in the corpus where the auto construct's licence — "it leaves the advance
unchanged" — has no solution anywhere, and the 17 Dec finding said so. A per-paragraph selector
cannot see it, because the defect is a property of the **page**: on that page every paragraph is the
degenerate case.

So the next arm on this row is a **page-level** test, not a per-paragraph one: count the top-level
paragraphs on the page and the ones that floor, and keep the exact construct for the page when they
are equal. The machinery to count both already exists — `loAutoDeficitTw(xml, out)` returns
`out[1]`, the number of floored fragments on a page, and it is called on the assembled page. A
`pageFloored == pageParagraphs` test needs one more counter in the same walk and a rewrite of the
page's `w:spacing` back to exact, which is the part that does not exist yet: the transform is
lossy, so the page has to be written twice or the exact string kept beside it.

## Not established

* Whether the 17 documents arm 140 newly refused all share one face or one size; only the mechanism
  (auto is looser on a normal line) is measured.
* Whether `eq-matrix-05`'s 2 pages can be cleared by anything that leaves `bank-statement` alone.
  Nothing tried so far does, and 141 attempts have now gone at this class.
* The three 12-page forms are untouched by either arm (`autoScope=single` excludes a 9/9/10-sheet
  source). Their ceiling on the arms in the record is 12 → 10, not 9.
