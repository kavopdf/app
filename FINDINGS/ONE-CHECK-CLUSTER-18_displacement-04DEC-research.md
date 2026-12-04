# The one-check cluster is `18_displacement`, 17 documents — and it is two constructs, the larger of which has an exact law

**04 Dec 2026 · research run · repo `kavopdf/app` @ main, cloned to `/scratch/work/CS` · read-only: nothing
under `app/` touched, nothing committed, nothing in `tools/p2w-bench/` state files modified.**
**Store engine: `070054f9fae91c57`.**

---

## 0. The answer in one paragraph

The store says **26 documents fail exactly one check, and 17 of them fail `18_displacement`** — the largest
group by a factor of five (next is `47_margins` with 3). That group is **not one construct**: ten of the
seventeen carry a per-row or per-line *ramp* in `dy` and seven carry a *block offset* or a small tail. The
largest single construct inside the group covers **seven** of the seventeen: **the engine writes the page's
own row pitch straight into `w:trHeight`, and Google does not lay a `w:trHeight` — it lays it on a 0.75 pt
staircase one pixel above the declaration** (`laid_pt = (round(declared_pt/0.75)+1)*0.75`). A pitch that is
not a staircase member is therefore laid 0.25–1.0 pt too tall on **every** row, and the error accumulates
down the table until the foot leaves tolerance. The engine already contains that law (`laidTw()`,
`DocxWriter.java:69`) but uses it only as a guard, never to *choose* the declaration. The defect is at
`DocxWriter.table()`, `DocxWriter.java:6693` (`int rowHeightTw = Math.max(rowTwHere, rowLineTw)`) feeding the
write at `DocxWriter.java:6876-6880`.

---

## 1. The committed table is stale; the store is the truth

`benchmarks/DOCS-RANKING-GOOGLE.md` says 238 records, 87 failing, **16 documents with one check left, 11 of
them `18_displacement`**, engine `ffc0602ac3221d26`.

Re-derived with the repo's own generator (`python3 tools/p2w-bench/docs-rank.py --print`, which writes
nothing) and diffed against the committed file: **every count differs.**

| | committed markdown | store, 04 Dec |
|:--|--:|--:|
| documents | 238 | **243** |
| clean | 36 | **49** |
| failing ≥1 check | 87 | **112** |
| on another engine | 107 | **74** |
| modal engine | ffc0602ac3221d26 | **070054f9fae91c57** |
| **fail exactly 1 check** | **16** | **26** |
| of those, `18_displacement` | **11** | **17** |

So the ranking file understates the cheapest work on the board by ten documents, and the cluster by six.
The two sets are not nested either: **10 of the committed 16 are no longer one-check**
(`70_magazine_drop_cap_photo_caption`, `74_balance_sheet_indented_subitems`,
`bus-timetable-station-left-times-right`, `gst-invoice-3line-items`, `hand-note-mixed-03`,
`hand-note-stamp-04`, `landscape-page-inside-portrait-document`, `purchase-order`,
`table-inside-two-column-page`, `two-tables-stacked-with-no-gap`) and **20 documents are one-check that the
committed file does not list** (`29_dot_leaders_txtpos`, `301_lab_report_panel`, `306_clinical_protocol_synopsis`,
`30_mixed_font_sizes_one_baseline_txtpos`, `317_rti_response`, `320_balance_sheet_statutory`,
`335_msds_safety_data_sheet`, `33_sans_nondefault_body`, `340_bill_of_lading`, `341_shipping_manifest`,
`342_packing_list`, `343_air_waybill`, `363_warranty_card`, `380_runbook_terminal_output`,
`381_incident_report_timeline`, `392_statistical_console_output`, `403_crossword_puzzle`,
`72_bank_statement_no_rules_right_amounts`, `gst-invoice-with-qr-code`,
`marksheet-subject-left-marks-right`). Only 6 names are common to both lists.

One-check population by check id, from the store:

    18_displacement            17
    47_margins                  3
    60_text_column_right_edge   2
    04_chars_missing            1
    46_text_crossing_rule       1
    59_shape_anchor             1
    66_table_cell_width         1

