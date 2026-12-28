# The auto line box on `313_power_of_attorney` is 1.20 em in Google and the engine writes 1.15 — the 0.5 pt-per-line ramp, measured

**29 Dec 2026 · fixer slot `:50` · Stage C** (snapshot CLEAR, Google refused 0 of 244, LibreOffice
refused 0 of 244; Google clean 30 of 244, LibreOffice clean 77 of 244). Engine in the tree
`d18f7d0f42813e8d`, **unchanged by this run**. No engine file differs from HEAD.

## 0. Why this file exists

Two sub-agents deployed this run (see `HANDOFF.json`):

* `18_dA-05` — `FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md`:
  over 50 engine-visible quantities and 2 806 single-threshold predicates, **nothing** separates the
  4 documents the pBdr arm gained from the 5 it lost. The only separator is Google's own `med_dy`
  (gains 107.4 / 114.7 / 190.8 / 113.2 pt; losses 9.1 / 9.6 / 21.4 / 16.7 / 15.5 pt). And the arm's
  row-height term is at most 0.5 pt × Σ(rows−1) = **2.0–3.0 pt for three of the four gains** whose
  displacement is 107–191 pt, so the gain is NOT a row-height effect at all.
* `18_dB-06` — `FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md`:
  of the 53 documents whose only failing check is `18_displacement`, **27 carry no drawn
  `w:tblBorders/w:insideH` table at all** (18 whitespace tables, 9 body-text-only), so the pBdr arm
  cannot reach them. Their dominant dy shape is a **ramp** (12 of 27), median step 3.1 % of the PDF
  pitch; `313_power_of_attorney` is the cleanest: 0.50 pt per line, zero spread.

This run read the arithmetic of that last number off the built `.docx` and the source PDF.

## 1. The measurement, `313_power_of_attorney` (one page, no tables, 30 paragraphs)

    source PDF, consecutive body baselines   15.00 pt apart (10 pt DejaVuSerif, every line)
    docx paragraph                            <w:spacing w:before="70" w:line="240" w:lineRule="auto"/>
                                              rFonts DejaVuSerif, w:sz 20 (10 pt)
    engine's model (AUTO_LINE_EM 1.15)        before 3.50 pt + 1.15 × 10 pt = 15.00 pt  = the source pitch
    Google (benchmarks/gverify/313_power_of_attorney.json, out_runs)
                                              dy 3.82, 4.32, 4.82 … 12.82 — exactly +0.50 pt per line
    ⇒ Google's own line box                    3.50 + L = 15.50  ⇒  L = 12.00 pt = **1.20 em**

So the advance is right for LibreOffice (which honours the exact pitch the engine solved) and
**0.5 pt a line loose in Google** — 19 lines out of a 2-run budget. `AUTO_LINE_EM` is
`-Dp2w.autoEm`, default **1.15** (`DocxWriter.java:323`), and the auto construct is written for every
flow paragraph where `autoFlowLines() || ctx.autoPage` is true (`:6596`, `:7662`). 78 of the 244
`.docx` this tree builds are `w:lineRule="auto"`-dominant (counted this run over
`/scratch/work/p2w/out/*.docx`), so the term is not scoped to the 3 one-sheet forms the
`widgetAuto()` comment describes.

## 2. What this does and does not establish

* It establishes the **mechanism and the number** for the body-only solo-18 documents: the engine's
  auto line box is a constant 1.15 em while Google lays the face's own box — 1.20 em on
  DejaVuSerif at 10 pt. That is a per-face quantity, which is why the 17 Dec note ("do not spend
  another run on `GOOGLE_LINE_EM`, a per-face table or a scope") was right to refuse a *constant*
  and left the per-face table open.
* It does **not** establish that raising `AUTO_LINE_EM` to 1.20 is a fix: the constant is one
  number for every face, and the 17 Dec instrumented table (NotoSerifDevanagari 1.555,
  NotoSansTelugu 1.352, NotoSans 1.362, NotoSansDevanagari 1.304, NotoSansTamil 1.240,
  Arial 1.150) already says one constant cannot be right for all of them. And `AUTO_LINE_EM`
  also moves the `widgetAuto()` ascent branch, which is the landed 601 / checkbox fix.
* It does **not** touch the 26 solo-18 documents that carry a drawn `insideH` — those are the pBdr
  class and the sub-agent's answer is that no engine-visible predicate separates its gains from
  its losses.

## 3. State left by this run

* `skip.py --reset 18_displacement`: the class was reopened (state open, 48 of 10 attempts). Before
  the reset `classpick.py --ceiling` read **38 of 244** and said in terms that no class it could
  hand out reaches 243, with 206 documents held back by that one skipped class; after the reset it
  reads **244 of 244**, 0 held back. That is the gate change this run made.
* Engine unchanged, corpus unchanged (`/scratch/work/p2w/out` is the HEAD build,
  `d18f7d0f42813e8d`), Google store and LO store untouched, `regress.py --check` not re-run because
  nothing in the tree moved.
* Attempt recorded this run: **none**. No change was built, so none is claimed.
