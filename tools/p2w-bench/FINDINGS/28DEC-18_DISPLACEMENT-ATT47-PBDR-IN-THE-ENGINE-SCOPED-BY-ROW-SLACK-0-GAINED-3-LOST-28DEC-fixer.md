# 18_displacement attempt 47 — insideH -> w:pBdr/w:bottom in the ENGINE, scoped by row slack: 0 gained, 3 lost

**28 Dec 2026, fixer slot `:50`, Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244;
snapshot CLEAR, 68 frozen / 0 open; Google clean 30 of 244, LibreOffice clean 77 of 244).
Engine in the tree at the start and at the end: `d18f7d0f42813e8d`. **No patch landed.**

## 1. What was built

Attempt 46 (this morning) put the arm on the CELL border (`w:tcBorders/w:bottom`) and measured it
inert on all 82 documents. This attempt put it on the PARAGRAPH border, which is the form the
22 Dec byte-edit measured to remove Google's 0.75 pt/row insideH charge:

* `DocxWriter.table(...)`: when `sideDrawn[4]` (insideH) is drawn, `sideDrawn[4]` is cleared so
  `borders()` writes `w:insideH w:val="nil"`, and a `w:pBdr/w:bottom` (the same `sideSz[4]` /
  `sideColour[4]`) is emitted on the last paragraph of every cell in every row but the last
  (`DocxWriter.java` ~10060 and ~11366, plus a `pBdr` argument on `cellParaXml`).
* **SCOPED BY ROW SLACK.** The arm is applied to a table only when a majority of its rows hold
  their measured cell baseline (`t.cellY`) within `INSIDEH_PBDR_SLACK_PT = 20` pt of the row's
  bottom edge (`t.rowEdge`). That is the guard the 402_calendar_month_grid regression demanded:
  its rows are 62 pt of `w:trHeight` with the text at the top (median slack 32.56 pt) and the
  arm lost `59_shape_anchor` there (46/47 -> 45/47) on the 22 Dec byte-edit. table-with-no-header-row
  is 6.14 pt, so it is inside the scope.

Built engine `166db4d8d5a8bc38`; `corpus-convert.py --ensure` 244/244 in 4.3 min; **84 of 244
`word/document.xml` moved**; **402_calendar_month_grid did NOT move** (the guard fired).

## 2. What was measured — 10 of the 25 changed solo-18 documents, in Google

Release `p2w-att47b-28dec`, suffix `att47b-28dec`, `gcheck.py` (Drive upload -> Docs -> PDF export
-> `gverify.collect`, same path as `--collect`), plus the LibreOffice leg gcheck runs beside it.

    document                              before    after   what changed
    301_lab_report_panel                  46/47     46/47   n_out 86 -> 79, med_dy 17.6 -> 15.3
    303_discharge_summary                 46/47     46/47   n_out 37 -> 37, med_dy 15.0 -> 12.0
    320_balance_sheet_statutory           46/47     45/47   GAINED 25_invisible_text
    325_demat_holdings_statement          46/47     45/47   GAINED 59_shape_anchor
    341_shipping_manifest                 46/47     46/47   unchanged verdict
    342_packing_list                      46/47     46/47   unchanged verdict
    370_offer_letter                      46/47     46/47   unchanged verdict
    381_incident_report_timeline          46/47     45/47   GAINED 25_invisible_text
    electricity-bill                      46/47     46/47   unchanged verdict
    insurance-policy-schedule             46/47     46/47   unchanged verdict

**0 documents became clean. 3 of 10 lost a check.** The row-slack scope did its job — 402 is
untouched and keeps its 59_shape_anchor — and the arm still costs checks on documents the scope
keeps, so the cost is not the row geometry.

## 3. Why it is reverted and not landed

`regress.py --check` cannot pass on a change that makes three documents worse, and the user's rule
is "no document gets worse". The arm gains nothing: `n_out` falls by 3-7 runs on two documents and
by 0 on the rest, and no document crosses the tail clause (`worst_over_tolerance > 2.0`) that
`18_displacement` fails on. Recorded as attempt 47, outcome `reverted`, 0 of 244 moved.

REFUTED: **the paragraph-border form is not a free replacement for insideH in the engine at this
scope.** Two of the three losses are `25_invisible_text`, which the 22 Dec byte-edit on
table-with-no-header-row could not see (that document does not fail it).

## 4. Restored

Engine source back at HEAD; engine rebuilt (`d18f7d0f42813e8d`) and the corpus reconverted 244/244
to it; `benchmarks/gverify` and `benchmarks/gverify-lo` restored to HEAD (the 10 arm records were
this engine's and describe bytes the tree no longer emits).
