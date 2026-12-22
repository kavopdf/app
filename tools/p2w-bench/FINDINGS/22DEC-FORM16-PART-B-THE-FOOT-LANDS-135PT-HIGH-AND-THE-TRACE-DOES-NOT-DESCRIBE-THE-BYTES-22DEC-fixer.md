# form16-part-b — the foot lands 134.9 pt high, and the trace does not describe the bytes

Run: fixer, 22 Dec 2026. Row: `open:form16-part-b` (attempt 1 of 3). Engine `bd92cc904b0c3beb`,
unchanged — instrumentation only, reverted. This is a diagnosis, not a landed change.

## What the page shows

`form16-part-b`, 2 pages, fails `18_displacement` and `44_header_footer` (45/47). The body is
faithful; the running foot is not.

| | source | ours (LibreOffice) |
|:--|--:|--:|
| "Form 16 Part B · Nirvaan Packaging Industries · TAN…" top, page 1 | **811.4 pt** | **676.6 pt** |
| "Page 1 of 2" top, page 1 | 811.4 | 680.6 |
| the same, page 2 | 811.4 | 686.1 |
| sheet height | 841.9 pt | 841.9 pt |

134.8 pt too high, on both pages. `18_displacement` reports it as `dy −104.87` on "Page 1 of 2" and
`−139.89` on "Page 2 of 2" — the sign is negative because our line sits above the page's.

## The trace and the bytes disagree, and that is the finding

`-Dp2w.traceLines=<file>` on the same build that wrote the file:

    LINE  form16-part-b  p=1  flowRow  y=816.38  before=6580  line=9  flowBefore=487.00  flowAfter=816.36
    LINE  form16-part-b  p=2  flowRow  y=816.38  before=6348  line=9  flowBefore=498.56  flowAfter=816.41

The writer's own positioner says it placed the foot at **y = 816.38** with a gap of **6580 twips**.
The bytes it wrote for that paragraph:

    <w:spacing … w:before="3882" w:after="0" w:line="240" w:lineRule="auto"/>

**6580 vs 3882 — 2698 twips, 134.9 pt, which is exactly the error the render shows.** So the engine
measured the placement correctly and then wrote a different number, and nothing in the file says so.

The arithmetic identifies where the written value came from. `spacing()`'s auto branch is

    b = beforeTw + lineTw − boxTw,   boxTw = AUTO_LINE_EM × size × 20

and 3882 = 4020 + 9 − 147 at size 6.4 pt, so the `beforeTw` that reached `spacing()` was **4020**,
not 6580. 4020 / 6580 = **0.611** — a page squeeze, applied to the gap but not to the trace.

## What was ruled out, with the measurement

* **`fitPage`'s gap clamp.** Instrumented (`p2w.debugFit`, printed in the `1. the gap goes first`
  branch) and re-run: **no FITCLAMP line for this document.** The clamp that shortened the gap is not
  that one.
* **The auto rewrite being the mover.** `-Dp2w.keepauto=0` re-renders page 1's foot at **676.6** —
  identical to the byte for byte. So the rewrite is not what moved it; the gap was already short
  before the rewrite ran, and the rewrite faithfully rewrote the short number.
* **The 19 Nov/11 Dec cell-charge bug this file's own comment describes** ("12_stamp_across_page_break
  … the footer's gap to its own y (798.8) was clamped by fitPage from 6341 twips to 4231, landing it
  at 693.3"). The symptom is identical in shape — a foot clamped from ~6300 to ~4000, landing ~135 pt
  high — but the clamp is not `fitPage` on this document, so that repair does not cover this case.

## The next probe, and it is one line

