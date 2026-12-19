# The anchor count is refuted in Google: 2,463 anchored shapes folded to 12, and the page count did not move

**19 Dec 2026 · relay fixer · engine `76ea28c21e01ef34` · two Drive round trips · change reverted, nothing
weakened, nothing deleted.**

---

## Summary

`READ-ME-FIRST-LAST-CHANCE-19DEC-agent.md` §1 tells the next run that the three Google refusals have
**one cause** - thousands of `wp:anchor` drawings - and that the fix is to stop emitting them one per
rule. That was a hypothesis. It is now **measured and refuted**, and so is the second hypothesis that
followed it (font substitution). The three refusals are unchanged at **Google 3 of 235, LibreOffice 0 of
244**.

| what was changed | 041122 source | 041122 Google render | verdict |
|:--|--:|--:|:--|
| HEAD | 9 | 11 | refused |
| 2,463 rects merged to 12 freeforms (anchor count 2,653 -> 1,395) | 9 | **11** | no movement |
| every `Effra` run renamed to `Arial` | 9 | **11** | no movement |

A change that moves nothing is not a fix. Both are **reverted**; the tree is `76ea28c21e01ef34`.

---

## 0. The number in the handoff was wrong before it was a hypothesis

`READ-ME-FIRST` §1 prints **5,306 anchors** for `041122-Account_Opening_Form`. The document holds
**2,653**. The measurement it prescribes -

    python3 -c "... print('anchors', len(re.findall('wp:anchor', x)))"

- matches both the opening tag and the closing tag, so it counts every anchor twice. The correct count
is `<wp:anchor[ >]`. Same document, same run: 5,306 by that line, 2,653 by this one. The handoff's
other two figures are doubled the same way (5,312 -> 2,656, 1,004 -> 502).

This is the disease `OWNERSHIP.md` names - a number that does not describe the thing it is printed
against - and it mattered: "5306 placements on a nine-page form" is an argument, "2,653" is a
measurement that has to compete with `324_loan_amortisation_schedule`'s 1,483.

---

## 1. Attempt: merge the rules into one freeform (built, converted, measured in Google, reverted)

**The change.** A new pass `DocxWriter.mergeRules()`, called once per page immediately after
`stampFrames()`. It folds every un-consumed, un-stamp, fill-free, stroked **rectangle** that shares a
`(lineRgb, lineWidthPt, lineAlpha)` key with at least one other rectangle on the same page into **one**
`Shape` of `kind=2` whose `freeform` carries every rectangle's four corners, built by the same
`mergedFrame()` a stamp frame already uses. Emission routes the group through its host
(`shape()` and the `pageBody` loop skip non-hosts). Predicate is structural - no document name, no
threshold.

**Measured before and after, on the tree engine, corpus converted:**

    041122-Account_Opening_Form            2,653 -> 1,395 anchors   (2,463 rects -> 12 shapes)
    Account_Opening_Form_Fillable_filled   2,656 -> 1,398 anchors
    Prakashan_Print_Fidelity_Handbook        502 ->   502 anchors   (its shapes are text boxes)

**The Google measurement** (`probe-docx.sh 041122-Account_Opening_Form --docx <merged build>`, 78 s,
one Drive round trip):

    01_page_count        source=9     render=11      <- unchanged, still refused
    GOOGLE               24/47 FAIL                   <- same as HEAD
    59_shape_anchor      source=1344  render=15       <- Google placed FIFTEEN of them

**Why it could not have worked.** Google is not laying out 1,344 anchored shapes and charging for
each. Its own export carries **15** shape anchors. The export's surplus page 11 holds 680 images and
125 words, and pages 5 and 6 hold 1,812 and 1,635 words - the render is a **text flow** problem with
the page's drawings rasterised behind it, not a drawing-count problem. Folding 2,463 objects into 12
reduced the object count by 2,451 and moved the page count by zero.

