# 18_displacement, attempt 86 (31 Dec 2026): the DejaVuSans line box in the AUTO branch — the body drift is 0.065 em a line, and the construct that removes it still costs two documents

Built, measured in Google on all 36 documents it moved, **reverted**. Tree back at `f3653aef41a937d4`,
corpus reconverted, store restored, `regress.py --check` clean, 0 of 244 `word/document.xml` moved.

## 0. Where the run started

Both refusal counts 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of 244), `snapshot.py`
CLEAR, so the gate is open and the work order was the only class that can move the clean count:
`18_displacement`, 49 documents one check from clean, all 49 failing it alone.

## 1. What the displacement on 303_discharge_summary actually is

The store says med_dy **+15.0**, worst +15.6, n_out 37 of 45, and it reads like a page-wide constant.
It is not. A HEAD render of the built docx (release `p2w-att86-303head-31dec`, suffix `att86head`,
`gone.py --no-collect --allow-foreign`) paired line-for-line against the source shows a **ramp**:

| source y (pt) | 12.1 | 27.3 | 64.7 | 95.5 | 146.2 | 199.9 | 231.4 | 256.1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dy (pt) | −4.40 | −1.42 | −1.38 | +1.04 | +1.90 | +4.37 | +5.31 | +5.17 |

then a **step** at the table: every table row and every line under it sits at **+13.04** and the four
lines after the table at +11.2…+12.9. So the class is two mechanisms on this document:

* a **body drift** of about **+1.0 pt per heading+body pair**, and
* a **table-top step** of about +7.9 pt (the family attempts 76/78 measured).

The body drift is exactly the auto-branch box error. Every body paragraph on this document is
`w:line="240" w:lineRule="auto"` with `w:before = pitch − 1.15·size` (the auto construct). Google
lays its own box for the face; for **DejaVuSans that is 1.215 em** — the number the EXACT branch
already uses in `boxExactExactEm` (attempt 50, 29 Dec) — so each auto paragraph advances
**+0.065 em long**. 0.065 × 7.0 pt (the heading) + 0.065 × 8.5 pt (the body) = **1.00 pt**, which is
the measured step to the hundredth.

## 2. The probe (byte edit, no build)

Rewrote the 19 unstyled auto paragraphs of the built docx into the box-exact construct the engine
already writes for DejaVuSerif in the auto branch — `w:before = pitch − 1.215·size`,
`w:line = (1.215 + (1.1641 − 1.15))·size`, `w:lineRule="exact"` — and rendered it in Google
(release `p2w-att86-dvs-303-31dec`, suffix `att86dvs`).

