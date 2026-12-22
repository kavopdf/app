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
