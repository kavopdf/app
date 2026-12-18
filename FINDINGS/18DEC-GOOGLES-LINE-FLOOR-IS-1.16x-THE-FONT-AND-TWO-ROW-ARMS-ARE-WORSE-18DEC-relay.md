# THE FLOOR IS 1.158 EM — AN INDEPENDENT CONFIRMATION ON SEVEN PURPOSE-BUILT DOCUMENTS, AND TWO ROW ARMS THAT ARE WORSE THAN ATTEMPT 148

18 Dec 2026, `:10` relay. Stage A. Google refused **4 of 244**, LibreOffice refused **0 of 244**
(`gverify.py --report`), all four measured on the engine in the tree `4c4ab5349244b4f2`. Nothing
landed. Two arms measured through Drive, one calibration probe, one law.

    gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (4c4ab5349244b4f2): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 12, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 11, source 10
        Google refused: eq-matrix-05                             renders 2, source 1

The base was re-measured on this pod before any change — `gpage.py --tag cpbase-18dec-b7e1
--suffix geo18dec` gave `041122 = 12`, `eq-matrix-05 = 2`, matching the store to the page. Both
Google PDFs were kept, and every statement below about "what Google does" is read out of those
files, not reasoned from the engine.

## 1. The law, confirmed independently — and it is NOT new

