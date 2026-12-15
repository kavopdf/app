# THE GROWTH ON THE NINE GOOGLE-ONLY REFUSALS IS THE HAIRLINE `w:line`, MEASURED PER ELEMENT

**16 Dec 2026 · measurement sub-agent of the 16 Dec fixer run · engine `7cef7b3b4a2da27c` · no engine
change, nothing built into the tree**

Stage A. The nine documents LibreOffice lays correctly and Google does not:

    041122-Account_Opening_Form 9/12 · 300_prescription_rx 1/2 · 330_cad_drawing_sheet 1/2 ·
    Account_Opening_Form_Fillable_filled 9/12 · Prakashan_Print_Fidelity_Handbook 10/12 ·
    eq-matrix-05 1/2 · itr-computation-with-slab-table 1/2 · price-list-right-aligned-amounts 1/2 ·
    script-devanagari-heavy-08 1/2            (source pages / Google pages)

## Method, and its one honest limit

LibreOffice is the control: it lays the source page count for all nine. The growth was measured as the
paired-line displacement, in points, between the LibreOffice render of the engine's `.docx` and a locally
rendered counterfactual in which every `w:lineRule="exact"` is rewritten to `auto` with `w:line=240` -
i.e. LibreOffice laying the face's own line height, which is the construct Google is said not to
implement. PyMuPDF line origins, in points.

**The limit, stated first: the counterfactual does NOT reproduce Google's page count.** Locally it gives
10, 2, 1, 10, 11, 2, 1, 1, 1 against Google's 12, 2, 2, 12, 12, 2, 2, 2, 2. It matches `300_prescription_rx`
and `eq-matrix-05` only. So the hairline declaration is a real and large term, and it is **not the whole
of the defect** - which is the most useful thing in this file.

## 1. Per document

| document | src | LO | growth (pt) | lines paired | elements ≥0.5 pt | median | max |
|---|---:|---:|---:|---:|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 9 | **783.19** | 1294 (1.000) | 75 | 3.60 | 816.5 |
| 300_prescription_rx | 1 | 1 | **2.90** | 50 (1.000) | 2 | 5.20 | 8.6 |
| 330_cad_drawing_sheet | 1 | 1 | **−38.30** | 40 (1.000) | 2 | 1.10 | 1.3 |
| Account_Opening_Form_Fillable_filled | 9 | 9 | **783.19** | 1322 (1.000) | 98 | 3.60 | 816.5 |
| Prakashan_Print_Fidelity_Handbook | 10 | 10 | **823.59** | 882 (0.997) | 127 | 2.30 | 673.5 |
| eq-matrix-05 | 1 | 1 | **415.64** | 107 (0.843) | 41 | 3.80 | 60.3 |
| itr-computation-with-slab-table | 1 | 1 | **3.70** | 114 (1.000) | 8 | 5.75 | 6.4 |
| price-list-right-aligned-amounts | 1 | 1 | **30.90** | 201 (1.000) | 62 | 1.25 | 1.7 |
| script-devanagari-heavy-08 | 1 | 1 | **184.30** | 32 (1.000) | 18 | 13.15 | 16.9 |

The two 9-page forms carry 8 and 9 hard page breaks (`w:type="page"`), so they were also measured
unpaginated on a 6000 pt sheet, per segment: 041122 **−46.80**, Fillable **−13.00**, Prakashan **+92.10**.
The sign flips on the two account forms because their `.docx` declares both tiny boxes (`w:line=1` tw ≈
0.05 pt) *and* very large ones (`w:line=3164` tw ≈ 158 pt); suppressing exact shrinks the large ones more
than it grows the small ones.

## 2. The construct, per element - natural line heights were measured, not assumed

A synthetic `.docx` laid one specimen per face/size pair and the modal origin-to-origin distance was
taken; 76 combinations, plus 24 for the Indic faces.