`benchmarks/RANKING.csv` and `benchmarks/CENSUS.csv` are stale in the same direction and must not be read as
this engine's numbers: CENSUS.csv holds 136 rows for a 243-document store, and it records
`dy_pt = 0.00` for `marksheet-university-consolidated` and `price-list-2col-dense-right-aligned`, whose
`18_displacement` medians in the store are −0.6 and +5.8. Use `benchmarks/gverify/*.json`.

---

## 2. The seventeen, as the store holds them

`n_out` / `budget` are page 1's, straight out of each record's `displacement.pages[0]`.
`LO share5` is `RANKING.csv`'s `share5` — the **percentage of source ink further than 5 px from any rendered
ink** (`benchmarks/p2w.py:1044 position()`), i.e. a badness score measured on a **LibreOffice** render
(`p2w.py` drives `soffice`), and `LO sig` is that table's `signature`.

| document | med dy | worst pt | n_out / budget | LO share5 | LO sig |
|:--|--:|--:|--:|--:|:--|
| `320_balance_sheet_statutory` | +7.2 | 16.20 | 54 / 4 | 0.00 | clean |
| `341_shipping_manifest` | +2.4 | 21.40 | 194 / 16 | 0.00 | clean |
| `price-list-2col-dense-right-aligned` | +5.8 | 8.76 | 218 / 13 | 27.89 | displacement |
| `marksheet-subject-left-marks-right` | −5.9 | 7.41 | 102 / 6 | 10.71 | displacement |
| `eway-bill` | −2.7 | 4.68 | 67 / 7 | 4.08 | displacement |
| `306_clinical_protocol_synopsis` | −0.4 | 6.57 | 36 / 4 | 1.11 | displacement |
| `340_bill_of_lading` | −4.2 | 5.55 | 33 / 3 | 0.07 | clean |
| `403_crossword_puzzle` | −7.7 | 10.57 | 14 / 2 | 0.38 | clean |
| `marksheet-university-consolidated` | −0.6 | 2.56 | 16 / 9 | 27.14 | displacement |
| `363_warranty_card` | +0.5 | 5.14 | 11 / 2 | 13.29 | displacement |
| `342_packing_list` | +0.4 | 3.02 | 10 / 3 | 0.00 | clean |
| `29_dot_leaders_txtpos` | +0.7 | 4.81 | 8 / 3 | 0.00 | clean |
| `335_msds_safety_data_sheet` | +0.5 | 3.10 | 8 / 3 | 0.00 | clean |
| `343_air_waybill` | +0.5 | 3.25 | 8 / 2 | 0.23 | clean |
| `72_bank_statement_no_rules_right_amounts` | −1.0 | 3.47 | 7 / 4 | 1.57 | displacement |
| `legal-pleading-us-01` | +2.0 | 5.39 | 7 / 3 (p1), 5 / 3 (p2) | 0.00 | clean |
| `30_mixed_font_sizes_one_baseline_txtpos` | +0.9 | 4.25 | 3 / 2 | 0.00 | clean |

Two things to read off it before any mechanism:

* **Nine of the seventeen are `clean` in LibreOffice.** On `320`, `341`, `403`, `340`, `342`, `343`, `29`,
  `legal-pleading` and `30_mixed` the engine's own `.docx` puts the ink where the source put it when
  LibreOffice lays it out. Their failure exists **only in Google's layout**. A construct change that "fixes
  the geometry" cannot be what these need: the geometry is already right on one renderer and wrong on the
  other, so the construct that matters is one the two renderers *read differently*.
* The magnitudes are sixty times apart: `341` is 194 runs on a budget of 16, `30_mixed` is 3 runs on a
  budget of 2. A single constant will not move both, and one that does is a check trick.

---

## 3. What the check measures (so the group can be split honestly)

`tools/p2w-bench/verify_google.py`, the `18_displacement` block:

* tolerance per run, `_tol()` at **6345**: `clamp(0.35*size, 1.5, 4.5)` pt — 2.63 pt at 7.5 pt type,
  2.17 pt at 6.2 pt type, 4.2 pt at 12 pt type;