**Reverted.** `git checkout -- app/.../DocxWriter.java`, engine rebuilt, corpus at HEAD.

---

## 2. Attempt: the font (measured in Google, reverted)

Both refused forms are set in **`Effra`**, which Google Docs does not have (1,188 runs on `041122`,
1,181 on the Fillable form). The probe reports `10_font_sizes source=10 render=1` - Google rendered one
size where the paper has ten - and `04_chars_missing render=3349`. A substituted, wider face would
reflow the form and add pages.

Measured by rewriting `w:ascii`/`w:hAnsi`/`w:cs` from `Effra`/`Effra-Medium` to `Arial` in
`document.xml` and `styles.xml` and probing the same document (125 s, one Drive round trip):

    01_page_count   source=9  render=11      <- unchanged
    04_chars_missing render=3349             <- unchanged
    10_font_sizes   source=10 render=1       <- unchanged
    GOOGLE          23/47 FAIL

**Refuted.** `04_chars_missing = 3349` and `10_font_sizes render = 1` are identical under both font
names, so they are properties of what the document *says*, not of the face Google picks.

---

## 3. What the render actually shows, and where that leaves the cause

Per-page, from the exported PDF of the merged build (`fitz`, words / images / drawings):

    page  1   681 w  647 img  186 dr      page  7   483 w    0 img   28 dr
    page  2   595 w  559 img   43 dr      page  8   523 w   26 img    8 dr
    page  3    99 w  419 img   28 dr      page  9   436 w    9 img   44 dr
    page  4   577 w  232 img   45 dr      page 10   143 w    0 img    5 dr
    page  5  1812 w   55 img    1 dr      page 11   125 w  680 img  142 dr
    page  6  1635 w   26 img    1 dr

Pages 3 and 10 are **near-empty** (99 and 143 words) and pages 5 and 6 are **over-full** (1,812 and
1,635). That is not a document that is uniformly 20 % too long; it is a document whose flow breaks
early in two places and dumps two pages of text in two others. A near-empty page is the signature of a
**block that could not fit and was pushed whole** - which is exactly what
`FINDINGS/THE-TWO-ACCOUNT-FORMS-CARRY-A-SURPLUS-SHEET-FROM-ONE-MERGED-CELL-BLOCK-15DEC-agent.md`
measured on the LibreOffice leg: the Annexure-1 table's row 1 is declared **84.1 pt** and laid
**280.2 pt**, because the engine merged a block of the page's lines into one cell paragraph and wrote
its `w:ind w:left` from the **first line's x** - 59.2 pt of a 531.8 pt cell - so the reader wraps a
526 pt block into 27 lines. `w:cantSplit` then moves the whole 325 pt row to the next sheet.

**That finding is still the only one with a number behind it, and it is the arm to build.** The
anchor path is closed; do not spend another run on it.

---

## 4. What this run did NOT do, and why

* **Did not rebuild the widened-inset patch.** The 15 Dec agent built it, measured it
  (table 1,084.2 -> 855.6 pt, deficit 242 -> 13.6 pt, **still 10 pages**), and refused it. Rebuilding a
  refused arm is not a new attempt.
* **Did not touch the row-height declaration.** Declaring `w:trHeight` at the wrapped line count would
  make the already-overfull table taller, not shorter; the paragraph must stop wrapping, not the row
  grow.
* **Did not land the merge.** It moved no number. `OWNERSHIP.md` §5: a change that moves nothing is
  not a fix, and it was never measured across the full corpus, so it could not have been committed.

## 5. For the next run, in one line

`041122` and the Fillable form: the surplus is one Annexure-1 table row that grows from 84.1 pt to
280.2 pt because a merged cell paragraph is given 59.2 pt of a 531.8 pt cell and wraps 27 lines. Google
is primary and its render shows the same early-break signature (page 3: 99 words). The anchor count is
not the cause - measured twice, reverted twice.
