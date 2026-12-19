Row 1 was worked with a real change, measured on both legs, and it was reverted on evidence -
one document got worse. What this run established is the size of the number the pipeline has
been compensating against.

The engine's spacer comment claims Google draws `w:line` exact at **21.6 %** of the declaration.
Measured this run through Drive, dose-response, one render per arm on `362_price_list_dense`:
HEAD med_dy **+16.2** (254 of 257 runs out); spacer zeroed **-2.2** (so a 15.2 pt declaration is
charged **18.38 pt**); all-in-`w:before` **+13.0**, which is what the 1:1-before model predicted
before the render. That solves to `w:before` 1:1 and `w:line` at **1.70x**. The second document
agrees to the twip: `59_landscape_mixed_portrait` page 2 charges 24.36 pt for 19.5 pt declared
(**1.82x**) and the change moved its table **4.86 pt** - the over-charge exactly. A control arm
(same bytes re-uploaded) reproduced +16.2, so the instrument is faithful.

So `SPACER_SPEND_FRAC` 0.70 -> 1.00 is a real win: row 1 goes med_dy 6.1 -> 1.2, n_out 38 -> 12 of
39 runs, worst_over_tolerance 3.57 -> 1.83, `59_shape_anchor` anchors 30 -> 15; LibreOffice clean
62 -> 82 on the full re-score. It was built, all 244 converted, **243 of 243 re-scored**, published
and gated - and then reverted, because `table-across-page-break-repeated-header` went share5
**2.01 -> 32.40**. Word and LibreOffice suppress `w:before` at the top of a page and Google honours
it, so on a spacer that starts a page the all-before form removes the gap from the LibreOffice leg.
The narrowing was tried and refuted in the same run: a writer-side guard on `ctx.newPage ||
ctx.flowY < 0f` does not fire (the emitted bytes for that document were unchanged), because the
page top is the renderer's decision. And no partial fraction exists - `before'+1.76*line'` equal to
the declaration with the sum held constant forces `line'=0`. All or nothing.

Zero documents became clean. One row closed (attempts exhausted, 5 of 5, now skipped and revisited
in the last cycle). The finding is committed and the patch is on a branch, so the next run starts
from the law instead of from the 21.6 % figure.
