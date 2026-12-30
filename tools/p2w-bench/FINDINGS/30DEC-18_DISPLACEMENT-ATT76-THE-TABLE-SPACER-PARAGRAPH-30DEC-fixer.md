# 18_displacement attempt 76 — the table spacer paragraph is 15.75 pt of Google's layout, and Google's exact-line box on an EMPTY paragraph is not the 21.6 % the engine models

**30 Dec 2026, fixer slot 19:03 IST, Stage C.** Google refused 0 of 244, LibreOffice refused 0 of 244,
GATE-SNAPSHOT CLEAR, Google clean 40 of 244, LibreOffice clean 76 of 244, txt 243 of 244.

## Why this document and this construct

Attempt 75 (`30DEC-18_DISPLACEMENT-ATT75-ARM15-ON-303-REMOVES-3-OF-15-PT-30DEC-fixer.md`) closed arm 15
and left the question in its own words:

> what does Google lay for `w:before=158` + `w:line=69 w:lineRule="exact"` on an empty paragraph, and
> does it lay the `w:trHeight atLeast 290` row taller than 14.5 pt.

A second subagent this run (`spacer_census.csv`, `/scratch/input/spacer_census.csv`) answered the blast
radius before the probe: **43 of the 50 solo-`18_displacement` documents carry an EMPTY spacer
paragraph immediately before their first `<w:tbl>`**, and all 43 are the same shape —
`w:after="0"`, `w:lineRule="exact"`, `w:rPr/w:sz w:val="2"`, no `<w:r>` at all, `w:before` ≈ 2.3 ×
`w:line`. That is the engine's table spacer (`DocxWriter.java` ~10290, `SPACER_SPEND_FRAC`).

## What was run — three byte-edit probes, one live Google render each

All on the HEAD build `/scratch/work/p2w/out/303_discharge_summary.docx` (engine `617f6a1e08ffe11c`),
measured with `gcheck.py --allow-foreign --stems 303_discharge_summary`, one document per release, the
store record restored to HEAD after each. The spacer paragraph in that build is:

    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="158" w:after="0"
                 w:line="69" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>

| probe | edit | release | Google | med_dy | worst_dy | n_out | table header dy |
|---|---|---|---:|---:|---:|---:|---:|
| HEAD | — | (store) | 46/47 | 15.0 | 15.6 | 37 | +14.96 |
| A | `w:before` 158 → 0 | `p2w-att76-before0-30dec` | 46/47 | **7.1** | 8.0 | 37 | +7.06 |
| B | the whole spacer paragraph deleted | `p2w-att76-nospacer-30dec` | 46/47 | **−0.8** | 8.0 | **12** | **−0.79** |
| C | `w:line` 69 → 1 (hairline), `w:before` kept | `p2w-att76-hairline-30dec` | 46/47 | 9.8 | 10.5 | 37 | +9.86 |

LibreOffice 47/47 in all four.

## What the three probes prove

**1. `w:before` is laid 1:1 by Google — re-measured on this construct.** A → 15.0 − 7.1 = **7.90 pt**
= 158 tw exactly. (The engine's own comment already claims this; it now holds on the empty spacer
paragraph too, not only on a paragraph with runs.)

**2. The empty spacer paragraph costs Google 7.85 pt, not the 0.744 pt the engine models.**
B (no paragraph) → A (paragraph with `w:line=69`) is 7.06 − (−0.79) = **7.85 pt** for a declaration of
3.45 pt. The engine's `DocxWriter.java` comment above `SPACER_SPEND_FRAC` says:

> Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt -
> 21.6 % of what is asked

At L=69 that is 0.744 pt. Measured: **7.85 pt — 10.5× the model.**

**3. It is not a constant floor; it scales with the declaration, plus a ~1.9 pt floor.** C (declared
0.05 pt) still lays 1.96 pt (9.86 − 7.90), so the two points are (0.05 → 1.96) and (3.45 → 7.85), i.e.
roughly **1.87 + 1.73·L**. Both are above the 0.216·L the engine assumes.

**4. Consequence for the engine's split.** The spacer's `want` on 303 is 227 tw = 11.35 pt, split
`spendTw = round(0.7·227) = 158` into `w:before` and the remaining 69 tw into `w:line`. Google lays
7.90 + 7.85 = **15.75 pt for an 11.35 pt charge** — a **+4.4 pt over-charge on every table spacer**,
and the arithmetic is worst at exactly the split the engine chose, because the 30 % it put in `w:line`
is the part Google over-delivers.

## What it does NOT do: the spacer is not enough to clean 303

B (spacer deleted) is the honest ceiling of this construct: `n_out` 37 → 12, `med_dy` 15.0 → −0.8, the
whole table block at **−0.79** — and the document still fails `18_displacement` (budget 3 on 45 runs).
The 12 survivors are a **ramp above the table**. From the render PDF of probe B, line by line:

