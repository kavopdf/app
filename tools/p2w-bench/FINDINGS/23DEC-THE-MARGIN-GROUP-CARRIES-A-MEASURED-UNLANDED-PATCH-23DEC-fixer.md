# 23 DEC — THE `margin` GROUP CARRIES A MEASURED, UNLANDED PATCH. READ THIS BEFORE SPENDING ITS 6 ATTEMPTS.

Written by the fixer run of 23 Dec 12:17. **I did not measure this patch.** Everything below is read
out of files that are in the tree, and each claim carries the file it came from. The point of the
file is that the next run should not re-derive it.

## The claim

`defect-group:margin` (17 items, 1 patch) is one of the 14 frozen rows still undecided in
`GATE-SNAPSHOT.json`. Its candidate patch is already written, already measured on both renderers,
and **not landed**.

    patch   tools/p2w-bench/patches/47-margins-cell-border-inset.patch   (4,051 bytes)
    file    app/src/main/java/com/kavopdf/app/engine/DocxWriter.java, method table()

## The mechanism, one line

`insetTw()` measures a cell's text x from the cell's **page edge**, and the writer then draws the
cell's own `w:left` / `w:insideV` rule on that same edge — so a renderer that insets content inside
its border pays that border width **twice**. Every cell of every ruled table lands
`w:sz × 2.5` twips too far right.

Source: `FINDINGS/47_margins-CELL-BORDER-PAID-TWICE-034500-f1x.md`.

## The evidence that is on file

From the same finding, and causal on the emitted XML alone rather than on a score:

* `404_sudoku_grid` — nine 44 pt columns, `sz=16` = 2 pt — had **all 30** unregistered runs at
  +2.1 pt. Setting only `w:left` / `w:insideV` to `nil` moved **all 30** to within 0.1 pt.
* LibreOffice, 9 documents: **2 improved, 0 worse** — `404_sudoku_grid` 46/47 → 47/47,
  `76_devanagari_table` 45/47 → 46/47.
* Google: `404_sudoku_grid` **43/47 → 44/47**, with `47_margins` flipping to PASS and **no check
  newly failing**.

## The contradiction that has to be settled first, and how

`FINDINGS/0K3CZA5V1E9A5AT051CEY213Z3-47_mB-02-MARGINS-ROOT-CAUSE-29NOV.md` §5 records
"2 docs better on 9, **24 worse on 210** → reverted (`ATTEMPTS.json` 21 Nov 19:44)".

**That citation does not resolve.** There is no 21 Nov 19:44 entry under that key or any other key in
`ATTEMPTS.json`, and there is no "24 worse" record anywhere in it. So the corpus-scale refutation is
a prose claim with a dangling reference — it is not a measurement on file, and it must not be quoted
as one.

The ledger's own state for the patch is `47-margins-cell-border-inset`: `attempts: 1`,
`history: []`, `state: "open"` — an attempt with no recorded outcome.

## What the next run should do, in order

1. Apply `patches/47-margins-cell-border-inset.patch` and **build**.
2. Convert the corpus and measure **both** renderers on the **full 244**, not the 9. The 29 Nov
   claim is a 210-document corpus claim; only a 210+ run can confirm or kill it.
3. `regress.py --check` must pass, and no document may become refused that was not refused before.
4. If it lands, record it on `defect-group:margin` with the measured numbers. If it does not, record
   the attempt with the document that moved wrong — that is what turns the 29 Nov prose into evidence
   and closes the group's most-repeated angle.

## Two traps in the same group, already checked

* `FINDINGS/Mechanism synthesis-22DEC-TOP5-LEVERS-AND-TWO-CITED-FINDINGS-THAT-DO-NOT-EXIST.md` ranks
  `47_margins` #1 on the same evidence but says its patch **"is not in the tree"** — it is, at the
  path above. It also says "no finding measures `47_margins` after 21 Nov", having missed the 29 Nov
  root-cause file.
* Dangling references are a pattern in this group. `FINDINGS/10DEC-THE-REFUSAL-IS-THE-FOOTER-PARAGRAPH-AND-A-REAL-FOOTER-CLOSES-IT-agent.md`
  cites `PATCHES/10DEC-FOOTER-AS-A-REAL-FOOTER-PART.patch`, which **does not exist** in the tree.
  Check that a cited path exists before spending an attempt on it.

## Also settled this run, so nobody re-derives it

* `defect-group:audit` — 5 files, 0 patches, no construct. The only group the script itself calls
  `closed`. Evidence: `FINDINGS/DEAD-GATES-AUDIT-20-MORE-BEYOND-THE-KNOWN-SIX-14DEC-explore.md`,
  `FINDINGS/AUDIT-pdf-to-word-deep-23nov-agent.md`.
* `defect-group:colour` — every arm refuted: `FINDINGS/08DEC-FILL-BOUND-48TW-REFUTED-35-BETTER-5-WORSE-fixer.md`,
  `FINDINGS/08DEC-FILL-RETIRED-23-BETTER-6-WORSE-REFUSED-ON-ITR-fixer.md`,
  `FINDINGS/EXTRA-PAGE-IS-A-WHITE-FILL-QUARTER-POINT-TALLER-08DEC-agent.md`.
