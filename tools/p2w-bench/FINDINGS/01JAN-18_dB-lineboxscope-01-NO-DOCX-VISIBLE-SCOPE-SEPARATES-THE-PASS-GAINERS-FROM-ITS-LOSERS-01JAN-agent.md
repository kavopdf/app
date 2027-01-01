# 18_displacement — CAN THE EXACT-LINE-BOX PASS BE SCOPED AT PARAGRAPH LEVEL?

**01 Jan 2027. Answer: NO. No property computable from `word/document.xml` separates the
paragraphs (documents) that GAIN from those that LOSE. 20 predicates and 3 threshold sweeps
were tried; the only zero-loss scope keeps 3 of the 14 gainers and is on the same surplus axis
that was already refuted. Every other scope admits a loser. The closest property is the
paragraph's surplus (F − w:line) and it is broken by two documents that carry the *same*
rewritten-paragraph kinds and the *same* maximum surplus.**

Nothing in `/scratch/work/CS` was modified, committed or pushed. No Google measurement was taken;
every number below comes from `word/document.xml` before any build.

---

## 0. What was built, and the check that it is the right arm

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/pod-prep.sh            # 244 corpus .docx in /scratch/work/p2w/out
cp -r /scratch/work/p2w/out /scratch/work/lbarm
P2W_LINEBOX=1 P2W_LINEBOX_FACE=1 python3 tools/p2w-bench/linebox.py /scratch/work/lbarm/<name>.docx
```

* **108 of 244** `word/document.xml` changed, **5531 paragraphs** rewritten.
  That is exactly attempt 118's own record (108 moved / 5531 paragraphs), so the arm under study
  here is the one that scored **13 GAIN / 8 LOSE** in Google. The pass was applied to all 244
  documents; 136 were byte-identical.

Extraction (`/scratch/work/extract.py`): the original and the arm `word/document.xml` were parsed
with lxml, their `w:p` lists walked in document order and paired; a paragraph counts as **rewritten**
when its `w:spacing/@w:line` differs between the two. For each rewritten paragraph the following
were computed from the **original** XML (the state the pass decides on):

| property | how it is read |
|---|---|
| surplus | `F − w:line` in twips, `F = round(FACE_EM[face] × 10 × w:sz)` — the pass's own `floor_tw_face()` |
| `w:before` | `w:pPr/w:spacing/@w:before` |
| before / surplus | the ratio; `< 1` means the paragraph cannot pay its own surplus |
| `w:line / F` | how far the exact box sits below the face's Google floor |
| `w:sz` | max run size, half-points |
| face | `w:rFonts/@w:ascii` of the tallest run — the pass's own `face_of()` rule |
| in a `w:tc` | an ancestor `w:tc` exists |
| first / last paragraph of its cell | first / last direct `w:p` child of that `w:tc` |
| enclosing row `w:trHeight`, `w:hRule` | from the nearest ancestor `w:tr`'s `w:trPr` |
| `w:pStyle` | `w:pPr/w:pStyle/@w:val` |
| number of runs | count of direct `w:r` children |
| `w:drawing` / `w:pict` | any descendant |
| first paragraph of a page | the previous `w:p` carries `w:br w:type="page"` |

Per-document features are the aggregates of those over that document's rewritten paragraphs
(max/min/median surplus, min `before`, min `before/surplus`, min and max `line/F`, the face set,
max `w:sz`, the fraction inside `w:tc`, the count of paragraphs in a `trHeight` row, the count
carrying a `w:pStyle`, the count with more than one run, the count with a drawing or pict, the
count preceded by a page break). A scope predicate is a predicate on those, i.e. on properties of
individual paragraphs.

## 0.1 The two lists this is scored against

* **GAINERS** — the 18 names in the brief (attempt 117). **14 of the 18 move under the per-face
  floor**; `script-bengali-02`, `script-gujarati-04`, `script-kannada-05` and `script-tamil-01`
  are above their face's floor and are not rewritten at all (attempt 118's own finding says two of
  them, bengali-02 and tamil-01, stopped moving). **14 is therefore the ceiling on gainers that
  any scope can keep.**
* **LOSERS** — the 9 names in the brief. Note a discrepancy: `FINDINGS/01JAN-THE-EXACT-LINE-BOX-
  PASS-…md` and `ATTEMPTS.json` both record **8** documents losing a check in attempt 118, but the
  brief lists **9**, and **all 9 move in my arm**. I take the 9 as the loser set — a superset is
  the conservative choice for a "no document gets worse" test, and it can only make the answer
  below harder to reach, not easier.
* **3 documents are in both lists** — `600_reviewed_invoice_with_annotations`,
  `legal-lineno-table-04`, `script-devanagari-heavy-08` (each gains one check and loses another).
  **No predicate can satisfy the rule for them**, whatever it is: dropping them loses a gainer,
  keeping them keeps a loser. Any "keeps the gainers and drops the losers" test is unsatisfiable
  for these three by construction.

---

## 1. The per-document table (gainers and losers)

108 documents moved. Below are the 20 that are in either list (3 appear twice).
`max surplus` is the largest `F − w:line` among that document's rewritten paragraphs; `before/surplus
min` the smallest `w:before ÷ surplus`; `line/F min` the smallest `w:line ÷ F`;
`in w:tc` the fraction of rewritten paragraphs inside a `w:tc`; `rows w/ trHeight` the count in a
row that declares one; `w:pStyle` the count carrying a style; `multi-run` the count with more than
one run; `drawing/pict` the count carrying either; `pgbreak` the count preceded by a page break.

| document | outcome | rewritten paras | max surplus tw | max surplus pt | before min tw | before/surplus min | line/F min | line/F max | faces | sz max | frac in w:tc | rows w/ trHeight | w:pStyle | multi-run | drawing/pict | pgbreak |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 03_stamp_vertical_90deg | GAIN | 75 | 87 | 4.3 | 96 | 1.10 | 0.58 | 0.84 | Arial,TimesNR | 18 | 1.00 | 75 | 75 | 0 | 0 | 0 |
| 20_numbered_list_separate_column_txtpos | GAIN | 27 | 240 | 12.0 | 248 | 1.17 | 0.05 | 0.06 | Arial,TimesNR | 22 | 0.89 | 24 | 1 | 0 | 0 | 0 |
| 412_page_labels_roman | GAIN | 15 | 309 | 15.4 | 387 | 1.61 | 0.04 | 0.06 | Arial | 28 | 0.00 | 0 | 5 | 4 | 0 | 4 |
| 416_many_tiny_pages | GAIN | 900 | 355 | 17.8 | 387 | 1.78 | 0.04 | 0.06 | Arial | 32 | 0.00 | 0 | 300 | 299 | 0 | 299 |
| 41_coloured_headings_white_bg | GAIN | 20 | 50 | 2.5 | 144 | 2.88 | 0.78 | 0.78 | TimesNR | 20 | 1.00 | 20 | 20 | 0 | 0 | 0 |
| 600_reviewed_invoice_with_annotations | GAIN/LOSE | 48 | 195 | 9.8 | 214 | 1.10 | 0.06 | 0.74 | Arial,TimesNR | 44 | 0.92 | 44 | 46 | 2 | 0 | 0 |
| 602_bookmarked_annual_report | GAIN | 25 | 332 | 16.6 | 288 | 1.48 | 0.04 | 0.06 | Arial | 30 | 0.00 | 0 | 3 | 2 | 0 | 2 |
| 72_bank_statement_no_rules_right_amounts | GAIN | 66 | 25 | 1.2 | 170 | 6.80 | 0.87 | 0.87 | TimesNR | 17 | 1.00 | 66 | 66 | 0 | 0 | 0 |
| bank-statement-5-pages | GAIN | 505 | 140 | 7.0 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 505 | 505 | 0 | 0 | 0 |
| form16-part-b | GAIN | 52 | 151 | 7.5 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 52 | 52 | 0 | 0 | 0 |
| gst-invoice-horizontal-rules-only | GAIN | 15 | 152 | 7.6 | 171 | 1.12 | 0.06 | 0.34 | Arial | 16 | 0.00 | 0 | 0 | 12 | 0 | 0 |
| legal-lineno-table-04 | GAIN/LOSE | 25 | 263 | 13.2 | 280 | 1.23 | 0.05 | 0.09 | Courier,TimesNR | 24 | 0.72 | 18 | 18 | 5 | 0 | 0 |
| script-devanagari-heavy-08 | GAIN/LOSE | 9 | 345 | 17.2 | 597 | 1.81 | 0.04 | 0.04 | NotoSerifDev | 23 | 0.00 | 0 | 0 | 1 | 0 | 0 |
| table-across-page-break-repeated-header | GAIN | 440 | 140 | 7.0 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 440 | 440 | 0 | 0 | 0 |
| 402_calendar_month_grid | LOSE | 15 | 254 | 12.7 | 109 | 1.06 | 0.05 | 0.99 | DejaVuSans | 22 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 404_sudoku_grid | LOSE | 30 | 419 | 20.9 | 570 | 1.36 | 0.03 | 0.03 | DejaVuSerif | 36 | 1.00 | 30 | 30 | 0 | 0 | 0 |
| 600_reviewed_invoice_with_annotations | GAIN/LOSE | 48 | 195 | 9.8 | 214 | 1.10 | 0.06 | 0.74 | Arial,TimesNR | 44 | 0.92 | 44 | 46 | 2 | 0 | 0 |
| 76_devanagari_table | LOSE | 13 | 274 | 13.7 | 463 | 1.69 | 0.05 | 0.05 | NotoSansDev | 22 | 0.00 | 0 | 0 | 0 | 0 | 0 |
| balance-sheet-and-profit-loss | LOSE | 75 | 151 | 7.5 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 75 | 75 | 0 | 0 | 0 |
| gst-invoice-multipage-item-table | LOSE | 298 | 140 | 7.0 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 298 | 298 | 0 | 0 | 0 |
| legal-lineno-table-04 | GAIN/LOSE | 25 | 263 | 13.2 | 280 | 1.23 | 0.05 | 0.09 | Courier,TimesNR | 24 | 0.72 | 18 | 18 | 5 | 0 | 0 |
| script-devanagari-heavy-08 | GAIN/LOSE | 9 | 345 | 17.2 | 597 | 1.81 | 0.04 | 0.04 | NotoSerifDev | 23 | 0.00 | 0 | 0 | 1 | 0 | 0 |
| script-telugu-03 | LOSE | 13 | 325 | 16.2 | 573 | 1.83 | 0.04 | 0.09 | NotoSansTel | 25 | 0.00 | 0 | 0 | 5 | 0 | 0 |

Note two rows: **`bank-statement-5-pages` (GAIN) and `gst-invoice-multipage-item-table` (LOSE)
have identical in every measured column except the three counts** (505 vs 298 rewritten paragraphs);
**`form16-part-b` (GAIN) and `balance-sheet-and-profit-loss` (LOSE) are identical in every measured
column except the counts** (52 vs 75 rewritten paragraphs). Same face (Arial), same `w:sz` (13 / 14), same `F` (149 / 161), same
`w:line` (9 / 10), same `w:before` values (187, 191, 195, 199, 203), same `w:pStyle` (`TableText`),
same row heights (360, 375, 380), same `hRule` (`atLeast`), one run each, no drawing, no page break.
The only thing that differs is how many such paragraphs there are.

---

## 2. The predicates tried, with admission counts

`ALL` = the document is kept only if **every** one of its rewritten paragraphs passes the
predicate (the scope removes the document unless it is uniformly clean).
`ANY` = the document is still moved if **at least one** rewritten paragraph passes (this is what a
literal paragraph-level scope does: it filters paragraphs, and a document with one surviving
paragraph is still rewritten).

| predicate | kept (ALL) | gainers kept | losers kept | kept (ANY) | gainers kept | losers kept |
|---|---:|---:|---:|---:|---:|---:|
| surplus <= 40 tw (2 pt) | 54 | 1 | 0 | 61 | 2 | 1 |
| surplus <= 60 tw (3 pt) | 60 | 2 | 0 | 66 | 3 | 1 |
| surplus <= 115 tw (5.75 pt) | 67 | 3 | 0 | 73 | 3 | 1 |
| surplus <= 140 tw (7 pt) | 73 | 5 | 1 | 81 | 7 | 3 |
| before/surplus >= 1.0 (the pass's own payment guard) | 108 | 14 | 9 | 108 | 14 | 9 |
| before/surplus >= 2.0 | 65 | 2 | 0 | 89 | 11 | 6 |
| line/F >= 0.80 | 54 | 1 | 0 | 61 | 2 | 1 |
| line/F >= 0.90 | 42 | 0 | 0 | 48 | 0 | 1 |
| not in a `<w:tc>` | 16 | 5 | 3 | 20 | 8 | 5 |
| not the first paragraph of its cell | 16 | 5 | 3 | 23 | 8 | 6 |
| not the last paragraph of its cell | 17 | 5 | 3 | 23 | 8 | 5 |
| enclosing row has no `w:trHeight` | 16 | 5 | 3 | 20 | 8 | 5 |
| row `hRule` is `atLeast` | 107 | 13 | 9 | 108 | 14 | 9 |
| no `w:pStyle` | 8 | 2 | 3 | 20 | 8 | 5 |
| exactly one run | 89 | 7 | 5 | 108 | 14 | 9 |
| no `w:drawing` and no `w:pict` | 108 | 14 | 9 | 108 | 14 | 9 |
| not preceded by a page break | 104 | 11 | 9 | 108 | 14 | 9 |
| face is a Latin face (Arial/TNR/Courier/DejaVu\*/NotoSerif/CMR10) | 103 | 13 | 6 | 104 | 13 | 6 |
| `w:sz` <= 24 (12 pt) | 96 | 10 | 6 | 107 | 14 | 8 |
| `w:before` >= 100 tw | 73 | 13 | 9 | 81 | 14 | 9 |

Small conjunctions of the two strongest levers (all under `ALL`, i.e. the most favourable reading):

| conjunction | kept | gainers kept | losers kept |
|---|---:|---:|---:|
| surplus <= 40 AND not in a `<w:tc>` | 0 | 0 | 0 |
| line/F >= 0.90 AND not in a `<w:tc>` | 0 | 0 | 0 |
| before/surplus >= 2.0 AND not in a `<w:tc>` | 1 | 0 | 0 |
| before/surplus >= 1.0 AND no `w:pStyle` | 8 | 2 | 3 |
| before/surplus >= 1.0 AND `frac in w:tc == 0` | 16 | 5 | 3 |
| before/surplus >= 1.0 AND no `w:trHeight` row | 16 | 5 | 3 |
| before/surplus >= 1.0 AND exactly one run | 89 | 7 | 5 |
| before/surplus >= 1.0 AND no drawing/pict | 108 | 14 | 9 |
| before/surplus >= 1.0 AND not after a page break | 104 | 11 | 9 |
| before/surplus >= 1.0 AND Latin faces only | 103 | 13 | 6 |
| before/surplus >= 1.0 AND surplus <= 40 | 54 | 1 | 0 |
| before/surplus >= 1.0 AND surplus <= 60 | 60 | 2 | 0 |
| before/surplus >= 1.0 AND line/F >= 0.90 | 42 | 0 | 0 |

**The two `<w:tc>` conjunctions come back empty** — consistent with attempt 120's refutation
(a `w:tc` scope deletes 88 of the 108): the 16 documents with no rewritten paragraph in a cell
contain 5 gainers and **3 losers**, so it is not a separator either.

### 2.1 The threshold sweeps, in full

Document admission by the **largest** surplus in the document (`ALL` reading):

| T (tw) | T (pt) | kept | gainers | losers |
|---:|---:|---:|---:|---:|
| 20 | 1.00 | 41 | 0 | 0 |
| 40 | 2.00 | 54 | 1 | 0 |
| 60 | 3.00 | 60 | 2 | 0 |
| 80 | 4.00 | 62 | 2 | 0 |
| 115 | 5.75 | 67 | 3 | 0 |
| 130 | 6.50 | 67 | 3 | 0 |
| 140 | 7.00 | 73 | 5 | **1** |
| 151 | 7.55 | 86 | 6 | **2** |
| 160 | 8.00 | 87 | 7 | 2 |
| 195 | 9.75 | 90 | 8 | 3 |
| 240 | 12.00 | 94 | 9 | 3 |
| 263 | 13.15 | 97 | 10 | 5 |
| 300 | 15.00 | 100 | 10 | 6 |
| 350 | 17.50 | 105 | 13 | 8 |
| 420 | 21.00 | 108 | 14 | 9 |

`before/surplus` minimum (`ALL`): R=1.0 → 108/14/9, R=1.35 → 77/6/4, R=1.7 → 69/4/2,
R=1.8 → 67/3/2, R=2.0 → 65/2/0, R=3.0 → 60/1/0.
`line/F` minimum (`ALL`): 0.50 → 67/3/0, 0.60 → 63/2/0, 0.80 → 54/1/0, 0.90 → 42/0/0, 0.95 → 33/0/0.

**And at the true paragraph level (a document survives if one paragraph survives):**

| T (tw) | kept | gainers | losers |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 6 | 0 | **1** |
| 20 | 48 | 0 | **1** |
| 40 | 61 | 2 | **1** |
| 60 | 66 | 3 | **1** |
| 115 | 73 | 3 | **1** |
| 121 | 74 | 4 | **2** |
| 140 | 81 | 7 | **3** |
| 151 | 92 | 8 | **4** |
| 214 | 99 | 11 | **5** |
| 330 | 107 | 14 | **8** |
| 420 | 108 | 14 | **9** |

The reason is visible in one line: **`402_calendar_month_grid` (a loser) has a rewritten paragraph
with a surplus of 2 twips — 0.1 pt.** Any paragraph-level surplus threshold at or above 2 twips
keeps that paragraph, so that document is still moved; below 2 twips nothing at all survives.
A paragraph-level surplus threshold can never be clean.

---

## 3. VERDICT: no usable predicate

**There is no predicate, on any property or small conjunction of properties computable from
`word/document.xml` before the build, that keeps the gainers and drops the losers.**

* Best zero-loss scope found: **max surplus ≤ 130 tw (6.5 pt)** — 67 of the 108 documents kept,
  **3 gainers kept, 0 losers kept**. It drops **11 of the 14 gainers**. It is the same surplus axis
  the brief records as already refuted ("surplus > 3 pt" — my 3 pt row, `surplus <= 60`, keeps
  2 gainers and 0 losers), and it does not survive being turned into a real paragraph-level scope:
  at paragraph level the same threshold keeps 66 documents with **3 gainers and 1 loser**.
* Every other predicate in section 2 either keeps a loser or keeps no gainer.
* The three documents that are both a gainer and a loser make the criterion unsatisfiable for any
  predicate, before any measurement is even consulted.

The reason is not that the properties are noisy — it is that they are **identical across the
boundary**. Two proof cases:

1. **`form16-part-b` (GAIN) is a strict kind-subset of `balance-sheet-and-profit-loss` (LOSE).**
   The gainer's 52 rewritten paragraphs are of 3 kinds —
   `(Arial, sz 14, F 161, line 10, before 190, style TableText, 1 run, in w:tc, first & last of
   cell, trHeight 360, hRule atLeast)` ×22,
   the same with `before 206, trHeight 380` ×15,
   the same with `before 202, trHeight 380` ×15.
   All 3 kinds occur in the loser, which has 75 rewritten paragraphs of 4 kinds — those 3 plus
   `(…, before 202, trHeight 375)` ×7.
   So **every paragraph property that admits a paragraph of the gainer admits a paragraph of the
   loser**. No predicate built from these properties can keep `form16-part-b` and drop
   `balance-sheet-and-profit-loss`.
2. **`bank-statement-5-pages` (GAIN, 505 paragraphs) and `gst-invoice-multipage-item-table`
   (LOSE, 298 paragraphs) are the same paragraphs.** Both are 100 % Arial, `w:sz` 13, `F` 149,
   `w:line` 9, surplus 140, `w:before` ∈ {187, 191, 195, 199, 203}, `TableText`, one run, in a cell,
   first and last of it, `trHeight` ∈ {360, 375, 380}, `atLeast`. `table-across-page-break-
   repeated-header` (GAIN, 440) is a third member of the same family. The three differ only in
   how many rows they have, and they land on opposite sides of the line.

The property that decides GAIN vs LOSE is therefore not a property of the paragraphs. It is a
property of the check being scored (which check the document was already failing, and what its
comparison does when the text moves), i.e. of the measurement, not of the XML.

---

## 4. The property that comes closest, and the two documents that break it

**Closest property: the paragraph's surplus, `F − w:line` (equivalently the document's largest
surplus), read against a ceiling.**

It is the only axis on which a zero-loss scope exists at all:

| scope | kept | gainers kept | losers kept |
|---|---:|---:|---:|
| max surplus ≤ 115 tw (5.75 pt), document-level | 67 | 3 | 0 |
| max surplus ≤ 130 tw (6.5 pt), document-level | 67 | 3 | 0 |

**The two documents that break it: `balance-sheet-and-profit-loss` (LOSE) and `form16-part-b`
(GAIN) — both with a maximum surplus of exactly 151 twips (7.55 pt), the same face, the same
`w:line` 10, the same `w:before` set, the same style, the same row heights, and the gainer's
paragraph kinds a strict subset of the loser's.** The moment the ceiling is raised from 130 tw to
151 tw to recover the 4th, 5th and 6th gainers, this loser enters with it (kept 86, gainers 6,
losers 2).

The runner-up tie is at 140 tw: `gst-invoice-multipage-item-table` (LOSE) against
`bank-statement-5-pages` and `table-across-page-break-repeated-header` (both GAIN) — identical
value, identical paragraph kinds, opposite outcomes.

And at the literal paragraph level the property is worse still, because the loser
`402_calendar_month_grid` contains a rewritten paragraph whose surplus is **2 twips**: there is no
paragraph-level surplus floor above 1 twip that leaves it out.

**What would overturn this:** a property of the *check*, not of the paragraph — e.g. which checks
a document already fails, or what `59_shape_anchor` / `23_line_pitch` / `47_margins` /
`34a_span_size_match` / `25_invisible_text` / `14_filled_shapes` compare when the text moves.
Nothing in `word/document.xml` carries that.

---

## Appendix — method notes and the full 108-document table

* Files: `/scratch/work/extract.py` (property extraction), `/scratch/work/analyze.py` (feature
  table + predicate search), `/scratch/work/tables.py`, `/scratch/work/appendix.py`,
  `/scratch/work/census.json` (per-paragraph facts, 5531 rows), `/scratch/work/docfeat.json`
  (per-document aggregates, 108 rows).
* `F` is recomputed with the pass's own `FACE_EM` and `floor_tw_face()`; a rewritten paragraph
  whose face is absent from `FACE_EM` cannot exist (the pass skips those), and none was found.
* Rewritten-paragraph counts were checked against the pass's own stdout: 108 documents and 5531
  paragraphs, an exact match with attempt 118's record.
* The 117 gainer list is a list for a *different* (flat-floor) arm. 14 of its 18 move here. The
  13-document gainer list for attempt 118 is **not recorded** in the repository (searched:
  `ATTEMPTS.json`, the 01JAN FINDINGS, `benchmarks/gverify/`), so 14 is an upper bound and the
  true 118 gainer count is 13 — using 14 can only overstate the number of gainers any predicate
  keeps, never understate it.
* The loser list in the brief has 9 names against the 8 recorded in the FINDINGS; all 9 move in
  this arm, and I use the 9.

### The full 108 moved documents (all of them, gainer / loser / neither)
| document | outcome | n para | max surplus tw | before min | before/surplus min | line/F min | line/F max | faces | sz max | frac in w:tc | rows w/ trHeight | w:pStyle | multi-run | drawing/pict | after page break |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 01_stamp_rotated_15deg_upright | - | 6 | 25 | 170 | 6.80 | 0.87 | 0.87 | Times New Roman | 17 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 02_stamp_rotated_15deg_upleft | - | 2 | 85 | 110 | 1.29 | 0.56 | 0.56 | Arial | 17 | 1.00 | 2 | 2 | 0 | 0 | 0 |
| 03_stamp_vertical_90deg | GAIN | 75 | 87 | 96 | 1.10 | 0.58 | 0.84 | Arial,Times New Roman | 18 | 1.00 | 75 | 75 | 0 | 0 | 0 |
| 04_stamp_180deg_upside_down | - | 3 | 27 | 144 | 5.33 | 0.87 | 0.87 | Times New Roman | 18 | 1.00 | 3 | 3 | 0 | 0 | 0 |
| 07_stamp_over_table | - | 42 | 15 | 144 | 9.60 | 0.92 | 0.92 | Times New Roman | 17 | 1.00 | 42 | 42 | 0 | 0 | 0 |
| 08_two_overlapping_stamps | - | 2 | 27 | 144 | 5.33 | 0.87 | 0.87 | Times New Roman | 18 | 1.00 | 2 | 2 | 0 | 0 | 0 |
| 10_stamp_as_image | - | 5 | 15 | 144 | 9.60 | 0.92 | 0.92 | Times New Roman | 17 | 1.00 | 5 | 5 | 0 | 0 | 0 |
| 13_stamp_non_english | - | 5 | 82 | 190 | 5.04 | 0.76 | 0.87 | NotoSansDevanagari,Times New Roman | 26 | 0.80 | 4 | 4 | 1 | 0 | 0 |
| 14_stamp_chars_positioned_td | - | 5 | 15 | 144 | 9.60 | 0.92 | 0.92 | Times New Roman | 17 | 1.00 | 5 | 5 | 0 | 0 | 0 |
| 16_right_aligned_amounts_txtpos | - | 35 | 17 | 190 | 11.18 | 0.92 | 0.92 | Times New Roman | 18 | 1.00 | 35 | 35 | 0 | 0 | 0 |
| 20_numbered_list_separate_column_txtpos | GAIN | 27 | 240 | 248 | 1.17 | 0.05 | 0.06 | Arial,Times New Roman | 22 | 0.89 | 24 | 1 | 0 | 0 | 0 |
| 22_invoice_four_columns_txtpos | - | 44 | 38 | 144 | 3.79 | 0.83 | 0.92 | Times New Roman | 19 | 1.00 | 44 | 44 | 0 | 0 | 0 |
| 23_timetable_grid_txtpos | - | 55 | 195 | 332 | 2.05 | 0.06 | 0.06 | Arial,Times New Roman | 18 | 1.00 | 55 | 55 | 0 | 0 | 0 |
| 25_signature_block_underscores_txtpos | - | 10 | 68 | 120 | 1.76 | 0.69 | 0.69 | Times New Roman | 19 | 1.00 | 10 | 10 | 0 | 0 | 0 |
| 29_dot_leaders_txtpos | - | 2 | 53 | 200 | 3.77 | 0.79 | 0.79 | Times New Roman | 22 | 1.00 | 2 | 2 | 0 | 0 | 0 |
| 300_prescription_rx | - | 35 | 6 | 28 | 4.83 | 0.97 | 0.97 | DejaVuSans | 17 | 1.00 | 35 | 35 | 0 | 0 | 0 |
| 301_lab_report_panel | - | 62 | 5 | 59 | 11.80 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 62 | 62 | 0 | 0 | 0 |
| 302_radiology_report | - | 10 | 6 | 35 | 6.50 | 0.97 | 0.97 | DejaVuSans | 17 | 1.00 | 10 | 10 | 0 | 0 | 0 |
| 303_discharge_summary | - | 20 | 5 | 67 | 13.40 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 20 | 20 | 0 | 0 | 0 |
| 305_vaccination_certificate | - | 24 | 5 | 69 | 13.80 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 24 | 24 | 0 | 0 | 0 |
| 30_mixed_font_sizes_one_baseline_txtpos | - | 2 | 27 | 144 | 5.33 | 0.87 | 0.87 | Times New Roman | 18 | 1.00 | 2 | 2 | 0 | 0 | 0 |
| 314_tender_rfp_boq | - | 66 | 5 | 78 | 15.60 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 66 | 66 | 0 | 0 | 0 |
| 316_contract_with_schedules | - | 15 | 5 | 69 | 13.80 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 318_court_summons_form | - | 12 | 5 | 93 | 18.60 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 12 | 12 | 0 | 0 | 0 |
| 320_balance_sheet_statutory | - | 64 | 5 | 43 | 8.60 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 64 | 64 | 0 | 0 | 0 |
| 323_credit_card_statement | - | 60 | 5 | 23 | 4.60 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 60 | 60 | 0 | 0 | 0 |
| 326_itr_computation | - | 51 | 5 | 59 | 11.80 | 0.97 | 0.97 | DejaVuSans | 16 | 1.00 | 51 | 51 | 0 | 0 | 0 |
| 330_cad_drawing_sheet | - | 32 | 5 | 36 | 8.60 | 0.97 | 0.97 | DejaVuSans | 13 | 1.00 | 32 | 32 | 0 | 0 | 0 |
| 332_bom_on_drawing | - | 42 | 5 | 73 | 14.60 | 0.97 | 0.97 | DejaVuSans | 13 | 1.00 | 42 | 42 | 0 | 0 | 0 |
| 333_datasheet_spec_tables | - | 34 | 5 | 53 | 10.60 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 34 | 34 | 0 | 0 | 0 |
| 340_bill_of_lading | - | 15 | 5 | 68 | 13.60 | 0.97 | 0.97 | DejaVuSans | 14 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 342_packing_list | - | 35 | 5 | 78 | 15.60 | 0.97 | 0.97 | DejaVuSans | 14 | 1.00 | 35 | 35 | 0 | 0 | 0 |
| 343_air_waybill | - | 12 | 5 | 93 | 18.60 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 12 | 12 | 0 | 0 | 0 |
| 344_customs_declaration | - | 54 | 5 | 68 | 13.60 | 0.97 | 0.97 | DejaVuSans | 14 | 1.00 | 54 | 54 | 0 | 0 | 0 |
| 351_omr_answer_sheet | - | 60 | 4 | 120 | 30.00 | 0.97 | 0.97 | DejaVuSans | 11 | 1.00 | 60 | 60 | 0 | 0 | 0 |
| 353_admit_card | - | 15 | 5 | 78 | 15.60 | 0.97 | 0.97 | DejaVuSans | 14 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 360_restaurant_menu | - | 40 | 23 | 164 | 9.57 | 0.91 | 0.98 | DejaVuSans,DejaVuSerif | 20 | 1.00 | 40 | 40 | 0 | 0 | 0 |
| 362_price_list_dense | - | 3 | 5 | 75 | 15.00 | 0.97 | 0.97 | DejaVuSans | 14 | 1.00 | 3 | 3 | 0 | 0 | 0 |
| 363_warranty_card | - | 10 | 6 | 35 | 7.00 | 0.97 | 0.97 | DejaVuSans | 17 | 1.00 | 10 | 10 | 0 | 0 | 0 |
| 365_recipe_card | - | 24 | 6 | 79 | 13.17 | 0.97 | 0.97 | DejaVuSans | 17 | 1.00 | 24 | 24 | 0 | 0 | 0 |
| 36_embedded_subset_font | - | 4 | 18 | 200 | 11.11 | 0.92 | 0.92 | Times New Roman | 19 | 1.00 | 4 | 4 | 0 | 0 | 0 |
| 370_offer_letter | - | 15 | 6 | 63 | 10.50 | 0.97 | 0.99 | DejaVuSans | 17 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 373_leave_application_form | - | 12 | 2 | 85 | 42.50 | 0.99 | 0.99 | DejaVuSans | 16 | 1.00 | 12 | 12 | 0 | 0 | 0 |
| 375_attendance_register | - | 455 | 2 | 91 | 45.50 | 0.99 | 0.99 | DejaVuSans | 11 | 1.00 | 455 | 455 | 0 | 0 | 0 |
| 381_incident_report_timeline | - | 48 | 5 | 61 | 12.20 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 48 | 48 | 0 | 0 | 0 |
| 383_api_docs_page | - | 7 | 42 | 140 | 3.33 | 0.77 | 0.77 | DejaVuSans | 15 | 1.00 | 7 | 7 | 0 | 0 | 0 |
| 38_faux_bold_italic_synthesised | - | 6 | 27 | 144 | 5.33 | 0.87 | 0.87 | Times New Roman | 18 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 402_calendar_month_grid | LOSE | 15 | 254 | 109 | 1.06 | 0.05 | 0.99 | DejaVuSans | 22 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 403_crossword_puzzle | - | 14 | 5 | 55 | 11.00 | 0.97 | 0.97 | DejaVuSans | 15 | 1.00 | 14 | 14 | 0 | 0 | 0 |
| 404_sudoku_grid | LOSE | 30 | 419 | 570 | 1.36 | 0.03 | 0.03 | DejaVuSerif | 36 | 1.00 | 30 | 30 | 0 | 0 | 0 |
| 406_passport_mrz_page | - | 22 | 6 | 19 | 3.17 | 0.97 | 0.97 | DejaVuSans,DejaVuSansMono | 17 | 1.00 | 22 | 22 | 0 | 0 | 0 |
| 411_nested_xobject_transforms | - | 1 | 217 | 2787 | 12.84 | 0.06 | 0.06 | Arial | 20 | 0.00 | 0 | 0 | 0 | 0 | 0 |
| 412_page_labels_roman | GAIN | 15 | 309 | 387 | 1.61 | 0.04 | 0.06 | Arial | 28 | 0.00 | 0 | 5 | 4 | 0 | 4 |
| 416_many_tiny_pages | GAIN | 900 | 355 | 387 | 1.78 | 0.04 | 0.06 | Arial | 32 | 0.00 | 0 | 300 | 299 | 0 | 299 |
| 417_rotate180_and_mirrored | - | 8 | 355 | 347 | 1.45 | 0.04 | 0.06 | Arial | 32 | 0.00 | 0 | 2 | 1 | 0 | 1 |
| 41_coloured_headings_white_bg | GAIN | 20 | 50 | 144 | 2.88 | 0.78 | 0.78 | Times New Roman | 20 | 1.00 | 20 | 20 | 0 | 0 | 0 |
| 42_table_coloured_header_alternating_rows | - | 6 | 7 | 200 | 28.57 | 0.97 | 0.97 | Arial | 18 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 50_invoice_coloured_total_row | - | 22 | 47 | 160 | 3.40 | 0.77 | 0.97 | Times New Roman | 18 | 1.00 | 22 | 22 | 0 | 0 | 0 |
| 52_one_cm_margin_wide_body | - | 6 | 25 | 170 | 6.80 | 0.87 | 0.87 | Times New Roman | 17 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 56_table_indented_from_margin | - | 8 | 15 | 144 | 9.60 | 0.92 | 0.92 | Times New Roman | 17 | 1.00 | 8 | 8 | 0 | 0 | 0 |
| 59_landscape_mixed_portrait | - | 5 | 15 | 144 | 9.60 | 0.92 | 0.92 | Times New Roman | 17 | 1.00 | 5 | 5 | 0 | 0 | 0 |
| 600_reviewed_invoice_with_annotations | GAIN/LOSE | 48 | 195 | 214 | 1.10 | 0.06 | 0.74 | Arial,Times New Roman | 44 | 0.92 | 44 | 46 | 2 | 0 | 0 |
| 602_bookmarked_annual_report | GAIN | 25 | 332 | 288 | 1.48 | 0.04 | 0.06 | Arial | 30 | 0.00 | 0 | 3 | 2 | 0 | 2 |
| 64_newspaper_uneven_columns_ad_boxes | - | 7 | 25 | 6 | 6.00 | 0.93 | 0.99 | Arial,Times New Roman | 30 | 1.00 | 7 | 7 | 0 | 0 | 0 |
| 65_two_col_full_width_figure_caption | - | 13 | 274 | 192 | 1.11 | 0.05 | 0.12 | Times New Roman | 25 | 0.00 | 0 | 1 | 4 | 0 | 0 |
| 66_two_col_footnotes_bottom | - | 5 | 251 | 201 | 1.10 | 0.05 | 0.12 | Arial,Times New Roman | 23 | 0.00 | 0 | 1 | 2 | 0 | 0 |
| 69_two_col_legal_numbered_clauses | - | 5 | 183 | 193 | 1.05 | 0.06 | 0.31 | Times New Roman | 17 | 0.00 | 0 | 0 | 2 | 0 | 0 |
| 71_invoice_space_aligned_no_rules | - | 42 | 47 | 144 | 3.40 | 0.77 | 0.87 | Times New Roman | 18 | 1.00 | 42 | 42 | 0 | 0 | 0 |
| 72_bank_statement_no_rules_right_amounts | GAIN | 66 | 25 | 170 | 6.80 | 0.87 | 0.87 | Times New Roman | 17 | 1.00 | 66 | 66 | 0 | 0 | 0 |
| 73_marksheet_subject_marks_grade | - | 6 | 7 | 200 | 28.57 | 0.97 | 0.97 | Times New Roman | 18 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 74_balance_sheet_indented_subitems | - | 15 | 25 | 170 | 6.80 | 0.87 | 0.87 | Times New Roman | 17 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| 75_merged_header_cell_three_columns | - | 3 | 2 | 170 | 85.00 | 0.99 | 0.99 | Arial | 15 | 1.00 | 3 | 3 | 0 | 0 | 0 |
| 76_devanagari_table | LOSE | 13 | 274 | 463 | 1.69 | 0.05 | 0.05 | NotoSansDevanagari | 22 | 0.00 | 0 | 0 | 0 | 0 | 0 |
| 79_inr_indian_digit_grouping_table | - | 6 | 84 | 240 | 2.86 | 0.54 | 0.54 | Arial | 16 | 1.00 | 6 | 6 | 0 | 0 | 0 |
| 80_gstin_pan_cin_ifsc_table | - | 25 | 100 | 140 | 2.13 | 0.52 | 0.87 | Arial,Courier New,Times New Roman | 18 | 1.00 | 25 | 25 | 0 | 0 | 0 |
| Account_Opening_Form_Fillable_filled | - | 13 | 41 | 82 | 2.00 | 0.75 | 0.93 | Arial | 14 | 1.00 | 13 | 13 | 6 | 0 | 0 |
| Prakashan_Print_Fidelity_Handbook | - | 8 | 2 | 40 | 20.00 | 0.99 | 0.99 | DejaVu-Sans-Mono | 11 | 1.00 | 8 | 8 | 0 | 0 | 0 |
| academic-paper-ieee-2col-abstract | - | 15 | 332 | 189 | 1.09 | 0.04 | 0.43 | Times New Roman | 30 | 0.00 | 0 | 2 | 4 | 0 | 0 |
| balance-sheet-and-profit-loss | LOSE | 75 | 151 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 75 | 75 | 0 | 0 | 0 |
| bank-statement-5-pages | GAIN | 505 | 140 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 505 | 505 | 0 | 0 | 0 |
| boq-tender-bill-of-quantities | - | 114 | 151 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 114 | 114 | 0 | 0 | 0 |
| electricity-bill | - | 36 | 151 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 36 | 36 | 0 | 0 | 0 |
| eway-bill | - | 59 | 151 | 92 | 1.26 | 0.06 | 0.57 | Arial | 14 | 1.00 | 59 | 59 | 0 | 0 | 0 |
| form16-part-b | GAIN | 52 | 151 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 52 | 52 | 0 | 0 | 0 |
| gst-invoice-3line-items | - | 71 | 140 | 92 | 1.31 | 0.06 | 0.57 | Arial | 14 | 1.00 | 71 | 71 | 0 | 0 | 0 |
| gst-invoice-horizontal-rules-only | GAIN | 15 | 152 | 171 | 1.12 | 0.06 | 0.34 | Arial | 16 | 0.00 | 0 | 0 | 12 | 0 | 0 |
| gst-invoice-multipage-item-table | LOSE | 298 | 140 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 298 | 298 | 0 | 0 | 0 |
| gst-invoice-with-qr-code | - | 40 | 140 | 183 | 1.31 | 0.06 | 0.06 | Arial | 13 | 1.00 | 40 | 40 | 0 | 0 | 0 |
| insurance-policy-schedule | - | 63 | 151 | 186 | 1.23 | 0.06 | 0.06 | Arial | 14 | 1.00 | 63 | 63 | 0 | 0 | 0 |
| itr-computation-with-slab-table | - | 9 | 151 | 106 | 1.34 | 0.06 | 0.68 | Arial | 15 | 1.00 | 9 | 9 | 0 | 0 | 0 |
| legal-lineno-table-04 | GAIN/LOSE | 25 | 263 | 280 | 1.23 | 0.05 | 0.09 | Courier New,Times New Roman | 24 | 0.72 | 18 | 18 | 5 | 0 | 0 |
| magazine-2col-pullquote-spanning | - | 3 | 240 | 269 | 1.28 | 0.05 | 0.77 | Arial,Times New Roman | 60 | 0.00 | 0 | 1 | 1 | 0 | 0 |
| marksheet-subject-left-marks-right | - | 4 | 64 | 96 | 1.50 | 0.65 | 0.76 | Arial | 16 | 1.00 | 4 | 4 | 0 | 0 | 0 |
| mutual-fund-statement | - | 164 | 151 | 183 | 1.31 | 0.06 | 0.06 | Arial | 14 | 1.00 | 164 | 164 | 0 | 0 | 0 |
| policy-2col-spanning-section-heading | - | 4 | 205 | 245 | 1.26 | 0.06 | 0.07 | Arial,Times New Roman | 19 | 0.00 | 0 | 0 | 0 | 0 | 0 |
| price-list-2col-dense-right-aligned | - | 52 | 20 | 164 | 8.20 | 0.89 | 0.95 | Times New Roman | 16 | 1.00 | 52 | 52 | 1 | 0 | 0 |
| price-list-right-aligned-amounts | - | 64 | 39 | 156 | 4.00 | 0.80 | 0.98 | Courier New,Times New Roman | 17 | 1.00 | 64 | 64 | 16 | 0 | 0 |
| property-tax-receipt | - | 15 | 151 | 203 | 1.34 | 0.06 | 0.06 | Arial | 14 | 1.00 | 15 | 15 | 0 | 0 | 0 |
| purchase-order | - | 76 | 151 | 186 | 1.23 | 0.06 | 0.06 | Arial | 14 | 1.00 | 76 | 76 | 0 | 0 | 0 |
| question-paper-marks-right-margin | - | 12 | 38 | 169 | 4.45 | 0.82 | 0.82 | Times New Roman | 18 | 1.00 | 12 | 12 | 0 | 0 | 0 |
| salary-slip-corporate | - | 27 | 151 | 199 | 1.32 | 0.06 | 0.06 | Arial | 14 | 1.00 | 27 | 27 | 0 | 0 | 0 |
| script-devanagari-heavy-08 | GAIN/LOSE | 9 | 345 | 597 | 1.81 | 0.04 | 0.04 | NotoSerifDevanagari | 23 | 0.00 | 0 | 0 | 1 | 0 | 0 |
| script-mixed-indian-07 | - | 13 | 287 | 419 | 1.46 | 0.04 | 0.05 | NotoSans,NotoSansDevanagari,NotoSansTamil | 22 | 0.00 | 0 | 0 | 1 | 0 | 0 |
| script-telugu-03 | LOSE | 13 | 325 | 573 | 1.83 | 0.04 | 0.09 | NotoSansTelugu | 25 | 0.00 | 0 | 0 | 5 | 0 | 0 |
| table-across-page-break-repeated-header | GAIN | 440 | 140 | 187 | 1.34 | 0.06 | 0.06 | Arial | 13 | 1.00 | 440 | 440 | 0 | 0 | 0 |
| table-with-merged-cells | - | 44 | 151 | 190 | 1.26 | 0.06 | 0.06 | Arial | 14 | 1.00 | 44 | 44 | 0 | 0 | 0 |
| table-with-rotated-header | - | 120 | 151 | 186 | 1.23 | 0.06 | 0.06 | Arial | 14 | 1.00 | 120 | 120 | 0 | 0 | 0 |
| two-tables-stacked-with-no-gap | - | 60 | 131 | 130 | 1.39 | 0.19 | 0.59 | Arial | 14 | 1.00 | 60 | 60 | 0 | 0 | 0 |
