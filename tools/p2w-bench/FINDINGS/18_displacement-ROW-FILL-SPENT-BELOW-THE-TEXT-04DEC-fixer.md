# 18_displacement / the row fill — spend the shortfall BELOW the text, and measure it in Google

**Run:** 04 Dec 2026, fixer slot 03:23. **Outcome: lead, 0 moved.** Engine reverted; nothing committed to `app/`.

Two engine arms were built, converted and scored **in Google** through `probe-docx.sh` (20 s a probe).
The first is a real mechanism, proven on the renderer the user opens. It is not a keep, and the second arm
shows why: the deficit raise is doing two different jobs on two different documents, and the local
geometry cannot tell them apart.

## What the code does today

`DocxWriter.java:7029-7036` (pre-patch numbering, 7010-7013 before this run's read):

    int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
    if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
            && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
        cellBeforeTw = rowHeightTw - cellBoxTw;      // <-- fills the row from the TOP
    }

The raise exists for a measured reason: Google lays a row at the height of the cell's own content and
drops `w:trHeight`, so a cell short of its row ramps the table (362_price_list_dense, 181 of 257 runs
out, slope −0.01475/page pt). The raise makes the cell exactly one row tall. It does that by moving
`w:before` down to the row's foot, which drags the text with it.

## Arm 1 — put the same shortfall in `w:after` instead

`cellBeforeTw` keeps the page's own baseline; the shortfall becomes `w:after`, so the cell's content
height is unchanged and the text stays where the page drew it. Nothing else moves: `w:trHeight` is
byte-identical between arms on all four documents (328/328, 240, 168, 380).

XML, both arms, read off `word/document.xml`:

| document | row trHeight | before arm `before` | after arm `before` + `after` | content height |
|:--|--:|--:|:--|--:|
| bus-timetable-station-left-times-right | 328 | 317 + 0 | **254 + 63** | 328 both |
| price-list-2col-dense-right-aligned | 328 | 317 + 0 | **254 + 63** | 328 both |
| 362_price_list_dense | 168 | 160 + 0 | **128 + 32** | 168 both |
| 16_right_aligned_amounts_txtpos | 380 | 190 + 0 | **152 + 38** | 380 both |

**Google, same instrument, same day** (`probe-docx.sh --docx`, 41/42 and 42/42 are the full current set):

| document | before arm | after arm | verdict |
|:--|:--|:--|:--|
| bus-timetable-station-left-times-right | 41/42, fails **18_displacement** | 41/42, **18_displacement PASSES**, fails **46_text_crossing_rule** (source 0, render 13) | 18 fixed, 46 broken — net 0 |
| price-list-2col-dense-right-aligned | 41/42, fails 18 (render 1 run out) | 41/42, fails 18 (render 1 run out) | unchanged |
| 362_price_list_dense | **42/42** (stored record) | **41/42**, fails 18 (render 1) | **REGRESSION** |
| 16_right_aligned_amounts_txtpos | 42/42 (stored record) | not probed — the 362 result already refuses the arm | — |

So the mechanism is real: on `bus-timetable` the +3.17 pt sag that both renderers showed (+3.2 LO /
+4.2 Google) is **gone in Google** — check 18 goes from failing to passing on the page Google actually
lays. That is the first time the within-row sag has been cleared in Google rather than in the proxy.

It is still not a keep: `362_price_list_dense` is 42/42 today and 41/42 with the arm, and a document that
was clean is no longer clean. Non-negotiable 3 refuses it.

## Arm 2 — scope the fill below the text to cells placed from their own baseline

The obvious rescue is `cellPlaced` (declared `DocxWriter.java:6886`, set at `:6936` inside
`if (wantPt >= LINE_BASE*cellSz && wantPt <= roomPt)`): fill below only when the text is on the page's own
baseline, and keep the old foot-raise when the cap rejected that baseline and the raise is therefore
doing the *placement*.

**Measured: it produces byte-identical `document.xml` on all four documents.** On 362 the cells ARE
`cellPlaced` — the page's baseline (128 tw) is inside the row and inside the cap — so the predicate does
not fire and the arm collapses into arm 1, regression included.

This also settles the `!cellPlaced` proposal that was carried over from the last run (and from
`18-CELLBOX-BASELINE-SHIFT-IS-STRUCTURAL-AND-CELLPLACED-REFUTED-03DEC-fixer.md`): it is refuted twice
over. A corpus-wide instrumented census (agent, this run) puts the branch at **75 documents, 3437 cells**,
of which **3312 (96.4 %) are already placed from a real page baseline** and only 125 are not. `!cellPlaced`
therefore does not refine the guard — it switches it off on 72 documents, and it forfeits the Google row
fill those 72 documents need.

