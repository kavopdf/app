# 16 DEC — THREE CANDIDATE RULES FOR THE NINE GOOGLE REFUSALS, MEASURED. ALL THREE REFUTED.

**Run:** fixer relay slot, 16 Dec 2026 (03:11–04:15 IST). Clone `2ee7d7568`. Tree engine
`7cef7b3b4a2da27c`. Live numbers at the start of this run, read off the tools and not from memory:

    gverify.py --report : 244 verified | 13 pass every check | 9 refused (page count)
                          on the engine in the tree: google 244 of 244, libreoffice 244 of 244
    gverify.py --matrix : LibreOffice 68 of 235 pass | Google 13 of 235 pass
    pending.py          : PENDING (212)
    classpick.py        : 00_page_count  (STAGE A - google 9 refused, libreoffice 0 refused)

So this run was **STAGE A**: the only legal row is `[page-count]`, and the work is the nine.

The nine, from `benchmarks/gverify/*.json` (`want` / `pages`), all stamped `7cef7b3b4a2da27c` at
2026-12-15T16:0x, i.e. current for the tree:

| document | src | Google | | document | src | Google |
|:--|--:|--:|:-:|:--|--:|--:|
| `041122-Account_Opening_Form` | 9 | 12 | | `itr-computation-with-slab-table` | 1 | 2 |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | | `price-list-right-aligned-amounts` | 1 | 2 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | | `script-devanagari-heavy-08` | 1 | 2 |
| `300_prescription_rx` | 1 | 2 | | `330_cad_drawing_sheet` | 1 | 2 |
| `eq-matrix-05` | 1 | 2 | | | | |

Nothing was landed. The engine is byte-identical to HEAD at the end of this run
(`git diff HEAD -- app/src/main/java` is empty), `regress.py --check` passes, and the one arm that
was built is kept as `PATCHES/16DEC-GOOGLE-LINE-CHARGE-CHANGES-31-AND-TOUCHES-NONE-OF-THE-NINE-REFUTED.patch`
with its measurement in the header.

---

## 1. REFUTED BEFORE IT WAS BUILT: "budget the band, not the sheet"

The 16 Dec recommendation this run was handed (`THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-
SIX-16DEC-relay.md`, and the six-mechanisms file it rests on) names two edits. Edit (i) is
"`:2266` — budget the **band**, not the sheet (`ph − w:top − w:bottom`)". **The band IS the sheet in
this engine, so there is nothing to deduct.**

`sectPrXml` writes the section properties (`DocxWriter.java:4534-4536`):

```java
return "<w:pgSz w:w=\"" + w + "\" w:h=\"" + h + "\"" + orient + "/>"
        + "<w:pgMar w:top=\"0\" w:right=\"0\" w:bottom=\"0\" w:left=\"0\""
        + " w:header=\"0\" w:footer=\"0\" w:gutter=\"0\"/>"
```

Every margin is zero. The "`w:top` = 264 / 395 / 987 / 1330 / 1649 tw" that the recommendation's
table quotes as a margin is the document's **first paragraph's `w:before`** — the top gap, not a
page margin. Building edit (i) would have subtracted that gap from the budget a second time on
exactly the documents the run was trying to fix.

This is the failure `OWNERSHIP.md` §5 names in its own words: a number that does not describe the
thing it is printed against. The measurement that settles it is one `grep` and one line of the
engine's own output — `FLOW page=1 ... budgetTw=16836` on a 841.89 pt sheet is 841.89 × 20 − 2, the
whole sheet.

**Consequence for the next run:** the `w:before` clamp still needs a *reserve*, and it cannot get it
from the margin. The doses that are proven on the Google render (300: 1371→205, price-list-right:
1898→879, script-devanagari-heavy-08: 358→180) remain the only evidence there is, and a reserve that
reproduces all three is a fitted per-page constant, which `OWNERSHIP.md` §5 forbids as a rule. The
honest form of that arm is not a reserve: it is a truthful page model, which is §2 and §3 below.

## 2. BUILT AND REFUTED: charge the flow line at Google's 1.18 em

The measured fact this rests on is not in doubt — Google does not honour a line box smaller than its
own line (`FINDINGS/THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md`: `w:line="13" exact` lays
0.65 pt in LibreOffice and 12.98 pt in Google at 11 pt). The engine writes that hairline on every
line whose pitch is carried by `w:before`, so the model is short by ~11.7 pt on each such line.