* the population is the **upright** source runs, keyed in reading space, `dy` taken from the **baseline**
  (`roy`), not the ink top;
* a page fails when `n_out > max(2, ceil(0.05*n))` (**6386**), or when every run on the page is out, or when
  any single run is out by more than `TAIL_FACTOR = 2.0` × its own tolerance (**6351**);
* the budget is **per page**, so a ramp and a block offset are both legal failures but they are not the same
  animal, and the record's `displacement.out_runs` (the instrument added 27 Nov) tells them apart.

Splitting the seventeen by the **shape of the `dy` ladder** in `out_runs` (levels = distinct `dy` values,
step = median gap between adjacent levels, spread = max−min):

| shape | documents | levels / step / spread |
|:--|:--|:--|
| **RAMP** — `dy` grows with position | `320`, `341`, `306`, `403`, `340`, `eway-bill`, `marksheet-subject`, `price-list`, `legal-pleading`, `29_dot_leaders` (10) | 17/0.50/10.0 · 7/0.50/14.5 · 8/1.00/10.2 · 8/0.25/2.8 · 11/0.30/8.6 · 6/0.28/1.5 · 5/0.25/1.0 · 13/0.05/0.7 · 12/0.12/1.1 · 5/0.47/1.8 |
| **BLOCK / TAIL** — a region off by one constant, or a tail on a page whose median is fine | `335`, `72`, `marksheet-university`, `342`, `343`, `363`, `30_mixed` (7) | 2/0.50/0.5 · 2/0.25/0.25 · 2/0.02/0.02 · 8/0.02/0.46 · 3/0.40/0.80 · 9/0.02/8.46 · 2/1.16/1.16 |

The ramps are a pitch problem. The blocks are not: on `marksheet-university-consolidated` the whole failing
population sits at −2.56 and −2.54 (sixteen runs, one constant) on a page whose median is −0.6, and on
`335_msds_safety_data_sheet` eight runs sit at −3.1 / −2.6 on a page whose median is +0.5. Those are regions
— a header band, a totals block, a signature block — displaced as a unit, and no row-pitch rule reaches them.

**So: no single construct explains the seventeen.** Below is the largest single construct that does exist in
it, priced honestly at seven documents, followed by what the other ten are.

---

## 4. The construct: the engine writes the page pitch; Google lays a staircase

### 4.1 The law, already in the tree

`DocxWriter.java:56-71`:

```java
/** How far under a pitch-bound row's own pitch w:trHeight is declared (see the row loop). */
private static final int ROW_RUNG_UNDER_TW = 10;
...
private static int laidTw(int declaredTw) {
    return (Math.round(declaredTw / 15f) + 1) * 15;
}
```

with the doc comment: *"laid_pt = (round(declared_pt / 0.75) + 1) × 0.75 … The laid height is a STAIRCASE
in the declaration, not a continuous function of it, so a declaration is a member of a 0.75 pt bucket and
not a value."* That is measured, in Google, exact to 0.00 pt on four tables in three documents
(`FINDINGS/18-LAID-HEIGHT-IS-THE-DECLARATION-ROUNDED-TO-PIXELS-04DEC-fixer.md`):

| document | declared | laid |
|:--|--:|--:|
| `320` table 1 | 280 tw (14.0) | **15.00** |
| `320` table 2 | 260 tw (13.0) | **13.50** |
| `303_discharge_summary` | 300 tw (15.0) | **15.75** |
| `341_shipping_manifest` | 260 tw (13.0) | **13.50** |

### 4.2 It reproduces every ramp's step, to the number

The excess a table accumulates per row is `laid(pitch) − pitch`. Predicted from the law, against the step
measured in each record's `out_runs`:

| document | page pitch | declared | laid (law) | predicted excess/row | measured step |
|:--|--:|--:|--:|--:|--:|
| `320` table 1 | 14.0 | 280 | 15.00 | **+1.00** | 1.00 |
| `320` table 2 | 13.0 | 260 | 13.50 | **+0.50** | 0.50 (then 0.25 at the foot) |
| `341` | 13.0 | 260 | 13.50 | **+0.50** | 0.50 |
| `303_discharge_summary` (not in this cluster) | 15.0 | 300 | 15.75 | **+0.75** | — |
| `72_bank_statement` | 17.0 | 330 (rung already taken) | 17.25 | **+0.25** | 0.25 |
| `340_bill_of_lading` | not stated | 290 (read from the shipped `.docx`) | 15.00 | **+0.50** | 0.50 |
| `306_clinical_protocol` | not stated | not in this clone | — | prediction only | 1.00 |
| `403_crossword` | not stated | not in this clone | — | prediction only | 0.25 |
| `eway-bill` | not stated | not in this clone | — | prediction only | 0.50 |

The first five rows are measured in Google by earlier runs and are exact to 0.00 pt; `340` is confirmed here
from the engine's own `.docx` (`tools/p2w-bench/PROBE-03DEC/340_bill_of_lading.docx`: one table, three rows,
`w:trHeight 290 w:hRule="atLeast"`, cells `w:before="192" w:line="10" w:lineRule="exact"`, so the content is
10.1 pt against a 14.5 pt declaration and the floor is the declaration). The last three rows are **predicted,
not measured** — their `.docx` is not in this clone — and they are stated as predictions because the step in
their `out_runs` is exactly the excess the law allows and no other.

`320`'s two tables are the decisive rows: two different pitches in one document, two different excesses
(+1.00 and +0.50), both predicted, and the record shows exactly those two ladder steps
(13.19/12.19/11.19/… in 1.00 steps for table 1, 15.12/14.62/14.12 in 0.50 steps for table 2). A single
constant cannot do that; the staircase does it without a free parameter.

### 4.3 Where the engine decides it

`DocxWriter.java`, all inside `table(StringBuilder, PdfToWord.Table, Ctx)`:

* **6598** `ruleTwHere = round((szAbove + szBelow) * TWIPS_PER_PT / 16.0)` — the rule the row must hold.
* **6693** `int rowHeightTw = Math.max(rowTwHere, rowLineTw);` — **the page's own pitch, written verbatim.**
* **6750** `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;`
  — a fixed 0.5 pt "rung under", gated on 5 pt of measured foot clearance (`FOOT_ROOM_MIN_TW = 100`, **73**).
* **6771-6800** the landed excess bound: charges `ROW_RUNG_DOWN_TW = 5` tw when a table's *tall* rows
  accumulate past `ROW_EXCESS_BUDGET_TW = 120`, capped at `ROW_EXCESS_MAX_OVER_TW = 60` (**93**).
* **6876-6880** the write:
  `<w:trHeight w:val="rowHeightTw" w:hRule="atLeast"/>`.

The defect is visible in that list: **`laidTw()` is used only to *test* a proposal (`laidTw(rowH0 -
ROW_RUNG_UNDER_TW) <= rowTw0`, 6570; `laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) <= pitchTwHere`, 6743). No
line in the row loop ever *chooses* the declaration by inverting it.** `rowHeightTw` arrives at the write
still being the page's pitch, and the staircase is applied by Google on top.

And the existing rung cannot stand in for the inversion: it is a fixed 0.5 pt, it is refused whenever the
row's foot clearance is under 5 pt, and on `320` it never fires at all (`footRoom` false on all 21 rows,
trace in `FINDINGS/18-320-IS-TWO-HAND-EDITS-AND-THE-FOOT-ROOM-GATE-IS-LOAD-BEARING-04DEC-fixer.md` §2). On
`72` it fires and overshoots: the page draws 17.0, the engine declares 16.5, Google lays 17.25, and the
document is *worse* when the pitch itself is declared (7 → 23 out-runs, same file §4a).

The second half of the construct is that **the excess is never mixed within a table**. The landed excess
bound only fires on rows that differ from the table's short rung (`overTw > 0`); a table whose every row is
declared at the same value has `overTw == 0` on every row, so the bound is inert and the accumulation runs
to the foot of the page. That is exactly the population in this cluster: `320`, `341`, `marksheet-subject`,
`340`, `403`, `eway-bill` all declare one value per table.

