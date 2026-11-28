# 60_text_column_right_edge — the edge is the PARAGRAPH's `w:ind w:right`, it is hard 0, and the shortfall is the drawn face's advance

**28 Nov 2026, 13:20 IST · read-only · clone `f41e76a` · nothing under `app/` or `tools/` changed; this file is the only write.**
Engine code read at `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`. Numbers are read from the committed
measurement findings named against each row (`FINDINGS/60-text-column-right-edge-28NOV.md`,
`FINDINGS/60-COLUMN-RIGHT-EDGE-CENSUS-27NOV-agent.md`, `FINDINGS/60-COLUMN-RIGHT-EDGE-0137-27NOV.md`) — no number here
is estimated. `benchmarks/gverify/*.json` stores pass/fail only, so the edge pairs are not in the store.

## 0. Verdict

Of the three candidate edges the brief names — paragraph right indent, cell right margin, table column width — the one
that decides the failing edge is the **paragraph's right indent `w:ind w:right`**, emitted from a value that is **`0` for
every left-aligned body line** (`DocxWriter.java:4450`, written at `:4678`), inside a section whose page margin is also
zero on the right (`:2454`). Nothing the PDF measured about the column's right edge (`b.right`) reaches the file for those
lines. The paragraph is therefore placed only by its **left** indent and closed by whatever advance the renderer's face
gives the string, and the quantity read from the source PDF that predicts the shortfall is the **ratio of the declared
face's advance to the source face's advance at the declared size** — concretely `1 − w_render/w_source`, driven by the face
name and by the size floored to a half point (`halfPointsDown`, `:7440`). Measured on the corpus this is a stable
**0.854–0.883 of the drawn width**.

## 1. The code path, exactly

| what | where | value |
|:--|:--|:--|
| the default | `DocxWriter.java:4450` `int rightTw = 0;` | 0 |
| set only for a right-aligned line | `:4472`, `:4478` `rightTw = round((pageWidthPt − b.right)·TWIPS_PER_PT)` | from `b.right` |
| set only for a *centred* line that is not centred on the paper | `:4466` same expression | from `b.right` |
| emitted | `:4678` `.append("\" w:right=\"").append(rightTw)` in `<w:ind w:left=… w:right=… w:firstLine="0"/>` | 0 for `p.align == 0` |
| page margin | `:2454` `w:pgMar w:top="0" w:right="0" …` | text area = full page width |
| alignment pin | `:4679-4680` `w:jc` only for `align == 1` / `align == 2` | no `w:jc` for a left-aligned body line |
| size | `:7440 halfPointsDown` = `floor(sizePt*2)`, `min 2` | floored to ½ pt |
| the only stretch | `:4682` `spacingTw = p.align == 0 ? stretchTw(b) : 0` → `w:spacing` character scaling | on the measured-ignored list |

So: **paragraph right indent, not the cell and not the table grid.** For a table, the widths *are* PDF-derived
(`:2224 w:gridCol`, `:2303 w:tcW` from the column grid), which is why table-width defects belong to
`66_table_cell_width`; the 5 documents that fail `60` alone are body text, and their right indent is 0.

## 2. Two (three) failing documents, with the arithmetic

`rs` = the right edge the source PDF drew (widest line of the column, its own text layer); `rg` = the right edge in the
Google render of the `.docx` this engine emitted; slack = one median word of that column; the check's underrun tolerance is
`8.00 + slack` (`verify_google.py`, `RIGHT_UNDERRUN`).

| document | store | rs (pt) | rg (pt) | rs − rg | slack | tolerance | excess under | rg/rs |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|
| `302_radiology_report` | 41/42, `60` only | 543.74 | 475.60 | **68.14** | 32.68 | 40.68 | **27.46** | 0.8747 (−12.53 %) |
| `316_contract_with_schedules` | 46/47, `60` only | 538.61 | 475.40 | **63.21** | 19.27 | 27.27 | **35.94** | 0.8827 (−11.73 %) |
| `370_offer_letter` | 46/47, `60` only | 538.62 | 459.88 | **78.74** | 22.51 | 30.51 | **48.23** | 0.8538 (−14.62 %) |

Arithmetic shown: `302`: 543.74 − 475.60 = 68.14; 8.00 + 32.68 = 40.68; 68.14 − 40.68 = 27.46 pt over the allowance.
`316`: 538.61 − 475.40 = 63.21; 27.27; 35.94. `370`: 538.62 − 459.88 = 78.74; 30.51; 48.23.