| block | src y | ren y | dy |
|---|---:|---:|---:|
| DISCHARGE SUMMARY | 22.00 | 20.79 | −1.21 |
| Shriram Multispeciality Hospital | 33.00 | 34.13 | +1.13 |
| Dr. Meera Krishnan | 80.00 | 82.83 | +2.83 |
| DIAGNOSIS | 92.00 | 94.81 | +2.81 |
| PRESENTING COMPLAINTS | 120.00 | 123.90 | +3.90 |
| COURSE IN HOSPITAL | 151.47 | 156.31 | +4.84 |
| INVESTIGATIONS | 194.42 | 200.66 | +6.24 |
| CONDITION AT DISCHARGE | 225.90 | 233.07 | +7.17 |
| MEDICATION ON DISCHARGE | 261.38 | 269.48 | +8.10 |

The increment is in one place only. Every **heading → its body** step is exact or short (PRESENTING → Breathlessness
12.00 → 11.93; COURSE → Treated 12.00 → 11.93; DIAGNOSIS → Acute 10.00 → 10.32), and every
**body → the next 7 pt heading** step is **+1.00 pt** (COURSE +1.01, INVESTIGATIONS +1.00, CONDITION
+1.00, MEDICATION +1.00; PRESENTING +0.77). The engine writes `w:before="228"` (11.40 pt) on COURSE,
INVESTIGATIONS and CONDITION, `w:before="199"` on PRESENTING and `w:before="308"` on MEDICATION. So the ramp is **+1.0 pt per body→7 pt-heading transition**, not a
per-paragraph drift, and it is worth 4.78 of the 8.10 pt on this page.


## Probe D (attempt 77) — the +1.00 pt step IS the heading's `w:before`

Byte edit on the HEAD build, `w:before` **−20 tw (−1.0 pt)** on the five 7 pt headings before the
table (PRESENTING COMPLAINTS 199→179, COURSE IN HOSPITAL 228→208, INVESTIGATIONS 228→208,
CONDITION AT DISCHARGE 228→208, MEDICATION ON DISCHARGE 308→288), release
`p2w-att76-headbefore-30dec`, suffix `att76headbefore`, one live Google render:

| | HEAD | probe D |
|---|---:|---:|
| MEDICATION ON DISCHARGE dy | 8.05 | **3.05** |
| table header dy | 14.96 | **9.96** |
| med_dy | 15.0 | **10.0** |
| worst_dy | 15.6 | 10.6 |
| n_out | 37 | **35** |

Both fell by **exactly 5.00 pt = 5 headings × 1.00**. So the ramp is one **1.0 pt over-charge in each
heading paragraph's `w:before`** — a dose, not a line-box drift — and the engine's `w:before` on a 7 pt
heading that follows a body paragraph is 1.0 pt too large on this document. Still 35 runs out: the
spacer and a ~4 pt drift in the header block (DISCHARGE SUMMARY −1.21 → DIAGNOSIS +2.81, the
`w:before="556"` block) remain. Nothing landed.

## Verdict

* **The spacer is refuted as a standalone fix**: deleting it is the maximum this construct can give
  and it leaves 12 runs out.
* **The engine's model of Google's exact-line box on an EMPTY paragraph is wrong by 10×** (7.85 pt
  laid for a 3.45 pt declaration; the code assumes 0.744). That is a measured defect in a comment the
  spacer dose is built on, and it applies to 43 of the 50 solo-18 documents.
* **The next arm is the body→heading step**: +1.00 pt per transition, on 5 transitions here. Nothing
  was landed — no engine file changed, the build in the tree is unchanged (`617f6a1e08ffe11c`), the
  store record for 303 is back at HEAD.
* Recorded as attempt 76 in `ATTEMPTS.json` (`18_displacement`), `reverted`, `moved 0`, `google 0`.

## If a run takes this again

1. **The spacer dose.** With Google laying `1.87 + 1.73·L` for the empty paragraph, no split of a
   `want` of 11.35 pt lands on 11.35: `before + 1.87 + 1.73·(want − before)` is minimised at
   `before → want`, where it is `want + 1.87`. So the best available dose is **all of it in
   `w:before`, `w:line` at the hairline** — worth about **5.1 pt per table spacer** (measured: probe C
   vs HEAD = 14.96 → 9.86). That is an engine change to `SPACER_SPEND_FRAC`'s split, not to its total,
   and it would move 43 documents' `word/document.xml`.
2. **The body→heading +1.00 pt.** Measure what Google lays for a 7 pt paragraph with `w:before=228`
   following an 8.5 pt paragraph: is the +1.00 in the heading's `w:before` (then it is a dose
   question), or in the preceding 8.5 pt line box (then it is the line-box question the 27 Dec arms
   were already refuting on the flow arm)? One byte edit on `w:before=228 → 208` on the four headings
   answers which, in one render.
3. **Do not re-run arm 15** (refuted on this document at attempt 75) or trHeight / footer-part /
   wrap-charge arms (HANDOFF).
