# THE FILL IS A TRADE AT EVERY DOSE, AND THE ROW'S OWN GEOMETRY CANNOT DECIDE IT

**21 Dec 2026 · fixer (relay, :10 slot) · row `regression:80_gstin_pan_cin_ifsc_table`, attempt 3 of 5**

## What was asked

`pending.py` row 1: `80_gstin_pan_cin_ifsc_table`, share5 2.01 -> **5.41** (+3.40) against the
15 Nov baseline. Attempt 1 (20 Dec) retired the cell fill (`MAX_FILL_TW` 48 -> 0) and measured
5.41 -> 2.01 on the document, refused by `regress.py --check` because six other documents moved.
Attempt 2 was recorded as "the same lever" and refuted. This run asked the question attempt 1 and 2
never asked: **is there a dose, or a row test, that separates the documents the fill helps from the
documents it hurts?** Measured, the answer is no, and the proof is a pair of identical rows with
opposite verdicts.

## The instrument

`MAX_FILL_TW` (DocxWriter.java:655) was made a property for the duration of the probe
(`Integer.getInteger("p2w.maxFillTw", 48)`) and swept. For each dose the six documents attempt 1
named were converted with `ConvertOne` and scored with `p2w.measure_doc`. **The harness reproduces
`benchmarks/RANKING.csv` exactly on all six at HEAD** (5.41 / 77.77 / 8.83 / 24.33 / 9.27 / 13.32),
so these are the gate's own numbers and not a second instrument.

The probe edits were reverted; the tree builds `52aee07e3fb0f26f`, the engine every stored verdict
is current against. `git status` on the engine source is clean.

## The dose curve (share5, LibreOffice render, lower is better)

| document | HEAD 48 | T=40 | T=32 | T=28 | T=0 |
|---|---:|---:|---:|---:|---:|
| **80_gstin_pan_cin_ifsc_table** (the row) | 5.41 | 4.36 | 4.36 | **2.05** | **2.01** |
| itr-computation-with-slab-table | 77.77 | 76.62 | 76.62 | 76.62 | 75.53 |
| salary-slip-corporate | 8.83 | 8.48 | 8.48 | 8.48 | 8.48 |
| marksheet-subject-left-marks-right | 24.33 | 24.33 | 24.33 | 24.33 | **25.52** |
| payslip-label-left-amount-right | 9.27 | **16.07** | **16.07** | **16.07** | **16.07** |
| gst-invoice-3line-items | 13.32 | 13.32 | **14.05** | **14.05** | **14.13** |

Read it as a threshold: 80_gstin's damage is its `deficit 32` group (8 rows) and its `deficit 43`
pair; below 32 the document reaches 2.05. But **payslip is already 6.80 worse at T=40**, the first
dose below HEAD. There is no threshold that improves this row and leaves payslip alone: the
populations overlap, and they overlap exactly.

## The proof: two identical rows, opposite verdicts

Every row that fires the fill, with `cellPlaced` instrumented, from the build's own `-Dp2w.debugFill`:

```
80_gstin_pan_cin_ifsc_table    fired= 50  placed=true H280 box140 d28 x40; H320 box160 d32 x8; H320 box107 d43 x2
marksheet-subject-left-...     fired=  4  placed=true H280 box140 d28 x4
salary-slip-corporate          fired= 48  placed=true H252 box11 d48 x48
payslip-label-left-amount...   fired= 82  placed=true H252 box10 d48 x20; H252 box11 d48 x20; H232 box10 d44 x14; H232 box11 d44 x12
gst-invoice-3line-items        fired= 36  placed=true H184 box10 d35 x18; H184 box92 d18 x12; H220 box9 d42 x6
itr-computation-with-slab...   fired= 70  placed=true H220 box10 d42 x40; H220 box110 d22 x4; placed=false H190 box10 d36 x4
```

* **`H252 before=193 box=11 deficit=48`** — salary-slip, 48 rows, the fill **hurts** (retiring it
  takes 8.83 -> 8.48). payslip, 20 rows, the fill **helps** (retiring it takes 9.27 -> 16.07).
  The same row to the twip. One must be filled and one must not.
