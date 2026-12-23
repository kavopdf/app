# What can lower the LAID row height on a content-filled uniform grid — ranked constructs

**Read-only synthesis, 23 Dec 2026. No build, no engine change, no Google call.**
Sources are the four files supplied for this run, cited by filename. Every number below is printed
in one of them; arithmetic that combines them is shown.

Files read:

- `18-displacement-STEP-IS-0.50PT-PER-ROW-EXACT-01DEC-fixer.md` (below: **01DEC**)
- `23DEC-18-DISPLACEMENT-MECHANISM-CENSUS-THE-FACE-BOX-LEVER-CLOSES-4-NOT-44-23DEC-subagent.md` (below: **CENSUS**)
- `23DEC-THE-DECLARATION-DITHER-LAYS-AT-THE-SAME-BUCKET-AND-MOVES-NOTHING-23DEC-fixer.md` (below: **DITHER**)
- `TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md` (below: **28NOV**)

---

## 0. Two things the four files jointly establish, and one they do not

**0.1 A uniform grid cannot lay at 13.0 pt at all.** Google's staircase returns multiples of 0.75 pt
(`laid = (round(d/0.75)+1)*0.75`, DITHER). 13.0 is not a multiple of 0.75. Recomputing every
declaration the files quote through that formula reproduces their numbers exactly:

| declared (tw) | declared (pt) | laid (tw) | laid (pt) | source |
|---:|---:|---:|---:|---|
| 247 | 12.35 | 255 | **12.75** | the bucket DITHER computes as `dBelow` |
| 250 | 12.50 | 270 | 13.50 | DITHER: "`laidTw(250) = 270` — the same bucket" |
| 260 | 13.00 | 270 | 13.50 | DITHER: "`laidTw(260) = 270`"; 01DEC |
| 262 | 13.10 | 270 | 13.50 | DITHER: "`laidTw(262) = 270`" |

So the only laid heights within reach of a 13.0 pt pitch are **12.75** and **13.50**. A single uniform
laid height is therefore wrong by ±0.25/0.50 pt per row and cannot clear the check: for 6.2 pt text
`tol = clamp(0.35*6.2, 1.5, 4.5) = 2.17 pt`, so a uniform 13.50 crosses tolerance at row 5 and a
uniform 12.75 at row 9 (0.25*9 = 2.25 > 2.17), and with 12 runs per row and 304 matched runs
(01DEC, CENSUS) the count budget is `max(2, ceil(0.05*304)) = 16` runs — 17 rows × 12 runs is 204.
**The target is not a lower uniform laid height; it is alternation.** Exactly 13.0 per row is
reachable only as the 2:1 mix of 12.75 and 13.50 (2×12.75 + 13.5 = 39.0 = 3×13.0); a 1:1 mix gives
13.125. That is precisely the cycle DITHER built — eight cycles of (255, 270, 255) plus one row,
"25 rows lay at 6500 tw against the page's 6500" (6500 tw = 325 pt = 25 × 13.0).

**0.2 The 12.75 bucket has never been requested.** This is the sharpest gap in the four files.
- DITHER *computed* `dBelow = 247` and then **emitted 262 on every row**: "the arm declares 262 on
  every row, not 247".
- 01DEC probe A lowered `w:trHeight` to **250** — which the staircase maps to 270, the *same* bucket
  as 260. It is not a test of the lower bucket.
- 28NOV v3/v4 moved `w:trHeight` by +5 and −4 tw (324, 332 on a 328 declaration) — same bucket.
- Nothing in the four files declares a `w:trHeight` at or below 247 tw.