---

## 5. The minimal patch I would try

Invert the law **and** mix the rungs inside one table, with the content floor kept in laid pixels. Five
lines in `DocxWriter.table()`, immediately after the existing rung at **6750**:

```java
// Google lays a declaration one pixel above its own bucket: laid = (round(d/0.75)+1)*0.75.
// Choose d so the laid height alternates about the page's pitch instead of standing above it.
int qLo  = (int) Math.floor(rowHeightTw / 15.0);          // laid members are 0.75*qLo, 0.75*(qLo+1)
int loD  = 15 * (qLo - 1), hiD = 15 * qLo;                // the declarations that lay them
int need = Math.max(rowTwHere, rowLineTw) + ruleTwHere;    // content floor, in laid terms
int pick = (rowResidualTw > 0 && loD >= need) ? loD : hiD; // keep the running residual smallest
rowResidualTw += laidTw(pick) - rowHeightTw;               // twips, carried to the next row
rowHeightTw = pick;
```

with `rowResidualTw` reset to 0 at the top of each table. Simulated on the pitches this cluster carries
(the same four lines, no tuning):

| table | pitch | rows at laid 0.75·q | rows at laid 0.75·(q+1) | mean laid | worst row error |
|:--|--:|--:|--:|--:|--:|
| `320` table 1 | 14.0 | 5 (13.50) | 11 (14.25) | **14.02** | **0.50 pt** |
| `320` table 2 | 13.0 | 3 (12.75) | 2 (13.50) | **13.05** | **0.50 pt** |
| `341` | 13.0 | 16 (12.75) | 9 (13.50) | **13.02** | **0.50 pt** |

A bounded ±0.5 pt sawtooth instead of a +0.5…+1.0 pt ramp: on `320` table 1 that is 0.5 pt at the foot
instead of 16. The mixing is what the last finding names as "the next run's work"; the existing
`ROW_EXCESS_BUDGET_TW` cannot express it because it denominates the excess in **twips** and the law is in
**pixels** — and because it only fires on a row that differs from the table's short rung, so a table declared
at one value (`320`, `341`, `340`, `403`, `eway-bill`, `marksheet-subject`) never triggers it at all.

**Do not** reach for these; all four are measured and refuted in `FINDINGS/`:

* `w:hRule` `atLeast` → `exact` — inert three times (`18-320-IS-TWO-HAND-EDITS…` §1, and the two earlier
  refutations it cites);
* the single-rung snap alone (`18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`) — `320` 54 → 9 (better, not
  clean), `303` swaps `18` for `59`, and **`341` 194 → 302 out-runs and worst 21.4 → 239.1 pt**;
* relaxing `FOOT_ROOM_MIN_TW` to 30 tw — costs `303` two checks (`46`, `59`);
* any one constant per table for `320` — arithmetic, not taste: 14.0 is not a staircase member, so no single
  declaration lays it (`18-LAID-HEIGHT…` §3).

---

## 6. The falsifiable prediction

**If the patch is right, `320_balance_sheet_statutory`'s `18_displacement` `n_out` falls from 54 to 0**
(budget 4), **its `worst_pt` falls from 16.20 to below 1.0**, and the nine residual runs the snap arm leaves
(`Note 12 - Revenue from operations` +4.27 … `1,68,20,450` +3.46, all table 1, tolerance 2.63 pt at 7.5 pt
type) land inside tolerance — because a bounded ±0.5 pt sawtooth never reaches 2.63 pt, where a +1.00 pt
ramp reaches 16 at the foot.

Two companion predictions, each of which can kill the patch on its own:

1. **`341_shipping_manifest` must not get worse.** Its pitch 13.0 is also off the staircase (members 12.75
   and 13.50), so the mixing predicts `n_out` 194 → at most the budget of 16, worst 21.4 → below 2.2. If it
   rises instead — as the snap alone did, 194 → 302 with a 239 pt break — then the content floor is not
   `max(rowTwHere, rowLineTw) + ruleTwHere` and the mixing form is refuted for content-bound tables.
