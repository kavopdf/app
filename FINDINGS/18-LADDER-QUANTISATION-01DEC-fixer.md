# Google renders a table row at the nearest multiple of 0.75 pt to its `w:trHeight`, and that is why `18_displacement` accumulates

**Measured 01 Dec 2026, fixer run 17:55 IST. Engine `2d7332b40254490c` (tree unmodified, nothing under
`app/` changed, nothing committed for the engine). One document: `72_bank_statement_no_rules_right_amounts`.
Thirteen probe `.docx` files, each a byte-level edit of the engine's own output, each rendered by Google Docs
(create Doc → export PDF) and read back with PyMuPDF. No LibreOffice number is used anywhere below.**

## 0. The answer in one paragraph

Google does not lay a table row at the `w:trHeight` the file declares. It lays it at **the nearest multiple
of 0.75 pt (15 twips)** to that declaration. A page whose row pitch is *on* that ladder is laid exactly; a
page whose pitch is off it is laid on the nearest ladder point, **always on the same side**, so the error is
the same on every row and **accumulates down the table** until the tail leaves `18_displacement`'s
`clamp(0.35*size, 1.5, 4.5)` pt tolerance. `72_bank_statement` has a 17.00 pt pitch: 340 tw is not a
multiple of 15, Google rounds every row up to 17.25 pt, and 17 rows of +0.25 pt is +4.25 pt. Declaring the
rows so the ladder points **alternate** around 17.00 keeps the error bounded at ±0.25 pt instead of summing.
Measured on 72: `max|dy|` 3.42 → 0.83 pt and **41/42 → 42/42**.

## 1. The engine already asks for the right y

A `p2w.debugCell` dump (added for this run, reverted) of the placement branch at
`DocxWriter.java:6900-6920` prints, for every placed cell, the page's own baseline (`cellBaseY`), the row
top, and the baseline the declared `before + LINE_BASE*box` will produce:

    CELLDBG placed r=1 c=0 sz=8.6 baseY=186.0 rowTop=172.4 want=13.6 room=17.0 rowH=340 rowLine=215
                  box=170 before=136 cap=170 applied=136 finalBase=186.0 dBase=0.0

`dBase = 0.0` on every one of the 17 rows. **The request is correct to a hundredth of a point.** Whatever is
wrong is in what Google does with the declaration, not in what the engine asks for. This kills every
"the cap / the clamp / the request is wrong" hypothesis in one measurement, including the one the 01 Dec
08:06 fixer run left open (`18-DISPLACEMENT-IS-TWO-CONSTRUCTS...` §5).

## 2. The law, on five points

One declaration changed per probe — `w:trHeight w:val` on the 17 data rows of 72 — nothing else. Row pitch
read from the y of the `DD-MM-YYYY` runs in the Google export.

| declared trHeight | declared pt | Google's row pitch | nearest 0.75 multiple |
|:--|--:|--:|--:|
| 335 tw | 16.75 | **16.50** | 22 × 0.75 = 16.50 |
| 340 tw (engine) | 17.00 | **17.25** | 23 × 0.75 = 17.25 |
| 345 tw | 17.25 | **17.25** | 23 × 0.75 = 17.25 |
| 350 tw | 17.50 | **17.25** | 23 × 0.75 = 17.25 |
| 355 tw | 17.75 | **18.00** | 24 × 0.75 = 18.00 |

All five are the nearest ladder point, and 355 is the point that separates "nearest" from "floor": floor
predicts 17.25, measured 18.00. Source pitch is 17.00 throughout.

**The corollary that matters for the class: 17.00 pt is not on the ladder, so no single `trHeight` makes
Google lay a 17.00 pt row.** 340 gives 17.25 (+0.25 every row) and 335 gives 16.50 (−0.50 every row). The
error is not the problem; its **constant sign** is.

## 3. Alternating the ladder points bounds the error — measured, and the check goes green

