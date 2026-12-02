# Agent A — independent review of part (B) of the t12_word_invention patch

**Scope.** Only part (B): the change that hands `findTables` results to `rowTables`
(call site `PdfToWord.java:1061`, ruled tables built at `:1307`). Part (A) is read only
where (B) touches it (the `Table.claimed` set and the body-side ink dedup), because the
patch's own hunks overlap there.

**Method.** Read the source, nothing else. No compile, no run, no file modified. Line
numbers are the **pre-patch** `PdfToWord.java` in the bundle (10,047 lines); the patch
hunk headers are quoted where the post-patch numbering differs. Every claim below is
either a trace of code I read or is marked as inference.

**What the patch actually changes for (B)** — four edits, three of them bookkeeping:

| edit | pre-patch site | what it does |
|---|---|---|
| new early call `findTables(pageEdges(rules, pageHeight), glyphs, pageWidth)` into `ruledFound` | inserted after `:1055` | builds the edge grid ~230 lines earlier than before |
| `ruledEarly = new ArrayList<>(firstPass); ruledEarly.addAll(ruledFound);` and `rowTables(rawLines, ruledEarly, pageWidth)` | `:1061` | **the behaviour change** |
| inline edge build + `findTables` replaced by `new ArrayList<>(ruledFound)` | `:1296–1307` | identical content, no behaviour change (verified below) |
| `pageEdges(...)` helper extracted | inserted before `:8834` | verbatim move of `:1297–1306` |

The two hunks at `:7967` (`t.claimed.addAll(glyphKeep)`) and `:9377`
(`for (Line cl : coveredLines(rows, i, j)) t.claimed.addAll(cl.glyphs)`) are part (A)'s
data supply, not (B) — but they are what makes (B)'s removed row tables *not* silently
reappear as body text, so they are traced in §2.

---

## 1. What `rowTables` does with its `firstPass` argument, and what the patch changes

`rowTables(List<Line> rawLines, List<Table> ruled, float pageWidth)` — `:9298`.

**`ruled` is a skip list and nothing else.** It is read in exactly one place:

```java
9309            boolean inRuled = false;
9310            for (Table t : ruled) {
9311                if (raw.inside(t)) { inRuled = true; break; }
9312            }
9313            if (inRuled) continue;
```

The function never reads a `Table`'s `rows`, `cells`, `colX` or text. So adding
`findTables`' output to it can only ever **widen the set of raw lines the row pass
refuses to look at**. It cannot add a table, cannot merge two, cannot change a cell.

`Line.inside(Table)` (`:3301–3304`) is
`cx = (x + right) / 2f` inside `[t.left-2, t.right+2]` **and** `y` inside
`[t.top-2, t.bottom+2]`. Two consequences that matter for everything below:

* **the line's centre decides, not its extent.** A raw line that starts left of the
  grid and ends right of it is "inside" if its centre falls in the grid — the whole line
  is skipped, not the part that overlaps;
* **`y` is the baseline only.** A line whose baseline sits 3 pt above the table's top rule
  is outside, however much of its ink is inside.

What the patch adds to `ruled` is exactly the tables the early `findTables` returns. Those
are built from the same `rules` list and the same `glyphs` list as the `:1307` call, and
`findTables`/`tableFromCells` neither consult nor mutate `Glyph.rotated` and do not reorder
the `glyphs` list (checked: no `rotated` reference and no list mutation in `:8834–9300`).
The only thing that runs between the two call sites and touches glyphs is
`uprightIfPageIsUpsideDown(glyphs)` at `:1258`, which clears `g.rotated` (`:3722`) without
moving coordinates — and `findTables` ignores `rotated`. **So `ruledFound` is byte-identical
to what `:1307` computed before, and the rewritten `:1307` is a pure refactor. The patch's
comment on that point is correct.**

### The three ways the widened skip list changes the page

Not one of them is "the row pass sees the panel and does better". `rowTables` has no code
path that benefits from knowing about a ruled table.

**(i) Lines are removed from the cell pool (`:9309–9313`).** A page with N raw lines loses
the ones inside the new tables. Two cliffs follow:

* `:9333  if (cells.size() < 6) return out;` — the row pass is **all-or-nothing per page**.
  Removing a handful of lines can drop a page below 6 cells and delete *every* borderless
  table on it, including ones nowhere near the new grid.
