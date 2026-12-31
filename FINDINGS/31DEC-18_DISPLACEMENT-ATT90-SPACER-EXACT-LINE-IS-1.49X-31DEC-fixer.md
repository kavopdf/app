# 18_displacement, attempt 90 (31 Dec 2026) — Google charges the table spacer's exact line at 1.49x,
# not the 21.6 % the engine's own comment claims; folding the gap into w:before clears one document
# and breaks one check -> reverted

Built, converted (244, engine 89235b35e6857555), **131 of 244 `word/document.xml` moved, all 131
measured in Google and LibreOffice** (release `p2w-att90-spacerfold-31dec`, suffix
`att90spacerfold`). **Reverted**: `regress.py --check` REFUSED.

Tree back at `f3653aef41a937d4`; store restored from git; corpus reconverted (0 changed);
`gverify.py --report`: 244 verified / 42 clean / 0 refused.

## 0. Where the run started

Stage C. `gverify.py --report`: google 0 of 244 refused, libreoffice 0 of 244 refused, 42 clean of
244 in Google, 76 in LibreOffice. `snapshot.py`: 68 frozen, 0 still open, **CLEAR**. `selfcheck.py`:
221 tools, 0 broken. Class `18_displacement` (94.3 % of the leverage, **49 documents one check from
clean**).

## 1. The measurement that made this attempt possible: a real Google render, read line by line

Every attempt on this class for a month steered off a stored summary (`med_dy`, `worst_dy`). This
run exported **303_discharge_summary** from Google (release `p2w-att90-probe-31dec`, suffix
`att90sp`) and matched every source baseline against the render with PyMuPDF. The displacement is
**not one number** — it is two mechanisms, and they are visible in one table:

| region | dy at HEAD | what it is |
|---|---|---|
| DISCHARGE SUMMARY (13 pt, y 22.0) | **−1.21** | the page's first line, already fine |
| the flow, line by line, y 33 → 261.4 | +1.13 → **+8.10** | **a gradient**: +0.47 pt a line |
| the table block, y 283.9 → 343.9 | **+15.01** flat | a jump of **+6.91** at the table top, then flat |
| below the table, y 364.4 → 733.9 | +14.11 → +15.70 | carries the jump |

The gradient is `(r_google − 1.15) · size` a line — DejaVuSans 1.215 and DejaVuSerif 1.2002 against
the auto branch's assumed 1.15 em (the construct attempts 86/88 wrote). The **jump** is the table
spacer. LibreOffice lays the same document clean (42/42), so both terms are Google's alone.

## 2. The spacer, isolated by three byte arms (all measured in Google, one document)

303's spacer is written `w:before="158" w:after="0" w:line="69" w:lineRule="exact"` with the mark
`<w:sz w:val="2"/>`. Three hand-edited variants of the HEAD .docx, one Drive render each:

| variant | the block under the spacer rises |
|---|---:|
| `before=158  line=1`   | **7.90 pt** = 158 tw, i.e. **w:before is charged 1:1** |
| `before=0    line=69`  | **5.15 pt** = **1.49 x its 3.45 pt declaration** |
| `before=0    line=1`   | (the floor the two above are read against) |

7.90 + 5.15 = **13.05 pt**, additive, for a gap the page drew as 11.35 pt.

**This refutes the comment the emitter has carried since 27 Nov** (DocxWriter.java, the table
spacer): *"Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt
- 21.6 % of what is asked"*. On an empty spacer paragraph Google charges **149 %**, not 21.6 %. The
21.6 % law may be true for an exact line box holding TEXT; it is false for the spacer, and the
`SPACER_SPEND_FRAC = 0.70` split is built on it.

## 3. The attempt

`DocxWriter`, table-spacer emitter (the `spendTw > 0` branch): write the whole gap in `w:before`
(`before = spacerTw - spacerHairTw`, `line = spacerHairTw`), `-Dp2w.spacerfold=0` restores HEAD.
`before + line` is unchanged to the twip, so a reader that honours both lays the same page — measured
LibreOffice: +0.05 pt (1 tw) per spacer, nothing else moved.

## 4. The measurement — 131 of 244 `word/document.xml` moved, all 131 rendered in Google and LO

* Google clean **42 -> 43**. **`29_dot_leaders_txtpos` became CLEAN** (its last check was
  18_displacement).
* `07_stamp_over_table` **gained** `59_shape_anchor` (6 -> 5 failing).
* **`306_clinical_protocol_synopsis` LOST `59_shape_anchor`** (1 -> 2 failing) — its own
  displacement improved (med_dy 20.0 -> 15.4, worst 101.9 -> 96.8), and the text-to-drawn-box check
  it broke is not a displacement check.
* 0 page-count refusals on either renderer; LibreOffice unchanged on all 131.

`regress.py --check`:

    docx: 1 document(s) fail MORE of Google's 42 checks than the committed results:
    306_clinical_protocol_synopsis  1 -> 2 failing
    REFUSED.

## 5. What this leaves the next run

1. **The spacer fold is real and it is worth 1.70 pt per spacer** (up to 5.1 pt on a page with
   three) on **131 documents**, and it cleared `29_dot_leaders_txtpos`. Its blocker is one check on
   one document, `59_shape_anchor` on 306 — the same check that blocked attempt 89 on 312.
   All three documents the fold moved that carry shapes (29, 07, 306) have `wp:positionV
   relativeFrom="page"`, so anchor relativity does NOT separate them: the discriminator has to be
   found in the drawn box itself (306 has 95 wps:wsp, 07 has 18, 29 has 3 — a count is not it).
2. **The flow gradient is the other half** and is untouched here: 0.47 pt a line on 303, from
   `(r_google - 1.15)*size` on DejaVuSans (1.215) and DejaVuSerif (1.2002). Attempts 86/88 wrote it
   and it is worth 8.10 pt of 303's 15.01. A variant of 303 with BOTH terms applied by hand
   (release `p2w-att90-probe-31dec`, `303_v8_flow_spacer.docx`) was measured: the flow lands at
   +0.55..+2.15 and the table block at **+7.36**, still out of tolerance — the table's own first-row
   term (Google charges the cell's `w:line="189" exact` at 1.49x too, 14.61 pt against the 10.91 pt
   the model intends) is the third term and it is **not** fixed by either.
3. So 303 needs three: the flow box, the spacer fold, and the cell line. `303_v8_flow_spacer` is
   the reference build; the cell arm (`boxExactCellEm`) excludes these cells because its scope is
   `lineTw <= 0.5*boxTw` (hairline cells only) and 189 tw is not a hairline.