So "Google cannot lay a row lower" has been inferred, never tested. Both DITHER and 01DEC explain the
null result by a *content floor* (DITHER: "`dBelow = 247` is under the row's own line floor, `okBelow`
is false"; 01DEC: "Google's content height is 13.5 pt against a 13.0 pt floor"), but **the staircase
alone explains the same null result** — 262 and 260 and 250 all round to 13.5. The content-floor story
is not yet separated from the staircase, and the separating test is cheap.

**0.3 What the four files do *not* establish.** That 341's rows are content-filled. 01DEC asserts it
from probe A/B; CENSUS records 341 at `step` 7.72 pt — but that is the median gap between distinct
`|dy|` levels in the stored **worst-40 out-run list** (CENSUS §0: `out_runs` is "the top 40 by `|dy|`";
341 is marked `T`), not a per-row pitch, and must not be quoted as one. 01DEC's own per-row scan gives
the real step: **+0.50 pt, `min == max` in every row, 25 of 25 rows**. Treat 0.50 as the pitch and
7.72 as a store artefact.

---

## 1. Ranked constructs (at most 4)

### 1 — Emit a declaration inside the 12.75 bucket (≤ 247 tw), then let the existing dither alternate

**Lever.** `w:trHeight w:val = 247` (or the DITHER's own `dBelow`), and the engine gate that refuses it:
`okBelow` is false because `rowLineTw = 252` (01DEC's `P2WTBL` trace: `rowH=260 rowTw=260 rowLine=252
exact=true`) is above `dBelow = 247` (DITHER). The change is to the row's line floor, i.e. to the
engine quantity that gates the below bucket — **not** to the cell's `w:before`/`w:line`, which is
already far below the edge: 341 declares `w:before="165" w:line="9" exact` (01DEC), 8.7 pt = 174 tw,
already under 12.375 pt, and Google still lays 13.5.

**Document it would move.** `341_shipping_manifest` (25 rows, pitch 13.0 pt, 24 of 24 source gaps —
DITHER). Reach if it works: the **59** documents that "carry a uniform `w:trHeight` grid that Google
lays off the declaration, and all 59 fail `18_displacement`" (DITHER), and within the sole-failure 44
the row-quantised half of bucket (b) — CENSUS §5.2 splits (b)'s 20 into 9 documents with a step
≤ 0.060 em (the face-box lever's) and **11 with 0.061–1.245 em**, of which 341 is the extreme at
1.2452 em.

**Measurement that proves it.** `probe-docx.sh` (25–36 s per probe, 01DEC) on two cells:
(a) `trHeight` 247 with `hRule` unchanged, no dither — read the per-row laid pitch out of the Google
export: **12.75** means the below bucket is real and the content-floor story is dead; **13.50** means
Google's row height is not declaration-driven and construct 2 is next. (b) the full DITHER pattern at
a `rowLineTw < 247` gate — success is the foot of the table at 325 pt of span with the cumulative `dy`
at the last row near 0, against today's +9.24 pt accumulated excess (28NOV) and worst run +20.03 pt
(01DEC base). Then `regress.py --check` over the 59 to catch the DITHER's own regression
(`table-across-page-break-repeated-header` 45/47 → 44/47).

**Why it ranks first.** It is the only construct in the four files that can produce exactly 13.0, it
needs no new mechanism (the arm exists and is scoped — DITHER), and its null result is as valuable as
its success: it is the only test that separates "content-filled" from "staircase rounding", and every
other construct's value depends on which of the two is true.

### 2 — Change the width of the row's own rule, keeping the strokes

**Lever.** `tblBorders` is `single sz="3"` = 0.375 pt on all six sides, `insideH` included, on 341
(01DEC). Emit `sz="1"` and `sz="6"` variants with the strokes present.

**Document it would move.** `341_shipping_manifest`, and whatever else in the 59 declares a rule.

**Measurement that proves it.** If the laid pitch scales with `sz`, the rule is the term that sets
Google's row height and the correction belongs in the row's declaration, not in `w:trHeight` (01DEC's
own ordering: this is its remaining candidate #1). The supporting signal, entirely inside the four
files: the four measured excesses are +0.10 at 16.40 pt pitch / 8 pt text, +0.13 at 18.40 / 8 pt,
+0.50 at 13.00 / 6 pt (28NOV) — and **all three of those documents declared `tblBorders` all `nil` and
`tblCellMar` all zero** (28NOV, "What was not measured"). 341 is the only bordered document in the
set and carries the largest excess. 28NOV states plainly that nothing separates font size from row
count from declared line box; `sz` is the untested fourth variable. Do **not** test this by removing
the borders: 01DEC probe C did, the geometry collapsed (`59_shape_anchor` 302 → 50, 45/47), so removal
is not a clean read of the border.

### 3 — `w:hRule="exact"` instead of `"atLeast"`

**Lever.** The declaration is `<w:trHeight w:val="260" w:hRule="atLeast"/>` — "a **floor**, not a
height" (01DEC). `exact` makes the same number a ceiling.

**Document it would move.** All 25 rows of `341_shipping_manifest`, then the 59.

**Measurement that proves it.** Same numeric value, rule flipped, one probe: does the laid pitch change
at all? Nothing in the four files has tested `hRule` — every probe varied the value, never the rule
(01DEC A: 260→250; 28NOV v3/v4: ±tw; DITHER: 260→262).

**Caveat that keeps it third.** Even if `exact` binds, an exact 13.0 is off-staircase: it lands 12.75
or 13.50 *uniformly*, and §0.1 shows a uniform landing fails (row 5 or row 9). `exact` is only useful
as the delivery mechanism for construct 1's alternation, not as a fix in its own right.

### 4 — Zero the cell margins (`w:tblCellMar` top/bottom)

**Lever.** The vertical space a row carries besides `before + line`.

**Document it would move.** `341_shipping_manifest` / the 59.

**Measurement that proves it.** With `before`, `line` and `trHeight` held, do the margins go to 0 and
does the laid pitch fall with them? This is untested: 28NOV records that all three of its documents
already declared `tblCellMar` all zero, so the lever has never been *varied*. Whether 341 declares
non-zero margins is **not stated** in the four files — the first step is a one-line read of
`word/document.xml`, and if 341's margins are already zero this construct is a no-op and drops out.

### Considered and not ranked

- **Splitting the table.** Per-row pitch is untouched by row count, and every table top re-charges the
  one-time term: 01DEC measures the constant at **−4.61 pt at the table's first row**, so splitting
  adds offsets rather than removing them. CENSUS's `two-tables-stacked-with-no-gap` is itself in
  bucket (a) at med 14.5 pt.
- **`w:tblLayout` / fixed layout.** A width lever; nothing in the four files connects it to row height,
  and 01DEC probe C shows that when the table's geometry moves, the pitch does not (`+0.0362*y` slope
  unchanged in probe B despite a whole-distribution shift).

---

## 2. Already refuted — do not spend another run

| construct | file | the number that refutes it |
|---|---|---|
| Lowering the declaration on a content-filled grid (the dither) | DITHER | declared **262 on every row**, not 247, because `dBelow = 247` < `rowLineTw`; `laidTw(262) = 270 = laidTw(260)`; Google clean **28 → 28**, gained 0, and one regression `table-across-page-break-repeated-header` **45/47 → 44/47** (the file's title records this as "lost 1"; its summary row reads 0/0 — a discrepancy inside the file) |
| The 10-twip rung / `FOOT_ROOM_MIN_TW` | 01DEC | probe A: `trHeight` **260 → 250 for all 25 rows**, page laid identically — span 26.50, med +1.03, worst +20.03, bottom-of-page dy +7.69 → **+8.19 (0.5 pt worse)** |
| `ROW_RUNG_MAX_ROWS` as the reason the rung is absent | DITHER | 341 has **25 rows > 10**, and independently `laidTw(250) = laidTw(260)` |
| `w:trHeight` as a pitch control at all | 28NOV | v3 (+5 tw) and v4 (−4 tw) both render **16.497**, span 659.88, last row 754.07 — identical to v0 |
| Reducing `w:before` | 28NOV | v5 (−4 tw) identical to v0 (**16.497 / 659.88 / 754.07**); `bm10` on 341, `before −10 tw` = −0.50 pt/row, export **identical**, span **570.52 both**, first row 14.28 both |
| `w:before` 165→0 + `w:line` 9→252 exact | 01DEC probe B | slope unchanged at **+0.0362\*y**; the distribution shifted, the pitch did not |
| The natural-line-box rewrite (`before 88 / line 240`) | 28NOV v2 | pitch **16.500** (unchanged from v0's 16.497) and first row **+11.51 pt** — "Do not build it" |
| Paragraph-mark font size | 28NOV v7 | 6 pt mark renders **16.497 / 659.88 / 754.07**, identical to v0 |
| `w:line="0"` | 28NOV v8 | read as single spacing — pitch **22.468** |
| `tblBorders` → `nil` | 01DEC probe C | geometry collapses: span **298.25**, med **−7.72**, `59_shape_anchor` **302 → 50**, fails **45/47** |
| `PdfToWord.rowTopPt = rowEdge[0] − 0.8f*lastPitch` | 01DEC | emitted `.docx` **byte-identical** under 0.8f and 1.0f, **0 bytes differ**; `0.2 × 13.0 = 2.6 pt`, not 3.28, and the sign is backwards; `0.8f` is `DocxWriter.LINE_BASE` |
| The per-line face-box lever (`AUTO_LINE_EM = 1.15` → typo box) | CENSUS | ceiling **4 documents** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `legal-pleading-us-01`); 341's step is **1.2452 em**, row-quantised; Arial/TNR delta **−0.0001 em** = no-op |
| "The excess is a constant floor / a 16.5 pt clamp" | 28NOV | refuted by the manifest: **+0.10 at 16.40, +0.13 at 18.40, +0.50 at 13.00** — not a constant |
| "Google adds 0.1–0.5 pt per row to every table" | 28NOV | `table-inside-two-column-page` reproduces its **11.8 pt** text pitch exactly (11 of 16 gaps), because its rows are taller than its text pitch |
| The row-height family / foot gap / `w:after` arm as a whole-class fix | CENSUS §5.1–5.2 | one-time quantities cannot straighten a gradient: bucket (b) is **20 documents** and 11 of them accumulate at a **per-row** pitch |

---

## 3. The one construct to spend the next run on

**Construct 1 — declare a row height inside the 12.75 bucket (≤ 247 tw) and read the laid height
back.** Concretely: force `okBelow` true by putting the row's line floor below 247 tw (today
`rowLineTw = 252`), emit `247` on the "below" rows of the existing DITHER pattern, and score the
Google export per row.

Why this one:

1. **It is the only untested bucket.** Every declaration the four files have ever emitted — 260, 250,
   262, 324, 332 — rounds to 13.5. Not one lands in 12.75. The conclusion the two 23DEC/01DEC files
   draw ("the next one has to lower the row's content line, not the declaration", DITHER) rests on a
   content-floor premise that the staircase alone also explains; this is the one probe that decides
   between them, and it costs 25–36 s.
2. **It is the only construct that can hit 13.0 exactly.** §0.1: no uniform laid height can, and the
   2:1 alternation is already built and already arithmetically correct (6500 tw for 25 rows).
3. **Both outcomes are worth the run.** 12.75 → the class opens on 341 and the 59, and the content
   story is retired. 13.50 → Google's row height is not declaration-driven at any value, which closes
   the entire declaration family and promotes construct 2 (`sz`) to the next spend with its hypothesis
   sharpened rather than guessed.
4. **Its risk is bounded.** The rows carry 6.2 pt text (01DEC) against a 12.35 pt line floor, so a
   smaller line box cannot clip the content, and `hRule="atLeast"` grows the row back if Google
   disagrees (DITHER's own backstop).

---

## 4. Confidence

High on §0.1 (the staircase formula is in DITHER and reproduces every quoted number) and on the
refutation table (each row is a quoted measurement). Medium on the ordering of constructs 2–4: the
`sz` signal is a correlation across documents that differ in font size as well as in borders, which
28NOV explicitly says it could not separate. Low on construct 4, because whether 341 declares non-zero
`tblCellMar` is not stated in the four files.