**The control that fixes the cause.** The *same* `.docx` rendered by a renderer that owns DejaVu (LibreOffice, 27NOV file
§2): `302` **543.26** (−0.48 pt), `316` **537.79** (−0.83 pt), `370` **537.48** (−1.14 pt) — all inside tolerance, all
`PASS`. The horizontal geometry in the file is right; the face Google draws is 12–15 % narrower and nothing in the
paragraph pins the edge. `321_auditors_report` is the same story from the other side: Google **539.21** vs source
**538.61** (+0.60) when the line is a right tab stop, i.e. an explicit position survives substitution to 0.6 pt.

## 3. The 5 that fail alone vs the 11 that fail with `18_displacement`

**Same horizontal cause, different axis — and one construct, not two.** `60` is a horizontal measurement; `18_displacement`
is a vertical one (`med_dy`/`worst_dy` in the store). A document failing both fails two independent quantities; the
co-occurrence is a property of the documents (table/figure-heavy, band-shifted pages), not of a shared code path — nothing
in `flowFromBox` couples `rightTw` to the vertical flow.

On the measured subset the horizontal verdict is identical in kind: `301_lab_report_panel` −62.47, `335_msds_safety_data_sheet`
−77.61, `boq-tender-bill-of-quantities` −21.95, all classified **(a) engine** (underrun from the substituted face) in
`FINDINGS/60-text-column-right-edge-28NOV.md`, exactly like the five solo documents. The exception inside that group is
`332_bom_on_drawing` **+181.62 OVER** against real ink movement of **+3.29 pt** — **(b) instrument**, the `columns()`
re-bucketing. So: one engine cause covering both sets, plus an instrument cause that is not confined to either set.
Eight of the eleven (`340`, `342`, `343`, `363`, `gst-invoice-3line-items`, `landscape-page-inside-portrait-document`,
`marksheet-university-consolidated`, `question-paper-marks-right-margin`) are marked **not measured** in that file, so their
horizontal verdict is asserted by no measurement here; `342_packing_list` is separately recorded as instrument (+51.88 charge
on +1.97 pt of ink, census 27NOV).

## 4. What would prove this WRONG

One measurement: take any of the five solo documents, emit the `.docx`, and read the `<w:rFonts>` and `<w:sz>` of the run on
the widest line against the source PDF's own span (`page.get_text("dict")`). If the declared family is one Google **has**, and
`sz/2` equals the PDF's size to within 0.01 pt, and Google's render of that `.docx` still lands the column **≥ (8.00 + slack)
short** of `rs`, then the shortfall is not the face and not the size floor, and the "no edge is written" claim is the only
remaining suspect — in which case the falsifying second check is: if `document.xml` carries a non-zero `w:ind w:right` on
that paragraph, `:4450` is not the path that set it. (For `321_auditors_report` the falsifier reads: a Google render below
`538.61 − (8.00 + 28.49) = 502.12 pt` with a matching face and size.)

## 5. Ruled out, with the line that rules it out

- **The PDF's column right edge reaching the file for body text** — `:4450 int rightTw = 0;` is never reassigned on the
  `align == 0` path (`:4466`, `:4472`, `:4478` are all inside `align == 1`/`align == 2` branches). `b.right` is read on the
  left-aligned path only for the centred/right-aligned tests.
- **The cell right margin** — no `w:tblCellMar` / per-cell right margin is emitted; cells carry width only (`:2303 w:tcW`),
  so a cell cannot be the construct for a body column.
- **The table column width** — `:2224 w:gridCol` / `:2303 w:tcW` are computed from the PDF's column grid, so a table edge is
  a written quantity; the five solo documents are body text and fail with `66_table_cell_width` passing.
- **A justification pin** (`w:jc="distribute"` + `w:ind w:right`) — `:4679-4680` emit `w:jc` only for `center`/`right`; and
  `FINDINGS/60-JUSTIFY-PIN-REFUTED-IN-GOOGLE-28NOV-fixer.md` refutes that family by measurement.
- **The page margin as the edge** — `:2454 w:pgMar … w:right="0"`: the text area is the whole page, so the paragraph's own
  right indent is the only thing that could stop a line short, and it is 0.
- **Character stretch as the edge** — `:4682 stretchTw(b)` applies `w:spacing` only for `align == 0`, and `w:spacing` is on
  the measured-ignored list; a stretch that the renderer honoured would make the column *over*, not 61–79 pt under.
