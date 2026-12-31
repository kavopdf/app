# 18_displacement: the last run's page-top lead is REFUTED, the displacement is a RAMP, and attempt 109 (auto box, DejaVuSans + floor dropped) is refuted

**1 Jan 2027** · fixer run (slot 03:54 IST) · engine `0bb317f05f7da4c8`, corpus warm 244/244.
Stage C: Google refused **0**, LibreOffice refused **0**, `snapshot.py` CLEAR, `classpick.py` ->
`18_displacement`. Google clean **46**, LibreOffice **80**, .txt **243**.

## 1. The lead the last run left is refuted: the page-top gap is NOT dropped

Attempt 108 left: "the first flow paragraph's `w:before` is 0 in the rewritten page where the exact
page had the source's page-top gap (1040 tw on `table-with-no-header-row`). ... the next run should
take that one question."

Measured this run on the emitted bytes and on a real Google render:

* `foldTopGapIntoMargin` (:4600) moves the first paragraph's `w:before` into `w:pgMar w:top`. The
  emitted `table-with-no-header-row` carries `<w:pgMar w:top="800">` and a first paragraph with
  `w:before="0"`; `303_discharge_summary` carries `w:top="144"`. The gap is in the margin, not gone.
* A real Google render of the tree's own `303_discharge_summary.docx` (release probe `p303a`, one
  Drive round trip) puts the first baseline at **20.79 pt** against the source's **22.00 pt** —
  **dy -1.21 pt**, i.e. 1.2 pt HIGH, not 15 pt low. There is no page-top drop to fix.

So the 108 lead is closed as a measurement artefact of comparing `w:before` without `w:pgMar`.

## 2. What the displacement on these documents actually is: a RAMP

The store's `med_dy 15.0` for `303_discharge_summary` reads like a block move. It is not. Read off
the same render line by line against the source:

    src_y   dy      text
     22.0  -1.21   DISCHARGE SUMMARY
     33.0  +1.13   Shriram Multispeciality Hospital ...
     70.0  +1.55   PATIENT WARD / BED CONSULTANT
    102.0  +3.13   Acute exacerbation of bronchial asthma ...
    151.5  +4.84   COURSE IN HOSPITAL
    194.4  +6.24   INVESTIGATIONS
    261.4  +8.10   MEDICATION ON DISCHARGE
    298.9 +15.01   2 puffs twice daily
    733.9 +15.70   (last line of the sheet)

dy grows ~0.5 pt a line and reaches the check's tail clause at the bottom of the page. The
`med_dy` is the median of a ramp, not a constant.

## 3. The cause, measured on the renderer: Google lays its OWN line box per face

The auto construct writes `w:before = before + line - 1.15*size` and `w:line="240" w:lineRule="auto"`,
so Google advances `before' + its own box`. A synthetic probe rendered through Drive this run
(`pbox2`: single-run paragraphs, `w:before=0`, `w:line=240 auto`, one per size) gives Google's box
for the DejaVuSans face — which Google substitutes to Verdana:

| size (pt) | Google advance (pt) | em |
|---:|---:|---:|
| 7.0 | 8.50 | 1.214 |
| 8.0 | 10.14 | 1.268 |
| 8.5 | 10.59 | 1.246 |
| 10.0 | 11.84 | 1.184 |
| 13.0 | 14.54 | 1.118 |

and Arial 1.10 em (10 pt 11.06, 13 pt 14.31), DejaVuSerif (substituted to Arial) 1.28 em at 8.5 pt.
The engine's auto branch assumes `AUTO_LINE_EM` = 1.15 for every face and every size, so each
DejaVuSans line advances `(r_g - 1.15)*size` too far — 0.8 pt a line at 8.5 pt, which is the ramp.

## 4. Attempt 109 — the auto box for DejaVuSans, floor dropped — REFUTED

**The change** (`DocxWriter.boxExactAutoEm`): return 1.215 for `DejaVuSans`/`DejaVuSansMono` (the
value `boxExactExactEm` and `boxExactCellEm` already carry for the same face) and drop the
`size < 9.5f` floor that excluded every line of the solo-18 documents. `boxExactAutoEm` returned 0
for both, so a page the AUTOPAGE rewrite turns auto lost the box-exact construct it had one pass
earlier in the exact branch.

**Built, converted, measured on both renderers, full corpus.**

* 41 of 244 `word/document.xml` moved.
* Google leg: 41 documents uploaded to Drive and rendered (release `p2w-probe-autobox-01jan`,
  suffix `att109`), LibreOffice leg: `gverify.py --lo-stale 41`.