* **`H280 before=112 box=140 deficit=28`** — 80_gstin, 40 rows, the fill **hurts**
  (5.41 -> 2.01). marksheet, 4 rows, the fill **helps** (24.33 -> 25.52). The same row to the twip.

So no test on the row's declaration separates them: row height, before, box, deficit, deficit as a
share of the row, or `cellPlaced` are identical across the two verdicts. The quantity that differs
is **the source page's ink at the row's foot** — whether the page drew its cell text at the row's
bottom (fill it) or at the cell's own measured baseline (leave it). The writer does not model that,
which is why the fill is a coin toss it cannot call, and why every dose is a trade.

## The defect the sweep found in the code

`DocxWriter.java:10332` documents a guard that the condition does not implement:

> *"Where cellPlaced is true the before/box pair came from a measured baseline inside the row, and
> the remaining 'deficit' to w:trHeight is the page's own slack above and below that text, not a
> shortfall the writer may spend."*

The condition at `:10371` tests `vspan`, emptiness, `rowTwHere`, `cellBoxTw`, `rungToPitch`,
`deficitTw` and the quarter-of-row bound — **and not `cellPlaced`**. Measured on the six documents,
the fill fires on placed cells almost exclusively (80_gstin 50/50, salary 48/48, payslip 66/82,
gst-invoice 36/36, itr 66/70). The block therefore spends the page's own slack, which is precisely
the harm the comment says it exists to avoid, and the 08 Dec regression that produced that comment
(`35_four_typefaces_one_page` 2.19 -> 9.10) was closed by a bound, not by the guard described.

**This is not the fix, and it must not be landed as one.** Adding `!cellPlaced` retires the fill for
almost every row — it is T=0 — which is the trade above: payslip 9.27 -> 16.07, marksheet
24.33 -> 25.52, gst-invoice 13.32 -> 14.13. It is recorded here as a defect of the *comment*: a
sentence describing a guard the code does not have is the same disease as a number that does not
describe the thing it is printed against.

## What the next attempt must do (attempt 4 of 5)

Do not tune `MAX_FILL_TW` again, and do not rebuild `!cellPlaced` — both are measured dead ends on
this row. The remaining arm is the one this sweep points at: **a per-row test against the source
ink**, not the declaration. The writer holds the source text positions (`wantPt`, the placed
baseline at `:10230`); a fill licence can ask whether the source drew anything between the cell's
own baseline and the row's foot — if it did, the row is genuinely short and must be filled; if it
did not, the space is the page's slack and the cell must stay where the page put it. That test is
document-independent and is the only quantity measured to differ between the two verdicts above.

## Honest status

No document became clean, no share5 fell corpus-wide, and the engine is unchanged. What this run
produced is the measurement that stops the next four runs rebuilding the same dose: the fill family
is closed at every threshold, the separation is proved impossible on the row, and the direction that
is left is named.

---

## Lead left on row 2 (`regression:14_stamp_chars_positioned_td`, 0 attempts) - NOT an attempt

Read this before starting row 2, so the first attempt does not spend itself on the wrong question.

Measured at HEAD: share5 **6.84** (`p2w.measure_doc`, matches RANKING.csv), 36/42 in Google,
failing `04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy, 59_shape_anchor,
60_text_column_right_edge`. The visual diff is one thing: the diagonal stamp.

* Source (`fitz`, page 1): `SUNRISE FASTENERS` at `dir=(0.99255, 0.12187)`, i.e. **7.00 deg
  clockwise**, bbox origin `(259.3, 406.7)`; `QUALITY ASSURED` the same angle at `(267.6, 444.3)`.
* Our `.docx` already emits it as a rotated textbox and the **angle is right**:
  `<a:xfrm rot="420000">` (= 7.000 deg), anchored at `posOffset x=3300792 y=5396924` EMU =
  `(259.9, 425.0) pt` against the source bbox top of 406.7 pt.
* **LibreOffice renders that textbox unrotated** - the LO render shows the stamp flat and about
  18 pt low, which is exactly the `18_displacement` / `59_shape_anchor` signature on the LO side.

