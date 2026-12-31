# FINDING — attempt 94: Google charges an empty spacer paragraph's exact line at 2.29x its declaration, not 21.6 %, and the model in DocxWriter.java:10433 is 10x low

**Conclusion in one line:** a synthetic probe rendered through Google Docs and five corpus
documents agree on one law — Google charges an empty spacer paragraph `w:before` 1:1 plus
`max(2.65 pt, 2.29 x declared exact line pt)` — where the engine's own comment and the constant
`SPACER_SPEND_FRAC = 0.70` are calibrated on `2.5873 * max(L/240, 0.06)` pt, which is **10.6x too
small** at L=69 tw. Nothing landed this run: the law is an instrument result, and the arms it
implies were already refuted on `59_shape_anchor` (attempts 78 and 90).

## 1. The synthetic probe (new, one Google render)

`spacerprobe.docx` (release `p2w-att94-spacerprobe-31dec`, suffix `att94spacer`, rendered through
`gone.py --no-collect --allow-foreign`, export kept at
`/scratch/work/exp/spacerprobe__att94spacer.pdf`, LibreOffice render at
`/scratch/work/exp/spacerprobe.pdf`).

The document is a chain of Times New Roman 10 pt markers, each pair separated by ONE empty
paragraph carrying `<w:rPr><w:sz w:val="2"/></w:rPr>`, with the spacer's `w:before` / `w:line` /
`w:lineRule` varied. The cost of a spacer is the marker-to-marker advance minus the control
advance (11.49 pt in Google, 11.50 pt in LibreOffice).

| spacer | declared before | declared line | Google cost | LibreOffice cost | Google line box |
|---|---:|---:|---:|---:|---:|
| none (control) | 0 | - | 0.00 | 0.00 | - |
| before=158, line=69 exact | 7.90 pt | 3.45 pt | **15.50** | 11.40 | 7.60 |
| before=0, line=69 exact | 0 | 3.45 pt | **7.59** | 3.50 | 7.59 |
| before=158, line=1 exact | 7.90 pt | 0.05 pt | **10.54** | 8.00 | 2.64 |
| before=0, line=1 exact | 0 | 0.05 pt | **2.65** | 0.10 | 2.65 |
| before=109, line=47 exact | 5.45 pt | 2.35 pt | **10.62** | 7.80 | 5.17 |
| before=0, line=240 auto | 0 | 240 auto | **2.65** | 1.40 | 2.65 |
| before=0, line=200 auto | 0 | 200 auto | **2.21** | 1.40 | 2.21 |

Two facts fall out:

* **`w:before` is charged 1:1** (158 tw = 7.90 pt exactly, twice, at both line values) — the same
  thing attempts 76/79/90 measured.
* **The exact-line box is `max(2.65 pt, 2.29 x L)`**, where L is the DECLARED line in points.
  3.45 -> 7.59 (2.20x), 2.35 -> 5.17 (2.20x), 0.05 -> 2.65 (a floor). The auto branch is
  proportional to `L/240` and reads 2.65 at 240.

## 2. The same law on real documents (sub-agent, 5 corpus documents)

A sub-agent moved the table gap out of the spacer paragraph into `w:after` of the preceding
paragraph on five built documents and rendered both HEAD and the probe in Google. The shift it
measured is a constant step below the spacer, 0.00 above it, so it is the spacer's own charge:

| document | declared gap | Google charged | over-charge | implied line box |
|---|---:|---:|---:|---:|
| 303_discharge_summary | 11.35 pt | 15.79 | 4.44 | 7.89 = 2.29 x 3.45 |
| 342_packing_list | 7.80 pt | 10.83 | 3.03 | 5.38 = 2.29 x 2.35 |
| 320_balance_sheet_statutory | 11.85 pt | 16.48 | 4.63 | 8.14 = 2.29 x 3.56 |
| 301_lab_report_panel | 17.85 pt | 24.81 | 6.96 | 12.26 = 2.29 x 5.36 |
| 325_demat_holdings_statement | 12.90 pt | 17.93 | 5.03 | 8.86 = 2.29 x 3.87 |

