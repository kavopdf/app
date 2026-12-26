# 26 DEC — `defect-group-big:encoding` attempt 4/10: the .txt writer drops a re-told table row, t12 goes 89 → 0, and the .txt gate refuses the t08 population 268 → 263 — REVERTED

**Run:** fixer, 26 Dec 16:53 UTC slot · **Row:** `defect-group-big:encoding` (3 → 4 attempts) ·
**Outcome: REVERTED** · Stage B (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot 7 open).

## The arm (a different writer from attempt 3)

Attempt 3 (26 Dec 12:0x) removed the duplicated RECORD OF ISSUE rows in **PdfToWord.dropRetellings** —
the shared model — which moved the .docx and lost Google `13_text_colours` on Prakashan.
This attempt leaves the model and the .docx alone and drops the re-told **rows in TxtWriter.java only**
(a TxtWriter change cannot move a .docx byte; scope.py: `scope: txt`).

Change, `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` (40 lines):

* per page, `priorBoxes` / `priorSets` — the box and the trimmed cell lines of every earlier table;
* in `appendTable()`, a row is **skipped** when some earlier table on the page whose box
  **overlaps** this table's box (`top/bottom/left/right`) already wrote every non-empty line of the row;
* a row with any new line is kept (the "Seal. Circular …" caption row), an empty row is kept.

**The geometry gate is load-bearing, measured.** A first, text-only form of the same drop (any earlier
table on the page, no box test) was built and scored: it lost three documents a check —
`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` (−t01, the `D D M M Y Y Y Y`
date box the form draws in several places on one page) and `80_gstin_pan_cin_ifsc_table`
(−t01, −t07, the `CIN —` row repeated). With the overlap gate those three documents' .txt are
**byte-identical to HEAD** (diffed against a HEAD conversion).

## Measured (gated arm)

* Engine built 7 s, corpus 244/244 re-converted (slices, `corpus-slice.py --force -j 2`).
* `restamp_txt.py --run`: **244 scored | 1 newly clean (check), 0 newly failing, 243 unchanged**
  — `Prakashan_Print_Fidelity_Handbook` no longer fails `t12_word_invention` (89 surplus chars → 0).
  t01_word_accuracy 98.6 still fails (14 missing characters, a different fault).
  `.txt` clean **241 → 241** (Prakashan still fails t01).
* `regress.py --check`: **PASS** — "scope of the change: txt … txt: no document worse than baseline …
  debt ratchet: no document joined or deepened the debt … google-safe: PASS".
* `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --baseline-from-txt /scratch/work/p2w/out`:
  **GATE: FAIL** — `Prakashan_Print_Fidelity_Handbook` t08_line_order **population 268 → 263**
  ("fewer partners can be judged"), plus INFO t02 population 699 → 706. Improved:
  `400_comic_page_speech_bubbles` rows 14 → 15.

**Why the population falls.** The 8 removed lines were a *second copy* of field labels the page draws
once. In HEAD's .txt the standalone copies ("DATE OF ISSUE", "TIME, IST", "CLASSIFICATION",
"REVIEW DUE", "11:42", "26 November 2027", "Confidential — specimen", "27 November 2026") gave
t08 five unique line partners; after the drop the labels survive only inside the kept grid lines
("DOCUMENT TITLE … DATE OF ISSUE"), so the line-level partner is gone. The gate's own rule —
a population that shrank is worse — is what refuses the arm, and OWNERSHIP 4d forbids landing a
change that makes a document worse on any check.

**Reverted**: `TxtWriter.java` back to HEAD, engine 658d89848a3cca19 rebuilt, corpus 244/244
re-converted at HEAD, `restamp_txt --run` → 244 scored, 244 unchanged; the tree carries no engine or
table change from this slot.

## What it proved for the next run

1. The .txt-side re-telling drop is real and safe for t12: with the **box-overlap gate** it is
   0 documents worse in `verify_txt` and PASS in `regress.py --check`.
2. The txt gate refuses it on t08 **population** (268 → 263), not on a check verdict (t08 stays
   pass 263/263). Any future form must keep those source lines as **standalone lines** — i.e. drop
   the duplicate **cell** (the grid row's right cell) and keep the retold table's standalone lines,
   or drop the grid rows that duplicate the table's rows — rather than dropping the whole retold row.
   That variant was not built this run.
3. Text-only dedupe across a page is refuted: 3 documents lose checks. The geometry is the gate.

## State left in the tree

`TxtWriter.java` at HEAD; engine 658d89848a3cca19; corpus 244/244 at HEAD; `restamp_txt` 244
unchanged; `regress.py --check` PASS; `snapshot.py` 68 frozen / 7 still open
(column, encoding, field, font, table, image, stamp); `.txt` clean 241 of 244
(Prakashan t01+t12, eq-inline-01 t01, legal-pleading-us-02 t08).