So the first question on row 2 is not "does the writer rotate the stamp" (it does, correctly) but
"which renderer honours `a:xfrm rot` on a `wps:wsp` textbox with `behindDoc=1` and `wrap=none`".
Test `01_stamp_rotated_15deg_upright` in the same harness before touching the writer: if LO renders
that one rotated, the difference is in this shape's other attributes (`behindDoc`, `wrap`, the
`w:txbxContent` line box) and not in `rot`. Do not change the angle, and do not fall back to
positioned characters - the source's per-character positions are already resolved to one line at
7.00 deg, which is the better construct.

---

## Independent verification (21 Dec, second agent, fresh clone, own build)

A separate agent cloned the repository, fetched the corpus, built the engine and re-ran the whole
sweep with its own instrument. **All 30 cells of the dose table reproduce to the hundredth**, plus
the intermediate doses it added as a stricter test, and its HEAD values equal `RANKING.csv` on all
six documents. It also rebuilt the firing-row table by copying the engine sources outside the clone
and printing `rowHeightTw / before / box / deficit / cellPlaced` itself: both "identical row,
opposite verdict" pairs are real on its instrument too, and it confirmed statically that the
condition at `:10371` does not test `cellPlaced`.

It corrected one sentence of this file: payslip's firings are **66 of 82 placed**, not 82 of 82 -
16 are `placed=false`. Corrected above. That makes the missing-guard defect *narrower and more
interesting*: the fill spends the page's slack on placed cells for five of the six documents, and on
16 guess-cells in payslip, which is the population the comment says the raise exists for.

It also measured that the `.docx` bytes are not stable (four distinct SHA-256 over six conversions of
one document, because `ConvertAll` calls `ReadingOrder.apply(r)` and `ConvertOne` does not) while the
**score** is: 5.41 on three HEAD repeats and identical T=0 values twice. So the numbers above are
reproducible, not luck - and a future run must not read a byte diff between two builds as a document
change.

## Row 2's question, answered (21 Dec, second agent, measured)

`regression:14_stamp_chars_positioned_td` renders its 7.00-degree stamp flat in LibreOffice, and the
cause is not this engine's XML. Measured on LibreOffice 7.4.7.2: `a:xfrm/@rot` rotates the **shape
geometry** but the text of a `wps:wsp` text box is laid out in a separate Writer text frame that the
rotation never reaches - a red-filled box at 7 degrees measures 251.1 x 23.0 pt (predicted 252.0 x
53.4) while the text inside it stays at `dir=(1,0)`, +0.000 deg. LibreOffice cannot round-trip a
rotated text box through DOCX at all: an ODT frame with `draw:transform="rotate(...)"` renders at
-7.000 deg, and the same document exported by LibreOffice to DOCX and re-imported renders flat.

**23 of 24 emitted variants fail**, including `behindDoc="0"`, `wrapSquare`, no wrap element,
`bodyPr wrap/anchor/rot`, `wp:inline`, `mc:AlternateContent` with a VML fallback, three VML rotation
encodings, `wpg:wgp` group rotation and `w:textDirection`. The only construct that renders at 7
degrees is a **picture** (`pic:pic` with the same `a:xfrm rot`) carrying the stamp pre-rendered as a
PNG - which trades real text for image ink and is therefore not a fix this pipeline may make: it
makes the stamp unselectable, unsearchable and uneditable, and it is exactly the "construct Google
ignores / text lost" trade the non-negotiables forbid.

**Consequence for the pending list, and it is not small:** this document's LO-side `share5` gap is a
LibreOffice import limitation over a construct that is correct in the file. Any `[regression]` row
whose whole delta is a rotated text box cannot be closed by a text construct, and a run that keeps
trying will burn five attempts proving it. Check the next such row for `a:xfrm rot` before working it.

## The run's own clock is still short (open finding, re-measured)

`report.py` printed **"slot 00:22 → running IST · 29 min"** for a run that claimed at 00:17 IST and
wrote this file after 02:15 IST. The header is the tool's number and the report copies it, but the
truth is about four times larger. This is `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`
still open: the window is restamped, so every report understates its own duration. Nothing in this
run fixed it, and it is worth a run of its own - a slot that looks 29 minutes long is a slot the next
cron will judge as having done very little.