**The arm.** `fitPage` (`DocxWriter.java:1575`) charges its ledger `max(lineTw, round(1.18 × size ×
20))` per flow line and emits `lineTw` unchanged. Model-only: the arm cannot move a glyph, only a
gap. Behind `-Dp2w.gem` so the two legs come from one build.

**The measurement.** Corpus converted twice, `word/document.xml` sha256 per document:

    control (tree engine 7cef7b3b4a2da27c)      244 of 244
    arm     (engine 5d424df4ffed0d22)           244 of 244
    bodies changed                               31 of 244
    of the nine refusals                          0 of 9

**Why it failed**, in the engine's own `-Dp2w.debugFlow=1` numbers for `script-devanagari-heavy-08`:

    FLOW page=1 flowTw=12896 budgetTw=16836 overTw=-3940 writtenTw=12791

The page has 3940 tw of slack by the model's reckoning and Google still lays it two sheets. Its 32
`w:line="13"` paragraphs are 11 in the body and **21 inside one table** (7 rows × 3 cells,
`w:trHeight 580 atLeast`). A cell's line is charged by the table path, not by `fitPage`, so the arm
adds ~2585 tw for the 11 body lines, the page stays under the budget, no gap is clamped and not one
byte changes. The same shape holds on the other eight: their hairline lines are in cells.

**Do not rebuild it as-is.** The construct is right about Google and wrong about where this engine
puts its lines.

## 3. MEASURED, NOT YET AN ARM: the engine's two height ledgers disagree by up to 20400 tw

While locating §2's charge, one number was measured over the whole corpus that no earlier finding
records. The engine keeps two heights for the same page:

* `spacingTw` (`DocxWriter.java:699-741`) sums **every `w:trHeight`** it wrote, at any depth;
* the table path charges a row `flowTwOf` of its cells — the **tallest cell's content** — and
  `ctx.flowTw` is advanced from that (`:4387`, `:4413`).

Where a row is written `w:trHeight w:val="580" w:hRule="atLeast"` over cells whose content is 285 tw,
the file says the row is 580 and the flow ledger says 285. Measured on the emitted `.docx` of all
244 (trHeight minus the tallest cell's content, summed over rows, only where positive):

| document | under-charge (tw) | | document | under-charge (tw) |
|:--|--:|:-:|:--|--:|
| `041122-Account_Opening_Form` | 10665 | | `300_prescription_rx` | 368 |
| `Account_Opening_Form_Fillable_filled` | 10466 | | `330_cad_drawing_sheet` | 658 |
| `Prakashan_Print_Fidelity_Handbook` | 10812 | | `price-list-right-aligned-amounts` | 462 |
| `itr-computation-with-slab-table` | 4038 | | `eq-matrix-05` | 0 |
| `script-devanagari-heavy-08` | 2107 | | | |

Corpus-wide: **129 of 244 documents are non-zero**, and the largest are
`bank-statement-5-pages` 20400, `324_loan_amortisation_schedule` 19680,
`very-long-single-column-table` 11869.

**What this is and is not.** It is a measured disagreement between two ledgers the engine already
keeps. It is **not** established that Google follows the larger one — a `w:trHeight atLeast` row is
laid at its declared height by every renderer, which would make the larger number the true one, but
no render in this run proves it, and 129 documents is a blast radius no run should cross on
arithmetic. The one experiment that settles it is a probe: one document, two builds that differ only
in the row charge, one Drive round trip, read the page count and the last-ink y. That is the arm
this run names for the next one — and unlike a reserve it is a rule, not a constant.

---

## What this run also leaves behind

* `PAGECOUNT-SIX-SINGLE-SHEET-AUDIT.md` and `PAGECOUNT-MULTISHEET-AUDIT.md` (committed beside this
  file as `16DEC-...`) — two read-only audits of the six single-sheet and three multi-sheet
  refusals. Their recommendation is the `w:before` clamp; §1 above removes half of it, and their own
  tables are the evidence for the other half. Their numbers were checked against the tree where this
  file cites them; the rest are their own and are marked "not recorded" where the repo has none.
* `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` was corrected:
  U1 is **landed**, not untried; U4 and U8 are **refuted by measurement**, not untried. A run that
  trusted the list as written would have rebuilt three dead arms.

## What was NOT done, said plainly

* No refusal was cleared. Google is 9 and LibreOffice is 0, the same as at the start of this run.
* The Google page-count leg was not re-rendered this run: the nine's counts are the store's
  (`7cef7b3b4a2da27c`, 15 Dec 16:0x) and this run's arm changed none of the nine's bytes, so the
  store's numbers are still true for it.
* The pixel leg (share@5) was not re-measured, because nothing was landed.
