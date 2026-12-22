# GOOGLE LAYS AN EXACT LINE BOX AT 2.29× ITS ASK — three single-variable probes, and two arms refuted

**22 Dec 2026, fixer slot.** Row worked: `regression:02_stamp_rotated_15deg_upleft` (pending row 1).
Engine in the tree `bd92cc904b0c3beb` (HEAD `9c25f215`). Nothing in the engine was changed, because
both candidate patches were refuted by measurement on the LibreOffice leg before either could land.

Everything below is a number read out of a real artefact. No arm is described from reasoning.

---

## 0. The answer in six lines

1. The document is **not** displaced in LibreOffice. LO lays it to **median dy +0.75 pt**, 5 of 88
   runs out of a tolerance of 2.975 pt against a budget of 5 — i.e. LO is **at** its budget, essentially
   correct. Google lays it **median +28.18 pt**, 75 of 86 runs out. **[measured]**
2. So the whole of row 1's Google failure is a **Google-vs-LibreOffice divergence**, not a placement bug.
3. `w:before` is delivered **1:1** by Google. `+300 tw` asked, `+15.00 pt` delivered, exactly.
   **[measured, one variable]**
4. `w:line="L" w:lineRule="exact"` is delivered by Google at **2.288 × L/20 pt**. Three points on the
   curve, all on one variable, linear through the origin to 0.1 %:
   `L 115→175 (+60 tw, +3.00 pt asked) delivered +6.86 pt`; `L 115→415 (+300 tw, +15.00 pt asked)
   delivered +34.33 pt`. **[measured]**
5. Both patches that follow from that law — `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`, and moving the
   carrier's exact box into `w:before` — **improve Google and wreck LibreOffice**. LO n_out goes
   **5 → 68 of 88**. Both are refuted. **[measured]**
6. Row 1 therefore stays open, and it is now a **FINDING, not a patch**. The next arm is named in §6.

---

## 1. The row, measured before anything was changed

| leg | verdict | runs out | budget | median dy | worst |
|:--|:--|--:|--:|--:|--:|
| Google (`gone.py` → Drive → export) | **37/42 FAIL** | 75 of 86 | 5 | **+28.18 pt** | 183.6 pt |
| LibreOffice (`soffice` on the same `.docx`) | 40/42 | **5 of 88** | 5 | **+0.75 pt** | 31.3 pt |

Failing checks, both legs from `benchmarks/gverify/02_stamp_rotated_15deg_upleft.json` and the probe:

    Google      04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor
    LibreOffice 18_displacement, 35_rotation

The Google number reproduces the store's own record exactly (37/42, same five checks, `med_dy` 27.9),
so the instrument is not the difference. `gdisp.py --source … --render …` reports the same block:
`matched 86 of 88  mean|dy| 22.37  median 28.17`.

**The regression the row was opened on is not what the row is about.** `pending.py` reports it as
`share5 0.00 -> 0.17`. In `benchmarks/RANKING.csv` this document reads `signature=clean`,
`problem=none`, `max_pt=2.88` — **identical to the 15 Nov baseline's `max_pt=2.88`**. 0.17 % of the ink
moved past a 5 px window; nothing moved 0.17 pt. The three checks that fail on every dated record in
`benchmarks/gverify/` from 25 Nov to 20 Dec (`04`, `13`, `35`) are **standing**, not the regression.
The two that flip (`18`, `59`) are the ones the law in §3 explains.

---

## 2. Where the 30 pt goes — a decomposition, measured per line

Baseline origin (`origin y`) difference, Google against the source, in document order:

    ANAND TRADERS                  -2.72      DELIVERY CHALLAN          -0.90
    Wholesale Electricals …        -0.50      Challan No.               +1.61
    Shop 12, Chikpet Market …      -0.39      Challan Date              +4.68   <- +3.07 on one line
    GSTIN 29AAGFA7712L1ZR          -0.39      CONSIGNEE                +16.30   <- +11.62 at one table top
    …                                        Sl (line-item table)      +27.43   <- +8.03 at the next
                                             Total packages …          +29.41
                                             Page 1 footer              -2.29

The same walk on the LibreOffice render is flat: `-3.20 … -1.60, +1.80, +0.75, … -1.59`.

So the drift is **three separate excesses that accumulate**, not one displacement:

| where | excess | what is there |
|:--|--:|:--|
| two mixed-size flow paragraphs (`w:sz` 17/18/17) | +2.2 pt each | `w:line="240" w:lineRule="auto"` |
| the empty carrier before each table (`line=115` and `line=71`, both exact, `w:sz=2`) | **+7.41 pt** and **+4.58 pt** | `w:before="267" w:line="115" w:lineRule="exact"` |
| the two tables' rows (5 rows at 260 tw, 11 rows at 340 tw, `atLeast`) | +0.25 pt per row | Google's 15-twip staircase, `laidTw()` |

The carrier line is the one with a law behind it, and it is the largest single term.

---

## 3. THE LAW — Google lays `w:line` with `lineRule="exact"` at 2.288 × its ask

One paragraph was changed per probe, nothing else. `w:before` on the same paragraph held at 267 tw.
The measured quantity is the `CONSIGNEE` origin in the Google export, which sits below the changed
paragraph and therefore carries its whole delivered height.

