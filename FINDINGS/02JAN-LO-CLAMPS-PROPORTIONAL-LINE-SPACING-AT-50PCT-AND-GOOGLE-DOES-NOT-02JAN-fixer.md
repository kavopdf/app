# LIBREOFFICE CLAMPS `w:line` UNDER `lineRule="auto"` AT 50 % (120 tw) AND GOOGLE DOES NOT

**2 Jan, fixer, attempt 143. Built, 244 converted, 61 documents measured in Google, REVERTED.**

The engine's floor line — the `b < 0` branch of the auto spacing emitter — writes
`w:line = pitch in twips` with `lineRule="auto"`. Under `lineRule="auto"` that value is in
240ths of a line, and the two renderers do not agree on what a value under 120 means.

## 1. The law, measured on the real corpus document

`annual-review-2col-uneven-columns` (Google 41/42, failing only 18_displacement; LibreOffice
42/42 clean) carries header paragraphs written `w:line="117"` (8.5 pt) and `w:line="82"`
(7.5 pt), both `lineRule="auto"`.

| renderer | 8.5 pt paragraph | 7.5 pt paragraph |
|---|---:|---:|
| LibreOffice | clamps 117 → 120 → 0.50 em | clamps 82 → 120 → 0.50 em |
| Google | honours 117/240 = 0.4875 em | honours 82/240 = 0.3417 em |

Verified here, not argued: rewriting the document's two values to 120 and rendering both
through `soffice` + PyMuPDF leaves **all 45 LibreOffice baselines identical to 0.00 pt**
(`/scratch/work/lo_probe`). The clamp is LibreOffice-neutral **by construction** — LO already
applies it.

Google's half is the law attempt 126 already measured: under `lineRule="auto"` Google lays
`(w:line/240) × r_face × size`. So the 7.5 pt line lays 2.947 pt in Google against LO's 4.312,
and every block under the header stack sits high in Google and only in Google. The sub-agent's
decomposition of this document's −4.24 pt median: −2.48 first baseline (shared, `w:pgMar/@w:top`
874 tw) + **−1.49 Google-only** (the two clamped header lines) + a shared −0.25.

## 2. The change and the measurement

`DocxWriter.java`, the `b < 0` branch: `lineOut = Math.max(lineOut, 120)`, gated
`-Dp2w.autoClamp120`. Built (engine `3f34aa200a118439`), 244 of 244 reconverted, **61 of 244**
`word/document.xml` moved (12 of the 43 solo-18). All 61 measured in Google through `gcheck.py`
(release `p2w-att143-autoclamp-02jan`, suffix `att143ac`, 61 of 61 scored).

| | HEAD | arm |
|---|---:|---:|
| Google clean | 49 | **46** |
| Google page-count refused | 0 | **3** |

The document it was built for **did clear**: `annual-review-2col-uneven-columns` 41/42 → 42/42
(n_out 42 → 1 against a budget of 3).

**Three clean documents were lost**: `315_gazette_notification` 42/42 → 41/42 (18_displacement),
`70_magazine_drop_cap_photo_caption` 42/42 → 41/42 (18_displacement), `checkbox-mixed-07`
42/42 → 39/42 (17_matched_runs, 18_displacement, 47_margins).
**Three page-count refusals were added**: `78_mixed_english_devanagari_line` 2 sheets for a
1-sheet source, `legal-pleading-us-01` 3 for 2, `script-tamil-01` 2 for 1.

## 3. The narrowing, and why it also fails

The pre-clamp values separate the gain from the clean-arm losses almost perfectly:

| document | outcome | pre-clamp `w:line` values |
|---|---|---|
| annual-review-2col-uneven-columns | **clean gain** | 82, 117 |
| 315_gazette_notification | clean lost | 9 |
| 70_magazine_drop_cap_photo_caption | clean lost | 12, 60 |
| checkbox-mixed-07 | clean lost | 13 ×4, 25 ×2 |
| 78_mixed_english_devanagari_line | refused | 13 ×10 |
| legal-pleading-us-01 | refused | 13 ×9 |
| script-tamil-01 | refused | 13 ×25 |

Every loser is a hairline spacer; the gain is a real proportional line. A floor of **80**
(clamp only a real proportional line, never a spacing device) therefore excludes all six.

**But it is not enough.** Recensused across the 61 moved documents, **27** carry a value ≥ 80,
and in the measured full arm **ten** of those 27 changed verdict:

* 1 clean gain — annual-review-2col-uneven-columns
* 3 check gains — `406_passport_mrz_page`, `delivery-challan`, `gst-invoice-with-qr-code`
  (each lost 26_text_overlap)
* **6 documents worse** — `12_stamp_across_page_break` (+18_displacement), `374_org_chart`
  (+59_shape_anchor), `382_architecture_diagram` (+59_shape_anchor),
  `46_chart_coloured_labels_body_text` (+23_line_pitch),
  `newsletter-3col-header-footer` (+23_line_pitch),
  `payslip-label-left-amount-right` (+47_margins)

No docx-visible cut separates those six from the gain (`374_org_chart` is a single value, 100;
annual-review is 82 and 117).

## 4. Verdict

**Not landed.** The whole arm adds three page-count refusals and loses three clean documents;
the floor-80 narrowing trades one clean document for six worse ones. Under OWNERSHIP 4d that is
not a fix.

Engine back at HEAD `2b499e4bd64c16df`, corpus reconverted 244/244, benchmarks restored from git,
`regress.py --check` PASS. Google 49 of 244, LibreOffice 81 of 244, refused 0/0, snapshot CLEAR.

## 5. What the law leaves open

The clamp is real and it is the only term found so far that is Google-only **and** LO-neutral by
construction — a rare shape, because it needs no compensation on the secondary leg. What blocks
it is not the law but the engine's *use* of `w:line` as a twip measure of a pitch under
`lineRule="auto"`, which conflates two different quantities: a pitch in twips and a fraction of
a line. A construct that writes the *fraction* (attempt 89's `w:line = 240 × pitchTw /
(r_face × size × 20)`) is the same question asked correctly, and attempt 89's measurement
(unscoped 8 gains / 3 losses; scoped to `pitchEm >= 0.90 && size >= 10`) is the record to read
before taking it again.
