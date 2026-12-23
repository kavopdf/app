# 24 DEC — two agent reads: the /ActualText census rebuild, and the colour / header-footer frozen rows

Two sub-agents deployed this run (read-only, no commits). Both ran inside the turn. Their numbers
were not re-measured by the fixer, and are reported as the agents' own.

## Agent 1 — how a census that carries the /ActualText declaration would be built

Question: `script-telugu-03` is the only `.txt` document failing on `t12_word_invention` alone; the
page's `/ActualText` declares the character the census drops. What change restores it without moving
another document's verdict?

* **Feasible mechanically, not as a rebuild.** A content-stream walker (BDC/BMC/EMC + `/ActualText`,
  BT/Tm/Td/T*/TL) matches every show-op to a `get_texttrace()` span by first-char origin on
  script-telugu-03 (153/153 ops) and 76_devanagari_table (343/343), but only 331/348 on
  script-bengali-02 — `seqno` is not usable (153 ops vs 151 seqnos on telugu).
* **A rebuild is wrong**: the content-order text is 985 chars on telugu (vs the census's 1028), reads
  `్కూల్` where the declaration has `స్కూ`+`ల్`, and drops the declaration's 17 newlines and the whole
  `dup_chars` census.
* **The safe shape is a splice in the existing span walk** (touch points: `glyph_truth` at
  `verify_txt.py:1016`, trace at 1093, span loop 1252, the `idx < 0` miss branch 1310-1313, the
  splice sites 1339-1343), gated on `b"/ActualText" in pg.read_contents()`.
* **Blast radius, measured**: 989 `/ActualText` declarations in **12 of 244** documents
  (script-bengali-02 175, kannada-05 136, devanagari-heavy-08 108, telugu-03 57, tamil-01 46,
  malayalam-06 45, gujarati-04 40, mixed-indian-07 29, 76_devanagari_table 143,
  40_devanagari_shaping_font 126, 78_mixed_english_devanagari_line 83, 413_tagged_pdf_actualtext 1).
  The other 232 are byte-identical. Of the 4 failing `.txt` documents, only script-telugu-03 has any
  `/ActualText`, so only it can move.
* **A per-glyph splice moves 1 document** (telugu 1028 -> 1029, t12 PASS). A greedy prefix-alignment
  prototype moved 11 of 12 (telugu +18 chars) — precision, not feasibility, is the problem.
* **Riskiest**: `walked` is one shared instrument (t01, t03, t07, t12, t06's glyph count); every
  character added raises t07's source count. And the span-level miss condition fires on 51 of 57
  spans on telugu for unrelated reasons — the `/ActualText` group must be the discriminator, not
  "the span was not found".

**The fixer's own attempt 1 (reverted) is the evidence for that last point**: keying declarations by
the `Tm` x mangled the word to `పిల్లూడా` (see
`defect-group-big:encoding-24DEC-SCRIPT-TELUGU-03-T12-IS-A-CENSUS-GAP-24DEC-fixer.md`).

## Agent 2 — `defect-group:colour` and `defect-group:header-footer` (both at 0 attempts)

* **colour** — 12 files, **0 patch files**. Five documents fail `13_text_colours` in
  `benchmarks/gverify/*.json` (305_vaccination_certificate, 318_court_summons_form,
  01_stamp_rotated_15deg_upright, 03_stamp_vertical_90deg, 14_stamp_chars_positioned_td); 305 is the
  only document in the corpus failing `34b_span_colour_match`. All five pass it on the LibreOffice
  leg. No unapplied unrefuted engine patch exists: the tick-tab-stop lever is already in the tree
  (`tickTabTw`/`tickRuns`, DocxWriter.java:7378/7612), FILL-BOUND refuted, FILL-RETIRED refused, and
  the one-line `&& !cellPlaced` fill edit (DocxWriter.java:10506) is refuted by the 21 Dec sweep
  (payslip 9.27->16.07, marksheet 24.33->25.52, gst-invoice 13.32->14.13).
* **header-footer** — 17 files, **1 patch and it is not engine**: `TXT-HEADER-REGRESSION-TEST.patch`
  adds a 224-line JUnit guard (`tools/engine-verify/TestTxtTableHeader.java`), applies clean, and its
  own docstring says neither reported fault reproduces. Eleven documents fail `44_header_footer`
  (the repo's `\d{3}_` regex misses the hyphenated names: 041122-Account_Opening_Form,
  Account_Opening_Form_Fillable_filled, balance-sheet-and-profit-loss, form16-part-b, ...). The
  one-line quarter-gate at `DocxWriter.java:2814` is unapplied and was measured 22 Dec: check level
  better on 2 documents, 0 worse, **but share5 worse on 7** (purchase-order 18.44->51.43,
  form16-part-b 3.74->33.85, balance-sheet 2.79->22.60) so `regress.py` refuses it.
* **Both rows therefore have no landable engine change.** Neither agent found a one-edit attempt that
  closes its row.
* **Missing measurement**: 318_court_summons_form and 331_pid_diagram carry Google verdicts from
  `64b0ff96fafdab9b`, one engine behind the tree — a `gverify.py --collect` re-verdict is the only
  open measurement.