| probe | change | asked | Google delivered | ratio |
|:--|:--|--:|--:|--:|
| A (`pB`) | `w:before` 267 → 567 | **+15.00 pt** | **+15.00 pt** | **1.000** |
| B (`pE`) | `w:line` 115 → 175 (exact) | +3.00 pt | **+6.86 pt** | **2.287** |
| C (`pC`) | `w:line` 115 → 415 (exact) | +15.00 pt | **+34.33 pt** | **2.289** |

Two points on the line clause, 0.1 % apart, straight through the origin — so there is **no constant
term**, and the law is `delivered = 2.288 × L/20` for every exact box in body flow. The two-point
linear fit `a·L + c` was tried first and rejected by the third point, which is why the third probe
exists.

This is a different statement from the one in `FINDINGS/18_dB-01-18-DISPLACEMENT-EXACT-LINEBOX-AND-
TRHEIGHT-03DEC-agent.md` §1, which says Google charges `max((L/240)·lineHeight(face,size), 0.069·size)`.
That model predicts `+0.48 pt` where the probe measured `+6.86 pt`. **The published model is wrong on
this construct, and it is wrong by a factor of fourteen.**

The same probe shows the other half, which is the useful one: **`w:before` is exact in Google.** Any
vertical distance the writer puts in `w:before` is delivered at par. That is the only lever that is
1:1 on both renderers.

**Limit of the measurement, stated rather than hidden.** All three points are at `w:sz=2` (a 1 pt
paragraph mark). Whether 2.288 is a function of the run size was not measured, and the coefficient
should not be used at another size until it is.

---

## 4. Arm 1 — `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` — REFUTED on the LibreOffice leg

The engine already knows Google lays `1.18 em` per flow line (`googleLineExcessTw`,
`DocxWriter.java:6647`) and `autoEm` defaults to 1.15. Setting both flags converts the cell and flow
paragraphs to `w:line="240" w:lineRule="auto"` and moves `line/20 − 1.18·size` into `w:before`.

    arm                     Google median dy   Google n_out   LO median dy   LO n_out
    HEAD                            +28.18        75 of 86        +0.75        5 of 88
    auto + autoEm=1.18              +20.10        72 of 86        -3.35       68 of 88

Google improves by 8.1 pt of median. **LibreOffice goes from at its budget to 68 runs out of 88.**
`13_text_colours` clears on the Google leg, and the document is still 37/42 and still fails
`18_displacement`. A change that clears a Google check and breaks the LO leg is not a fix — LO is the
second gate and must reach 243 as well.

The mechanism is arithmetic, not a mystery: `before' + 1.15·size` is 0.03·size short of the pitch on
every line, so LO loses 0.26 pt a line and 4.1 pt by the foot of this page.

## 5. Arm 2 — the carrier's exact box moved into `w:before` — REFUTED on the LibreOffice leg

`before += line − 1; line = 1` on the two `w:sz=2` carriers, which is LO-advance-neutral by
construction (`before + line/20` is preserved) and Google-positive by the law in §3 (2.288·L → L).

    arm                              Google median dy   Google n_out   LO median dy   LO n_out
    auto + autoEm=1.18 (arm 1)              +20.10        72 of 86        -3.35       68 of 88
    + carrier into w:before                 +13.51        72 of 86        -3.35       68 of 88

Google gains another 6.6 pt of median — the predicted 7.41 + 4.58 pt shows up almost in full. And LO
does not move at all, which refutes the "LO-advance-neutral" argument: **the advance is preserved but
the baseline is not.** In an exact box the baseline sits inside the box, so collapsing 115 tw to 1 tw
lifts every run by ~4.1 pt even though `before` paid for the lost advance. Preserving the advance is
not preserving the line.

Neither arm landed. No engine source was modified in this run.

---

## 6. What the next arm is

The law in §3 says the only 1:1 lever is `w:before`. So the construct to reach for is: **all of the
pitch in `w:before`, and an exact box chosen so that the baseline inside it lands where the page drew
it** — not merely so that the advance adds up. That needs the baseline offset inside an exact box
measured as a function of `L` and `size` in both renderers, which is two more single-variable probes
per renderer and is not something this run had the slot left to finish.

Two things a later run should NOT repeat, because they are measured dead ends:
* `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` as a global default (arm 1);
* `before += line; line = 1` on the carriers (arm 2).

And one thing a later run should fix before anything else: the model written down in
`FINDINGS/18_dB-01-…-03DEC-agent.md` §1 is **wrong by 14×** on `w:line` and every attempt that
steered by it was steering by the wrong number. §3 replaces it.

---

## 7. Instruments used, and what each one is for

    gone.py --tag … --suffix … --stems …    one built .docx through Drive, keeps the render, scores it
    probe-docx.sh <name> --docx <path>      the same, for a docx edited by hand (no engine build)
    gdisp.py --source … --render …          matched-line displacement, source against render
    soffice --headless --convert-to pdf     the LO leg, locally, in ~4 s
    /scratch/work/cmp.py                    per-line dy by text on both sides, with the jump points
    /scratch/work/surgery.py                one named edit to a .docx's document.xml, for probing

`surgery.py` is not committed: it is a probe harness, and the probes it ran are recorded above as
numbers, which is what has to survive.
