# ATT113-B — audit of the `315_gazette_notification` "debt" claim

**Question.** The pipeline records the frozen debt score `share@5` for `315_gazette_notification`
as **5.21 (HEAD) → 5.71 (ARM)**, a +0.50-point rise, and the engine change is `w:before`
250 → 241 twips on paragraphs. Is that a real loss of fidelity, or a metric artefact?

**Answer: a metric artefact.** The change moves ink by 0.45 pt (0.94 px at the instrument's
150 DPI). No ink pixel in the ARM render is more than **2.00 px (0.96 pt)** from ink in the HEAD
render; the median pixel distance to the source ink *improves*; p90 and max distance to the
source are bit-identical; text recall, font share and ink-pixel count are identical. The +0.50 pp
is 104 source ink pixels crossing a quantised threshold that `p2w.py`'s integer-truncated EDT
sets at 6.0 px (2.88 pt), not at the nominal 5 px.

---

## 1. What was measured, and how

* Renders: `soffice --headless --convert-to pdf` on `315_HEAD.docx` and `315_ARM.docx`
  (LibreOffice in the sandbox). My two renders are byte-identical in page content stream to the
  ones `p2w.measure_doc()` produced for itself (md5 of `page.read_contents()`:
  `75d96ec8…` for HEAD, `a4ea24ef…` for ARM, in both cases) — the LibreOffice render is
  deterministic here, so the comparison is reproducible.
* Scoring: `p2w.measure_doc("/scratch/work/z/315_source.pdf", "<docx>")` — the same function the
  pipeline calls. `measure_doc(pdf, dx)` takes the **source PDF** first and the **docx** second,
  renders the docx itself via `conv()`, and returns `share1/share2/share3/share5/share10`
  (worst page, `position()`), `median_pt/p90_pt/max_pt`, `invent5`, `text_recall`,
  `font_share`, `order_share`.
* Instrument check: my independent HEAD run reproduced the stored **share@5 = 5.21** to the
  hundredth, and my ARM run reproduced the claimed **5.71**. The instrument matches the
  pipeline's.
* `share@N` = the percentage of **source ink pixels** whose distance to the nearest render ink
  pixel exceeds N px (`position()`: `(sm & (d>t)).sum()/n*100`). `INK = 68`, `DPI = 150`,
  `1 px = 0.48 pt`.
* **Gotcha found in the instrument:** `p2w.edt()` returns `distance_transform_edt(~mask).astype(np.int32)`
  — the Euclidean distance is **truncated to an integer**. So the "5 px" band really means
  *true distance ≥ 6.0 px = 2.88 pt*. Recomputing with the truncated distances reproduces 5.21
  and 5.71 exactly; computing with untruncated floats gives 7.92 % and 8.27 % instead. The
  threshold sits on a discontinuity, which is what lets a sub-pixel shift move half a point.

## 2. Position numbers (worst page = page 1, the only page)

| measure | HEAD | ARM | delta |
|---|---|---|---|
| share@1px | 44.00 | 43.86 | **−0.14** |
| share@2px | 27.37 | 27.71 | +0.34 |
| share@3px | 17.46 | 17.92 | +0.46 |
| **share@5px** | **5.21** | **5.71** | **+0.50** |
| share@10px | 0.81 | 0.87 | +0.06 |
| median_pt (unmatched ink) | 1.44 | 1.44 | 0.00 |
| p90_pt | 2.88 | 2.88 | 0.00 |
| max_pt | 8.64 | 8.64 | 0.00 |
| invent5 | 2.26 | 2.50 | +0.24 |
| text_recall | 100.0 | 100.0 | 0.00 |
| font_share | 100.0 | 100.0 | 0.00 |
| order_share | 99.55 | 99.55 | 0.00 |
| source ink px | 20741 | 20741 | — |
| render ink px | 19796 | 19796 | **0** |
| source ink px beyond 5 px | 1081 | 1185 | **+104** |

104 / 20741 = 0.50 pp — the whole of the debt rise is 104 pixels crossing one threshold.

## 3. Per-check pass/fail

The 42-check suite (`01_page_count` … `61_blank_not_filled`) is **not shipped in the bundle**;
the zip carries `p2w.py` (the position/content instrument) plus the stored ARM check record
`315_lo_ARM.json`. So:

* **ARM** — from the stored record: **41/42 passed, 1 failed: `18_displacement`** (n_out 11 vs
  budget 2, med_dy −1.2, worst_dy 4.7). Every other check passes, including
  `01_page_count` 1/1, `17_matched_runs` 35/35, `45_char_accuracy` 100/100,
  `34a/b/c_span_*` 100/100/100, `23_line_pitch` (8.4 → 8.2), `44_header_footer` 5/5.
