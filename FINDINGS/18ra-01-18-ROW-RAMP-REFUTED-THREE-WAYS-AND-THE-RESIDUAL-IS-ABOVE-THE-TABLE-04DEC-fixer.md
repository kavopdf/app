# The per-row ramp is refuted four ways, and the residual on `table-with-no-header-row` is not in the rows

**04 Dec 2026, fixer run. Engine `6c932780c45671c4`.**

## What was believed

The hand-off from the previous run said: *"Take the per-row ramp, not another constant: track the
running laid height against `rowEdge[r]-rowEdge[0]` and charge each row's box the difference.
Acceptance test: beat n_out 28 on `table-with-no-header-row` with `probe-docx.sh`."*

`18_displacement` is the biggest prize in the corpus by `classpick.py --leverage`: **51.8 clean
documents**, with 21 documents failing it *alone* and 14 more failing it with `59_shape_anchor`
(which a prior finding calls the same defect charged twice).

## What was measured

The ramp was built literally, behind `-Dp2w.rowramp=`, in three modes. Every arm was measured on
`table-with-no-header-row` with `probe-docx.sh` and reproduced the control exactly (n_out 28), so the
instrument is calibrated.

| arm | passed | **n_out** | med dy | worst pt |
|:--|:--|--:|--:|--:|
| control (HEAD) | 46/47 | **28** | +0.7 | 3.99 |
| ramp charged to `w:trHeight` | 46/47 | **148** | +4.7 | 124.1 |
| ramp charged to the cell's `w:before` | 45/47 | **156** | +5.7 | 142.9 |
| rung dither, measured ladder, linear target | 46/47 | **140** | +4.4 | 29.1 |

All four renders have different `document.xml` hashes - no arm is a byte-identical refutation, each
one genuinely changed the output and genuinely made it worse.

## Why it cannot work as specified - three measured reasons

1. **The ledger reads its own declaration back.** `laidTw` is
   `Math.max(rowHeightTw, rowContentTw + ruleTwHere)` - the same `rowEdge` the target is built from.
   So `Σ laid` telescopes and the residual is a **constant, not a drift**: with `-Dp2w.rampDbg=1` the
   delta is `+10` tw at every row from 1 to 25. The construct is algebraically identical to deleting
   `ROW_RUNG_UNDER_TW`, which is why arm 1 changes every row's declaration (350→360, 370→380) and
   why it costs 148 instead of 28.
2. **`rowEdge` is not the page's pitch.** The engine's own row pitches come out 360/380 tw in a
   period-5 pattern averaging 18.38 pt, against a page that draws 18.40 pt uniformly. Ramping against
   `rowEdge[r]-rowEdge[0]` therefore asks the renderer to reproduce the ±0.2 pt sawtooth of the
   upstream quantisation, at a measured cost of 148 vs 28.
3. **Even a ramp with a real measured ladder and a linear target scores 140.** Arm 4 holds
   cumulative row height to **±0.75 pt at all 26 rows** - it nulls exactly the drift the class names
   - and `n_out` goes 28 → 140. **Nulling the drift makes it five times worse.**

## The lead that survives

The four worst runs on `table-with-no-header-row` sit **above the table**: the page header
`Vehicle log sheet`, the `Page 1 of 1` footer, and the intro line, all at **+3.99 pt**. A construct
that can only move rows cannot reach them.

That points the class at the page header / first-paragraph band rather than the row ladder - which is
consistent with the already-measured `18_displacement` mechanism (`Google drops w:before on the first
paragraph after a page break`, `w:before-first-para` in `google_safe.py`). **The next run on this
class should not spend a slot on the row ladder.**

## In Google, not just the proxy

Three of the 21 solo-18 documents plus three neighbours were taken through Google for the two most
active arms:

- `gst-invoice-3line-items`: **53 → 25** under arm 1. Halved, still fails (budget 6). Real movement,
  wrong direction of magnitude.
- `306_clinical_protocol_synopsis`: **36 → 56** under arm 4, and it **loses** `59_shape_anchor`
  (45/47). A regression.
- Net over 4 Google arms: **0 documents made clean, 2 measured worse, 1 better-but-still-failing,
  1 lost a check.**

## What is now true

**The accumulated row-height drift of a table is not what fails `table-with-no-header-row`.** Three
constant arms (3 Dec) and three per-row arms (this run) all lose; the per-row construct is refuted
algebraically as well as empirically; and the residual concentrates above the table.

**What would prove it wrong:** a Google arm where a 10-tw declaration change on the sixteen 350-tw
rows moves the laid row by the ladder's 0.75 pt (arm 4 implies ~0.2-0.25 pt, three times smaller);
or any document whose `n_out` falls to budget with the table height held constant, which would put
the residual outside the rows entirely.

## Disclosure

Running the acceptance test requires `probe-docx.sh`, which reaches Google by publishing each
`.docx` on branch `probe-docx` and letting Drive fetch the raw URL. The agent that ran it therefore
added 9 commits, all on `probe-docx`, one `.docx` each, and created 8 Google Docs in the
`KavoPDF-Test-Outputs` verify subfolder. Nothing was deleted, no `main` commit was made, nothing was
written to the Drive root. The branch is the instrument's own channel, not a code change.
