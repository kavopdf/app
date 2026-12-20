# THE RUNG'S HEIGHT LAW IS ONE BUCKET WRONG, AND GOOGLE SAYS SO IN ITS OWN RENDER

**21 Dec 2026 · fixer (`:50` slot) · row `regression:14_stamp_chars_positioned_td`, attempt 1 of 5**

## What was asked

`pending.py` row 1: `14_stamp_chars_positioned_td`, share5 **3.89 -> 6.84** (+2.95) against the
15 Nov baseline. It is a `regression` row and not a `regression-proxy` row, so it lost a Google
check as well as a proxy number. Read from git, not from memory:

    pre-rung (2026-11-26, engine a4d8fca469bba636)  38/42  failed 04, 13, 45, 60
    now      (2026-12-18, engine a252139c6eb989ca)  36/42  failed 04, 13, 18, 45, 59, 60
    LOST since the rung: 18_displacement, 59_shape_anchor

`RUNG_CUT` is `2026-11-27T02:13:46`, i.e. the commit that introduced the row rung (`8fb4f5035`) —
the same commit `ROW_RUNG_UNDER_TW`'s own javadoc names as the one that pushed three documents
clean on 15 Nov out of tolerance.

## The measurement, in Google, on the primary renderer, both legs, one tool

`gmeasure.py --drive` on the same document, same session, same instrument. Row baselines read off
the exported PDF; source pitch is **18.00 pt** (baselines 194.05, 212.05, 230.05, 248.05, 266.05,
284.05, 302.05).

| build | `w:trHeight` declared | Google row pitch | LibreOffice share5 |
|---|---:|---:|---:|
| HEAD (rung on) | 350 tw = 17.50 pt | **17.25 pt** | **6.84** |
| rung 0 | 360 tw = 18.00 pt | **18.00 pt** | **4.21** |

The page draws 18.00. The rung moves the declaration off the pitch and Google lays it **0.75 pt
short, every row**, so the shortfall accumulates to the foot of the table — exactly the mechanism
`ROW_RUNG_UNDER_TW`'s javadoc describes, running in the direction the gate was written to prevent.

## The law the code implements is falsified

`laidTw()` (`DocxWriter.java:117`) is

    laidTw(d) = (round(d / 15) + 1) * 15        # 15 tw = 0.75 pt

Measured today, from Google's own export, three declarations, two documents:

| document | table | declared tw | `laidTw()` predicts | **Google laid** | `round(d/15)*15` |
|---|---|---:|---:|---:|---:|
| 14_stamp_chars_positioned_td | **no borders** (`w:top/left/bottom/right = nil`) | 350 | 360 (18.00) | **345 (17.25)** | 345 |
| 14_stamp_chars_positioned_td | no borders | 360 | 375 (18.75) | **360 (18.00)** | 360 |
| 303_discharge_summary | **ruled** | 290 | 300 (15.00) | **300 (15.00)** | 285 |

The `+1` bucket is wrong on both rows of the unruled table and right on the ruled one. The one
quantity that separates them is the **row's own border**, and one law fits all three:

    laid(d) = round((d + borderTw) / 15) * 15 ,  borderTw = 15 for a ruled row, 0 for an unruled one
      350,0 -> 345 (17.25) ✓    360,0 -> 360 (18.00) ✓    290,15 -> 300 (15.00) ✓

That is the same shape the 04 Dec finding reported — the declaration plus the row's rule, snapped
to the 0.75 pt grid — with `round` instead of `+1`. **Three points, two documents, one renderer, and
the third point is what proves it is not simply `round(d/15)`.**

## What this means for the rung, and why it was NOT landed

`rungRepairs()` asks `laidTw(rowH) > pitch && laidTw(rowH - 10) <= pitch`. With the corrected law
on an unruled row declaring exactly the page's pitch — 360 against a pitch of 360 — `laid(360)` is
360, not 375, so there is **no overshoot to repair** and the rung must be refused. That is the row
this document's table is: the rung fires on it only because the model invents an overshoot.

On a ruled row the rung is still a repair and must still fire: 303 declares 300 against a pitch of
300, `laid(300)` is 315 (0.75 too tall) and `laid(290)` is exactly 300.

So the patch is one function plus a border width at the call site — narrow, and it moves **both**
renderers the right way on this row (Google 17.25 -> 18.00, LO 6.84 -> 4.21). **It is not landed
this run**, for two reasons that are the pipeline's own rules and not caution:

1. An engine commit resets every stored verdict (OWNERSHIP 4b). The store is current against
   `52aee07e3fb0f26f`; landing this makes 0 of 244 true and the next run must re-measure the corpus
   in Google, which is ~235 Drive calls. This run measured 3 documents in Google and could not
   measure 244.
2. The border term is inferred from **one** ruled row. It fits all three points, but a law that
   changes which rows get the rung must be proven on more than one ruled and one unruled table
   before it decides for the corpus. The probe is cheap and is written down below.