**Correction, written into this file before it was committed.** A read-only audit of the two
`FINDINGS/` trees (this run's second sub-agent) found that the constant below has already been
measured three times: `r = 1.158 em` in `FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-AND-THE-REWRITE-IS-TALLER-THAN-EXACT-18DEC-fixer.md` (tool `tools/p2w-bench/pgfloor.py`, three
purpose-built documents), `r = 1.18 em` in `FINDINGS/THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md`
(flow lines, and the engine's own `GOOGLE_LINE_EM = 1.18f`), and `r = 1.15` in
`tools/p2w-bench/FINDINGS/GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md` (table cells, pinned only at 8.5 pt).
So the probe below is a **fourth, independent confirmation**, not a discovery, and it must not be
quoted as one. Its only addition is the third bullet: the declared value is ignored *entirely*
below the floor, which none of the three records states in those words.



`DocxWriter.spacing()` carries the advance of a line in `w:before` and writes a hairline
`w:line` (1, 11, 13, 21 tw = 0.05 – 1.05 pt), which is correct for a reader that honours
`lineRule="exact"`. The comment at `spacing()` has said since 08 Dec that Google "does not
implement exact: it lays its own full line height and charges before on top". It has never said
**where the floor is**, so every arm since has been a guess at a dose.

A calibration probe pins it. Seven documents of N identical paragraphs, A4, margins 1417 tw
(body height 700 pt), each paragraph `w:spacing w:before="0" w:line=<L> w:lineRule=<R>` at
`w:sz=<S>`, published and counted through Drive (`floor-18dec-relay`, `floor2-18dec-relay`):

| probe | N | `w:line` | rule | sz | pages |
|:--|--:|--:|:--|--:|--:|
| `floor70_line13_exact` | 70 | 13 | exact | 21 (10.5 pt) | **2** |
| `floor70_line240_exact` | 70 | 240 | exact | 21 | **2** |
| `floor70_line13_atleast` | 70 | 13 | atLeast | 21 | **2** |
| `f57_l13_sz21` | 57 | 13 | exact | 21 | **1** |
| `f58_l13_sz21` | 58 | 13 | exact | 21 | **2** |
| `f32_l13_sz40` | 32 | 13 | exact | 40 (20 pt) | **2** |
| `f57_l13_sz40` | 57 | 13 | exact | 40 | **2** |

Three things follow, and none of them is an inference:

1. **The declared value is not used at all below the floor.** `w:line="13"` (0.65 pt) and
   `w:line="240"` (12 pt) give the same page count at the same font size — 70 paragraphs of
   either is 2 pages. If 13 were honoured, 70 of them would be 45 pt and one page.
2. **The floor is between 700/58 and 700/57 pt per paragraph** — 12.07 to 12.28 pt at a 10.5 pt
   font, i.e. **1.15–1.17 × the font size**. The engine's own `AUTO_LINE_EM` is 1.15, which is
   the same number arrived at from the other direction.
3. **It is the font's height, not a constant.** At 20 pt (sz=40) 32 paragraphs overflow 700 pt,
   so the floor there is above 21.9 pt — it moved with the size. A `lineRule="atLeast"` gives
   the same answer as `exact`, so the rule name buys nothing below the floor.

**The consequence for this pipeline.** A paragraph whose true advance is under 1.16 × sz cannot
be represented in Google at any `w:line`. Google charges it `w:before` **plus** the floor, and
the model charged it `w:before` plus a hairline: it grows by ≈ 11.5 pt per such paragraph at
10.5 pt text, every page, and the page count follows. That is the mechanism behind the four
refusals, and it is why every lever that only redistributes `before` and `line` (fold, pitch-box,
cell dose) leaves the page count where it was or makes it worse — the redistribution changes the
model's arithmetic, and Google never reads it.

Read off the two renders:

* `eq-matrix-05`, source page 1: 93 lines, last baseline **y = 496.8**. Google page 1: 64 lines
  ending **y = 801**, and 41 more lines on page 2. Its `word/document.xml` carries `w:line="13"`
  on 38 paragraphs, `w:line="1"` on 41 and `w:line="251"` on 29, with the advance in `w:before`
  (0, 21, 91, 118, 159, 286, 425, 673 tw). Google's own gaps between those lines are 11.0, 12.3,
  17.0, 19.4 pt — nothing below 11.0, and 11.0 is the floor for a 10.5 pt run.
* `041122-Account_Opening_Form`, source page 3: **5610 characters**. Google page 3: **565**, ending
  at y = 381 with 460 pt of the sheet unused; the rest of that page's content is on Google page 4.
  The document has 625 paragraphs at `w:line="1"` — the anchored-drawing carriers — each of which
  Google charges a full 12.2 pt line box where the model charged 0.05 pt.

## 2. Arm 1 — `hRule="exact"` on the ruled/recut rows. WORSE ON THREE. Reverted.

`DocxWriter:9780` writes every row of that writer as
`<w:trHeight w:val="rowHeightTw" w:hRule="atLeast"/><w:cantSplit/>`. Flipping the rule to `exact`
is the arm the engine's own comment at `:9770-9781` records as the fix for a row that grows past
the sheet. Measured on the four refusals, tag `rowexact-18dec-relay` / suffix `rowexact`:

| document | base | exact |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | **14** |
| Account_Opening_Form_Fillable_filled | 12 | **14** |
| Prakashan_Print_Fidelity_Handbook | 11 | **19** |
| eq-matrix-05 | 2 | 2 |

`FINDINGS/ROW-HEIGHT-EXACT-16DEC-fixer.md` closed this arm on both renderers and recorded that
blanket `exact` also clips. This run re-measures it on the four that are left and gets the same
sign, so it is closed for the fourth refusal set as well. **Read `ATTEMPTS.json` before spending a
build: this arm was already in it, and this run spent one anyway.**

## 3. Arm 2 — `cantSplit` removed from the same rows. IDENTICAL TO ARM 1, AND WORSE. Reverted.

The gap on Google page 3 of `041122` (460 pt of empty sheet) reads like a row that could not fit
and was pushed whole to the next page, which is what `w:cantSplit` does. So the next arm removed
`<w:cantSplit/>` and left `hRule` at `atLeast`. Tag `nosplit-18dec-relay` / suffix `nosplit`:

| document | base | no cantSplit |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | **14** |
| Account_Opening_Form_Fillable_filled | 12 | **14** |
| Prakashan_Print_Fidelity_Handbook | 11 | **19** |
| eq-matrix-05 | 2 | 2 |

**To the page, the same four numbers as arm 1.** Two different mutations of the same `w:trPr` give
one result, which says Google re-derives the whole row grid from the declaration rather than
honouring either term, and says the 460 pt gap is not a row that could not fit. A row that cannot
fit is not what breaks these pages: letting it split costs two sheets on each form.

## 3b. Arm 3 — the floor lift, which refutes the mechanism and then undermines all three

Arm 3 was the one the floor law points at, and it is the only arm here that was built to be
*geometry-preserving*. `spacing()` raises a hairline `w:line` to the measured floor
(1.158 × size) and takes the difference out of `w:before`, so `before + line` — the advance a
reader that honours `exact` lays — is unchanged, while Google's box becomes the model's own
advance instead of the floor. On `041122` 404 paragraphs moved from `w:line="1"` to `w:line="23"`
with `w:before` down 22 tw. Tag `floorlift-18dec-relay` / suffix `floorlift`:

| document | base | floor lift |
|:--|--:|--:|
| 041122-Account_Opening_Form | 12 | **14** |
| Account_Opening_Form_Fillable_filled | 12 | **14** |
| Prakashan_Print_Fidelity_Handbook | 11 | **19** |
| eq-matrix-05 | 2 | 2 |

Two things follow, and the second one is a warning about this run's own numbers.

1. **Charging Google less per line adds sheets.** The arm reduces what Google is charged and the
   page count rises by two. The mechanism in §1 is a correct description of Google's line box and
   an incorrect explanation of these four documents: their page count is not a smooth function of
   height, so a dose that shortens the page cannot be expected to shorten it.
2. **All three arms return the identical triplet 14 / 14 / 19 / 2**, on three different mutations
   of the layout XML, and 14 / 14 / 19 is the exact signature
   `FINDINGS/14DEC-THE-FLOORED-EXACT-ARM-ADDS-17-GOOGLE-REFUSALS-MEASURED-ON-ALL-84-RELATED-relay.md`
   recorded as an artefact of the measurement route. The bytes were not stale — the uploaded
   asset's `word/document.xml` was hash-verified equal to this build — so the number is a real
   render of a real build, and it is still suspicious: three unrelated perturbations cannot
   plausibly land on 19 pages of `Prakashan` by physics. **The next run should re-measure attempt
   170 on the documented route (platform `upload` → `GOOGLEDRIVE_CREATE_FILE` →
   `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`, i.e. `gpage-local.py`) before it believes the 14 or
   the 19.** If the documented route reads 12 / 12 / 11 again, then `gpage.py`'s
   `GOOGLEDRIVE_UPLOAD_FROM_URL` route is measuring something other than the document on any build
   that is not HEAD, and every arm measured through it today — and any day — has to be re-read.

## 4. What this run did to the tree

Nothing. `DocxWriter.java` is byte-identical to HEAD (`git status --short app/` empty), the corpus
is the warm cache on `4c4ab5349244b4f2`, and no engine commit was made. Attempts **168** (`exact`)
and **169** (`no cantSplit`) are in `ATTEMPTS.json` as `reverted` with these numbers. The probe
documents are release assets under `floor-18dec-relay` and `floor2-18dec-relay`.

## 5. What the next run should take — and what this run's first answer got wrong

This file first said the next run should merge same-baseline fragments into one paragraph. **That
was wrong, and the audit is why.** The merge has been built and measured four times and refused
every time, on a reason each time:

| when | arm | result | why not landed |
|:--|:--|:--|:--|
| 12 Dec | `PdfToWord.touching()` fragment merge | `eq-matrix-05` **2 -> 1** | 4 LibreOffice regressions; `FINDINGS/THE-FRAGMENT-MERGE-CLEARS-THE-PAGE-AND-COSTS-FOUR-DOCUMENTS-12DEC-fixer.md` |
| 13 Dec | tab-at-drawn-x merge | **2 -> 1** | LO share5 25.48 -> 42.20 |
| 18 Dec | post-write `fragrow.py`, 38 documents | **2 -> 1**, corpus 4 -> 3 | 29 documents fail more of Google's 42 checks; `FINDINGS/18DEC-EQ-MATRIX-IS-18-PARAGRAPHS-ON-4-LINES-NOT-ITS-TEXT-BOXES-18DEC-fixer.md` §8 |
| 16 Dec | the same as a spec only | never built | `16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md` |

The same audit also shows **attempt 148 (18 Dec 08:22) already ran this run's `exact` arm family
and recorded 14 / 14 / 19 / 2 against 12 / 12 / 12 / 2** — the numbers in §2 above are that result
reproduced, not a new one. And `18DEC-SEVEN-ARMS-REFUTED-...-18DEC-fixer.md` arm 8 dropped all 88
`w:cantSplit` from the identity table at **12 -> 12**, where §3 above drops them from the
ruled/recut writer at **12 -> 14**: the same construct, two sites, two answers, so §3 closes the
site and not the construct.

What is actually left, read from the record rather than reasoned:

* **`eq-matrix-05` has seven measured clearing arms** and every one of them either creates a new
  refusal (`-Dp2w.lineRule=auto` puts `300_prescription_rx` on 2 pages for a 1-page source;
  `autoBox=advance` takes the corpus from 4 refused to 20) or costs the pixel leg (the 240 pt
  `w:before` shave: `eq-matrix-05` share5 23.67 -> 38.79). Its clearing arm is known. Landing it
  needs the new refusal solved, not the page count found.
* **`041122` and `Fillable` are one defect** (`18DEC-THE-FOUR-REFUSALS-ARE-FOUR-DIFFERENT-DEFICITS-18DEC-fixer.md`).
  Their smallest valid count is **11**, reached by five arms and landed by one (`sz=2` on
  `shapeRun()`, `7b38fcc0f`, which is why HEAD is 11 and not 12 in that record). The 10 was
  bought by deleting 31 ellipses — the radio buttons — and does not count.
* **The charge model is the open question, not the page count.** Attempt 148 replaced
  `GOOGLE_LINE_EM` 1.18 with the measured 1.158 and made all three forms worse. So the constant is
  known and the model built on it is refuted, which means the next run's question is "what does
  the writer charge a line for", not "what is r".