The engine writes `before = 0.70 G`, `line = 0.30 G` (`SPACER_SPEND_FRAC`, DocxWriter.java:160 and
:10465), and 0.30 x G is exactly the line column above on all five. So the whole over-charge is
`0.29 x (0.30 G) = 0.087 G` — i.e. the spacer is charged `G + 1.29 x line`, not the `G` the engine
believes it wrote. `18_displacement` cleared on none of the five (5.1–13.8 pt of median drift left)
and 342 lost `59_shape_anchor`. LibreOffice did not move on any of them: identical gdisp numbers,
`+0.00 pt mean`, same check verdicts.

## 3. What this refutes in the engine's own comments

`DocxWriter.java:10433` and `:10468`:

    Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt
    - 21.6 % of what is asked

At L=69 tw that predicts 0.744 pt; Google charges 7.60. At L=1 it predicts 0.1552 pt; Google
charges 2.65. **The formula is right for `lineRule="auto"` (240 -> 2.5873 predicted, 2.65
measured) and wrong by 10x for `lineRule="exact"`.** Every arm that reasoned from it —
`SPACER_SPEND_FRAC`, the hairline at 1 twip, attempt 78's "0.219*want" — was reasoning from a
number that does not describe the thing it is printed against.

The optimal split under the measured law is NOT the hairline: charge = `G - L + max(2.65, 2.29L)`
is minimised at `L = 2.65/2.29 = 1.157 pt = 23 tw`, giving `G + 1.49 pt`; the current hairline
(L=1 tw) gives `G + 2.60 pt`. That is 1.1 pt per spacer left on the table by the landed fold
(attempt 91b), and it is LO-neutral to the twip (`before + line` still equals the gap).

## 4. What is NOT available, and why (sub-agent, 244 documents)

A second sub-agent re-implemented the fold on the rebuilt corpus and searched for a
docx-visible predicate that would let it be widened past the landed hairline ∧ gap>301 scope.
Of the 131 documents the fold moves, 52 already fail `59_shape_anchor` and 79 pass; 6 of those 79
lose it. Across 26 numeric properties, 13 booleans and every pairwise threshold conjunction:
**0 separating predicates**. `purchase-order` (loses) and `invoice-line-items-qty-rate-amount`
(keeps) have identical shape profiles; `306_clinical_protocol_synopsis` (loses) and
`341_shipping_manifest` (keeps) share the same gap to the twip and the same 5.65 pt shift.
`59_shape_anchor` convicts a run only when its offset from the enclosing rect's centre exceeds
3.0 pt, and whether a given run crosses depends on its own box-relative dy at HEAD — a Google
render quantity, not a byte.

**Consequence for the class: the spacer fold cannot be widened from the .docx. Any further gain
from this mechanism is capped at the 10 documents attempt 91b already moves.**

## 5. Attempt 94, the part that was a real change and was refuted

Before the probe, one live Google render on 303_discharge_summary (release
`p2w-att94-headstyle-31dec`, suffix `att94hs`) tested the 31 Dec sub-agent finding that Google
adds the `Heading1/2/3` paragraph STYLE's `w:spacing` (`before 120/240/360`, `after 60`) on top of
the paragraph's own direct `before=0 after=0` — 300 tw = the 15.00 pt shift 303 carries exactly.
Byte edit: the three heading styles' `w:before`/`w:after` set to 0 in `word/styles.xml`.
**REFUTED**: `gdisp.py` on the HEAD render and the probe render gives the identical
`mean|dy| 8.19 median 12.77 max 13.98` and `+0.00 pt mean`. Google ignores the style spacing on a
paragraph that carries its own.

## 6. Cost

Google renders this run: 4 (303 HEAD, 303 heading-style probe, spacerprobe, plus the sub-agent's).
Two sub-agents deployed, both named in the report. Engine unchanged (9a9320bcf5d05b07), corpus
unchanged, 0 of 244 word/document.xml moved, store unchanged. Google clean 44 of 244, LibreOffice
77 of 244, refused 0 / 0.
