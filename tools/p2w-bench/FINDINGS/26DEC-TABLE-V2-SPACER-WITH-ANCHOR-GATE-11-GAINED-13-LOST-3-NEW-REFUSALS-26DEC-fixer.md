# 26 DEC — the v2 pre-table spacer with the anchored-picture gate: Google +11 checks, −13, and 3 NEW page-count refusals. REVERTED.

26 Dec 2026, fixer (00:14 IST slot). Stage B, frozen row `defect-group-big:table`, **attempt 5 of 10**.

## What was attempted

The arm `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md` names as the one untried lever left on this
row: the 21 Dec **v2 spacer** form — write the pre-table spacer paragraph's `w:line` as 1 twip
and leave `w:before` untouched — **withheld where an anchored drawing sits on the same page as
the table**. The 21 Dec ungated run measured 2 worse, 5 better, 1 newly clean, 0 page-count
changes, and both losses gained `59_shape_anchor`.

## The change (one file, `DocxWriter.java`)

1. `Ctx.pageHasPicture`, set per page beside `pageRuledRowCount` as
   `pagePictures(page) > 0` (blocks of type `Picture`).
2. in the spacer emitter: `boolean spacerLineOne = !ctx.pageHasPicture;` and `w:line` written as
   `1` instead of `spacerTw` / `max(hair, spacerTw - spendTw)` where it holds. `w:before` is
   exactly what it was in both branches.

## Measured

Engine built (8 s), corpus converted 244/244 (4.3 min, engine `608635dfa8502275`).
`word/document.xml` sha256 vs HEAD: **127 of 244 changed** (the ungated 21 Dec form changed 138;
the gate withholds 11 documents).

All 127 measured in Google (`gcheck.py --tag p2w-tablespacer-v2gate-25dec --suffix tsv2a`,
127 of 127 scored):

| | count |
|---|---:|
| checks gained | **11** (on 10 documents) |
| checks lost | **13** |
| newly page-count REFUSED in Google | **3** |
| unchanged | 100 |

Gained: `30_mixed_font_sizes_one_baseline_txtpos`, `343_air_waybill`, `362_price_list_dense`,
`373_leave_application_form`, `381_incident_report_timeline`, `404_sudoku_grid` (+2),
`73_marksheet_subject_marks_grade`, `80_gstin_pan_cin_ifsc_table`,
`academic-paper-ieee-2col-abstract`, `payslip-label-left-amount-right`,
`salary-slip-factory-wages`.

Lost: 9 x `59_shape_anchor` (`301_lab_report_panel`, `314_tender_rfp_boq`,
`390_wide_data_appendix`, `boq-tender-bill-of-quantities`, `gst-invoice-multipage-item-table`,
`insurance-policy-schedule`, `purchase-order`, `table-with-merged-cells`,
`two-tables-stacked-with-no-gap`), 3 x `25_invisible_text` (`375_attendance_register`,
`script-devanagari-heavy-08`, `script-tamil-01`), and `landscape-page-inside-portrait-document`
46/47 -> 38/47 (8 checks).

Newly refused (Google pages source -> render): `330_cad_drawing_sheet` 1 -> 2,
`344_customs_declaration` 1 -> 2, `406_passport_mrz_page` 1 -> 2.

    Google refused 0/244 -> 3/244   gained 11 checks, lost 13

## What it proves

**The anchored-picture gate is not the discriminator.** Nine of the thirteen losses are
`59_shape_anchor` on pages the gate let through — so the loss is not a property of the page
carrying a picture, and a page-level picture test cannot withhold the loss set. The v2 spacer
form moves the shape-anchor verdict on 9 of 127 documents whether a picture is there or not.
It also adds three page-count refusals, which is forbidden outright (Stage A rule).

The v2 spacer lever is closed. Nothing about this row was left untried by the 21 Dec finding
that this attempt could confirm.

## State after the revert

Source reverted, engine rebuilt at HEAD `108b18688a15b3fc`, corpus reconverted 244/244, both
stores restored to HEAD, `regress.py --check` PASS.
`defect-group-big:table` is **5 of 10 attempts**, still open.