2. **`share5` on `320` must not move: it is 0.00 in `RANKING.csv` today and must stay at or below 1.0.** That
   number is a LibreOffice measurement, and LibreOffice does **not** apply the staircase — it lays the
   declaration. So the patch trades nothing on LO only if the mixed declarations average the pitch, which is
   the whole point of the residual. A `share5` above 1.0 on `320` (or any rise on `341`, `340`, `403`,
   `eway-bill`, `342`, `343`, `29`, `legal-pleading`, `30_mixed`, all of which are 0.00–0.38 today) is a
   ratchet regression and refuses the patch, whatever Google says.

---

## 7. What the other ten are (a refutation, plainly)

The staircase reaches seven of the seventeen. The remaining ten are **not** this construct, and the evidence
for that is in the same records:

* **Line-pitch drift, not row pitch — `price-list-2col-dense-right-aligned` (step 0.05), `legal-pleading-us-01`
  (0.12), `29_dot_leaders_txtpos` (0.47).** Their `dy` ladders are per *line of body text* at 12 pt and 8–9.5 pt
  type — their failing runs are consecutive lines of body text, one ladder step per line, which is what a
  `w:spacing w:line`/`w:before` pitch error produces. The staircase is a `w:trHeight` law; these are a
  different construct on the same page, and neither `320`'s nor `341`'s shape.
* **Block offsets — `335`, `72`, `marksheet-university-consolidated`, `342`, `343`, `363`, `30_mixed`.** Two
  to nine distinct `dy` values with spreads of 0.02–8.46 pt on pages whose medians are within ±1.0 pt: a
  region (header band, totals block, signature block, footer line) displaced as a unit. `72` is the clearest
  case and is already root-caused to something else — a flat 75-twip deficit on the **first row of the
  table**, which probe O showed is a property of row position, not of any declaration
  (`18-LADDER-QUANTISATION-01DEC-fixer.md` §4b). Row-height arithmetic cannot move a block that is off by
  one constant, and a patch that tries will move the page median instead.
* **And the store itself is not fully reproducible.** `purchase-order` is recorded at 46/47 failing only
  `26_text_overlap`, and re-measured on the same engine it is 45/47 failing `26` and `46`
  (`18-320-IS-TWO-HAND-EDITS…` §7). One document, so not a broken store — but it is why "one check from
  clean" is a count of rows, not a promise, and why 17 is an upper bound on documents this construct can
  finish.

**So the honest answer to the question as asked: no single construct explains the group.** The largest one
covers seven documents and is worth doing; the other ten need at least two more constructs, one of which
(`w:line`/`w:before` pitch on body text) has no engine lever the tree does not already know about.

---

## 8. What would refute §4 outright

1. A Google render in which `320` table 1 lays at 14.00 pt from some single declaration — that would mean
   14.0 *is* a staircase member and the law has a finer step than 0.75 pt.
2. A document whose ramp step is not in {0.25, 0.50, 0.75, 1.00, 1.125} — the law's excess is bounded above
   by 1.125 pt, so any larger step is a different mechanism wearing the same verdict.
3. `341` worsening under the mixing patch while `320` improves — then the axis is the content floor and not
   the bucket, and the patch as written is wrong.

## 9. Reproduce

```
cd /scratch/work/CS
python3 tools/p2w-bench/docs-rank.py --print | diff - benchmarks/DOCS-RANKING-GOOGLE.md   # the staleness
python3 - <<'EOF'
import glob,json,collections
rows=[json.load(open(f)) for f in glob.glob('benchmarks/gverify/*.json')]
rows=[d for d in rows if isinstance(d,dict)]
eng=collections.Counter(d['engine'] for d in rows if d.get('status')=='ok' and d.get('engine')).most_common(1)[0][0]
one=[d for d in rows if d.get('status')=='ok' and d.get('engine')==eng and len(d.get('failed') or [])==1]
print(len(one), collections.Counter(d['failed'][0] for d in one).most_common())
EOF
```
