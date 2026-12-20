# THE FLOORED AUTO LINE SCALES THE PITCH BY boxTw/240 — AND THE FIX TRADES, SO IT IS REVERTED

**Run:** fixer, 20 Dec 2026. **Row worked:** `regression:06_rect_paid_stamp_red_transparent` (pending
row 1, attempt 5 of 5). **Engine at start and at end:** `8c70c77ab0a196009e554653c8741ce59f594fe9ee3051f8d7618736c56d1651`
(the tree's `52aee07e3fb0f26f`). **Nothing landed.** This file is the record so the next run does not
rebuild it.

---

## 1. The row, measured, not remembered

    python3 tools/p2w-bench/pending.py | head -8
    1. [regression] 06_rect_paid_stamp_red_transparent
       share5 0.00 -> 3.66 (+3.66); Google on this engine 37/42, failing 04_chars_missing,
       13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor

`benchmarks/RANKING-BASELINE.csv` (15 Nov) and `benchmarks/RANKING.csv` (now) for the same document:

| | signature | problem | share1 | share5 | share10 | median_pt | p90_pt | max_pt |
|:--|:--|:--|--:|--:|--:|--:|--:|--:|
| baseline | clean | none | 0.80 | **0.00** | 0.00 | 0.96 | 1.44 | 1.92 |
| now | displacement | content-present-wholly-displaced | 11.45 | **3.66** | 1.65 | 1.92 | 5.76 | 8.64 |

`python3 tools/p2w-bench/measure1.py 06_rect_paid_stamp_red_transparent` on the HEAD engine prints
`share5 3.66  share10 1.65  median 1.92  max 8.64  displacement  recall 100.00` — the committed row
is reproducible on the engine in the tree. The defect is real and it is not stale.

## 2. What the page actually does

Both renders are one sheet; the page count is not involved. Word-level positions from the two PDFs,
the ten lines after the item table:

| source y | render y | drift | line |
|--:|--:|--:|:--|
| 342.31 | 342 | 0 | Sub Total |
| 349.21 | 348 | −1.2 | Amount in words … |
| 355.31 | 352 | −3.3 | Discount 5% |
| 362.76 | 358 | −4.8 | Pharmacist: K. Ramesh … |
| 368.31 | 363 | −5.3 | CGST 6% |
| 377.21 | 369 | −8.2 | Store timing: 8:00 AM … |
| 381.31 | 373 | −8.3 | SGST 6% |
| 391.21 | 382 | −9.2 | Prescription No. 4471 … |
| 406.40 | 397 | −9.4 | 1,352.88 / NET AMOUNT |
| 423.67 | 415 | −8.7 | Goods once sold … |

A cumulative **9 pt** compression of the block. The page drew 13.0 pt pitches for 8.5 pt type in the
right-hand column and 13.5–14.5 pt for 7.5–8.0 pt type in the left; the render lays 10–11 pt.

## 3. Why — the engine's own numbers

`-Dp2w.traceLines=` on the HEAD engine, the same ten lines:

    flowRow     y=350.00  before=314 line=12   Sub Total
    flowFromBox y=356.00  before=109 line=10   Amount in words …
    flowRow     y=363.00  before=129 line=12   Discount 5%
    flowFromBox y=370.00  before=129 line=11   Pharmacist …
    flowRow     y=376.00  before=108 line=12   CGST 6%
    flowFromBox y=384.00  before=149 line=10   Store timing …
    flowRow     y=389.00  before=89  line=12   SGST 6%
    flowFromBox y=398.00  before=169 line=10   Prescription …
    flowRow     y=415.00  before=328 line=13   NET AMOUNT
    flowFromBox y=430.00  before=290 line=10   Goods once sold …

Two columns are laid as **one flow**, so each line's pitch is the gap to the line *beside* it —
5.95, 7.05, 7.00, 6.00, 7.95, 5.05, 8.95 pt. Every one is under one line box, so `spacing()` floors
them, and the emitted `.docx` carries `w:lineRule="auto"` with `w:before="0"`:

    <w:spacing … w:before="0" w:after="0" w:line="119" w:lineRule="auto"/>   Amount in words …

**That is the defect, and it is general.** Under `lineRule="auto"` a reader advances by
`line/240 × its own line height`, not by `line/20` pt. The floored branch
(`DocxWriter.spacing()`, the `if (b < 0)` block) writes `line = beforeTw + lineTw`, which is the
pitch **in twips** — so the advance is the pitch the page drew only when the reader's line height is
exactly 240 tw (12 pt). For 7.5 pt type the reader's box is `1.15 × 7.5 = 8.6 pt = 172 tw`, and the
advance is multiplied by **0.72**. Once per floored paragraph, cumulatively: ten of them is the 9 pt.

This is not the floor being wrong. The floor is right — the construct's own comment
("A PARAGRAPH WHOSE PITCH IS UNDER ONE BOX MUST NOT KEEP A WHOLE BOX", measured 08 Dec on
`newsletter-3col-header-footer`) is correct. What is wrong is writing a pitch where the reader will
scale it.

## 4. The change, and what it measured

`DocxWriter.spacing()`, floored branch, solved for the line that makes
`line/240 × boxTw` equal the pitch the page drew:

    long pitchTw = (long) beforeTw + lineTw;
    lineOut = (int) Math.max(1L, Math.round(pitchTw * 240.0 / (double) boxTw));

Built, and the row closes:

    06_rect_paid_stamp_red_transparent   share5 0.00  share10 0.00  median 0.96  max 2.40  clean/none

**Full corpus, LibreOffice, both arms, 244 of 244 measured** (`tools/p2w-bench/measure1.py` over
every PDF in `/scratch/work/p2w/corpus`, one JVM per document):

    BETTER 51    SAME 178    WORSE 14

Best movers: `66_two_col_footnotes_bottom` 78.06 → 2.92, `312_affidavit_stamp_paper` 64.13 → 1.99,
`gst-invoice-horizontal-rules-only` 46.21 → 0.38, `eq-inline-01` 38.86 → 6.16,
`600_reviewed_invoice_with_annotations` 38.53 → 8.22, `53_single_space_body_15_headings` 13.10 → 0.00,
`322_mutual_fund_factsheet` 7.04 → 0.00.

And the 14 that got worse — the reason it cannot land:

| document | before | after |
|:--|--:|--:|
| 46_chart_coloured_labels_body_text | 7.30 | **57.66** |
| 350_question_paper | 58.96 | 66.46 |
| 55_sidebar_box_beside_body | 27.54 | 34.13 |
| 70_magazine_drop_cap_photo_caption | 32.69 | 37.00 |
| journal-2col-with-footnotes | 45.94 | 48.13 |
| 382_architecture_diagram | 9.88 | 11.82 |
| 374_org_chart | 5.47 | 7.37 |
| 332_bom_on_drawing | 10.67 | 12.08 |
| report-2col-table-spanning-both-columns | 42.37 | 43.39 |
| Prakashan_Print_Fidelity_Handbook | 68.08 | 68.87 |
| price-list-2col-dense-right-aligned | 2.66 | 3.32 |
| 353_admit_card | 1.22 | 1.82 |
| eq-mixed-06 | 70.67 | 70.86 |
| price-list-right-aligned-amounts | 2.08 | 2.18 |

No page-count refusal on either arm: all 14 keep their source page count in LibreOffice, and
`Prakashan_Print_Fidelity_Handbook` stays 10 → 10. So this is not a Stage A trade; it is a Stage B
regression.

## 5. The two narrowings tried, and why they did not save it

**Narrowing 1 — gate on the pitch being a plausible line pitch (`pitchTw >= 10 * size`, i.e. half an
em).** `46_chart`'s twelve month names share one baseline (all at y=412.00) and arrive as 0.5–2.4 pt
pitches under 6.5 pt type, 0.08–0.37 em — not a line pitch at all. Measured: `46_chart` 57.66 →
**29.80**. Still 22.5 pt worse than the 7.30 it started at.

**Narrowing 2 — additionally require `beforeTw > 0`** (the page drew a gap above this line; with
`before=0` the line is on the previous baseline already). Measured: `46_chart` **29.80**, unchanged.

**Why neither works, measured.** Diffing `word/document.xml` between the two arms shows the change
is not confined to floored paragraphs: non-floored ones move too —
`w:before` 86 → 91, 442 → 454, 2018 → 2059. That is `resync()`: the writer re-syncs to what it
wrote, so **one solved line moves the `before` of every line after it on the page**. A predicate on
the floored line itself cannot contain that; the harm is in the cascade, not in the line. Any future
attempt has to constrain the cascade (or solve the whole page's pitch model at once), not the gate.

## 6. The decision, and what would overturn it

**Reverted in this run.** `git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`,
engine rebuilt to `8c70c77ab0a19600`, and
`measure1.py 06_rect_paid_stamp_red_transparent` prints `share5 3.66` again — the row is back to its
committed value, not to an unmeasured one.

The reason is OWNERSHIP 4d, which is absolute: *"A change that makes any document worse on any
check, on either renderer, is reverted in the run that made it… There is no exception for a change
that also improves something else."* 51 better against 14 worse is exactly the trade that section
forbids, and `46_chart_coloured_labels_body_text` 7.30 → 57.66 is not a rounding.

**What would overturn this decision.** A form that keeps the advance correction on the lines that
need it and leaves the page's remaining `before` values alone — i.e. a solve that is applied to the
page's pitch model as a whole (so `resync` consumes the corrected advance instead of cascading a
delta), or one that is confined to a page whose flow is a genuine two-column interleave. Measured
both arms, full corpus, 0 worse, is the bar. Until then the 9 pt compression on
`06_rect_paid_stamp_red_transparent` stands, and `regression:06_rect_paid_stamp_red_transparent` is
at attempt 5 of 5 and SKIPPED — the row is closed by evidence, not by being ignored.

## 7. What this run leaves behind

* `regression:06_rect_paid_stamp_red_transparent` — attempt 5/5 recorded with the numbers above, row
  SKIPPED. It is closed by attempts that proved the trade, which is one of the two ways a row closes.
* A general, reproducible statement of the defect (§3) with the trace that shows it.
* 51 documents' worth of measured improvement that a future run can re-derive in one build, and the
  exact 14 that block it, so it starts from the cascade and not from the gate.
* No engine change. `regress.py --check` PASS on the reverted tree.

---

## 8. THE LEAD THIS RUN FOUND AND DID NOT HAVE TIME TO MEASURE

`DocxWriter` already contains the correct model of what LibreOffice lays for an auto line, and it
already contains the gate that keeps this class of change off pages it does not own. Both were
written for the shave arm and neither is used by `spacing()`:

    /** One top-level paragraph's share of loAutoDeficitTw. */
    float em = loFaceEm(face);
    if (em < 0f) return;                       // unmeasured face: the page is NOT this arm's to move
    if (line < 120) out[1] = 1;                // a floored fragment
    int effLine = Math.max(line, 120);         // LO clamps proportional spacing at half a line
    float sTw = em * (maxSz / 2f) * TWIPS_PER_PT;
    int charge = Math.round(effLine / 240f * sTw);

    private static float loFaceEm(String face) {
        case "NotoSansDevanagari": return 1.3036f;
        case "NotoSerifTamil":     return 1.5586f;
        case "NotoSans":           return 1.3636f;
        case "Times New Roman":    return 1.1517f;
        case "Liberation Serif":   return 1.1517f;
        case "Liberation Sans":    return 1.1509f;
        default:                   return -1f;   // not measured: do not guess
    }

Three things follow, and they change the shape of the fix:

1. **`max(line, 120)` is the real mechanism, not `line/240 × 1.15em`.** LO clamps proportional
   spacing at half a line, so every floored line — 5, 66, 101, 119 tw — lays the SAME half-line.
   That is why the block compressed uniformly by 9 pt and why §3's "×0.72" is the right direction
   but the wrong arithmetic. The line to write is `round(240 × pitchPt / S)`, not
   `pitchTw × 240 / boxTw`.

2. **`loFaceEm()` returning -1 IS the gate.** This file's own comment records the measurement that
   makes it one: *"Measured on this engine with a 1.30 default: bank-statement-horizontal-rules-only
   (Arial 6.5 pt, 19 floored fragments) and 350_question_paper (DejaVuSans 8 pt, 18) were each shaved
   76-77 pt of white space and gained nothing… Restricting the arm to a measured face removes both
   and keeps every document it actually fixes."* `350_question_paper` is the SECOND-WORST row in §4.
   The predicate that excludes it is already written and already measured — §5's two gates were
   invented from scratch while this one sat in the same file.

3. **Arial is the one missing entry.** `06_rect`'s `.docx` carries `w:ascii="Arial"` and `Arial` is
   not in the table, so the gate as written would exclude the row this run fixed. LibreOffice
   substitutes **Liberation Sans** for Arial and the code already treats `Times New Roman` and
   `Liberation Serif` as the same 1.1517 — so `"Arial" → 1.1509f` is the same substitution this table
   already makes for the serif pair, not a new guess.

**The next attempt is therefore:** solve `lineOut = round(12 × pitchTw / (em × size))` for floored
lines, gated on `loFaceEm(face) >= 0` with `Arial` mapped to Liberation Sans's 1.1509 — and, because
§5 proved the harm travels through `resync()`, the page's height accounting (`spacingTw` charges
`line` as twips and would charge the solved value as extra height) must use the advance, not the
line. Measure both arms, full corpus, 0 worse, or it does not land.