* `defect-group:header-footer` — refuted by surgery on a copy of the `.docx`:
  `FINDINGS/IS-THE-SPILLED-LINE-A-FLOW-FOOTER-15DEC-agent.md` (the line moves, the page does not), and
  at corpus scale by `FINDINGS/22DEC-FOOTERGAP-PAYS-A-GROWTH-THAT-IS-NOT-THERE-AND-THE-FOOT-IS-184PT-HIGH-22DEC-fixer.md`
  (21 documents measured in Google, 0 gained, 2 lost a check, reverted).
* `defect-group:font` — the ligature route is refuted from both ends:
  `FINDINGS/ligature-identity-UNRECOVERABLE-2350.md`,
  `FINDINGS/05-CHARS-EXTRA-FFFD-NO-GLYPH-NAME-28NOV-fixer.md`,
  `FINDINGS/t01_word_accuracy-FFFD-PATCH-REJECTED-133200-b3e7.md`.
* `defect-group:stamp` — its one `git apply` file already landed (commit `be22dc68d`); the remaining
  arms are refuted by `FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
  and `FINDINGS/STAMP-SECOND-PAGE-IS-BODY-HEIGHT-TWO-LEVERS-REFUTED-08DEC-agent.md`.
* `defect-group:image` — the arm that worked landed as `7b38fcc0f`; the two candidates are dead
  (`FINDINGS/09DEC-THE-EXTRA-SHEET-IS-ONE-DRAWING-AND-THE-BUDGET-IGNORES-THE-TOP-MARGIN-fixer.md`,
  `FINDINGS/00_page_count-350-INLINE-PICTURE-CARRIES-THE-LINE-1120-agent.md`).
* `defect-group-big:chars-missing` — the text-box route is dead in Google:
  `FINDINGS/04_chars-missing-GOOGLE-RASTERISES-THE-BOX-CHECK-FIX-IS-NOT-THE-FIX-26NOV-relay.md`,
  `FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md`.
* `defect-group-big:text-position` — every `18_displacement` arm on file is refuted or landed; the one
  live item (the per-face typo line box) has **no arm and no patch**.
* `defect-group-big:column` — two files contradict each other: `FINDINGS/00_page_count-MERGE-LANDED-1120-fixer.md`
  reports the patch landed with a full corpus pass, `FINDINGS/00_page_count-COLUMN-PAGE-MERGE-1615-agent.md`
  says "not landed". The landed file carries the measurement. **Settle this before spending an
  attempt** — one of the two is stale.

## Why this file exists

The 14 undecided frozen rows are all defect-groups, and 8 of them have no landable mechanism left —
their files refute every arm. Without a file like this, each run re-reads the same 1,199 finding files
to discover that, and the queue never moves. `margin` is the one group in the set with a written,
measured, unlanded patch. It should be the next attempt.

---

## 23 Dec, later the same day — THE PATCH WAS BUILT AND MEASURED IN GOOGLE ON ALL 82 DOCUMENTS IT MOVED. IT IS REFUTED. DO NOT APPLY IT AGAIN.

`git apply` no longer takes the patch (the engine moved from line 6363 to 10507), so it was re-derived
at the current `w:ind` emission sites exactly as this file specifies: `leftBorderTw = (col 0 ?
sideSz[1] : sideSz[5]) * 5/2`, subtracted at the emission and NOT from `insetTw` itself. Built
(`javac`, engine `3d2970f25816719f`), corpus reconverted, **82 of 244 `word/document.xml` moved**.

Measured in Google through `gcheck.py` (release `margin47-23dec`, 80 of the 82 scored):

    Google clean         27 -> 27        (0 gained, 0 lost)
    LibreOffice clean    70 -> 71        (1 gained)
    Google page-count refusals   0 -> 2

The two new refusals are the pair this group's own documents are about:

    041122-Account_Opening_Form              9-sheet source, 11 pages drawn
    Account_Opening_Form_Fillable_filled     9-sheet source, 11 pages drawn

A change that adds a Google page-count refusal is not a fix (OWNERSHIP 4.1 — Google is primary), and
`regress.py --check` refuses a document that became refused when it was not. Reverted; corpus
reconverted at HEAD `64b0ff96fafdab9b`; all 82 re-measured at HEAD (release `margin47-head`); the
store is back to **google 243 of 243 current, 0 refused; libreoffice 244 of 244, 0 refused**; and
`regress.py --check` PASS. Recorded as attempt 1/6 on `defect-group:margin` in `ATTEMPTS.json` with
the full numbers.

**What this settles and what it does not.** It settles the 29 Nov prose claim — there was no ledger
entry for "24 worse on 210", and this is a real corpus measurement instead: the cell-border
subtraction is not the lever, and it costs both Account Opening Forms a page. It does NOT explain
*why* a reduction of 1–2.5 pt per cell adds two sheets, and that is the open question the next run
inherits: the files' only measured direction for an in-cell `w:ind` reduction is the opposite one
(`THE-WRAP-CLAMP-IS-LOAD-BEARING-AND-THE-037-IS-ITS-PRICE-22DEC-relay.md` — less reduction, taller
row, page lost). Row 33 of the table at `w:body` child 407 is 111.0 pt against 109 pt of room, so a
2 pt change is the right order of magnitude; the sign is what is unexplained.
