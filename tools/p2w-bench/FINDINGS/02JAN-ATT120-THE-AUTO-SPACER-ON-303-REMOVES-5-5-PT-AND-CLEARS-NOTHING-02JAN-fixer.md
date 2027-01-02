# ATTEMPT 120 (18_displacement): the auto table-spacer on 303_discharge_summary removes 5.5 pt and clears nothing

**Date:** 02 Jan 2027 · **Class:** `18_displacement` · **Stage:** C (Google 48 / LO 81 of 244,
refused 0/0, snapshot CLEAR) · **Outcome:** reverted - built by hand, measured in Google, not landed.

---

## 1. What was done

Two sub-agents (see §5) decomposed the stored +15.0 pt `med_dy` of `303_discharge_summary`
(the one document the 02 Jan ceiling analysis says the exact-line lever family could clear) on a
REAL Google render, and named one step:

* the shift is acquired at the **body-level empty spacer paragraph immediately before the `w:tbl`**
  (paragraph mark `w:sz=2`, `w:before="158"`, `w:line="69"`, `w:lineRule="exact"`);
* Google lays that exact line at **2.35x its declaration** (8.100 pt for a declared 3.450 pt;
  28.100 pt for 12.000 pt) - the `max(2.65, 2.29 x declared)` law already in `DocxWriter.java:435`;
* the jump there is **+6.909 pt** (spacer excess +4.650, baseline-in-box +2.259), after which dy
  never comes back.

The spacer arm of attempt 114 (`w:before = spacerTw - 27`, `w:line = 27`, `w:lineRule="auto"`,
`DocxWriter.java:10688`) is scoped by `spacerAutoOk` to a document with **no `<w:drawing` and no
`<w:pict`**. 303 carries 23 extents (8 of them page-wide bands), so the arm does not fire on it.

## 2. The measurement

The arm was applied by hand to the built `.docx` (one attribute pair changed: `w:before="158"
w:line="69" w:lineRule="exact"` -> `w:before="200" w:line="27" w:lineRule="auto"`, `before+line`
still 227 tw so LibreOffice and Word see the same page), published as release `p2w-sp303-02jan`,
uploaded to Drive, copied to a Google Doc and exported, then scored by
`verify_google.py --docx <arm.docx>`:

| | HEAD (stored verdict) | arm |
|---|---:|---:|
| `med_dy` | 15.0 | **9.5** |
| `worst_dy` | 15.65 | **10.2** |
| `n_out` (budget 3 of 45) | 37 | **37** |
| checks | 46/47, failed `18_displacement` | 46/47, failed `18_displacement` |

The arm does exactly what the law predicts: **-5.5 pt of a +15.0 pt shift**. It clears nothing,
and it loses no check on 303.

## 3. Why it is not landed

* **No clean gain.** 303 still fails `18_displacement` at med_dy 9.5 pt, and no other document is
  in the widened set.
* **The unscoped arm was already measured and refused** (attempt 112): Google clean 46 -> 48,
  11 documents gained a check, **22 documents lost one check each, 21 of them 59_shape_anchor**,
  every loser carrying drawings. Widening the scope to admit 303 is therefore the refused arm.
* **A scope that admits 303 and excludes the losers was looked for and does not exist.**
  A drawing-size predicate (no drawing >= 20 x 4 pt) admits 65 documents and excludes 303 (its
  bands are 595 x 40 and 510 x 15 pt). A drawing-count cap (<= 23) is fitted to the gap between
  303's 23 extents and the smallest loser's 24 - a threshold, not a mechanism.

## 4. What is left on 303, measured

After the arm the residual dy is still a **ramp**, not a constant: -1.21 pt at src y 22,
+10.21 pt at src y 734 - slope 0.016 pt/pt, ~0.25 pt per line. So the remaining term is the
per-line pitch, and the only docx-visible lever on it is the face box:

* `autoBoxFaceEm()` returns 1.215 for DejaVuSans, so the negative-shift arm wants
  `before' = before + line - 1.215*size`, where HEAD writes `- 1.15*size`.
* That arm is gated by `faceBoxNegOk`, i.e. **`tallestWrittenPt <= 9 pt`** (attempt 125). 303's
  tallest written size is 13 pt (its Heading2), so it is out.
* Raising the cap to 13 pt re-admits the four debt-deepeners attempt 124 measured
  (302 1.75 -> 6.44, 315 5.71 -> 6.11, 340 27.67 -> 27.69, 350 58.84 -> 63.81), so it cannot land.
* A body-size predicate was tried as a replacement and rejected on its blast radius:
  "tallest auto-paragraph w:sz > 9 but the tallest non-Heading auto-paragraph <= 9" admits
  **55 of 244** documents (measured on `/scratch/work/p2w/out`), and 303's own body max is
  **9.5 pt**, so it would not even admit the document it was written for.

## 5. Sub-agents deployed (2)

* `303 displacement decomposition` - real Google render of 303, span-by-span dy table, the
  spacer jump named and confirmed by three probe renders (spacer deleted / line=240 exact /
  line=240 auto): the 2.348x exact-line law at two `w:line` values, `w:trHeight` contributing
  nothing. Finding: `FINDINGS-303-decomposition.md`.
* `clean vs solo-18 signature` - the 48 clean vs the 44 solo-18: **22/22 of the solo-18 with a
  hash-matched .docx carry `w:lineRule="exact"` on >= 50 % of paragraphs (median 0.92) and 0/18
  of the clean (max 0.04)**; 22/22 solo-18 are tables with `w:trHeight` on 100 % of rows against
  2/18 clean. Convicted by the budget clause 44/44, by the 2x-tolerance clause alone 0/44;
  median `n_out/runs_matched` 0.913 - a whole-page drift, not a localised defect.
  Finding: `FINDINGS-CLEAN-VS-SOLO18.md`.

## 6. What the next run should do

Do not rebuild the auto spacer for the drawing documents: it is measured to give no clean gain
and to cost 22 documents a check. The only lever left on 303's remaining 9.5 pt is the DejaVuSans
face box, and it is blocked by a LibreOffice pixel debt on four documents. What would re-open it
is a **construct that leaves LibreOffice's advance where HEAD has it while making Google's box
right** - the two readers' DejaVuSans boxes differ (1.215 vs 1.1641) and no `w:line` value under
`auto` can satisfy both, so it needs a different property, not a different dose.
