# autoEm 1.15 -> 1.20 clears the 0.050 em drift family exactly, and costs 20 clean documents corpus-wide

**Run:** fixer, 24 Dec 2026. **Stage:** B (both refusal counts 0, frozen snapshot NOT CLEAR).
**Frozen row worked:** `defect-group-big:text-position` (attempt 5, `reverted`).

## 0. The measurement the gate reads was stale, and is now current

Before this run `gverify.py --report` said **0 of 244** Google rows carried the engine in the tree
(`f909929be1cbc03c`); the clean count of 28 was carried from `64b0ff96fafdab9b` (197 rows) and two
older engines. Every class table, the ranking and the 243-of-244 target were steering on bytes this
tree does not emit.

Re-measured all 244 in Google on this engine (`gcheck.py` over release
`p2w-engine-f909929-24dec`, suffix `t24dec-full`, 4-5 chunks, ~7 s a document at jobs 7) and then
`gverify.py --lo-stale` for the LibreOffice half. Result, after:

    google  244 of 244 current   28 pass every check offered   0 refused
    libreoffice 244 of 244 current   74 pass every check offered   0 refused
    regress.py --check PASS

So the truth on this engine is **Google 28 of 244, LibreOffice 74 of 244, both refusals 0** - the same
numbers the carried store showed, now measured rather than inherited.

## 1. What the new per-check detail says about the 208-document class

`gverify.collect()` now stores `displacement` (med_dy, worst_dy, per-page n_out/budget, and the 40
worst `out_runs` with the run's text, size and dy). 44 documents fail `18_displacement` and nothing
else. Read from that detail, not from a summary:

* **16 of the 44 are an arithmetic progression** - every line is out by the same step, so the page
  drifts. The residual `step / size` in em clusters hard: **~0.017 (2 docs), ~0.029 (2), ~0.039 (3),
  ~0.050 (6)**; two more at 0.13-0.17.
* The 0.050 cluster spans run sizes **6.8 to 10.5 pt** at a 3.4 % coefficient of variation, and at
  10.0 pt alone the corpus produces 0.0170, 0.0500, 0.0500 and 0.0700 em. A size-keyed rule cannot
  produce four answers at one size; a per-face constant can. (Spearman rho of residual against size
  over the 16: -0.16.)
* The other **25** are not a drift at all: whole blocks displaced (adjacent dy jumps of 0.38-190 pt),
  two of them a single uniform offset (`362_price_list_dense`: 255 of 258 runs out at two dy values).

## 2. The attempt

`AUTO_LINE_EM` is the engine's assumption for the reader's own single-line height (1.15 em), and the
`w:before` remainder is solved against it. If Google's face really lays 1.20 em, the error is
`(1.20 - 1.15) * size` per line - **0.5 pt a line at 10 pt**, which is exactly the step measured on
`313_power_of_attorney` and `310_court_judgment`.

Arm: `P2W_PROPS="-Dp2w.autoEm=1.20"`, whole corpus converted (`variant-convert.py`), published as
release `p2w-autoem120-full-24dec`, measured in Google on all 244 (suffix `a120full`).

**It clears exactly what it predicts.** `313_power_of_attorney`, `310_court_judgment` and
`321_auditors_report` all reach **42/42** in Google - the 0.5 pt/line residual gone, `w:before`
70 -> 60 twips at 10 pt. That is the first arm on this class that has produced clean documents.

**And corpus-wide it is a large regression:**

    Google clean   28 -> 12
    lost clean     20 documents   (48_form_coloured_border_coloured_values, 62_two_col_newsletter_
                                    pull_quote, 31_times_body_arial_headings, 17_three_column_widths_
                                    txtpos, ...)
    gained clean   1              (334_patent_document)
    page-count refusals  0 -> 4   (041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled,
                                    eq-matrix-05, Prakashan_Print_Fidelity_Handbook)

Reverted. The engine was never edited, so the tree is unchanged; the store was restored to HEAD
truth from the pre-arm copy and the 244 Google records re-measured on this engine.

**Why it fails, in one line:** 1.20 is right for the face Google substitutes for one class of
document and wrong by 0.03-0.05 em for the faces the rest of the corpus uses, so the constant has to
be **per face**, not global. That is what the residual clusters above say.

## 3. The next attempt, with its shape already worked out

A per-face table is small. `AUTO_LINE_EM` is read in code in exactly one place -
`DocxWriter.java:371` inside `spacing()` (declared `:321-323`) - and the face name is reachable at
all four call sites. A table of the same shape already exists for the LibreOffice side
(`loFaceEm`, `DocxWriter.java:1042`), and `PATCHES/pair-line-box-15DEC-relay.patch` already carries
the overload shape (a `spacing()` taking an extra `float em`).

So the next arm is: key the constant on the PDF face, start with the four measured clusters
(1.167, 1.179, 1.189, 1.200), and measure all 244 in Google the same way. The 16 progression
documents are the population it can move; the 25 block-offset documents are a different mechanism and
must not be lumped in with them.

## 4. Instruments added this run

* `benchmarks/gverify/*.json` now carry `displacement.out_runs` and `displacement.pages` on 210 rows
  that had neither. That detail is what makes a residual computable at all; before it, this class
  could only be steered by the count.
* Release `p2w-engine-f909929-24dec` holds the 244 `.docx` this tree emits, so any later run can
  re-measure the corpus without rebuilding.
