# On `30_mixed_font_sizes_one_baseline_txtpos`, both line-box constructs are refuted in Google — and the residue is not the big type

**29 Nov 2026 · fixer slot 07:13 → · Google renders via `probe-docx.sh`, engine `f4ce54f257d15f1c`**

## Why this document

`30_mixed_font_sizes_one_baseline_txtpos` is one of the six documents on the current engine that fail
`18_displacement` and **nothing else** (41/42). It is a single page, 38 matched runs, so a construct can be
judged on it in one 15-20 s Google round trip with no corpus pass.

Baseline measured this slot, HEAD build, real Google render:

| build | passed | `med_dy` | `worst_dy` | `n_out` / budget | fails |
|---|:--|--:|--:|:--|:--|
| HEAD (`-Dp2w.lineRule=exact`, `w:line = 1.38*size`) | 41/42 | +2.3 | 4.2 | 8 / 2 | `18_displacement` |
| `-Dp2w.lineRule=auto` (`w:line=240 lineRule=auto`, remainder in `w:before`) | **40/42** | **+9.8** | 14.0 | 36 / 2 | `18_displacement`, **`59_shape_anchor`** |
| hand-built: `w:line` capped at 12 tw for `size > 9.4`, `w:before` re-solved on Google's floor | 41/42 | +2.2 | 4.0 | **5** / 2 | `18_displacement` |

`worst/tol` is 1.43 on HEAD and 1.36 on the capped build — both well under the 2.0 tail clause. **The document
fails on `n_out`, not on the tail:** 8 runs (5 capped) out against a budget of 2.

## What the numbers say

1. **`auto` is refuted on this document.** `med_dy` 2.3 -> 9.8 and it opens `59_shape_anchor`. The
   `w:line=240 auto` construct is 4x worse here, so "Google does not implement exact" is not the whole story:
   Google does honour `w:line … exact` closely enough that the scaled hairline beats the reader's own line box.
2. **The floor-cap is directionally right and not enough.** Capping `w:line` at 12 twips for `size > 9.4` (where
   `1.38*size` leaves the `0.069 em` floor) and re-solving `w:before` on Google's own charge takes `n_out`
   from 8 to 5 and `worst_dy` from 4.2 to 4.0. It does **not** close the check.
3. **Therefore the drift is not dominated by the big type.** The two `size=26` runs sit at `dy` +4.25 and
   +3.46 and the cap moved them by 0.2 pt. The histogram is broad — `0:5, 1:12, 2:4, 3:13, 4:3` — so the
   residue is a per-line advance error spread over the whole page, not a step under the headings.

## Why it was not taken further this slot

The next step the arithmetic points to is solving `w:before` on Google's charge for **every** size, not only
the capped ones. That is a change to `spacing()` in `DocxWriter`, which every one of the 213 documents is
written through, and it has a known conflict on the other side: Word and LibreOffice advance by
`w:before + w:line/20`, Google by `w:before + max((w:line/240)*r*size, 0.069*size)`, and the two are equal at
only one size, `12/r`. **A declaration that is exact for Google above 9.4 pt is wrong for LibreOffice by
`0.6 - 0.069*size` per line** — up to -1.19 pt/line at 26 pt. The commit gate measures LibreOffice, so the
construct that Google wants is the construct the gate refuses. That is a gate-vs-truth conflict to be named,
not a patch to be forced in with a corpus pass that cannot finish in the slot.

## What the next slot should do

1. Do not re-propose `auto` on this document — measured, 40/42, and it costs `59`.
2. If the line advance is to be worked, work it as a **two-renderer** question from the start: state the
   LibreOffice error the Google-exact declaration costs, per size, before building it. A construct that is
   right in Google and wrong in the proxy cannot land through this gate as it stands.
3. `303_discharge_summary` is the other cheap one: `n_out=4` against a budget of 3, no ramp, `worst/tol 1.24`.
   That is instrument margin, not a construct — it belongs in a finding, not an attempt.