Print `ctx.squeeze`, `beforeTw` on entry to `flowRow`, and `beforeTw` at the `spacing()` call for a
paragraph whose text starts with "Form 16 Part B", on this document. The three numbers say which of
the two remaining possibilities it is: a squeeze that should not be applied to a page whose content
fits (the page's flow ends at 487 pt of 841.9, so the page is not over), or a second call to
`spacing()` with a recomputed gap. Nothing else on this page is wrong — every body line lands within
a few points — so whatever shortens the foot's gap is reaching the foot and not the body, which is
why the foot alone carries a 135 pt error.

**Nothing was changed.** The instrumentation was reverted, the engine rebuilt, and `regress.py
--check` passed on the full corpus after the revert.

## Appendix — commands

    DOC=form16-part-b python3 /scratch/work/conv1.py            # out/form16-part-b.docx
    java -Dp2w.traceLines=/scratch/work/trace16b.tsv -cp $CP ConvertAll <shard> <out>
    java -Dp2w.debugFit=1        -cp $CP ConvertAll <shard> <out>   # no FITCLAMP line
    java -Dp2w.keepauto=0        -cp $CP ConvertAll <shard> <out>   # foot still 676.6
    soffice --headless --convert-to pdf form16-part-b.docx          # 2 pages, foot 676.6

## The probe was run: neither traced pass writes the number in the file

A temporary probe was installed at the one `spacing(...)` call `flowRow` uses (the paragraph's own
spacing emitter), printing what reaches it, and reverted before commit. Same build, same document:

    PROBEFOOT auto=false beforeTw=6580 lineTw=9 squeeze=1.000 boxTw=147 wouldWrite=6442 flowY=816.36 page=1
    PROBEFOOT auto=true  beforeTw=6580 lineTw=9 squeeze=1.000 boxTw=147 wouldWrite=6442 flowY=816.36 page=1
    PROBEFOOT auto=false beforeTw=6348 lineTw=9 squeeze=1.000 boxTw=147 wouldWrite=6210 flowY=816.41 page=2
    PROBEFOOT auto=true  beforeTw=6348 lineTw=9 squeeze=1.000 boxTw=147 wouldWrite=6210 flowY=816.41 page=2

`squeeze` is **1.000**, so the 0.611 ratio was a red herring. Both passes — exact and auto — carry
beforeTw 6580 and would write **6442**. The file carries **3882**. The difference is 2560 twips,
128 pt, and **no traced call produced it**.

So the foot's paragraph is written by a third writer, after both of these ran, and that writer
computes its gap from its own model: 3882 = 4020 + 9 − 147, so it believes the gap above the foot is
4020 twips (201 pt) where the page drew 6580 (329 pt). The page is then re-emitted by that writer and
the trace still shows the first pass's numbers, which is why the trace has been trustworthy-looking
and wrong on this document.

**The next run's first move is therefore not the probe above — it is to find the writer.** Grep for
every place `pg.setLength(0)` or a page buffer is re-emitted, and for every second call of `spacing(`
on a page after `ctx.autoPage` has been set (the candidate is the `flowFromBox` emitter at line 7303,
which the autoPage rewrite may reach with a recomputed `beforeTw`). Whichever it is, it is the only
code that can turn 6580 into 4020, and it is invisible to `-Dp2w.traceLines`.

## The page's own accounting, and the sign of the correction

`-Dp2w.debugFlow=1` on the same build prints what the page thinks of itself:

    AUTOPAGE exact=16329 google=18501 extra=2172 budget=16836 auto=14491     page 1
    AUTOPAGE exact=16330 google=18431 extra=2101 budget=16836 auto=14883     page 2

    exact  16329 tw = 816.5 pt   — FITS the budget (16836 tw = 841.8 pt)
    Google 18501 tw = 925.1 pt   — 83.2 pt over the sheet
    auto   14491 tw = 724.6 pt   — 91.9 pt UNDER the exact model

Three numbers that should not be able to sit together:

1. **The exact model says the page fits** — 816.5 of 841.8 pt. That is also what the render shows:
   every body line lands within a few points and the foot is the only thing out of place.
2. **Google measures the same page 83.2 pt taller.** That is a real overrun and it is the defect the
   `autoPage` rewrite exists to answer.
3. **The rewrite answers it by making the page 91.9 pt shorter than exact** — the wrong direction and
   the wrong size for an 83 pt overrun. `spacing()`'s auto branch writes `w:line="240"` while removing
   only `AUTO_LINE_EM × size` from `w:before` (147 tw at 6.4 pt), so each rewritten paragraph's advance
   grows by 240 − 147 = 93 tw in the reader; over the page's lines that is the same order as the
   1,838 tw the model lost. The engine's own comment says this: *"the box removed from w:before has to
   be 240 twips, not a guess at the face's line height"* — and that repair is gated behind
   `-Dp2w.autoBox=advance` **and `autoScopeOk()`, which is `docSourcePages == 1`** (DocxWriter:341).
   This document has two pages, so the repair cannot reach it.

**That is the finding: the auto construct's identity repair is limited to single-page documents, and
this two-page document is exactly where the identity fails.** The foot's 134.8 pt is the accumulated
difference being paid out of the one gap big enough to pay it — the running foot.

The probe for the next run, in order: (1) run this document with `-Dp2w.autoBox=advance` and lift the
`autoScopeOk()` gate for the measurement only, then read `AUTOPAGE auto=` — if it comes out at
~16329 instead of 14491, the identity is the whole of it; (2) if it does, render it and measure the
foot's y in both renderers before landing anything, because the gate is there for a measured reason
(the comment cites Prakashan going 10 → 11 sheets in LibreOffice) and this document is 2 pages, not 1.

## The identity repair was tested on this document, and it is REFUTED

The obvious arm from the paragraph above is `-Dp2w.autoBox=advance` (make the box removed from
`w:before` exactly the 240 twips `w:line="240"` puts back) with `autoScopeOk()`'s single-page gate
lifted for the measurement only. Built, converted, rendered, both numbers read:

| build | `AUTOPAGE auto=` (page 1) | LibreOffice foot top, page 1 | source |
|:--|--:|--:|--:|
| HEAD | 14491 tw (724.6 pt) | 676.6 pt | 811.4 pt |
| `autoBox=advance`, gate lifted | **13769 tw (688.5 pt)** | **643.0 pt** | 811.4 pt |

**REFUTED, and in the opposite direction to the prediction.** The identity repair makes the model
1,000 twips *shorter* still (14491 → 13769) and moves the foot *further* up (676.6 → 643.0). So the
auto model's 1,838-twip shortfall against the exact model is not the `AUTO_LINE_EM × size` versus 240
mismatch the comment names, and `boxTw = 240` is not the missing term.

What the pair of numbers does establish is that the foot's position on this page is a monotone
function of the auto model's own total: shrink the model and the foot rises, by roughly a third of
the shrink. That is the signature of a gap being recomputed against a shorter page, not of a fixed
clamp — and it means the next run should print the foot's `before` inside the autoPage rewrite itself
(the emitter at line 7303 is the candidate: it is the only other `spacing(` call that can carry this
paragraph) rather than reasoning from the total.

Both the gate lift and the flag were reverted; the engine was rebuilt; `regress.py --check` passed on
the full corpus afterwards. Nothing was landed.

## SOLVED — the foot's gap is paid to the table's growth, and the arithmetic closes to the twip

`-Dp2w.debugFlow=1` also prints the footer-gap shave, and the two lines are the whole story:

    FOOTERGAP grow=2560 gave=2560 auto=14491 budget=16836      page 1
    FOOTERGAP grow=2400 gave=2400 auto=14883 budget=16836      page 2

`shaveLastGap(pg, cellGrowTw)` rewrites the page buffer's last `w:before` — the running foot's gap —
by the table growth the writer has charged, and that is why nothing traced it: it is a TEXTUAL edit
of the page's bytes after both `spacing()` calls have run.

The chain closes to the twip, on both pages:

    page 1:  before 6580 − gave 2560 = 4020 ;  4020 + 9 − 147 = 3882   = the file's w:before
    page 2:  before 6348 − gave 2400 = 3948 ;  3948 + 9 − 147 = 3810   = the file's w:before

and the render then puts the foot 134.8 pt high, which is 2560 tw = 128.0 pt plus the box difference.

**So the defect is a renderer split, and it is now named.** The table is charged 2560 tw (128 pt) of
growth on page 1 and 2400 tw (120 pt) on page 2; the engine pays that debt out of the one gap big
enough to hold it, the running foot's; and the renderer that receives the file does NOT grow the
table, because the rows we declare are honoured. The foot therefore loses 128 pt it did not owe, on
both pages, in LibreOffice and in Google alike — `44_header_footer` fails on both.

The question the next run has to answer with a measurement, not with a preference: is that 2560 tw of
growth real in GOOGLE? The engine's own `AUTOPAGE google=18501` says Google lays the page 2,172 tw
taller than the exact model, so on this document some growth is real — but 2,172 ≠ 2,560, and the
shave pays the whole charge rather than the measured excess. The probe: build with the shave paying
`google − exact` (2,172 on page 1) instead of `cellGrowTw` (2,560), render both, and read the foot's y
and the page count in each. If Google keeps 2 pages and the foot comes back within tolerance, the
charge is over-stated by 388 tw and the shave should be bounded by the measured excess.

Nothing was landed. Both probes were reverted, the engine rebuilt, `regress.py --check` passed on the
full corpus.

## The bounded-shave arm, and why it is inconclusive rather than refuted

A `-Dp2w.shaveExcess=1` arm was built that caps the charge at the page's actual excess
(`min(cellGrowTw, autoTw + cellGrowTw − pageBudgetTw)` = 215 tw, not 2,560). It changed nothing:

    FOOTERGAP grow=2560 gave=2560        (the arm's own print, still the full charge)
    LibreOffice: 2 pages, foot 676.6     (identical to HEAD)

The `grow=` in the shave's own print is still 2,560, so the property did not reach the value the
print reads. That is a build/property-plumbing question, not a measurement of the idea — **the arm is
untested, not refuted**, and it should not be read as either. The next run should confirm the flag is
read at the site it patches before drawing any conclusion from it (the engine has several
`ctx.cellGrowTw` reads and a scoped copy).

Everything the run did land is the diagnosis above: the shave, its two numbers, and the arithmetic
that closes to the twip on both pages.