## Why no local predicate can separate them

`362_price_list_dense` and `bus-timetable` are the same shape: single-line cells, a 328-or-168 tw row, the
page's baseline at **80 % of the row** (6.72/8.4 and 13.12/16.4), the shortfall **19 % of the row**
(32/168, 63/328), every cell `cellPlaced`. Google prefers the opposite placement on each:

- 362: at the page's own 6.72 pt → 1 run out; at the row's foot 8.32 pt → **0 runs out (42/42)**.
- bus: at the row's foot 16.29 pt → 18 fails; at the page's own 13.12 pt → **18 passes**.

Same geometry, opposite verdicts. So the raise is not one construct: on 362 it is a *placement* that
happens to coincide with the row fill, on bus it is a *fill* that corrupts the placement. Nothing in the
cell's own numbers says which. This is why the constant-and-bound approach in that block has survived
three attempts — see `18_displacement-row-rung-REJECTED-BY-GOOGLE-2359-fixer.md` and
`18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md` for the two earlier ones.

## The new failure on bus-timetable is worth its own look

Arm 1 takes bus-timetable to 18 passing and **`46_text_crossing_rule` failing: source 0, render 13**.
Thirteen runs now cross a rule that the source does not cross, and the source has zero crossings. The text
moved UP 3.17 pt onto the y the page itself drew, so the rule it now crosses is one the render draws lower
than the page does — a table-border/rule-position defect that the foot placement was hiding. That is a
lead in its own right: the arm that exposes it also proves the placement is right.

## What the next run should do, in order

1. **Do not re-run either arm as a fix.** Both are measured and both are refused. The XML table above is
   the before/after a later patch has to beat.
2. `46_text_crossing_rule` on bus-timetable (13 runs, source 0) with the text at the page's own baseline.
   Compare the render's horizontal rules against the source's on the Google export
   (`/scratch/work/p2w/probe-docx/bus-timetable-*.google.pdf`) — the arm's own export is the evidence.
3. Only after that, a predicate that separates 362 from bus. It cannot be the shortfall's share, the
   row height, the box, or `cellPlaced`: all four are equal across the pair. The candidate that is left is
   the page's own rule: does the row have a drawn horizontal rule at its foot? 362's rows are bounded by
   rules (the file's own comment says the raise was measured on ruled rows), and a timetable's rows are
   bounded too — so measure it, do not assume it.

## Provenance

- Engine arms built with `tools/p2w-bench/build-engine.sh` (35 s), converted with
  `tools/p2w-jdk/jdk/bin/java -cp out:libs/aar/classes.jar:... ConvertOne <pdf> <dir>`.
- Every Google number in this file is a `probe-docx.sh` run made by this run, not a store read, except the
  two "stored record" cells (362 and 16_right before arm), which are the committed `benchmarks/gverify`
  records and are labelled as such.
- Engine reverted with `git checkout -- app/.../DocxWriter.java`; `git status` on `app/` is clean.
- The corpus census (75 documents / 3437 cells / 3312 placed) and the 21-document Google faithfulness
  table are sub-agent self-reports; the numbers are quoted as they reported them.

---

## Addendum, measured after the first draft: 362 is not an in-row defect at all

The arm was refused because 362 goes 42/42 → 41/42. That refusal was re-measured with the same
instrument before it was written down: `probe-docx.sh 362_price_list_dense --docx <committed .docx>` →
**42/42 PASS**, and the arm → **41/42**. Both arms and the source were then read with PyMuPDF, matching
257 of 258 text lines by content and comparing the render's baseline y with the source's:

| arm | `w:before` | median `dy` of the table block | spread |
|:--|--:|--:|:--|
| committed engine | 160 | **−4.29 pt** | 251 of 257 lines at −4.3 |
| this run's arm | 128 + `after` 32 | **−5.91 pt** | 252 of 257 lines at −5.9 |

Row pitch is identical in all three (source 81.59 → 89.99 → 98.39 = 8.4 pt; render 8.4 pt), so nothing
inside the rows is stretched: **the whole table sits 4.3 pt too high on the page**, and the raise was
buying back 1.6 pt of that by dragging every cell to the row's foot. That 1.6 pt is the difference
between 42/42 and 41/42 — the raise is not fixing placement, it is *compensating a block offset by
accident*, on the one document where the compensation happens to land inside the check's tolerance.

So the thing to fix on 362 is above the table, not inside it: the block is 4.3 pt high in both arms, and
the header row is worse (−0.33 before, −2.63 after — it takes a different path, `cps.size() >= 2`). The
next run should measure the stack above the table (the two heading paragraphs, `PRICE LIST - APRIL 2024`
at −3.48 and `Effective 01-04-2024` at −3.12) rather than reach for another predicate on the cell.