* **HEAD** — no stored check record is in the bundle; the brief states it read 41/42 with
  `18_displacement` failed. I could not re-run the other 41 checks (the checker is not in the
  zip), but everything `p2w.py` can compute is identical between the two renders: page count
  1/1, matched runs 35/35, chars_missing 0 / chars_src 1110 (text_recall 100), font_share 100,
  order_share 99.55, render ink pixels 19796, p90 2.88 pt, max 8.64 pt.
* **Checks that change:** only `18_displacement` (already failing in both). Re-deriving it by
  matching spans on text and taking `dy = render_y − source_y` reproduces the stored ARM numbers
  (med −1.199 vs −1.2, worst −4.699 vs 4.7, the 11 out-runs and their texts in the same order);
  on HEAD it gives med −1.0, worst 4.3, 8 out-runs — i.e. **failing in both, and 0.4–0.5 pt
  worse in ARM**. (`23_line_pitch` reads 8.1 in my HEAD recomputation vs 8.2 stored for ARM, but
  that is a tie-flip: HEAD has 12×8.1 + 10×8.2, ARM has 12×8.2 + 10×8.1 — the same multiset,
  the median just lands on the other side. Not a real change; passing in both.)

## 4. Vertical displacement against the source (span-matched, 35 runs each)

| | HEAD | ARM |
|---|---|---|
| runs matched | 35 | 35 |
| median dy | **−1.0 pt** | **−1.2 pt** |
| worst dy | **−4.3 pt** | **−4.7 pt** |
| runs beyond 0.4×size tolerance | 8 | 9 |

Per-run change ARM − HEAD: **27 runs moved by −0.4 / −0.5 pt, 8 runs unmoved, max |Δdy| = 0.50 pt**
(extraction is rounded to 0.01 pt; the docx change is exactly 9 twips = 0.45 pt).
All deltas are negative, so ARM does push those lines *further* from the source — the direction
is genuinely worse, by 0.45 pt.

## 5. Why the direction is real but the score rise is not a fidelity loss

The ink displacement between the two renders, measured with the instrument's own EDT:

* HEAD ink → nearest ARM ink: **max 2.00 px = 0.96 pt**, mean **0.216 px**;
  15 639 of 19 796 ink pixels (79 %) are unmoved, 4 053 moved 1 px, 104 moved 2 px.
* Median distance from *all* source ink to render ink: **0.679 pt (HEAD) → 0.480 pt (ARM)** —
  the bulk of the page got slightly **closer** to the source.
* The truncated-distance histogram is the mechanism: the band at truncated distance 5
  (true 5.0–6.0 px, i.e. 2.4–2.88 pt) holds 1079 px for HEAD and 1067 px for ARM, and the band at
  6 holds 356 → 415. A 0.94 px shift of a ~1070-px population sitting on the 6.0 px boundary
  pushes 104 px over it. Nothing else in the page changed: same 19 796 ink pixels, same
  max_pt 8.64, same p90 2.88, same text (1110 chars, recall 100 %), same typeface (font_share 100).
* At 150 DPI, 0.45 pt = **0.94 px** — under one pixel, i.e. below the instrument's own resolution
  for a `share@Npx` threshold.

## 6. Verdict

**A sub-pixel re-rasterisation artefact at a quantised threshold, not a loss of fidelity.**

The deciding number: **the maximum distance between any ink pixel of the HEAD render and the
nearest ink pixel of the ARM render is 2.00 px = 0.96 pt (mean 0.216 px)**, against a `share@5px`
threshold that is really 6.0 px = 2.88 pt. The whole +0.50 pp is **+104 source ink pixels**
(1081 → 1185 of 20741) crossing that boundary because the paragraphs moved 0.45 pt = 0.94 px.

Supporting, and the honest caveat: the ARM change *does* move the affected lines 0.45 pt further
from the source (median dy −1.0 → −1.2 pt, worst −4.3 → −4.7 pt, 27 of 35 runs moved up), so the
direction is real — the change is a 0.45 pt regression in vertical position that the pipeline
should ideally not have made. But it is a 0.94-pixel regression with no change in content,
typeface, reading order, page count, ink volume, or the tail of the distance distribution
(p90 2.88 pt and max 8.64 pt are identical in both). Recording it as a 0.5-point rise in the
frozen debt score overstates it by roughly an order of magnitude; `share@1px` even *improves*
(44.00 → 43.86) on the same renders, which is the signature of ink being re-rasterised in place
rather than being moved off the source.