* `:9368–9371` — a run of rows must be `>= 3` consecutive rows each with `>= 2` cells and
  `alignedStart` + `rowGapOk` against the run's first row. Removing the cells of one row in
  the middle of a run ends the run there (`rows.get(j).size() >= 2` fails), so a 10-row BOQ
  can come out as a 3-row table plus a 6-row one, or as nothing at all.

**(ii) `starts` loses its protection (`:1064–1076`).** This is the biggest effect and the
one the patch's own comment does not mention:

```java
1065        for (Float x : columnStarts(rawLines)) {
1067            for (Table t : firstPass) { ... if (x >= t.left-4 && x <= t.right+4) inTable = true; }
1071            for (Table t : rowPass)   { ... if (x >= t.left-4 && x <= t.right+4) inTable = true; }
1075            if (!inTable) starts.add(x);
```

A row table's x-range *absorbs* the cell separators of the borderless table it describes,
so they never become page columns — that is the stated reason the row pass runs before
this loop (`:1057–1060`). **`findTables`' tables are not in this loop** (only `firstPass`
and `rowPass`), before or after the patch. So the patch moves the protection of those x
positions from "a row table absorbs them" to **nothing at all**, and `starts` grows.

`starts` is not cosmetic: it is handed to `toLines(glyphs, asBands(starts), …)` at `:1259`,
where `crossesGutter` (`:4384`) cuts any line that spans one of those 4-pt bands, and to
`page.columns` at `:1253`. A separator admitted through the middle of a numeric cell splits
`1,23,456.00` into two lines; that is a token change, not a layout preference.

**(iii) The `:1227–1234` rule-gutter detector is untouched** — it also consults `firstPass`
only. On a page where `buildTables` finds nothing and `findTables` finds the panel, a single
vertical rule spanning `>= 30 %` of the page height inside that panel is *already* taken as
the page's one gutter (`:1236 if (ruleGutters.size() == 1) { starts.clear(); starts.add(...) }`).
The patch does not change this, and it is the mechanism most likely to be mistaken for a
(B) regression when the measurement lands.

---

## 2. Page where `buildTables` finds a table *and* `findTables` also finds one: double-count, suppress, or unchanged?

**Answer: suppress. Never double-count. Frequently unchanged.** Traced:

1. `:1055 firstPass = buildTables(topRules, rawLines, pageWidth)` — `T_b`.
2. `:1307 tables = findTables(edges, glyphs, pageWidth)` — `T_f`, and because the list is
   **not empty**, `:1308–1310 if (tables.isEmpty()) tables = buildTables(...)` never runs.
   **`T_b` is discarded from the model entirely on this page.** It exists only as a skip
   region for the row pass. So `T_b` cannot be double-written with `T_f` — only one of them
   is ever in `tables`.
3. `rowPass` (patched) skips lines inside `T_b ∪ T_f`. `rowPass` produces *candidate*
   tables only from the lines left over.
4. `:1316–1331` — each candidate is dropped if it overlaps an existing `tables` entry by
   `>= 50 %` of the **smaller** box. With `T_f` in `tables`, a candidate sitting under `T_f`
   is dropped here — and if `T_f`'s box is wholly inside the candidate's box the ratio is
   1.0, so **that candidate was already being dropped before the patch.** On such a page
   the patch changes nothing about what is written; it changes only `starts` (§1 ii).
5. `:1333–1346` containment drop, `:1355–1371` `solid` (≥60 % of inside lines held by a row,
   plus `rowSane`, plus `cellsFilled`), `:1371 tables = solid`.
6. `:1439–1469` body build: a line is dropped from `body` if `line.inside(t)` for a
   **surviving** `t`, or if its `(text, face)` matches a cell and its baseline is in that
   table's band.

So the state space is:

| case | pre-patch | post-patch |
|---|---|---|
| `T_f` survives, `T_b` ≈ `T_f` | row pass skipped `T_b`'s lines; candidates under `T_f` dropped at `:1316` | **unchanged** (identical skip set, identical drops) |
| `T_f` survives, `T_f` ⊃ `T_b` (the margin case — `T_b` is built from `>= 12 pt` horizontals and `>= 6 pt` verticals, `:8957–8958`; `T_f` accepts every edge `>= 3 pt`, `EDGE_MIN` at `:7621`) | lines in the margin still entered the row pass and could be written by a candidate that cleared the 50 % test | **suppressed**: those lines are now skipped, and they are also excluded from `body` by `line.inside(T_f)` at `:1443–1451`. If `T_f`'s cells do not hold their glyphs, they are written by nothing |
| `T_f` is dropped later (containment `:1333`, or `solid`/`rowSane`/`cellsFilled` `:1367`) | those lines were cut into cells and a candidate could be emitted | **the row pass never sees them**, and since `T_f` is gone, `line.inside(t)` is false for every surviving table, so they fall through to `body` as prose. Characters survive; the table does not. The `wordsSurvive` guard (`:9377`) that would have rejected a lossy table never runs, because no table is built |

