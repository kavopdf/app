# THE PITCH-IN-LINE ARM IS REFUTED AT CORPUS SCALE - IT CLEARS A GOOGLE REFUSAL AND DISPLACES TEXT ON SEVEN DOCUMENTS

**18 Dec 2026, fixer slot. Stage A. Engine in the tree `d68eac4fcd2fedff`, Google refused 4,
LibreOffice refused 0, both read live off `gverify.py --report` after the corpus was built on this
pod (`corpus-convert.py --ensure`, 244 of 244 converted).**

This closes the question `THE-LINE-BOX-REPARAMETERISATION-CLEARS-TWO-OF-THREE-GOOGLE-REFUSALS-16DEC-relay.md`
§5 left open: *"If `score-slice.py` on this arm reads no document worse on the pixel leg, the
construct is landable and Google goes 9 -> 7. If it reads even one worse, the arm is refuted as a
trade and this paragraph is its exhaustion reason."* It reads seven documents much worse. The arm is
refuted as a trade.

---

## 1. The four refusals on the tree engine

    Google refused: 041122-Account_Opening_Form              renders 12, source 9
    Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
    Google refused: Prakashan_Print_Fidelity_Handbook        renders 12, source 10
    Google refused: eq-matrix-05                             renders 2, source 1

Every page count below is a Google Docs render taken **this run** through `probe-docx.sh` (publish to
the `probe-docx` branch, `GOOGLEDRIVE_UPLOAD_FROM_URL`, export `application/pdf`, read `page_count`
with PyMuPDF), each against a control converted in the same session.

## 2. Arms refuted before a build was spent

**Route ruled-table cells' anchored boxes into the page carrier** (`DocxWriter.java:8486`,
`ctx.inColumn`) - named "the first thing to measure" on 18 Dec, with the `401_trifold` 2 -> 1
precedent. **Dose measured at zero:** of the anchors in all four refusals, **0** sit inside a `w:tc`
- 041122 0/2653, Fillable 0/2656, Prakashan 0/502, eq-matrix-05 0/36. Every anchor is body-level
(`drawing>r>p>body`). The arm cannot touch these documents.

**Anchors in the document's final paragraph.** All four end `tbl, p, p, tbl, p<sectPr>` and the last
paragraph carries 15/15/22/17 anchors - exactly the image count on each surplus page (15/15/22/17).
Moving all 17 out of `eq-matrix-05`'s final paragraph into paragraph 0, at the same page coordinates
(a page-positioned anchor does not consult its container): **Google still 2 pages.** Refuted.

**Row height.** `eq-matrix-05` carries 11 rows, all `hRule="atLeast"`, declared 6.55 pt and 3.15 pt
against 10.5 pt type. Pinning every row `hRule="exact"` at its content's natural height: **Google
still 2 pages.** Refuted.

**The bars themselves.** Stripping all 36 anchored shapes from `eq-matrix-05`: **Google still 2
pages.** The surplus sheet is the text flow, not the drawing objects.

## 3. The construct, and what it buys on Google

`spacing()` writes the pitch as `w:before = pitch - hairline` plus `w:line = hairline`,
`lineRule="exact"`. LibreOffice advances `before + line`; Google lays its own line box and charges
`before` on top. The property `-Dp2w.pitchinline=1` already existed in the tree and folds the pitch
into one attribute: `w:before="0"`, `w:line = before + line`, `exact`.

Applied to the corpus `.docx` and measured on Google this run:

| document | source | HEAD | folded | verdict |
|---|---:|---:|---:|---|
| `eq-matrix-05` | 1 | **2** | **1** | **CLEARED** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | 11 | better, still refused |
| `041122-Account_Opening_Form` | 9 | 12 | 12 | unchanged |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | 12 | unchanged |

`eq-matrix-05`'s single page carries 450 characters, byte-identical to the 450 the two-page render
carried, ink bottom 817.3 of 842.0 pt - nothing clipped. **Google refusals 4 -> 3.**

