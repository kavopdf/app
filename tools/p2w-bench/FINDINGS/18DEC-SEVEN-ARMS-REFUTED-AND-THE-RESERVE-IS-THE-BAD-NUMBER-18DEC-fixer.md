# The four remaining Google refusals: seven arms measured and refuted, and the "bad instrument" of 18 Dec is not a bad instrument

Written 18 Dec 2026 by the `:10` fixer run that claimed the slot at 10:01 IST.
Every number below was copied from a tool or from a PDF this run exported through Drive. **No engine
change was landed**: the seven arms in section 4 are all refuted by measurement, and a refuted arm is
a result, not a patch.

## 0. Where the run started, read from the tools

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (d68eac4fcd2fedff): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

    Google refused: 041122-Account_Opening_Form              renders 12, source 9
    Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
    Google refused: Prakashan_Print_Fidelity_Handbook        renders 12, source 10
    Google refused: eq-matrix-05                             renders 2, source 1

    python3 tools/p2w-bench/classpick.py | head -3
      suggest : 00_page_count   (STAGE A: google 4 refused, libreoffice 0 refused)

Stage A, LO already 0. `00_page_count` was the only legal row and it is the row this run worked.

**The four refusals are current, not stale — verified, not assumed.** The store records were measured
on engine `562b4558` (17 Dec 19:57) while the tree is `d68eac4f`. That is only a staleness if the
bytes moved, so the bytes were hashed:

    gverify._docxml_sha('041122-Account_Opening_Form')  = eb49bacc387c0f0b...   store: eb49bacc387c0f0b...
    gverify._docxml_sha('eq-matrix-05')                 = a8490b6be4af908c...   store: a8490b6be4af908c...
    gverify._docxml_sha('Prakashan_Print_Fidelity_Handbook') = 7518003d94cb3b4d... store: 7518003d94cb3b4d...

Identical. The engine changed between the two stamps; these four documents did not, so a page count
measured on them is a fact about the bytes in the tree.

## 1. The instrument, and a control that proves this run's route

`FINDINGS/18DEC-…-18DEC-fixer.md` (00:56 run) says:

> Never measure with `GOOGLEDRIVE_UPLOAD_FROM_URL` + `mime_type=google-apps.document`; it reports
> 14/14/19 where the documented route reports 12/12/12.

**That conclusion is wrong, and this run measured the thing it missed: 14/14/19 is the
`-Dp2w.autoreserve=1200` build, not the instrument.** See section 3. The route the 00:56 run called
broken is the route `probe-docx.sh` is built on, so the sentence has been corrected in that finding
rather than left to mislead the next arm.