| | HEAD | probe |
|---|---:|---:|
| body dy, first → last line | −4.40 → **+5.17** | −4.40 → **+0.39** |
| table top rule (source 273.4) | 286.5 (+13.1) | 281.5 (**+8.1**) |
| n_out (this run's own scorer, same tolerance rule) | 37 | **24** |
| runs out of tolerance | 37 of 45 | **24 of 40 — all 24 in the table block and the 4 lines after it** |

**The whole body goes inside tolerance and every remaining out-run is the table-top step.** LibreOffice
on the same pair: page count 1 → 1, table top rule 273.4 → 273.4 (unchanged, it already matches the
source), text moves a constant **−0.6 pt** (first baseline only — the advance is unchanged).

## 3. The engine change and the corpus measurement

`DocxWriter.boxExactAutoEm` gained, ahead of the 9.5 pt floor:

```java
if (boxExactWideOnly && ("DejaVuSans".equals(fn) || "DejaVuSansMono".equals(fn))) return 1.215f;
```

— the same shape attempt 85 landed for Courier New (1.1328 em, within 0.003 em of 1.15). The floor is
dropped **for this face only**: 303's body is 7.0–8.5 pt and the floor is what kept every one of
these documents out.

Built, corpus converted (244 in 2.0 min), **36 of 244 `word/document.xml` moved**, and all 36 were
rendered through Google (release `p2w-att86-dvs-auto-31dec`, suffix `att86dvsauto`, 35 of 36
measured).

| | before | after |
|---|---:|---:|
| clean, every check, Google | 42 | **42** |
| Google page-count refused | 0 | **1** (`300_prescription_rx`, renders 2, source 1) |
| documents improved (med_dy toward 0) | — | 28 of 36 |
| documents worse | — | **2** |

Improved, measured: 303 15.0 → 9.9 (n_out 37 → 30); 394 −43.8 → **+5.6**; 382 −55.8 → **−4.1**;
350 −26.0 → −15.6; 343 −1.7 → +0.1; 365 1.2 → 0.4; 374 4.5 → 2.4; 391 4.7 → 2.4; 320 18.3 → 16.7;
325 12.1 → 10.5; 302 12.6 → 10.1; 342 17.4 → 15.4; 370 9.1 → 8.1; 381 13.5 → 12.1; 402 9.1 → 8.4.
315_gazette_notification, the one document of the 36 that was clean, **stayed clean** (42/42,
med_dy 0.6 → −0.9, n_out 0) — the one-way worry did not fire on it.

The two that break it:

* **300_prescription_rx** — 45/47 with 18_displacement and 59_shape_anchor at HEAD, now a **page-count
  refusal** (2 sheets for a 1-sheet source). Stage A: a refusal outranks every clean count.
* **334_patent_document** — 41/42 (18_displacement alone) → **40/42**, lost `59_shape_anchor`. The
  construct moves every paragraph top by 0.065 em a line and an anchored shape follows its paragraph;
  this is the same cost attempt 53/55 recorded on `312_affidavit_stamp_paper`.

There is no document-visible predicate to scope them out: all 36 carry `wp:positionV
relativeFrom="page"` anchors only (checked, 36 of 36), and 300/334 differ from 303 in nothing the
engine can read that the other 34 do not share.

## 4. Verdict

**Refuted and reverted.** The mechanism is real and measured — the body drift of the 18_displacement
solo documents whose body is DejaVuSans auto text is **+0.065 em a line** and this construct removes
it — but the construct pays for it with a Google page-count refusal and a lost shape check, and it
made **no document clean**: the clean count is 42 before and 42 after.

Engine reverted (`git checkout DocxWriter.java`), corpus reconverted to `f3653aef41a937d4`, the 36
store rows restored to their committed HEAD verdicts, `gverify.py --report` reads 244 verified /
42 clean / **0 refused** again, `regress.py --check` PASS.

## 5. What this leaves for the next attempt

1. **The residual on 303 is the table-top step, not the body.** After the probe, 24 of 40 runs are out
   and all 24 are the table block: the first row sits **+8.01 pt** low and every row below it inherits
   it (row pitch is right, 15.0 pt in both renders). The spacer paragraph before the table is
   `w:before="158" w:line="69" w:lineRule="exact"` with a 1 pt paragraph mark — a measured target for
   attempt 87, independent of the face question.
2. **Do not re-run the blanket DejaVuSans auto construct.** Its two costs are named and measured; a
   future arm must first find a predicate that excludes a document carrying `59_shape_anchor` and a
   document that would go from 1 sheet to 2.
3. The one thing that would have landed it — dropping the `(LO_BOX_EM − AUTO_LINE_EM)` term so
   `w:line = r_g·size` exactly, leaving Google advancing the pitch to the twip — was **not** tried:
   it moves LibreOffice's advance by +0.065 em a line, which is a LO page-count risk on the same 36.

## Files

* renders: `/scratch/work/exp/303_discharge_summary__att86head.pdf`,
  `303_discharge_summary__att86dvs.pdf`, and 35 `__att86dvsauto.pdf`
* releases: `p2w-att86-303head-31dec`, `p2w-att86-dvs-303-31dec`, `p2w-att86-dvs-auto-31dec`
* probe script: `/scratch/work/att86_edit.py`; stem list `/scratch/work/att86_stems.txt`

## 6. The spacer probe that followed (attempt 87, no build, 3 Google renders, nothing landed)

Three byte edits of the HEAD `303_discharge_summary.docx`, each one Google render (`gone.py
--no-collect --allow-foreign`), the table's top rule read off the render against the source's 273.4:

| arm | spacer `w:before` / `w:line` | table top rule | charge Google lays for the spacer |
|---|---:|---:|---:|
| no spacer paragraph at all | — | 270.5 | 0 |
| `nobefore` | 0 / 69 exact | 278.5 | **8.0** |
| HEAD | 158 / 69 exact | 286.5 | **16.0** |
| `pitchline` (pitch moved into w:line) | 0 / 227 exact | 296.5 | **26.0** |

What it says:

1. **Google charges the spacer's `w:before` 1:1** (158 tw = 7.9 pt; 286.5 -> 278.5) **on top of its
   own box**, and that box is 8.0 pt for a paragraph whose mark is 1 pt.
2. **The pitch-in-line form is refuted in Google**: moving 227 tw into `w:line` raises the charge from
   16.0 to 26.0, i.e. Google grows the box with `w:line` instead of replacing it.
3. **So the two renderers cannot both be given the gap.** LibreOffice honours `before + line` = 11.35
   pt and its table is already at the source's 273.4; Google needs the charge to be 8.0. With
   `before=0, line=69` Google lands at 278.5 (correct once the body drift above it is removed: 273.3
   against 273.4) and LibreOffice's table would rise 7.9 pt off the source. No pair of the two knobs
   gives LO 11.35 and Google 8.0.
4. Nothing landed; the tree, engine and store are as HEAD.

Renders: `/scratch/work/exp/303_discharge_summary__att87{nospacer,nobefore,pitchline}.pdf`;
releases `p2w-att87-{nospacer,nobefore,pitchline}-31dec`.