**The double-count direction is closed**, and closed by part (A), not by (B): the row pass
never emits a table over a line it skipped, so nothing is written twice by (B)'s skip. The
one place (B) can *create* a duplicate is hunk `:9377`, which now records a row table's
source glyphs in `claimed`; part (A)'s body dedup then deletes those glyphs from body lines
by identity. That is guarded — `wordsSurvive` is checked *before* the claim (`:9377`) and it
is an exact multiset, not a percentage, and `columnOf` (`:9518–9534`) always returns `>= 0`
so no cell can be dropped from a row table. I could not find a path where hunk `:9377`
deletes ink the table did not write.

**Where characters are actually lost** is the middle row of that table: a line whose centre
is inside a surviving `T_f` but whose glyphs fall outside `T_f`'s cell rectangles. Those
glyphs get `hit < 0` at `:7946–7956` and are dropped from `glyphKeep`, so the table does not
write them; `line.inside(T_f)` excludes the line from `body` at `:1443`; and the patch has
already removed it from the row pass. The `solid` check tolerates up to 40 % of inside lines
being held by no row (`:1367 covered * 100 / inside >= 60`), and glyphs outside every cell
are not counted by `inside`/`rowHolds` at all. This is the only mechanism I found that
removes characters rather than structure, and it is exactly the failure mode `wordsSurvive`
exists for — a guard `findTables` never had.

---

## 3. Which populations are most at risk of LOSING content

The row pass exists for borderless and weakly-ruled multi-column layouts. What the patch
adds is a skip region drawn from *short-rule grids* — and the two readers disagree on
exactly those:

* `buildTables` needs `>= 2` horizontal rules `>= 12 pt` and `>= 2` vertical rules `>= 6 pt`
  (`:8957–8959`) grouped by `>= 60 %` shared extent (`:8966–8972`);
* `findTables` accepts any edge `>= 3 pt` (`EDGE_MIN`, `:7621`) and needs only two closed
  cells (`:8844–8846`).

So **the new skip region is, by construction, the set of boxes `buildTables` refused**: date
boxes, tick boxes, checkbox grids, cell borders of a form — short rules. And symmetrically,
`findTables` returns **empty** when the page has fewer than three rules in one direction
(two horizontals + two verticals gives one cell, `cells.size() < 2` at `:8846`), which
protects the pure horizontal-rules population.

### Watch list, from RANKING.csv / CENSUS.csv

RANKING.csv has 213 documents (97 `clean`); CENSUS.csv carries only the 117 documents that
already have a docx-level problem, so `docx_tables`/`docx_cells` exist only for those. I
have marked which column I am quoting.

**Tier 1 — currently `clean`, so any movement is a check that passes today going red**

| rank | document | share5 | max_pt | text_recall | order_share | why it is on the list |
|---|---|---:|---:|---:|---:|---|
| 147 | `391_survey_questionnaire_grid` | 0.11 | 4.32 | **99.58** | 100.00 | questionnaire grid = many short-rule tick boxes; `docx_tables = 0`, `docx_cells = 0` (CENSUS) means the whole page is currently laid out by the row pass or by prose, and `findTables` is the reader that would see those boxes. Already 10 characters short of source |
| 163 | `351_omr_answer_sheet` | 0.01 | 2.88 | 100.00 | **52.81** | bubble/box grid, worst order_share of any clean doc. Any re-cut of columns moves order |
| 123 | `362_price_list_dense` | 0.82 | 4.80 | 100.00 | **39.52** | dense borderless price list, thinnest share5 headroom of the clean set and an order_share already below 40 |
| 142 | `372_timesheet_grid` | 0.22 | 3.36 | 100.00 | 100.00 | ruled name/date box on the left, borderless hour columns on the right — the exact "one ruled box beside a borderless grid" shape |
| 143 | `admission-form-labels-left-boxes-right` | 0.21 | 4.32 | 100.00 | 93.64 | labels left, short-rule boxes right; the boxes are `findTables`-only |
| 150 | `323_credit_card_statement` | 0.09 | 4.32 | 100.00 | **73.58** | the transaction grid is ruled and the SPEND BY CATEGORY summary is borderless on the same page — the engine already documents this collision at `:1400–1412` |
| 184 | `324_loan_amortisation_schedule` | 0.00 | 2.40 | 100.00 | 100.00 | 7 pages of borderless amortisation rows, zero displacement headroom |
| 166 | `325_demat_holdings_statement` | 0.00 | 2.88 | 100.00 | 98.50 | borderless holdings table, zero headroom |
| 175 | `320_balance_sheet_statutory` | 0.00 | 2.40 | 100.00 | 100.00 | two columns of figures with a ruled statutory box |
| 197 | `322_mutual_fund_factsheet` | 0.00 | 1.44 | 100.00 | 72.57 | several small ruled panels beside borderless tables |

