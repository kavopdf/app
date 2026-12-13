# The named body-gap arm cannot fire on its own target, and the floor-unit arm is a trade the gate refuses

**13 Dec 2026 · fixer slot 00:08 IST · STAGE A · engine in tree `a8562a56bb5e7cb3` (unchanged at the
end of this run)**

Read live at the start of this run, never from memory:

```
gverify.py --report   244 verified | 13 pass every check | 215 fail at least one | 16 refused (page count)
                      on the engine in the tree (a8562a56bb5e7cb3): google 244 of 244, libreoffice 244 of 244
gverify.py --matrix   LibreOffice : 66 of 228 pass every check offered
                      Google Docs : 13 of 228 pass every check offered
pending.py            PENDING (237), of which 55 closeable by a patch
```

**Google refuses 16, LibreOffice refuses 7, so STAGE A is the only work and `[page-count]` is the
only kind of row.** The 16 Google refusals and the 7 LibreOffice refusals overlap on 3 documents, so
they are 20 distinct documents:

```
Google (16)  041122-Account_Opening_Form  Account_Opening_Form_Fillable_filled
             Prakashan_Print_Fidelity_Handbook  newsletter-3col-header-footer
             newspaper-2col-fullwidth-headline  bus-timetable-station-left-times-right
             300_prescription_rx  330_cad_drawing_sheet  363_warranty_card  401_trifold_brochure
             59_landscape_mixed_portrait  eq-matrix-05  itr-computation-with-slab-table
             price-list-2col-dense-right-aligned  price-list-right-aligned-amounts
             script-devanagari-heavy-08
LibreOffice (7)
             041122-Account_Opening_Form  Account_Opening_Form_Fillable_filled
             78_mixed_english_devanagari_line  legal-indian-court-03
             newsletter-3col-header-footer  newspaper-2col-fullwidth-headline  script-tamil-01
```

Two arms were built, measured on the full corpus where it was possible, and **both were reverted**.
Neither is a success, and this file says exactly why so the next run does not pay for them again.

---

## Attempt 1 — the body-gap arm the brief names. IT CANNOT FIRE ON ITS OWN TARGET.

`FIXER-BRIEF.md` (13 Dec block) names the next attempt precisely: at `DocxWriter.java:2471`,
`judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen)` omits `cellUnpaidTw`, so on
`eq-matrix-05` it reads 3829 twips of slack on a page that is 75 twips over, wants
`GOOGLE_UNDERCOUNT_TW (1531) - 3829 = -2298`, and never fires. Include the term, let the slack go
negative, and let `shaveLastBodyGap` pay the overrun out of one gap.

**Built exactly that**, as an additive `else if` branch so that no page which fires today could move.
Measured with `-Dp2w.debugFlow=1` on `eq-matrix-05`:

```
CELLGAP  grow=3904 paid=0 written=8447 extra=4560 budget=16836
AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
AUTOPAGE ABANDONED - the rewrite paid nothing
```

With `cellUnpaidTw` in the sum the branch is reached: `judgedSlackTw` 3829, `cellUnpaidTw` 3904,
`overTw` 75, `wantCellTw` 1606. **`shaveLastBodyGap` then returned 0, and it is right to.**

The page's last two `w:before` are `0` and `0` (offsets 116860 and 117919 of `word/document.xml`), and
`shaveLastBodyGap` reads the SECOND-TO-LAST gap and refuses when `val < wantTw`. There is no gap on
this page that can hold 1606 twips.

Nor can the table pay it. Census of the same page: 204 `w:before` values, of which **54 are inside a
table and all 54 are the first paragraph in their cell** — 5063 twips in total and **0 twips
payable**, because `shaveTableGaps` skips a gap that is first in its cell on the 12 Dec measurement
that the renderer collapses it (`payslip-label-left-amount-right`, 3153 twips shaved and 0 pt
returned). That is also why `CELLGAP` printed `paid=0` on this page.

