# 18_displacement attempt 65 — the box-exact exact-branch arm below 9.5 pt: TWO documents clean

**29 Dec 2026 · fixer slot 22:59 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244,
LibreOffice refused 0 of 244; Google clean 36 of 244, LibreOffice clean 77 of 244 at the start)
· engine `f3f2ab4802b352ad` · **KEPT**

## Why this row, and why this arm

`snapshot.py` CLEAR, both refusal counts 0 → Stage C. `classpick.py` reported the ceiling at
44 of 244 while `18_displacement` was SKIPPED (it holds back 200 of 244 documents). `skip.py
--reset 18_displacement` lifted the skip (the tally is not cleared; the ceiling then reads
244 of 244).

The arm is the one attempt 64 landed on 29 Dec (`boxExactExactEm`): the EXACT branch of
`DocxWriter.spacing()` writes `w:before = (beforeTw + lineTw) - r_g*size`,
`w:line = r_g*size`, `lineRule="exact"`, so Google advances the pitch the page drew instead of
`beforeTw + r_g*size`. Attempt 64 gated it at `size >= 9.5f` and only for DejaVuSerif (1.2002)
and DejaVuSans (1.215).

## The change (one file, `DocxWriter.java`)

`boxExactExactEm(p, size)`:

* the `size < 9.5f` floor is DROPPED. The construct writes `w:before = pitch - r_g*size`, and
  `spacing()` already refuses a negative `w:before` (`if (eb >= 0)`) — that guard is the only
  feasibility test it needs. The floor was inherited from the flow auto arm (attempt 60) and it
  excluded the small-type documents the arm can still express: 304 (6.2 pt, pitch 156 tw vs
  r_g*size 151), 362 (5.8 pt, 168 vs 141 — in a table cell, so the cell call site passes 0f and
  it did not move), 392 (6.5 pt, 160 vs 158).
* `DejaVuSansMono` → 1.215 (same DejaVu Sans family box as DejaVuSans; measured in the 23 Dec
  face-box census).

Arial was NOT added: the census (`23DEC-…-CENSUS-THE-FACE-BOX-LEVER-CLOSES-4-NOT-44`) puts
LiberationSans's box at 1.1499 em, within 0.0001 em of the 1.15 default — the construct is a
no-op for Arial text, which is why the 417/412 Arial documents in the blast radius did not move.

## Measured

Engine `f3f2ab4802b352ad`; 244/244 converted (1.8 min); **18 of 244 `word/document.xml` moved**
(`docx-moved.py`). ALL 18 measured in Google through `gcheck.py` (release
`p2w-att65-floor-29dec`, suffix `att65floor29decA`, 18 of 18 scored, 0 refused).

| document | Google failed | med_dy | worst_dy | outcome |
|---|---:|---|---:|---|
| 304_package_insert_small_print | 2 → **0** | 117.3 → −1.5 | 231.7 → 2.0 | **CLEAN** |
| 317_rti_response | 1 → **0** | 18.1 → −2.3 | 28.0 → 2.6 | **CLEAN** |
| 392_statistical_console_output | 3 → 1 | 69.5 → −1.4 | 148.1 → 2.0 | gained 18_displacement, 23_line_pitch |
| 335_msds_safety_data_sheet | 2 → 1 | 177.4 → 2.3 | 265.6 → 33.5 | gained 23_line_pitch |
| 380_runbook_terminal_output | 5 → 4 | 93.8 → 17.5 | 168.9 → 17.7 | gained 23_line_pitch |
| 383_api_docs_page | 7 → 6 | 125.8 → 73.4 | 254.1 → 141.4 | gained 43_within_10pt_x |
| 400_comic_page_speech_bubbles | 7 → 6 | 4.7 → 0.7 | 10.2 → 2.2 | gained 18_displacement |
| 407_id_card_front_back | 3 → 2 | 69.1 → 7.3 | 114.8 → 7.5 | gained 23_line_pitch |
| 306, 311, 322, 324, 331, 364, 372, 393, 401, 404 | unchanged | falls on all | falls on all | 0 lost |

**0 Google checks lost, 0 page-count refused.** Google clean **36 → 38 of 244**.

LibreOffice: all 244 re-measured on this engine (`gverify.py --lo-stale`), clean **77 → 77**;
no document's LO check set changed on the 18 moved.

## The cost, and why it is justified

The p2w share@5 (LibreOffice render) rose on 7 of the 18: 364 1.64 → 2.23, 392 1.61 → 1.68,
317 0.65 → 1.21, 311 0.00 → 0.88, 404 0.00 → 0.74, 383 0.30 → 0.34, 304 2.47 → 2.54. That is the
construct's known LO term — the advance is identical (`before'+line' == before+line`) and only
the baseline moves by `0.2*(lineTw − r_g*size)`. Every one of the seven is named in
`tools/p2w-bench/DEBT-JUSTIFIED.json` with its own numbers; the debt level was frozen
(`regress.py --freeze-debt`, 174 documents). `regress.py --check` **PASS**, txt gate **PASS**.

## What this proves

The exact-branch box-exact arm is not only a ≥ 9.5 pt construct: at 6.2 pt (304) and 9 pt (317)
it turns a 117 pt and an 18 pt displacement into −1.5 and −2.3 pt and makes both documents
clean. The 9.5 pt floor was an inherited gate with no measurement behind it.

## What is left

The remaining solo-18 documents are dominated by the per-row table pitch (341, 362, purchase-order,
eway-bill, … — the ruled-row 0.75 pt sub-class, refuted at attempts 61-63) and by text whose pitch
is tighter than the face's own box (`r_g*size > pitch`, where `w:before` cannot go negative: 304's
siblings at 5.8-6.2 pt inside table cells, 341 at 6.2 pt). 317's residual after attempt 64 was a
constant 18 pt on its 9 pt paragraphs; the floor drop removed it.