Probe F: header `trHeight` 360 → 435 (see §4) **and** the 17 data rows cycling 340, 340, 335 (two rows at
17.25 and one at 16.50 — mean exactly 17.00).

| | `max abs(dy)` vs the source PDF | check |
|:--|--:|:--|
| engine output (base) | **3.42 pt** | 41/42, `18_displacement` FAIL |
| probe F | **0.83 pt** | **42/42 PASS** |

Per-row dy on probe F is a sawtooth that never grows: `-0.33, -0.58, -0.83, -0.33, -0.58, -0.83, …` over all
17 rows. Tolerance at 8.5 pt is `clamp(0.35*8.5, 1.5, 4.5)` = 2.98 pt, so 0.83 pt is inside it and no run is
out. Probe E (1:1 alternation, mean 16.875) was the refutation arm and moved the wrong way — `max|dy|` 5.42 —
which is the model predicting itself: −0.125/row × 17 rows on top of the header's −3.42.

## 4. The header row is a second, separate defect — a flat 75-twip deficit, and `before`/`line` are not the cause

On 72 the header row is declared `trHeight` 360 (18.00 pt) with `w:before="348"` and `w:line="12"
`w:lineRule="exact"`, and Google lays it **14.25 pt** — 3.75 pt (75 twips) short, which is what puts the first
data row 3.42 pt high before any accumulation begins. Six probes, one field each:

| probe | change to the header row | row as laid |
|:--|:--|--:|
| base | — | 14.25 pt |
| D | `trHeight` 360 → 435 (+75) | **18.00 pt** |
| G | `w:before` 348 → 423 (+75) | **18.00 pt** |
| I | `trHeight` 360 → 361 (+1) | 14.25 pt |
| J | `trHeight` 360 → 359 (−1) | 14.25 pt |
| M | `w:before` 348 → 273 (−75) | 14.25 pt |
| K | `w:before` 348 → 0 **and** `w:line` 12 → 170 | 14.25 pt |

All six fit one rule — `row = quantise_0.75(max(trHeight, before+line)) − 75 tw` — and every one of them
refutes a cheaper explanation:

* I and J: it is not a rounding of `trHeight`; ±1 twip is invisible, so the +75 in D is a threshold, not a slope.
* M: it is not proportional; −75 in `before` does nothing, so 14.25 pt is a **floor**, not a subtraction that
  scales.
* **K is the one that matters: setting the header's `w:before` and `w:line` to exactly a data row's (0 and 170)
  does not move it.** So the 75 twips are **not** in `before` or `line`, which was the obvious guess and is now
  excluded. What is left in the header cell that a data cell does not have is `w:b` (bold), `w:sz 17` at bold
  metrics, and the fact that it is row 0.

That is the next run's first measurement and it is cheap: three probes, about two minutes each. It is worth
more than the ladder fix — it is 3.42 of the 3.42 pt that 72 fails on.

### 4b. Two more probes, and two agents: the deficit belongs to the row's POSITION

| probe | change | result |
|:--|:--|:--|
| N | `<w:b/>` deleted from the header row's five runs, nothing else | **14.25 pt — bold REFUTED** |
| O | the header `<w:tr>` block duplicated verbatim and inserted as row 1 | the first data row moves down by **exactly 18.00 pt** |

O is the decisive one. The copy carries the same `w:trPr`, the same `w:before="348"`, the same `w:line="12"`,
the same bold, the same cells — and it costs its full declared 18.00 pt, while the original costs 14.25. So the
75 twips are a property of being **the first row of the table**, not of the row's content, its spacing or its
weight. That also kills the "content-driven" reading I had written here before O was run.

Two agents were deployed on this and both top candidates are now excluded by facts already in hand:

* **Agent A** (XML diff, `FINDINGS/…` and `/scratch/output/header-row-diff.md`): exactly one element is present
  in the header and absent from all 17 data rows — `w:b` — and probe N refutes it. Its second finding stands and
  matters: both rows are *exactly saturated* (`348+12 = 360 = trHeight`; `170+170 = 340 = trHeight`), so no
  function of `(trHeight, before, line)` can produce a row-local −75.
* **Agent B** (public OOXML/Docs record): first candidate was `w:tblBorders/w:top` at `w:sz="30"` = 3.75 pt
  booked inside row 1. **This table's `w:tblBorders` are `w:val="nil"` on all six sides**, so that is excluded
  before it is tested. Its second candidate — Google's importer treating row 1 as a header and never writing a
  `minRowHeight` for it — is the live one, and its third (a shifted top edge rather than a shorter row) is
  excluded by probe O, which compares two rows with identical within-row spacing.

**Next probe, with its prediction written first:** set `w:trPr/w:tblHeader` on row 1 (a one-field change; it is
absent today). If the header role is what suppresses the floor, the row goes to **18.00 pt** and the first data
row moves down **+3.75 pt** with every pitch unchanged. If it stays 14.25, the role is not it and the remaining
difference is the position itself, which no XML field names.

**What is NOT established:** whether the −75 tw is a property of every header row or of this one. `pD` shows
that declaring `trHeight` 75 twips above the intended height corrects this row, but one document cannot tell a
law from a coincidence, and a −75 constant written into the engine on this evidence would be exactly the kind
of unmeasured guess this file exists to prevent.

## 5. What this is worth, and why it cannot land in this slot

The ladder rule is general, not a 72 special case, and its blast radius is large: across the 144 corpus
`.docx` that carry a table, **128 have at least one `w:trHeight` that is not a multiple of 15 twips, and
2059 of 2394 rows (86 %) are off-ladder.** The commonest remainders are 5 tw (1045 rows, the +0.25 case 72
is in) and 10 tw (743 rows, the −0.50 case). So this is a corpus-wide change to the row-height declaration,
and the commit gate needs the whole corpus re-measured on the new engine: `score-slice.py` is ~43 minutes
on its own (`pod-prep.sh` step 10), before `rank.py` and `regress.py --check`. That is the slot, and it
leaves nothing to build or Google-measure with. Recorded as a **lead**, not a kept change, and the reason is
a measured cost, not a shrug.

## 6. What the next run should do, in this order

1. **Header first, ladder second.** The header's −75 twip deficit is 3.42 of the 3.42 on 72 and it is
   unmodelled. Find the term: the header paragraph differs from the data rows in `w:before` (348 vs 170),
   `w:line` (12 vs 170) and bold. Change one of the three at a time — `w:line` 12 → 170 with `before` 348 → 0
   is the single most informative, because it makes the header a data row.
2. Then the ladder alternation, as a residual tracker: for each row take `lo = 15*floor(want/15)` and
   `hi = lo + 15`, and pick the one that keeps the running residual smallest. On-ladder pitches are
   untouched, so 16 documents and 335 rows do not move at all.
3. The gate is the cost, not the code. A run that wants to land this must start `score-slice.py` in its
   first 10 minutes or it will not have a stamped table by minute 75.

## 7. Method note — the Google loop is 3 calls and it works

`upload(path=/scratch/output/gv/<n>.docx, tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")` →
`GOOGLEDRIVE_CREATE_FILE(name, mimeType="application/vnd.google-apps.document",
file_to_upload={name, mimetype, s3key}, parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij")` →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId, mimeType="application/pdf")`. The export lands at
`/scratch/downloads/composio/<name>.pdf` and is read with PyMuPDF. Thirteen probes ran in this loop inside this
run, each about 40 s end to end. **The `.docx` side is measurable in Google in a slot** — pending item #1
("cannot reach drive for a NEW engine output") is stale as of 26 Nov and is closed by this run's evidence.
The probe Google Docs created here are deleted; nothing else in Drive was touched.