**So the named arm is inert on the one document it was named for, and the reason is structural, not a
threshold.** `eq-matrix-05` is a page whose height IS a table whose every gap is a cell's first
paragraph; the only remaining lever is the row height, and `w:trHeight hRule="exact"` is dead for
LibreOffice (12 Dec, a hard clip) while `atLeast` cannot go below its content.

What would have to change for this document: the 3904 twips of pinned cell growth would have to be
given back out of the rows themselves, or the table's rows re-laid — neither of which any measured arm
in this tree can do. **Do not re-attempt the body-gap arm on this document.**

## Attempt 2 — the floored-line-box unit arm. A REAL WIN ON PAGES, AND A TRADE THE GATE REFUSES.

The 11 Dec relay measured this and reverted it for blast radius, naming the reason in its own words:
"the LibreOffice leg of the full corpus was not re-measured … An engine change with a 99-document
radius that only three documents were measured on is not landable." **That leg is now measured, on
the full corpus, and the arm still does not land — for a different reason.**

The construct: `spacing()`'s floor branch writes `w:line = beforeTw + lineTw` (twips) under
`w:lineRule="auto"`, where `w:line` is 240ths of a line. A continuation fragment on the same baseline
gets 13, i.e. 13/240 of a line = 0.65 pt, which no reader lays. Written as `exact`, the twips value is
honoured. Scoped here to an advance under one line (`lineOut < 240`), which is the population the
defect is about; at 240 and above the two units are numerically the same thing.

**Blast radius, measured, not estimated.** Corpus converted on a HEAD build and on the arm in the same
sandbox and `word/document.xml` compared per document:

```
document.xml changed : 68 of 244
document.xml same    : 176 of 244
```

(The `.docx` byte hash is useless for this — the zip carries a timestamp on every entry, so all 244
differ byte-wise on every build. Diff `word/document.xml`.)

**LibreOffice leg, full corpus, 244 of 244 re-measured on the arm (`5fb7e7cb026149f6`):**

```
LO page-count refusals :  7 -> 4      (0 new, 3 fixed)
   78_mixed_english_devanagari_line   2 -> 1
   legal-indian-court-03              3 -> 2
   script-tamil-01                    2 -> 1
checks gained          : 23 documents
   legal-indian-court-03 34 -> 42   checkbox-mixed-07 38 -> 42   script-tamil-01 36 -> 39
   78_mixed 34 -> 38   342_packing_list 45 -> 47   01_stamp_rotated 39 -> 41   (+17 more)
checks lost            :  7 documents, by one or two
   343_air_waybill 40->39   350_question_paper 41->40   46_chart_coloured_labels 41->40
   bank-statement-horizontal-rules-only 41->40   bus-timetable 41->40    eq-display-02 32->31
   eq-fraction-03 32->30
new 04_chars_missing   : 0    (the clipping this arm was feared to cause does not happen)
```

Text diff of the three documents that close, source vs render, misses only spaces and newlines — no
glyph is lost.

**And the pixel leg refuses it.** Corpus scored 243 of 243 on the arm, `rank.py` published:

```
rank.py: STATE.json engine cb833d054+0da19575ed, verdict
         'REGRESSION: 2 document(s) worse than baseline'
         46_chart_coloured_labels_body_text        7.30 -> 46.54   (max_pt 4.80 -> 11.52)
         30_mixed_font_sizes_one_baseline_txtpos   7.13 -> 20.75   (max_pt 4.80 ->  7.68)
rank.py: do not commit - the table got worse and the gate will refuse it.

regress.py --stamp: REFUSED - the table this stamp would certify moves the debt ratchet
```

Both are `displacement` documents on the LibreOffice renderer, and the render says why: on
`30_mixed_font_sizes_one_baseline_txtpos` the arm does not tighten the line, it **grows** it. Line
boxes on page 1, `soffice` render, HEAD then arm:

```
HEAD  (109.8, 129.8)  then (127.0, 136.0)
ARM   (109.8, 132.4)  then (139.7, 150.7)      the block below moves +12.7 pt
```

So the construct is not uniformly "tighter" in LibreOffice: on a page whose floored paragraph is a
same-baseline fragment of a mixed-size line it lays taller than the `auto` box it replaced, and every
line below it moves. Three LO page counts for 2 documents displaced by 12-14 points is a trade, and
nobody authorised it.

**Verdict: reverted. Nothing landed. Google refusals 16 -> 16, LibreOffice 7 -> 7.**

## What the next run should do with this

1. **The floor-unit arm is worth 3 LibreOffice refusals and costs 2 severe pixel regressions.** It is
   not a dead end, it is an unscoped one. The narrowing to try is by paragraph SHAPE, not by
   document: the two that regress carry the floor on a same-baseline fragment of a mixed-size line
   (`30_mixed_font_sizes_one_baseline_txtpos` is that in its name), and the three that win carry it
   on a continuation line whose own size is the line's size. A scope on "the paragraph's tallest run
   is the size the floor was computed from" would keep the three and drop the two, and it is a
   general rule rather than a document list.
2. **Do not spend another run on `eq-matrix-05` with a gap arm.** Its gaps are 0 and its table gaps
   are all first-in-cell. The row height is the only lever left on it and the trHeight arms are
   already measured dead for LibreOffice.
3. **The two `Account_Opening_Form` documents are the largest single block left on BOTH renderers**
   (Google 12 pages for 9, LibreOffice 10 for 9, and the 041122 export emits two EMPTY sheets). They
   are one mechanism, not four defects, and nothing in `FINDINGS/` has measured their font-size carry.
4. **The census method is now cheap and should be reused.** `word/document.xml` diff between a HEAD
   build and an arm, in the same sandbox, gives the true blast radius in about four minutes of compute
   — the `.docx` sha is not that number, because the zip stamps every entry.

## What is NOT claimed

No document became clean. No engine change is in the tree. Google refused **16 -> 16** and
LibreOffice **7 -> 7**. The only thing this run produced is two measured dead ends and the full-corpus
LibreOffice numbers for an arm that had been carried for three days on a page-count-only measurement.

---

## CORRECTION, same run, from the second agent on this slot

Point 3 above said the two `Account_Opening_Form` documents are "one mechanism, not four defects, and
nothing in `FINDINGS/` has measured their font-size carry". **Both halves of that are wrong**, and the
second agent on this slot measured why:

* the font-size carry IS now measured, and it is a real defect — 1,211 of 4,069 runs carry
  `w:sz w:val="2"` (1 pt) for 46,887 of 57,037 characters, so the body of pages 1–6 and 9–10 is
  drawn at 1 pt and is invisible. It comes from `PdfToWord.processTextPosition` holding
  `g.sizePt = 6.0` and `g.size = 1.0`, with the run built from `g.size`;
* but it is **not** the cause of the surplus page, and it pushes the other way: at 1 pt the file is
  10 LibreOffice pages, at 6 pt it is 12, at the style sizes 19. Fixing the carry therefore makes the
  page-count refusal **worse**, not better;
* the one surplus LibreOffice page is a single table — 24 rows, 6,281 characters — whose rows carry
  `w:ind w:left="9452"` (472.6 pt) and `"4610"` (230.5 pt) inside a 531.8 pt cell, so two rows render
  280 pt and 373 pt against 84 pt and 231 pt declared.

So the two documents are **two** mechanisms pushing in opposite directions, not one. The general rule
the agent proposes — a run's `w:sz` is the larger of the point size the page draws and the `Tf`
operand — fires on exactly 2 of 244 documents and closes no refusal, so it is a lead, not a fix, and
it was not built this run. Full measurement in
`FINDINGS/THE-1PT-BODY-IS-A-SIZE-CARRY-AND-THE-SURPLUS-PAGE-IS-AN-INDENT-13DEC-fixer.md`.