| document | construct | declared | face lays | growth |
|---|---|---|---|---|
| script-devanagari-heavy-08 | 30 × `NotoSerifDevanagari` `w:sz=22` (11 pt) | `w:line="13"` tw = **0.65 pt** | **17.10 pt** | **+16.45 pt each, +174.5 pt realised** |
| eq-matrix-05 | 17 × maths cell `CMEX10`/`CMMI10`/`CMR10` `w:sz=21` | `w:line="13"` tw = 0.65 pt | 14.30 pt | +13.65 pt each |
| eq-matrix-05 | 13 × same cells | `w:line="218"` tw = 10.90 pt | 14.30 pt | +3.4 pt |
| 041122 / Fillable | 390 / 360 cell paragraphs, `Effra` `w:sz=2` (1 pt) | `w:line="1"` tw = **0.05 pt** | **1.40 pt** | +1.35 pt each ≈ **527 / 486 pt of 783** |
| Prakashan | 131 × body `w:line="1"` tw at `w:sz=15` | 0.05 pt | 10.20 pt | **+10.15 pt each** |
| Prakashan | 104 × cell `Noto-Serif` 14 pt | `w:line="175"` tw = 8.75 pt | 9.50 pt | +0.75 pt each |
| price-list-right-aligned-amounts | 32 × row `Times New Roman` 16 pt | `w:line="156"` tw = 7.80 pt | 9.20 pt | +1.40 pt each |
| itr-computation-with-slab-table | 7 × `w:line="10"` tw at `w:sz=14` | 0.50 pt | 8.00 pt | +7.50 pt each |
| 300_prescription_rx | 1 × cell `w:line="90"` tw = 4.50 pt | 4.50 pt | 13.10 pt | +8.6 pt |
| **330_cad_drawing_sheet** | **none of the above** | — | — | **+0.10 pt: there is no line-rule defect here at all** |

## 3. What this changes for the next run

1. **The largest single term is a hairline `w:line` on a paragraph whose face is far taller.** It is the
   "cell line box" the 15 Dec per-element audit named, now with a number and a construct per document.
2. **`330_cad_drawing_sheet` is a different defect entirely.** Its last ink sits at y = **563.9 of a
   595.28 pt page - 31.4 pt of slack** - and `w:pgMar` declares `w:bottom="0"`. Google needs ~31 pt more
   than LibreOffice does on a page with that much room left. That is a vertical-reserve/slack defect and
   no spacing construct will reach it.
3. **`300_prescription_rx` is not a hairline problem either** - the counterfactual moves it 2.90 pt. Its
   79 pt (the 16 Dec fixer finding) is the `w:line=477 auto` floor, the two empty paragraphs and the
   column, as that finding says.
4. **`itr-computation-with-slab-table` (3.70 pt) and `price-list-right-aligned-amounts` (30.90 pt)** are
   within a few points of their page foot, so a small construct clears them - and they are the two
   cheapest of the nine.
5. **Do not treat "suppress `lineRule=exact`" as the fix.** It under-explains six of the nine, and every
   form of it that has been built (pitchinline, the auto construct, the floored-line arm) is on record as
   moving the LibreOffice baseline.

## 4. What was not done

* No Google render was inspected by this measurement. Every number is LibreOffice laying a modified
  `.docx`. The claim "Google charges `w:before` on top" was given, not measured here.
* `eq-matrix-05` is only 84.3 % pairable (the maths columns re-order between renders); its 415.64 pt is a
  lower bound on what pairing can see.
* `w:contextualSpacing`, `w:widowControl`, `w:keepNext` and `w:tblCellMar` were not tested as separate
  contributors.
* The residual 200+ pt on the two account forms was not attributed to a second construct.

The measurement data is committed beside this file: `FINDINGS/16DEC-GROWTH-AUDIT/` (`final.json`,
`natural.json`, `pitch.json`, `seg.json`, `tall.json`, `paras.json`).
