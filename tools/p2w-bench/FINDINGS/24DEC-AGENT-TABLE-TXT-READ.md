# Two frozen Stage-B rows read: `defect-group-big:table` and `defect-group:txt-structure`

**Read-only. No engine file edited, nothing committed, nothing pushed.**
Repo `kavopdf/app`, shallow clone at `95e568bdc72012bc080edda340f3808518df6a75`
("watchdog: 25 Dec report — clean 29/244, live fixer run, last three records produced nothing"),
committed 2026-12-24 18:41 UTC. **This clone predates this run's own `defect-group-big:gate`
attempt 3** — `ATTEMPTS.json` in the tree shows `defect-group-big:gate` at `"attempts": 2`; the
attempt-3 result quoted below is taken from the task brief, not from a file I read.

The corpus PDFs / converted `.txt` are not in the repository and not in `/scratch/input`
(empty), so **no count in this report was re-measured**; every number is quoted from a committed
file and named as such.

## What I read

| file | what it gave |
|---|---|
| `tools/p2w-bench/ATTEMPTS.json` | full history for both rows (all 3 attempts each) |
| `tools/p2w-bench/GATE-SNAPSHOT.json` | the 68 frozen ids, both rows present |
| `tools/p2w-bench/skip.py:62,81` | `'defect-group-big': 10`, `'defect-group': 6` — the 3-of-10 and 3-of-6 limits |
| `tools/p2w-bench/findings-group.py --key table` | `table - 260 items, 25 patches, landable=True, closed=False` |
| `tools/p2w-bench/findings-group.py --key txt-structure` | `txt-structure - 2 items, 1 patches, landable=True, closed=False` |
| `tools/p2w-bench/txt/RANKING-TXT.csv`, `STATE-TXT.json`, `txt/DEFECT-CLASSES-TXT.md`, `txt/HISTORY-TXT.jsonl` | the committed `.txt` score |
| `tools/p2w-bench/STRUCTURE-LAST.json`, `txt-structure.py`, `verify_txt.py:251-256` | the structure checks and the scored universe |
| `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, `TxtWriter.java` | the exact code sites |

---

# Row 1 — `defect-group-big:table` (3 of 10 attempts used)

`ATTEMPTS.json` → `"attempts": 3`, `"state": "open"`, `"last_attempt": "2026-12-19T21:50Z"`.
All three history entries are dated **2026-12-20** (03:11, 03:14, 03:20 IST) and all three carry
`"outcome": "reverted"`. The `reason` fields are truncated in the JSON; the full write-up is

    tools/p2w-bench/FINDINGS/GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW-AND-IGNORES-EVERY-ROW-HEIGHT-KNOB-20DEC-fixer.md

## What was tried

Three recorded attempts, which together are **nine byte arms on one live Google render of
`table-with-no-header-row`** (control reproduced the committed verdict to the digit: `GOOGLE 46/47
fail: 18_displacement med_dy 11.1 worst_dy 371.7 n_out 196`), plus three shapes priced in the same
run:

| arm | Google row pitch | verdict in the finding |
|---|---|---|
| HEAD | 19.15 / 18.90 (source **18.40**) | the state being fixed |
| `<w:tcMar>` 0 on all 208 cells | 19.15 / 18.90 | refuted — Google ignores cell margins |
| `w:trHeight val=368 hRule="exact"` | 19.90 / 18.90 | refuted, worse — exact row height not implemented |
| `w:before="0"` in 208 cell paragraphs | 18.75 / 19.50 | content stops binding |
| `w:line="1"` in 208 cell paragraphs | 18.75 / 19.50 | identical to the arm above |
| `w:trHeight val=353 atLeast` | 19.15 / 18.15 | refuted — content binds |
| `w:tblBorders sz=2` / `sz=8` | 19.15 / 18.90 | identical to each other and to HEAD's sz=4 |
| `w:tblBorders` all `nil` | **18.40 / 18.15** | the source pitch exactly |
| `nil` + `w:pBdr bottom` on 208 cells (9th arm) | **18.40 / 18.15** | charge gone, but 148 segments / 7 598 pt against the source's 29 / 14 797 pt |

## What it proved

1. **Google charges a flat 0.75 pt per RULED table row and honours no row-height knob the engine
   has** — not `tcMar`, not `hRule="exact"`, not `hRule="atLeast"`, not the rule's width
   (`sz=2/4/8` all lay 19.15). The charge is for the rule's presence.
2. **The charge is `w:tblBorders` membership; `w:pBdr` is free.** A paragraph border carries the
   same rule at 18.40 pt with no 0.75 pt added.
3. **Removing it does not clear the check.** `nil` borders: `med_dy 11.1 → 3.9`, but `n_out
   196 → 210`; `mobile-bill` gains `59_shape_anchor`; `bus-timetable-station-left-times-right`
   does not move at all (10.1 / 536.8 / 174 before and after). Nothing landed.
4. **The pre-table spacer paragraph is the other half.** The engine writes
   `<w:spacing w:before="172" w:after="0" w:line="75" w:lineRule="exact"/>` with `w:sz w:val="2"`;
   LibreOffice lays `172 + 75` tw = 12.35 pt, Google lays the paragraph mark's own box. Trimming
   `w:before` 172 → 31 tw on HEAD measured `gap 30.42 → 23.37 pt` (source 22.60) and
   `med_dy 11.1 → 5.3, worst_dy 371.7 → 193.9, n_out 196 → 164` — the first arm in the run that
   moved the document's geometry without breaking anything.
5. **The 9th arm's geometry objection was later superseded.** 20 Dec recorded 148 mis-shaped
   segments; the 22 Dec refinement (below) drew 26 separators at 104.5 / 123.5 / 141.5 against the
   source's 104.92 / 123.32 / 141.72.

## Work done since, recorded under other rows (same mechanism, different row)

- **22 Dec** — `FINDINGS/22DEC-THE-075PT-CHARGE-IS-INSIDEH-AND-THE-TABLE-TOP-IS-A-SEPARATE-591PT-22DEC-fixer.md`:
  the charge is `insideH` and **any** relaxation of the six-sided grid removes it. `insideH → nil`
  with the row separators redrawn as `w:pBdr/w:bottom` on each cell's last paragraph (outer box
  kept as table borders) gives pitch 18.40 / 18.15 with 26 rules at the source's positions —
  "the first form of the border family that fixes the pitch without deleting a rule the page drew".
  Measured on `table-with-no-header-row`: `med_dy 4.6, worst_dy 205.6, n_out 212` — **still fails**.
  Table top is a separate **+5.91 pt**; spacer `w:before` 172 → 55 gives `med_dy −1.2,
  n_out 4` against a budget of 11 — **the page passes on the out-run count**, and fails only on
  `worst/tol > TAIL_FACTOR 2.0` (`211.5 / 2.24 = 94`) at the **body-emitted footer**
  (source y 816.38, render y 604.94; `[n for n in z.namelist() if 'footer' in n]` → `[]`;
  151 of 244 packages carry no footer part, 70 of those have text in the bottom 8 % band).
  On a second table, `370_offer_letter`, the same arm gains `60_text_column_right_edge`
  (41/42 → 40/42). **Nothing landed.**
- **21 Dec** — `FINDINGS/21DEC-THE-PRE-TABLE-SPACERS-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-ONE-TWIP-CLEARS-ONE-DOCUMENT-BUT-TWO-LOSE-59-21DEC-fixer.md`:
  the v2 form (`w:line → 1`, `w:before` untouched) applied to the 313 spacer paragraphs on 138 of
  244 documents, measured through Drive on 144: **2 worse, 5 better, 137 same, 1 newly clean,
  0 page-count changes**. Worse: `newsletter-3col-header-footer` 40 → 39 and `314_tender_rfp_boq`
  44 → 43, both gaining `59_shape_anchor`. Better: `73_marksheet_subject_marks_grade` 41 → **42
  (CLEAN)**, `payslip-label-left-amount-right` 38 → 40, `salary-slip-corporate` 44 → 45,
  `gst-invoice-multipage-item-table` 43 → 44, `80_gstin_pan_cin_ifsc_table` 35 → 36.
  Reverted under OWNERSHIP 4d (2 worse). The finding names the narrowing gate in as many words:
  *"withhold the change where an anchored drawing sits on the same page as the table, and measure it.
  That is the next attempt, not this one."*
- **21 Dec** — `FINDINGS/21DEC-THE-SPACER-W-LINE-CHARGE-IS-2.4X-LO-NOT-A-FIFTH-…-21DEC-fixer.md`:
  three arms on `73_marksheet_subject_marks_grade` (HEAD 233/101 → +7.89; 100 % spend 333/1 →
  +4.08; line up 74/260 → +17.88; tolerance 3.15 pt, budget 4 of 64). The spacer's Google charge is
  **not proportional to `w:line`**: a fixed **~4.1 pt** plus ~0.088 pt/twip, 8.1× the slope the code
  comment assumes. Named next measurement: a spacer written `w:before=0 w:line=1` on a document
  whose table the page draws at the very top.
- **23 Dec** — `SPACER_SPEND_FRAC 0.70 → 1.00` is already refuted corpus-wide: 131 documents, 3
  better / 7 worse, net −4 Google checks, 0 newly clean
  (`FINDINGS/THE-SPACER-SPEND-100-ARM-IS-REFUTED-ON-GOOGLE-20DEC-fixer.md`,
  `SPACER-SPEND-100-PER-DOCUMENT-20DEC-fixer.csv`).
- **This run** (from the brief, not in the clone): `defect-group-big:gate` attempt 3 — the
  `w:line=13 lineRule="exact"` hairline on a flow paragraph is charged by Google as a **1.149 em
  box**; with `line=240 auto` + top margin 5004 tw the document scored **42/42 in Google**.

## Is there an untried, landable lever left? — YES, one, and it is named in a committed finding

**The v2 spacer arm gated on "no anchored drawing on the same page as the table".** It is untried
(the 21 Dec finding says so explicitly), it is landable in shape (a pure `.docx` transform on the
emitted spacer paragraph, no engine arithmetic change — the finding measured it on 144 documents
through the real Drive loop, `0 page-count changes`), and on the record it is worth **+1 Google
clean document** (`73_marksheet_subject_marks_grade` 41 → 42) with the two `59_shape_anchor`
losses withheld.

**Exact site to change:**

    app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
      - the pre-table spacer emitter, lines 9317-9334 (the `sb.append("<w:p>…")` block that writes
        `w:line` as `Math.max(spacerHairTw, spacerTw - spendTw)`), with `SPACER_SPEND_FRAC` at
        line 160 and `int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw)` at line 9308.
        v2 is `w:line` written as 1 with `w:before` left as it is (i.e. do NOT move the share into
        `w:before` — that is v3, which the finding measured worse than HEAD on two of three docs).
      - the gate: skip the rewrite on a page that carries an anchored drawing beside the table
        (same page as the table). No such guard exists in the spacer emitter today.

**The one measurement that decides it:** the 21 Dec arm's own corpus run with the anchor gate on —
one Google pass over the 138 changed documents: **does `73_marksheet_subject_marks_grade` stay
42/42 while `newsletter-3col-header-footer` (40) and `314_tender_rfp_boq` (44) keep every check
they had, with 0 page-count changes?** If yes it lands at +1 clean and −0 checks; if either still
gains `59_shape_anchor`, the gate is wrong and the arm stays reverted.

**Two lesser, also-untried candidates (weaker, both cost something):**

- The three-term build the 22 Dec finding asks for — `insideH → w:pBdr` + spacer `w:before`
  correction + a footer term — measured together on the **ruled-table subset**. It is untried as a
  combination (it has only ever been measured as two halves on one document) but it already carries
  a known cost (`370_offer_letter` loses `60_text_column_right_edge`) and a corpus-wide page-count
  risk on 193+ `word/document.xml` files. Note that the footer term the 22 Dec finding calls
  "not fixed" is **not** an absent mechanism: `DocxWriter.footPart()` (line 3597, called at 3552,
  on by default, disabled only by `-Dp2w.nofootpart`) already emits `word/footer1.xml`, and the open
  question is **which of its guards declines** on the ruled-table documents (`before < 0.04 ×
  pageHeightTw` at 3620; `xmlBottomTw > flowBottomTw - footLineTw`; `footBottomTw < 0.90 ×
  pageHeightTw`). That is a measurement, not a new feature.
- The gate row's `line=240 auto` + margin result generalised to the sz=2 spacer paragraph. Untried
  at that site, but it overlaps the gate row and the ~4.1 pt fixed charge of 21 Dec is not explained
  by the 1.149 em law, so it would need its own render before it could be claimed.

---

# Row 2 — `defect-group:txt-structure` (3 of 6 attempts used)

`ATTEMPTS.json` → `"attempts": 3`, `"state": "open"`, `"last_attempt": "2026-12-24T14:06Z"`.

## What was tried, and what it proved

| # | date | arm | result |
|---|---|---|---|
| 1 | 23 Dec | modal-edge fraction 0.8 → 0.5 when the right side is prose | cleared `t16_columns` on 2 documents but the `.txt` gate refused it: row integrity 12/21 → 8/21, 28/31 → 26/31, 29/35 → 27/35. Reverted |
| 2 | 24 Dec 19:23 | furniture + straddle rule, edge guard counting `colParas` | t16 cleared with rows intact, but the full-corpus `.txt` gate FAILED: **9 documents regressed on `t08_line_order`** (27_two_column… 33 → 28, 66_two_col_footnotes_bottom 31 → 26, 67_two_col_with_sidebar 47 → 39, …). Refuted as written — it was the `colParas` relaxation, not the furniture rule. Reverted |
| 3 | 24 Dec 19:36 | the **same** relaxation gated on alternation ≥ 8, straddle/furniture scoped to that branch, original `bestCount >= 0.8*rightParas` untouched | **LANDED.** `regress-txt-gate.sh --jobs 4` → `GATE: PASS`, 244 compared, 1 improved (`400_comic_page_speech_bubbles` rows 14 → 15); `txt-structure.py --corpus` **28 → 26**; `315_gazette_notification` t16 FAIL (alternation 17) → PASS (2); `magazine-2col-pullquote-spanning` FAIL (11) → PASS (3); rows intact 12/21 and 29/35 = baseline; `.txt` clean 240 of 244 unchanged; `regress.py --check` PASS |

**Two record defects I found and did not paper over:**

1. `ATTEMPTS.json` records attempt 3 as `"outcome": "reverted"` and the row as `"state": "open"`,
   while its own finding is titled `24DEC-TXT-STRUCTURE-ATTEMPT-3-ALTERNATION-GATED-RELAXATION-LANDS-24DEC-fixer.md`
   and says `LANDED`. **The code is in the tree** — `TxtWriter.java` carries `straddlesGutter`
   (1075), `hasFurniture` (1080) and `admitted = colParas >= 3 && bestCount >= 0.8f * colParas &&
   bestAlt >= 8` (923). So the landing is real and the `outcome` field is stale.
2. Attempt 3's prose names **five** remaining t16 documents (`65_two_col_full_width_figure_caption`,
   `68_journal_wide_table_spanning`, `report-2col-table-spanning-both-columns`, `eq-mixed-06`,
   `Prakashan_Print_Fidelity_Handbook`) while `STRUCTURE-LAST.json` counts **4**. One of the five
   must now pass; the committed files do not say which.

## The current `.txt` state (committed)

`tools/p2w-bench/txt/RANKING-TXT.csv` — 244 rows, **240 clean, 4 failing**. `STATE-TXT.json`:
`"scored": 244, "clean": 240, "failing": 4, "pct": 98.4`, written `2026-12-24 23:41`;
`HISTORY-TXT.jsonl` last three lines all `clean 240 / failing 4`. `txt/DEFECT-CLASSES-TXT.md`:

| document | failed | failed_ids |
|---|---|---|
| `Prakashan_Print_Fidelity_Handbook` | 2 | `t01_word_accuracy`, `t12_word_invention` |
| `eq-inline-01` | 1 | `t01_word_accuracy` |
| `legal-pleading-us-02` | 1 | `t08_line_order` |
| `script-telugu-03` | 1 | `t12_word_invention` |

**None of those four fails a structure check**, and none of t15–t18 is in the scored universe:
`verify_txt.py:251-256` `CHECKS = ["t01_word_accuracy", "t02_position", "t03_symbols",
"t04_structure", "t06_encoding", "t07_symbol_counts", "t08_line_order", "t09_page_furniture",
"t10_page_completeness", "t11_page_breaks", "t12_word_invention", "t13_amount_columns"]`.
`txt-structure.py` says of itself: *"Four .txt checks that no existing check makes. Separate tool:
verify_txt.py is untouched."* So **no fix under this row can move the `.txt` clean count** —
attempt 3's own measurement says so (`240 of 244 → 240 of 244`).

The row's own instrument, `STRUCTURE-LAST.json` (committed in the 25 Dec watchdog commit):

    "fail": 26, "measured": 244,
    "per_check": {"t15_page_width": 21, "t16_columns": 4, "t17_token_split": 0, "t18_structure": 2}

21 + 4 + 0 + 2 = 27 check-failures across 26 documents (one document fails two).

### Documents still failing

- **t18_structure (2): `eq-matrix-05`, `eq-mixed-06`** — named in
  `FINDINGS/23DEC-THE-TXT-STORE-WAS-FIVE-DOCUMENTS-BEHIND-THE-ENGINE-23DEC-fixer.md:67`.
- **t16_columns (4, 5 named):** `65_two_col_full_width_figure_caption`,
  `68_journal_wide_table_spanning`, `report-2col-table-spanning-both-columns`, `eq-mixed-06`,
  `Prakashan_Print_Fidelity_Handbook` (see the 5-vs-4 note above).
- **t15_page_width (21): no committed per-document list exists.** The only committed list is the
  05 Dec scan `FINDINGS/TXT-STRUCTURE-CORPUS-SCAN.txt` (`213 measured, 33 fail`), which is stale
  and predates the landed change; it names 14 t15 documents (`041122-Account_Opening_Form`,
  `18_centred_heading_left_body_txtpos`, `29_dot_leaders_txtpos`, `312_affidavit_stamp_paper`,
  `322_mutual_fund_factsheet`, `323_credit_card_statement`, `324_loan_amortisation_schedule`,
  `340_bill_of_lading`, `343_air_waybill`, `344_customs_declaration`, `35_four_typefaces_one_page`,
  `360_restaurant_menu`, `364_event_ticket`, `371_experience_certificate`, `59_landscape_mixed_portrait`,
  `Account_Opening_Form_Fillable_filled`, `admission-form-labels-left-boxes-right`,
  `electricity-bill`, `journal-2col-with-footnotes`, `table-of-contents-dot-leaders`). **I could
  not name the current 21: the corpus is not in the repo or the sandbox, and `txt-structure.py
  --corpus` needs it.**

## Is there an untried, landable lever left? — YES for t16, NO for t15, t18 undiagnosed

### t16_columns — untried lever, three documents, one line of code

`FINDINGS/TXT-T16-SEVEN-COLUMN-DOCUMENTS-CENSUS-06DEC-agent.md` (a `-Dp2w.gdbg=1` census, not a
theory) gives the guard each t16 document stops at:

    report-2col-table-spanning-both-columns   the table guard   [TBL]
    68_journal_wide_table_spanning            the table guard   [TBL]
    Prakashan_Print_Fidelity_Handbook         the table guard   [TBL] x9
    65_two_col_full_width_figure_caption      the absolute floor [NUM] right=4 left=43
    eq-mixed-06                               after the gutter   [GUT] gutter=338.2 gap=12.3

**The table guard is still untouched at HEAD:**

    TxtWriter.java:788   if (b instanceof PdfToWord.Table) return natural;

Attempt 3's landed change operates only on pages the guard already admits (315, magazine — both
`[GUT]`), so the three `[TBL]` documents were never reachable by any of the three attempts. The
census names the shape: a `Table` block carries no y of its own, but `Table.CellPara.baseY` does,
and `Line.segment` already exists for this page shape — order the paragraph segments above and
below the table separately.

**Exact site to change:** `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`,
`pageOrderByColumn`, the early return at **line 788** (`if (b instanceof PdfToWord.Table) return
natural;`) — replace it with a segment-aware ordering that keeps the table in place and orders the
paragraphs above and below it.

**The one measurement that decides it:** `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --jobs 4`
over the 244 documents. It must print `GATE: PASS` (no document worse on rows, `t02`, `t13`, `t08`,
pushed cells — the exact failure that killed attempt 2) **and** `txt-structure.py --corpus` must
fall from 26 to 23–24 with `report-2col-table-spanning-both-columns` and
`68_journal_wide_table_spanning` moving from FAIL to PASS on t16. The `.txt` clean count will not
move (t16 is not scored); the gate is what says whether the change is landable at all.

### t15_page_width (21 documents) — untried on this row, and on the record NOT landable

No attempt under this row has touched t15. But the mechanism was measured on 06 Dec under a
different row, `FINDINGS/TXT-WORD-PLACEMENT-BOTH-BLOCKERS-FIXED-ZERO-CHECKS-MOVE-06DEC-fixer.md`:
the word-placement fix landed 244 of 244 non-space-identical and left `t15` at **22 → 22**, and
the finding concludes

> "`t15` is not measuring a displacement the writer can remove by placing words. It is measuring the
> mismatch between the page's own advance and the writer's cell … `t15` divides page width by the
> PDF's median WORD advance; the `.txt` is laid out at `0.6 x dominant size`. Those are two
> different rulers on the same document."

The two candidate levers it names are (a) set the writer's cell to `min(0.6 x dominant, page median
advance)` — which compresses the `.txt` and moves `t02_position` / `t13_amount_columns`, both of
which **are** scored and gated; and (b) give `t15` the writer's ruler — an instrument change to a
check that charges nothing. Neither is a landable gain: (a) trades a scored check for an unscored
one, (b) is the store grading itself. **Verdict: no landable t15 lever on the record.**

### t18_structure (2: `eq-matrix-05`, `eq-mixed-06`) — untried and undiagnosed

Never attempted under this row and no cause on record beyond the check's own definition ("a bracket
the page drew around content must not arrive empty"; `FINDINGS/TXT-STRUCTURE-44-DOCUMENTS-FOR-FIXER.md`
records that v1 looked for exploded subscripts and missed `eq-matrix` entirely). Two documents,
unscored check. **Not stated** anywhere I read: which writer path empties the bracket.

---

# The answer, in one line each

- **`defect-group-big:table`** — 3 of 10 used; the 9 arms proved Google charges 0.75 pt per ruled
  row for `w:tblBorders`/`insideH` membership and honours no row-height knob, and that the charge is
  only half the defect (the pre-table spacer owns the rest). **Yes, an untried landable mechanism
  remains:** the v2 spacer arm (`w:line → 1`, `w:before` untouched, `DocxWriter.java:9317-9334`)
  gated on "no anchored drawing on the same page as the table" — worth +1 Google clean
  (`73_marksheet_subject_marks_grade` 41 → 42) at the cost of the two `59_shape_anchor` losses the
  ungated arm paid. Decide it with one Google pass over the 138 changed documents.
- **`defect-group:txt-structure`** — 3 of 6 used; attempts 1–3 all attacked `t16_columns` and
  attempt 3 landed (28 → 26, gate PASS, `.txt` clean unchanged at 240/244). **Yes, one untried
  lever inside the row's own family:** lift the table guard at `TxtWriter.java:788` for the three
  `[TBL]` two-column documents; decide it with `regress-txt-gate.sh` over 244 documents.
  **No landable lever for `t15_page_width`** (21 documents — a ruler disagreement, measured
  22 → 22 on 06 Dec); `t18_structure` (2 documents) is untried and undiagnosed.

## Open questions

- Which four (or five) documents currently fail `t16_columns` — the committed files disagree
  (attempt 3's prose names 5, `STRUCTURE-LAST.json` counts 4) and I could not re-measure without
  the corpus.
- The 21 documents currently failing `t15_page_width` are not listed in any committed file after
  the 05 Dec scan.
- Whether the `59_shape_anchor` gate for the table row should live in `DocxWriter`'s spacer emitter
  or upstream in the anchor pass is a design choice I cannot settle from the files.
- This clone (`95e568b`, 24 Dec 18:41 UTC) does not contain this run's `defect-group-big:gate`
  attempt 3; I quoted it from the brief. If the gate row's landing changes the spacer/hairline code
  path, the table-row lever above may need re-reading against the newer tree.