* **Google clean 46 -> 46** (2 measured on this engine + 44 carried).
* **LibreOffice clean 80 -> 83** (+3).
* **Google refused 0 -> 1**: `300_prescription_rx` renders 2 pages against a 1-page source.
* **LibreOffice refused 0 -> 1**: `350_question_paper` renders 2 against 1.
* `303_discharge_summary` improved and did not clear: worst dy **15.70 -> 8.56 pt**, mid-page
  +7.10 -> +1.88 pt, still failing 18_displacement (37 of 45 runs out before, tolerance 3.5 pt).

**Why it is refuted.** A change that gains no clean document in Google and adds one Google
page-count refusal and one LibreOffice refusal is a Stage A regression: refusals were 0/0 and must
stay 0/0. The gain (LO +3) is on the secondary renderer and does not pay for a primary refusal.
**Reverted** — engine back to `0bb317f05f7da4c8`, corpus rebuilt, `regress.py --check` PASS.

## 5. What this leaves for the next run

* The ramp is now attributable: it is `(r_g(face,size) - 1.15)*size` per auto line, and r_g is
  **not a constant em** — measured 1.214 (7 pt) to 1.268 (8 pt) on the DejaVuSans face. A single
  em (1.215, attempt 109) removes ~2/3 of it and clears nothing.
* The two refusals came from the page's own declared height moving: the construct rewrites
  `w:line` from 240 to `(r_g + 0.0141)*size`, which changes `spacingTw`. A scope that refuses to
  apply where the page sum grows would be the next narrowing, and it was not tried.
* Reproduce the Google side: `p2w-probe-autobox-01jan` holds the 41 arm .docx;
  `/scratch/work/exp/p303a.pdf` (HEAD) and `p303d.pdf` (arm) are the two renders of 303.

## 6. Two sub-agents, and what they settled

**Agent 1 - Google's line box per face and size (50 cells measured through Drive).**
The em is a per-face CONSTANT with no size rounding, which corrects the size-varying numbers in §3
of this file (those came from one probe where the paragraphs were not all single-run):

| face (w:rFonts) | Google advance / size | what Google substitutes in the PDF |
|---|---:|---|
| DejaVuSans, DejaVuSansMono | **1.2153** | Verdana |
| DejaVuSerif | **1.2000** | ArialMT |
| Arial | 1.1499 | ArialMT |
| Times New Roman | 1.1499 | TimesNewRomanPSMT |

Measured at 6, 7, 8, 9, 10, 11, 12, 14, 16, 20 pt for every face, all 50 cells. So
`AUTO_LINE_EM = 1.15` is right only for Arial/TNR and is 0.0500 em low on DejaVuSerif and 0.0653 em
low on DejaVuSans - 0.65 pt a line at 10 pt, exactly the engine's own 1.2002 / 1.215 figures.

**Agent 2 - where 303's residual is after the arm (line-by-line on both renders).**
The arm cut the body slope from +0.688 to +0.373 pt/line (slope +0.0315 -> +0.0106 pt per pt of
page) and out-of-tolerance lines from 17 to 10. The residual is NOT the body:

* **+7.002 pt of the +9.530 pt worst dy sits at ONE step** - from `MEDICATION ON DISCHARGE` across
  the empty spacer paragraph (para 16: `w:before=158 w:line=69 exact`, a 1 pt paragraph mark) into
  the table's first cell row (para 17: `w:before=67 w:line=189 exact`). Declared 24.15 pt against
  the source's 22.50 pt gap; Google lays 29.50 pt.
* The arm never touched that step: both paragraphs are byte-identical in the two .docx.
* The spacer's gap is **227 tw**, under `SPACER_FOLD_MIN_TW = 301` (:425), so attempt 91's spacer
  fold does not reach it. That floor was set because the fold raised n_out on eq-fraction-03
  (gap 301), form16-part-b (168) and **table-with-no-header-row (247)** - so lowering it below 247
  is measured to cost a solo-18 document. The next run must discriminate, not lower the floor.
* Two paragraphs escaped the arm on feasibility: para 03 (9.5 pt, pitch 220 tw < box 231 tw) and
  para 05 (8.5 pt, under the 9.5 pt floor and nb = -4.55). Both are inside tolerance today.

Recorded as attempts 109 (this run). Sub-agents: 2 deployed, both landed measurements, neither was
an attempt.