**Tier 2 — already failing, expected to lose *more* (the interesting regression, because it
is invisible in the clean count)**

| rank | document | share5 | src→docx chars | docx tables / cells | why |
|---|---|---:|---|---|---|
| 9 | `boq-tender-bill-of-quantities` | 41.95 | 2794 → 2643 | 1 / 156 | a BOQ with 38 drawing ops: one ruled header/panel plus a borderless bill. Losing the row table here removes 156 cells at once |
| 11 | `itr-computation-with-slab-table` | 38.49 | 2041 → 1881 | 4 / 130 | ITR schedule, already short 160 chars; the slab table is ruled, the computation is not |
| 30 | `bank-statement-5-pages` | 14.14 | 11130 → 10625 | 5 / 625 | 5 pages × borderless statement; the `cells < 6` cliff (`:9333`) is per page, so one page falling over deletes that page's whole statement |
| 10 | `very-long-single-column-table` | 41.14 | 5112 → 4611 | 3 / 495 | 3 pages, 495 cells from the row pass |
| 26 | `form16-part-b` | 26.45 | 2822 → 2664 | 2 / 124 | Form 16 has ruled boxes beside borderless amount columns |
| 28 | `two-tables-stacked-with-no-gap` | 21.93 | 991 → 1559 | 1 / 117 | docx already carries 568 characters *more* than source; the two stacked tables are adjacent, so a skip region at the seam cuts a run in half |
| 1, 3 | `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` | 98.65, 97.62 | 48837→48623, 48936→48702 | 26 / 659 | the date boxes are the short-rule grid the whole finding is about. Part (A) fixes the weld; if the same page's boxes are `findTables`-only, (B) may suppress the row pass on the very page (A) is repairing, and the two effects are measured together |
| 5 | `601_fillable_admission_form` | 52.39 | 562 → 539 | 0 / 0 | a filled form: no tables at all today, so everything comes from prose or the row pass; 23 characters already missing |
| 55 | `23_timetable_grid_txtpos` | 5.58 | 909 → 847 | 1 / 56 | timetable grid, 62 characters short, `max_pt` 46.56 — the most displaced document in the timetable family |

**Deliberately NOT on the watch list, and why** — this is part of the prediction:

`boq-horizontal-rules-only` (145, clean), `bank-statement-horizontal-rules-only` (149, clean),
`gst-invoice-horizontal-rules-only` (135, clean). These are named as the row pass's home
population, but a page ruled *only* horizontally cannot produce a `findTables` table at all:
no vertical edges means no intersections (`:8843–8844 isect.size() < 4`), and two horizontals
plus two verticals close only one cell (`:8846 cells.size() < 2`). `findTables` returns
empty, `ruledEarly == firstPass`, and the patched code is a no-op on those pages. I predict
their `.txt` and `.docx` are **byte-identical** after (B).

---

## 4. Prediction — falsifiable

**P1 (no-op control).** After (B), `boq-horizontal-rules-only`, `bank-statement-horizontal-rules-only`
and `gst-invoice-horizontal-rules-only` are unchanged: identical `.txt`, identical
`.docx`, identical `share5`/`max_pt`/`order_share` in RANKING.csv, identical `docx_tables`
and `docx_cells`. *Falsified if any of the three moves at all* — which would mean my reading
of `findTables`' `cells.size() < 2` floor is wrong.

**P2 (the claim).** After (B), **6 named documents** will lose characters or fail a check
that currently passes:

| # | document | expected movement | confidence |
|---|---|---|---|
| 1 | `391_survey_questionnaire_grid` | `text_recall` falls below 99.58 (RANKING.csv, the only column on it that is already below 100) and `docx_tables`/`docx_cells` stop being 0/0 (CENSUS.csv) | high |
| 2 | `324_loan_amortisation_schedule` | `docx_tables` falls below its current count or `share5` rises above 0.00 with `max_pt` above 2.40 | medium-high |
| 3 | `boq-tender-bill-of-quantities` | `docx_cells` falls below 156 and `docx_chars` falls below 2643 (CENSUS.csv); `share5` rises above 41.95 | medium-high |
| 4 | `bank-statement-5-pages` | `docx_tables` falls below 5 and `docx_chars` below 10625; at least one page loses its table | medium |
| 5 | `323_credit_card_statement` | `signature` leaves `clean`, or `order_share` falls below 73.58 | medium |
| 6 | `itr-computation-with-slab-table` | `docx_cells` falls below 130 and `docx_chars` below 1881 | medium |

Aggregate, so the prediction can be scored with one number: **at least 4 of those 6 move in
the stated direction, and at least 3 of the 10 Tier-1 clean documents lose their `clean`
signature.** If fewer than 3 of the 6 move, (B) is materially safer than I predict and my
reading of the `starts` cascade (§1 ii) is the part to distrust.

**P3 (the mechanism, and the test that discriminates it).** The movement in P2 will be
*structural before it is textual*: `docx_tables` and `docx_cells` fall, `share5` rises
(content lands further from where the page drew it), while `text_recall` and `chars_missing`
move only on the documents where the `hit < 0` glyph drop applies. If instead
`chars_missing` rises broadly while `docx_tables` holds, the mechanism is the §2 middle-row
glyph drop, not the `starts` cascade.

**P4 (the cheap discriminator, worth running before the 28-minute score).** The txt leg alone
separates the two mechanisms: the `starts` cascade changes `.txt` line order and splits
numeric cells (t01/t12 tokens move, `text_recall` moves); the `cells < 6` cliff (`:9333`)
changes `.docx` only, because prose still writes every character to `.txt`. So: **if the txt
leg is completely clean (214/214 t12) and the docx leg regresses, the damage is (ii)+`:9333`;
if the txt leg regresses on a BOQ/bank-statement document, it is the `starts` cascade.**

---

## 5. Where the code does not let me decide

Stated plainly rather than guessed:

1. **Which documents actually have a `findTables`-only grid.** Neither CSV records rules or
   `findTables` output. `src_drawings` (CENSUS) counts drawing ops, not edge grids, and is
   absent for the 96 clean documents. My watch list is built from document *names and
   stated layouts* plus the `findTables`/`buildTables` threshold asymmetry — it is inference,
   not measurement. The measurement that would settle it is a one-line instrument: log
   `ruledFound.size()` and `firstPass.size()` per page and diff the two.
2. **Whether `T_f` ⊃ `T_b` on any real page.** I can prove the thresholds differ
   (`:8957–8958` vs `EDGE_MIN` `:7621`) but not which of the two boxes is larger on a given
   page, and that decides whether §2's middle row (characters lost) or its last row
   (structure lost) is what happens.
3. **Whether the 50 % overlap test at `:1316–1331` already drops the row table on the at-risk
   pages.** If it does, (B)'s only live effect is the `starts` cascade, and P3's ordering
   changes. This is one boolean per page and I cannot read it from source.
4. **The `:1236` rule-gutter detector.** On a page where one vertical rule of the panel spans
   `>= 30 %` of the height and sits between `cLo + 60` and `cHi - 60` (`:1224–1234`),
   `starts` is already replaced by that one x. I cannot tell whether that fires on
   `Prakashan_Print_Fidelity_Handbook` page 10 — the document the patch was written for —
   and if it does, part of the `starts` growth I predict is already happening today and the
   patch's delta is smaller than §1 (ii) suggests.
5. **Part (A) and (B) are not separable in the corpus measurement.** Both move the same
   three documents (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
   `Prakashan_Print_Fidelity_Handbook`) and (A) also edits `body`, which changes `starts`
   indirectly through `page.columns`. Any before/after on those three cannot attribute a
   movement to (B) alone. The patch should be measured twice, once with the `:1061` hunk
   reverted.
6. **`markInnerRules(rowPass, topRules)` at `:1062`** now runs over fewer tables. I read it
   as writing stroke metadata onto the row table only, so a row table that is no longer
   built simply has no strokes — but I did not trace its consumers in the writer, so I
   cannot rule out a `.docx` border difference that has nothing to do with content.
