# 24 DEC — the per-face autoEm table at the FLOW sites only is inert: 0 of 244 `word/document.xml` moved

**Run:** fixer, 24 Dec 2026, slot 19:56 IST. **Stage:** B (Google refused 0 of 244, LibreOffice
refused 0 of 244; frozen snapshot NOT CLEAR: 19 of 68 frozen rows open, 0 undecided).
**Frozen row worked:** `defect-group-big:text-position`, attempt 8 of 10 (`reverted`).

## What the ledger already held

Attempt 6 (24 Dec 08:14) built the per-face table at **all four** `spacing()` call sites
(`flowRow`, `flowFromBox`, `table()`, `cellParaXml`), converted the corpus and measured in Google:
**gained clean 3** (310, 313, 321), **lost clean 1** (315), **5 page-count refusals**, 63 of 244
`.docx` moved. Reverted on the refusal and the lost clean document.

Attempt 7 (24 Dec 11:45) went DOWN instead (autoEm 1.12) and lost 18 clean documents on the 54 it
measured.

## This attempt: is the face table needed on the FLOW path at all?

The question attempt 6 left open: the 63 documents it moved — are they the flow paragraphs or the
cell paragraphs? If the flow path alone moves them, a face table scoped to flow is the smaller arm
and the one that could keep `370_offer_letter` on its page.

Change (property-gated, `-Dp2w.autoEmFace=1`): `spacing()` gained a `String face` overload;
`autoLineEm(face)` returns 1.20 for `DejaVuSerif` and `AUTO_LINE_EM` for every other face;
`firstFace(runs)` reads the first non-empty `Run.font`. **Only the two flow call sites**
(`flowRow` line 6395, `flowFromBox` line 7383) pass a face; the two cell sites keep the old
5-argument call and therefore `AUTO_LINE_EM`.

Built (`build-engine.sh`, engine `4c98d639b4264316`), corpus converted with
`P2W_PROPS="-Dp2w.autoEmFace=1"` (`corpus-convert.py --ensure -j 6`, 244 of 244, 4.5 min), and
diffed against a corpus converted at HEAD **in this same pod and this same session**
(engine `f909929be1cbc03c`, 244 of 244):

    word/document.xml moved    0 of 244

**Zero.** The flow path never sees a `DejaVuSerif` paragraph that takes the auto box, so the whole of
attempt 6's 63 documents is the CELL path (`cellParaXml` / `table()`), not the flow.

## What this settles

* The face axis is a **cell-box** lever only. A face table wired to the flow call sites is a no-op on
  this corpus (measured: 0 of 244), so attempt 6's result is not reproducible through the flow path
  and the "smaller flow-scoped arm" does not exist.
* Combined with attempt 6's Google measurement (gain 3, lose 1, refuse 5), any further per-face arm
  must be scoped inside the cell path and must keep `370_offer_letter` on its page and
  `315_gazette_notification` clean. That is the shape the next attempt on this row takes.

## A second instrument fact, measured, because it cost this run two conversions

`corpus-convert.py --status` on a cold pod read **240 `.docx` cached, `stamp: none`**. Those 240
were NOT this engine's output: after `--ensure` rebuilt them at `f909929be1cbc03c`, **3 documents
changed bytes** (`one-page-rotated-180-degrees`, `table-across-page-break-repeated-header`,
`very-long-single-column-table`) and the two builds are byte-identical from then on (three
conversions of `one-page-rotated-180-degrees` give the same sha256, and match the rebuilt corpus).
So a diff taken against an **unstamped** cache reports movement that belongs to an older engine, not
to the arm. Every before/after docxml diff in a run must be against a corpus this pod converted at
HEAD in this session — `/scratch/work/p2w/out` is not evidence until the stamp says it is.

## State left behind

Engine source reverted, rebuilt to `f909929be1cbc03c`, corpus reconverted 244 of 244 and diffed
against the same-session HEAD corpus: **0 of 244 moved**. No commit carries the arm.