`-Dp2w.pitchinline=1` set on the engine itself converts `eq-matrix-05` to a docx that still renders
**2** pages, because a raw `ConvertOne` build is not the carrier-merged corpus `.docx`. The property
is only measurable on the corpus output, which is why it had never been measured.

## 4. What it costs - the number that refutes it

Landed as the default (`!0.equals(System.getProperty("p2w.pitchinline"))`), engine rebuilt
(`c231fa2d87dbaaf5`), corpus reconverted, **all 243 documents scored** (`score-slice.py`, 5 slices),
`rank.py` published:

    rank.py: STATE.json engine edb810976, verdict 'REGRESSION: 1 document(s) worse than baseline'
    rank.py: do not commit - the table got worse and the gate will refuse it.

The arm's own displacement, from the same `rank.py` run:

| document | share@1px before | after |
|---|---:|---:|
| `410_form_xobject_reused` | 0.00 | **62.44** |
| `417_rotate180_and_mirrored` | 5.50 | **66.79** |
| `script-bengali-02` | 2.84 | **63.71** |
| `script-malayalam-06` | 5.29 | **57.95** |
| `checkbox-blank-05` | 0.00 | **54.07** |
| `20_numbered_list_separate_column_txtpos` | 0.02 | **52.88** |
| `412_page_labels_roman` | 0.00 | **52.76** |

**The 8-document screen read 8 of 8 "same".** `screen.py --docs` on the four refusals plus
`script-devanagari-heavy-08`, `price-list-right-aligned-amounts`, `300_prescription_rx`,
`62_two_col_newsletter_pull_quote`: *8 measured, 8 same, 0 better, 0 worse.* The same shape of screen
read 6 of 6 same on 16 Dec. **A six- or eight-document screen cannot see this arm's cost**, and this
finding is the proof of that, not an opinion about it.

## 5. Why the trade cannot be repaired

The cost is structural, and it is the same invariant the file already rejected at the row level
(`DocxWriter.java` ~9769-9775, `18_median_dy` 64 -> 100 documents).

    baseline = before + LINE_BASE * box,      LINE_BASE = 0.8

Fold the pitch: `before' = before - delta`, `box' = box + delta`, advance unchanged at `before+box`.
Then `baseline' = before + 0.8*box - 0.2*delta` - every line lifts by `0.2 * delta`. To cancel it,
`before` must fall by `0.8 * delta` instead, which makes `before' + box' = before + box + 0.2*delta`:
the advance **grows** by the amount the baseline was rescued by. There is no setting that preserves
both the advance and the baseline. A reader that ignores `exact` charges a line box that is taller
than the hairline, so the height has to come out of `before` - and taking it out of `before` moves
the text. That is the whole arm.

## 6. What was left standing

The engine is reverted to `d68eac4fcd2fedff` (`git checkout -- app/.../DocxWriter.java`), the corpus
rebuilt on it, and **all 243 re-scored on HEAD** so the store is not left describing the refuted
build. `regress.py --check`: **PASS**.

## 7. A separate finding this run measured by accident

Scoring HEAD's engine for the first time (the committed table was measured on `7cef7b3b4a2da27c` and
is stale) makes `rank.py` read:

    rank.py: STATE.json engine edb810976, verdict 'REGRESSION: 1 document(s) worse than baseline'
             script-mixed-indian-07 6.39 -> 32.46

`DEBT-SNAPSHOT.json` line 162 freezes `script-mixed-indian-07` at **6.39**; HEAD renders it at
**32.46**. That is a regression already in HEAD, hidden for weeks by a stale table, and it is not
this arm's. `benchmarks/` is restored to HEAD rather than committed with a regression frozen, so the
debt is still visible and still unpaid. **Closing `script-mixed-indian-07` 32.46 -> 6.39 is real
Stage-A work for the next run**, and it is the reason a fully-scored table must be published before
the next engine change - not after.
