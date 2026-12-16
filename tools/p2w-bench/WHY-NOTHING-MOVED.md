Both arms were built, converted over all 244 documents, measured against a HEAD control built by the
same harness, and reverted. Neither changed a single page count.

**Arm 1, the crossing-gap clamp, is refuted by the page's own structure.** The idea was that the block
which crosses a flow page's sheet is its last one and it crosses by the page's own Google debt, so
clamping that one `w:before` pays the page back. The engine's own debug lines say otherwise. On
`300_prescription_rx` the page's debt is 1917 tw and its last top-level `w:before` is 168 tw - the
clamp can pay 8.8 % of it. On `itr-computation-with-slab-table` it is 165 against 803; on
`330_cad_drawing_sheet`, 0 against 201. The claim the arm rests on is false on every one-page refusal
in the corpus, and a clamp that pays only part of a debt changes bytes on a page that still has to be
rewritten anyway. Priced before it is taken, it changes 17 of 244 documents, moves 0 LibreOffice page
counts, and clears 0 of 9 Google refusals.

**Arm 2 is refuted by the engine's own arithmetic, in one line.** `300_prescription_rx` prints
`AUTOPAGE auto=16664` with the one-line reserve subtracted from the rewrite's budget and `auto=16664`
without it - identical to the twip. `pageBody()` in the auto construct does not shorten its lines
against `ctx.budgetTw`; the rewritten page's height is its own geometry. No target handed to that call
can move it, so the arm cannot exist in the form the earlier finding suggested.

**What the two refutations leave is a number, and it is the next arm.** Google's own export of the
tree's `300_prescription_rx` renders 2 pages with page 1's text ending at 801.43 pt of 842.00 and a
two-line footer on page 2, while the model calls the finished page 16400 tw = 820.00 pt against an
841.80 pt budget. The auto construct runs `ctx.googleExtraTw = 0` before `AUTOPAGE-FINAL` is printed,
so the rewritten page is judged by a model that has stopped counting the very excess it was rewritten
for. That is why a page can read 436 tw of slack and still spill: the payer must be re-charged from
the string that is actually written, not from the model that wrote it.

That is consistent with what the run before this one concluded from the other side - that the surplus
is a reader term the writer does not declare. This run adds where the writer stops counting it.