Engine unchanged, corpus unchanged, `regress.py --check` **PASS**, debt still 170.

## The second defect this document carries, measured on the same two exports

The stamp is a floating `wps:txbx` carrying `rot="420000"` (7 degrees, correct — `35_rotation`
passes). Google's export of **both** builds contains **no stamp text at all**:

    'SUNRISE FASTENERS' in export  -> False   (both builds)
    'QUALITY ASSURED'   in export  -> False   (both builds)

LibreOffice keeps all 32 characters. That is `04_chars_missing`, `13_text_colours` and
`45_char_accuracy` on this document. **15** documents in the store whose name is a stamp or a seal
document fail `04_chars_missing`; this run proved the construct for one of them (14) and did not
check the other 14, so the family claim is a lead and not a measurement.

Pixel cost, measured on the LO render of HEAD: the stamp's ink is **2651 of the page's 4895
missing pixels (54.2 %)**; the paragraphs below the table (4.6 pt high) are another **1983
(40.5 %)**; the table itself is **0.0 %**. The 6.84 is the stamp plus the rung, not the table.

## What the next attempt must do (attempt 2 of 5)

1. **Prove the border term** with `probe-rowpitch.py`'s own method: build one .docx holding an
   unruled and a ruled table at declarations 340/350/360 and 280/290/300, one Drive round trip,
   and read the laid pitch per variant. The law above predicts 345/345/360 and 285/300/300.
2. If it holds, change `laidTw()` to `round((d + borderTw)/15)*15` and thread the row's border
   width to `rungRepairs()`; then rebuild the corpus, `regress.py --check`, and re-measure Google.
   Expected: this document's Google pitch 17.25 -> 18.00 and LO share5 6.84 -> 4.21, with 303's
   rung untouched.
3. Do **not** expect that to make the document clean: it still fails `04_chars_missing` and its
   table sits 12.85 pt below the page in Google (`18_displacement`, tolerance 2.24 pt at this
   size). The stamp's text needs a construct Google reads — `w:tblpPr` (a floating table, whose
   text Google does keep: every cell of this document's table survives the export) is the arm to
   measure, not another rotation form.

---

## The law change was built, measured on the whole changed set, and REVERTED

Attempt 2 in the same run: `laidTw()` changed to `round(d / 15) * 15` (the ten-point law above),
`rungRepairs()` left as it is, corpus rebuilt on the candidate engine (`25f9d1860e6adc07`,
**244 converted in 4.1 min**), then every document whose bytes moved measured with the gate's own
instrument (`benchmarks/p2w.py::measure_doc`, LibreOffice render) against `RANKING.csv`.

    corpus-changed.py --record   -> 72 of 244 .docx changed
    measured                     -> 71 of them, 0 errors
    WORSE 26 | BETTER 30 | SAME 15

| document | HEAD | candidate |
|---|---:|---:|
| payslip-label-left-amount-right | 9.27 | **31.07** |
| 74_balance_sheet_indented_subitems | 0.23 | **18.15** |
| 71_invoice_space_aligned_no_rules | 11.19 | **23.02** |
| 36_embedded_subset_font | 0.01 | **11.47** |
| 80_gstin_pan_cin_ifsc_table | 5.41 | **15.95** |
| 52_one_cm_margin_wide_body | 0.01 | **7.68** |
| 42_table_coloured_header_alternating_rows | 0.00 | **7.15** |
| 79_inr_indian_digit_grouping_table | 2.12 | **8.87** |
| 404_sudoku_grid | 0.27 | **3.63** |
| 372_timesheet_grid | 0.00 | **0.22** |
| 41_coloured_headings_white_bg | 19.72 | **0.00** |
| 14_stamp_chars_positioned_td (the row) | 6.84 | **4.21** |

**26 documents get worse and the rule is absolute, so the change is out.** Engine restored to
`52aee07e3fb0f26f`, corpus rebuilt, `corpus-changed.py --record` reads **0 changed**, the row's own
document measures **6.84** again, `regress.py --check` **PASS**, debt **170**.

### What the 26 prove

The rung is not only a bucket repair. On those 26 rows the engine's declaration sits about half a
point ABOVE the page's own pitch, and the ten twips are absorbing that half point in LibreOffice —
the rung is a general −0.5 pt row correction there, and 26 documents are resting on it. On
`41_coloured_headings_white_bg` it is doing the opposite (19.72 -> 0.00 when withheld), which is the
document the javadoc already names. So the same −10 tw is a repair on one row and a drift on
another, and **no function of the declaration alone can tell them apart** — which is the identical
conclusion the previous run reached about the cell fill
(`FINDINGS/21DEC-THE-FILL-IS-A-TRADE-AT-EVERY-DOSE-AND-THE-ROW-CANNOT-DECIDE-21DEC-fixer.md`).
Both defects want the same missing quantity: **what the source page drew between the row's text and
the row's foot.** Until the writer models that, every dose of either construct is a trade.