This run measured through the documented route in `GVERIFY-BRIEF.md` —
platform `upload` → `GOOGLEDRIVE_CREATE_FILE` (`application/vnd.google-apps.document`) →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (`application/pdf`) → PyMuPDF page count — and it
**reproduces the store on the control**:

    eq-control (the tree's own build of eq-matrix-05, byte-for-byte)   PAGES = 2   store: 2

A measurement route that cannot reproduce the number it is testing is not a measurement, so the
control is reported before every arm below.

## 2. What the four actually contain (counted from the built .docx, not from prose)

    document                              anchors   wps:txbx   custGeom rects
    041122-Account_Opening_Form              2653        189           2402
    Account_Opening_Form_Fillable_filled     2656        192           2402
    Prakashan_Print_Fidelity_Handbook         502        349             25
    eq-matrix-05                               36         35              0

This corrects a second number in the record. The 00:56 finding says "`041122`'s `word/document.xml`
is 3.99 MB holding **2653 anchored `wps:txbx` shapes**". `041122` holds **189** text boxes and 2402
plain `custGeom` rule rectangles; 2653 is the anchor count, and the two were read as one. It matters,
because a text box carries text Google can reflow and a rule rectangle carries none.

The carrier paragraphs are **already consolidated**, contrary to the 17 Dec finding's "35 anchorShape
carriers" on `eq-matrix-05`: its body has 28 children and exactly **four** paragraphs holding
drawings (1, 17, 1, 17 = 36 shapes). The 35 came from counting `w:p` with `body.iter()`, which walks
into `wps:txbx/w:txbxContent` and counts the paragraphs *inside* the text boxes as if they were in
the flow. The engine's `flushShapes` (`DocxWriter.java:5342`) is doing its job.

## 3. The arm the 00:56 run left for measurement: the fit reserve. MEASURED, IT MAKES THREE OF THE FOUR WORSE

`DocxWriter.java:3132-3145`, `-Dp2w.autoreserve` (default 400, raised from 96). Built with
`P2W_PROPS="-Dp2w.autoreserve=1200"`, converted with `ConvertAll`, pushed through the documented
route. Same source PDF, same engine, one flag:

| document | source | HEAD (400) | autoreserve=1200 |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | **14** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | **14** |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | **19** |
| eq-matrix-05 | 1 | 2 | 2 |

**14 / 14 / 19 / 2.** Those are, digit for digit, the numbers the 00:56 finding blamed on
`GOOGLEDRIVE_UPLOAD_FROM_URL`. They are the reserve arm's own render. The 17 Dec run measured the
same seven documents through `UPLOAD_FROM_URL` and got 12/2/12/12/2/2/2, agreeing with the documented
route — so the two routes do not disagree on a build, and the arm does change the render.

**The arm is dead.** Raising the reserve takes three of the four refusals further from the source. Do
not land `autoreserve=1200`; do not spend a run measuring its 47-document changed set. That was the
one task the 00:56 run handed forward, and this is its answer.

## 4. The other six arms, every one refuted on `eq-matrix-05` or `041122` through the documented route

`eq-matrix-05` was the probe document: smallest (8 KB), one-page source, two pages in Google, 35
text boxes whose content Google places at the anchor but taller. Each variant is a byte-level edit of
the tree's own build, so the only variable is the construct.

| # | arm (the construct changed) | document | HEAD | arm | verdict |
|---|---|---|---:|---:|---|
| 1 | `behindDoc="1"` → `"0"` on all 36 anchors | eq-matrix-05 | 2 | 2 | no effect |
| 2 | drop `wrap="none"` from `wps:bodyPr` (35 boxes) | eq-matrix-05 | 2 | 2 | no effect |
| 3 | 1 and 2 together | eq-matrix-05 | 2 | 2 | no effect |
| 4 | widen every text box `wp:extent cx` 289842 → 1800000 EMU | eq-matrix-05 | 2 | 2 | no effect |
| 5 | widen to 3600000 EMU | eq-matrix-05 | 2 | 2 | no effect |
| 6 | fold `before` into `line` only where `line < 1.2 × sz` (404 paragraphs) | 041122 | 12 | 12 | no effect |
| 7 | `-Dp2w.autoreserve=1200` (section 3) | 4 docs | 12/12/12/2 | 14/14/19/2 | **worse** |
| 8 | drop all 88 `w:cantSplit` from the 30-row identity table | 041122 | 12 | 12 | no effect |
| 9 | delete the trailing carrier paragraph (15 anchored shapes) outright | 041122 | 12 | 12 | no effect |

Arm 4 and 5 were built to test a specific hypothesis this run formed from the render: Google places
each text box's text at the anchor's x and y (measured: `posOffset` 3524847 EMU = 277.6 pt, Google
puts the glyph at x 289.8; `posOffset` 2437228 EMU = 191.9 pt, Google at y 184.1), so the boxes are
*not* being flattened into a column. The remaining overflow is vertical advance: a `w:line="251"
exact` line (12.55 pt) is laid as 23.3 pt inside a box. Widening the extent did not change it, so the
extra height is not a wrap — PyMuPDF had merged two adjacent boxes into one block and the "double
height" was two boxes, not one wrapping. **That hypothesis is refuted; do not build a wrap-width arm
on it.**

Arm 6 is the narrow gate the 17 Dec `pitch-in-line` arm could not be: it fires only on paragraphs
whose declared `w:line` is already below the font's natural line height, i.e. exactly the construct
where the engine's model and Google are known to disagree by construction, and it preserves each
paragraph's total advance (`line + before`) so LO's layout cannot move. 404 paragraphs folded on
`041122`, Google still 12 pages. The notes block the 17 Dec finding blames (`w:line="24" exact`,
leading in `w:before="188"`) is inside that set and folding it does not recover the page.

## 5. What is left, with the numbers

**Arms 8 and 9 refute this run's own first reading of the record, so the reading is withdrawn.** The
17 Dec finding says `041122`'s third surplus page "is a second, separate construct: body child 428 …
carrying 15 anchored text boxes … It is pushed to a fresh page." It is not. Deleting that paragraph
outright leaves the render at **12 pages**, and the pages differ exactly where they should — page 12
carries 15 images before and **0** after — so the deletion took effect and the page survived without
them. Likewise all 88 `cantSplit` flags can be removed from the identity table with **no change to the
page count at all**: Google does not push that table by refusing to split a row.

The per-page census says why. Google's page 3 carries **99 words** where the source page 3 is full,
and page 5 carries 1812. The reflow starts on **page 1**, not at the table on page 8 — the growth is
distributed over the whole dense form, not localised in one construct. That is the same conclusion the
pitch-in-line arm reached from the other direction, and it is why every single-construct arm on this
document has died.

The four refusals are one class and it is not the reserve, not the carrier count, not the text-box
width, not `cantSplit`, and not the tiny-line construct. From the per-page census the previous runs
already measured, the surplus is:

* `041122` / `Fillable` — p10 = the notes block of source p8 (143 words), p11 = all of source p9,
  p12 = 0 words. **The surplus is not the table's `cantSplit` and not the trailing carrier (arms 8, 9);
it accumulates across pages 1–8.**
* `Prakashan` — p11 = all of section 08 (170 words), p12 = 0 words. Section 08 opens with two
  2-column tables (6843 tw and 7347 tw, both `tblInd=794`) emitted where the source has one 4-column
  row, so they stack for +122 pt.
* `eq-matrix-05` — p2 = the determinant expansion and equation (5), 49 words, ~82 pt of overflow
  against a 759.45 pt body.

**A static measurement this run made and refuted its own hypothesis with:** the natural next guess is
"a table is wider than the text area". It is not. Over all 244 built `.docx`, tables whose
`tblInd + tblW` exceed the section's text width number **3 of 244**, and the worst overflow is
**5 twips (0.25 pt)**. `Prakashan`'s stacked tables are both at `tblInd=794` and both inside the
sheet — they are stacked, not side by side, and the defect is that they are two tables at all.

## 6. The next arm, stated so the next run does not re-find any of this

The one construct that survives every refutation above is the **row-height growth on
`trHeight atLeast` tables** — but only as a *contributor*, not as the switch: arm 8 removed every
`cantSplit` and moved nothing, so the table's indivisibility is not the mechanism and the growth is
accumulated over the whole form. `Prakashan` is the cleanest remaining single construct and should be
taken first: its two stacked 2-column tables (6843 tw and 7347 tw, both `tblInd=794`) should be one
4-column row, and that is a writer defect that pays **+122 pt** in both renderers, not a Google-charge
tuning.

## 7. What this run did not do

It did not lower the refusal count. It closed no row. It landed no engine change, because the nine
arms it built were all refuted by measurement and a refuted arm is not a patch. What it did do is
remove the 00:56 run's one open task (the reserve, section 3), refute eight constructs that would
otherwise be rebuilt (sections 4 and 5), and correct four numbers in the record (sections 1, 2, 5)
that were being used to steer the next arm — including one this run wrote itself and then refuted.