The bucket law in the code is still wrong — ten declarations, one renderer, ten misses — and it is
left in place with this measurement beside it rather than silently corrected, because correcting it
alone loses 26 documents. **The next attempt must not repeat this one**: change the law only together
with the row test that keeps `payslip`, `74_balance_sheet`, `71_invoice_space_aligned`,
`36_embedded_subset_font`, `80_gstin`, `52_one_cm_margin`, `42_table_coloured_header` and
`79_inr_indian_digit_grouping` where they are.

---

## The stamp's replacement construct is measured: a floating table keeps its text in Google AND lands on the point

The stamp family's `04_chars_missing` cannot be reached by any row height. It is the construct: a
`wps:txbx` inside `wp:anchor behindDoc="1"` has **no text at all** in Google's export. So the
question is what to write instead, and `w:tblpPr` — a floating table, whose cell text is real text —
was measured today on a five-variant probe, one variant per page, uploaded to Drive once and
exported:

| variant | text in Google export | Google baseline (x, y) | LibreOffice baseline | asked |
|---|---|---|---|---|
| V1 inline table, control | **yes** | (72.8, 99.4) | (72.1, 99.2) | in flow, left margin |
| V2 `vertAnchor=page horzAnchor=page`, `tblpX`=6000 tw / `tblpY`=8000 tw, `tblOverlap=overlap` | **yes** | **(300.8, 419.3)** | (300.1, 419.3) | (300, 400) + 19.3 pt ascent |
| V3 the same offsets, `margin` anchors | **yes** | (372.8, 491.3) | (372.1, 491.3) | (372, 472) + ascent |
| V4 `tblpXSpec=center` `tblpYSpec=top` | yes, but the two lines collapse onto each other (y 105.2 and 106.1) | (188.2, 105.2) | (188.0, 91.3) | centred |
| V5 page anchors, absolute offsets, no `tblOverlap` | **yes** | (300.8, 419.3) | (300.1, 419.3) | (300, 400) + ascent |

**V2 is the construct.** Google keeps both lines as real text and lays them within **0.7 pt in x and
0.0 pt in y** of the LibreOffice render, which is itself within 0.1 pt of the offset asked for. No
`tblpXSpec`/`tblpYSpec` (V4 breaks the line layout), `w:tblOverlap w:val="overlap"` not required for
position (V5) but wanted so body text may sit over a stamp.

    <w:tblPr>
      <w:tblpPr w:leftFromText="0" w:rightFromText="0" w:topFromText="0" w:bottomFromText="0"
                w:vertAnchor="page" w:horzAnchor="page" w:tblpX="6000" w:tblpY="8000"/>
      <w:tblOverlap w:val="overlap"/>
      <w:tblW w:w="4400" w:type="dxa"/><w:tblLayout w:type="fixed"/>
      <w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/>
                    <w:bottom w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>
    </w:tblPr>
    <w:tblGrid><w:gridCol w:w="4400"/></w:tblGrid>

This also refutes, on the construct the engine would use, the hint from LibreOffice's own
`floattable-anchorpos` fixture that Google resolves a page-anchored `tblpY` from the text-area top
(that fixture's table landed 285 pt low). On a page with ordinary margins Google honoured the
page-absolute offset exactly. A tall header may still change it, so the engine's first build with
this construct must be checked on a page that has one.

A second fact from the same probe run, worth recording: Google also **drops the shaded band** behind
`INSPECTION CERTIFICATE` while keeping its white text, so a filled shape in the flow is not rendered
at all — the same family of loss as the text box, one layer down.

## Independent re-measurement of the pixel numbers, and one correction it forced

A second agent recomputed the whole breakdown from the three PDFs with its own code. All three
claims reproduce **exactly, to the pixel**: 66516 source ink; 4895 missing at 5 px (7.36 %); 2651
in the stamp band (54.2 %); 1983 in the paragraph band (40.5 %); 0 in the table band. It also found
the 261 px that fall outside the three bands (the bottom strip of the header line, a sub-threshold
shift) and showed the table's zero is a 5 px artefact: at 3 px the table band holds 457 missing
pixels, so the table *is* displaced, by less than 2.4 pt. That is the rung's 0.5 pt per row, seen
under the threshold.

**The correction matters.** Google's export does **not** drop the stamp shape. The stamp is present
as a **raster image**, correctly rotated, at (259.0, 409.3, 511.8, 463.3) — it is only the *text
layer* that is gone: zero rotated text lines, no extractable characters. So the loss is
`04_chars_missing` / `13_text_colours` / `45_char_accuracy` and nothing else, and a pixel metric
scores the stamp **better** in Google than in LibreOffice (which de-rotates it, putting source
glyphs up to 45 pt from any render ink). The two renderers therefore fail this document on opposite
axes, and no single number covers both. Any arm on the stamp must be judged on the text checks, not
on share5.
