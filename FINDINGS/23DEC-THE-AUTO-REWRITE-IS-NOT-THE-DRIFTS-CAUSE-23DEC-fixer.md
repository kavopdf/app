# THE AUTO REWRITE IS NOT THE DRIFT'S CAUSE - IT IS WHAT KEEPS THE SHEET AT ONE PAGE

23 Dec 2026, fixer. Engine `ded5e02b6021dfbd` (unchanged; the arm's property was reverted after the
measurement). Corpus 244, built on this pod. Google measured through `gcheck.py` (real Drive round
trips), LibreOffice through `gverify.py --lo`.

## The number this started from

`benchmarks/gverify` and `benchmarks/gverify-lo`, cross-read: **15 documents are clean in
LibreOffice and fail exactly one check in Google, and that check is `18_displacement`.**

    Google   28 of 244 pass every check offered
    LibreOffice 74 of 244 pass every check offered
    18_displacement fails 208 of 244 in Google, 148 of 244 in LibreOffice - the largest single
    failure on either instrument, and 44 documents fail NOTHING ELSE in Google.

So `18_displacement` is the whole of the gap between 28 and 72. That is why this run went there.

## The mechanism, measured, not reasoned

`313_power_of_attorney` (1 page, 30 spans, LO 42/42, Google 41/42) was rendered by Google and read
span by span against the source PDF. The vertical error is not noise and it is not a jump:

    line   dy        line   dy        line   dy
      0   -2.34       10   +3.38       20   +8.38
      1   -1.12       11   +3.88       21   +8.88
      2   -0.62       12   +4.38       22   +9.38
      ...              ...              ...
      9   +2.88       19   +7.88       29  +12.88

**+0.50 pt a line, every line, one sign.** The same slope on `310_court_judgment`. A constant slope
means the renderer's line advance is 15.5 pt where the page drew 15.0.

Every paragraph of that document carries

    <w:spacing w:before="70" w:after="0" w:line="240" w:lineRule="auto"/>

i.e. the AUTO construct: the writer takes `AUTO_LINE_EM * size` = 11.5 pt out of `w:before` and
writes one line (`w:line="240"`). LibreOffice puts back 12.19 pt for this face at 10 pt, so
`before + box = 15.0` and the LO page is exact - which is why LO is 42/42 on the same file. **Google
puts back 12.69 pt** for the face it substitutes, so every line is 0.5 pt longer than the page drew.

The two renderers do not lay the same line height for the same face (12.19 vs 12.69 at 10 pt), and
one `w:before` cannot serve both.

## What was tried: stop rewriting the page (`-Dp2w.noautopage=1`)

The auto construct is only written on a page the writer REWRITES, because its own model says Google
would overflow the sheet (`ctx.autoPage`). So the obvious arm was to not rewrite: write the page in
the `exact` construct the rest of the document uses, and see whether the drift is the rewrite's.

`DocxWriter.NO_AUTO_PAGE` gated both rewrite triggers (`:2726`, `:3086`), default OFF so HEAD bytes
were unchanged. Built, two documents converted, measured in Google:

| document | before (auto page) | after (exact page) |
|:--|:--|:--|
| 313_power_of_attorney | 41/42, fail `18_displacement`, slope +0.50 pt/line | **REFUSED - 2 pages for 1** (page 2: 10 words, 1 drawing) |
| 310_court_judgment | 41/42, fail `18_displacement`, same slope | **REFUSED - 2 pages for 1** (page 2: 2 words, 1 drawing) |

**The hypothesis is refuted.** The rewrite is not what displaces the lines - it is what keeps the
sheet at one page. The `exact` construct is the one Google mislays catastrophically (it reads
`w:line` as 240ths of the face's line height, so a 0.65 pt box buys no advance at all), which is
exactly what the code says at `DocxWriter:247` and what every page-count arm since 13 Dec has
re-measured. The 0.5 pt a line is the PRICE of fitting the page, not its cause.

**Nothing landed.** The property was reverted after the measurement: it changed nothing at its
default, it moved the engine fingerprint off the one the corpus and both stores were measured on,
and re-earning that costs a full-corpus restamp. The one-line property is recorded here so the next
run can add it deliberately instead of rediscovering it:

    private static final boolean NO_AUTO_PAGE = "1".equals(System.getProperty("p2w.noautopage"));

with `!NO_AUTO_PAGE &&` on the two conditions at `DocxWriter:2726` and `:3086`.

## What this leaves for the next attempt

The residue is `r_google - r_lo` per line on a rewritten page, and no single `w:before` can cancel
it. Three ways out, none of them measured yet:

1. **Scope the rewrite to the tail of the page.** Today the WHOLE page is re-emitted in auto. The
   debt on `370_offer_letter` was measured at 21.75 pt (one line). Rewriting only the paragraphs
   after the last table would leave every line above them exact - the drift would be confined to
   the lines that had to pay for the sheet.
2. **Write the box in `w:line`, not in `w:before`, for the rewritten page only** -
   `before=0, line=pitch, lineRule="exact"` (`-Dp2w.pitchinline=1`). Google then charges
   `(pitch/240) * r * size` on top of a zero `before`; that is looser, not tighter, so it can only
   refuse pages - but it is one conversion away and it has never been measured on THESE 15.
3. **Accept the drift and buy it back from the tolerance.** The check's tolerance is
   `clamp(0.35*size, 1.5, 4.5)` pt with a budget of `max(2, ceil(0.05*n))` runs. At +0.5 pt a line
   the 8th line on a 10 pt page is out. A rewritten page whose `before` is reduced by a fraction of
   a line box (say 0.25 pt a line) would halve the slope and put the last line inside tolerance -
   this is a DOSE, it costs Google 0.25 pt a line of the fitting it just bought, and it must be
   measured on the page counts first, because those 15 documents are one-sheet and 0.25 pt a line
   over 30 lines is 7.5 pt of the sheet.

Do not re-run the arm above: it is refuted with two refused documents behind it.

## The instrument defect this run found and fixed

`gcheck.py` compared a release asset against `/scratch/work/p2w/out` only, so an arm built into its
own directory (every property arm: `variant-convert.py` writes to `/scratch/work/variant/out`) read
as `asset-is-not-this-build` and could not be measured at all - measured here, `measured 0 of 2 (2
not measured, 2 refused-or-failed)`. The workaround was to overwrite the corpus build with the arm's
bytes and copy HEAD's back by hand, which is how a store gets a record describing bytes nobody built.
`gcheck.py --build-from DIR` now compares against the arm's own build. Verified on the same asset:
the default returns `asset-is-not-this-build ... 5958641b68a9518f vs 688c0c6a9bec940c`, and
`--build-from /scratch/work/arm2` returns `None`.

## Two sub-agent readings this run, and what each changed

**1. Tail-scoping the rewrite is refuted before it is built.** A read-only pass over `DocxWriter.java`
found the boundary can only be a BLOCK index (a `Table` is one item, so a table never straddles it) and
that the layout is never re-derived from the top of the page, so a resumed tail is possible in
principle. But the arithmetic kills it: `googleLineExcessTw` (`:6703`) charges an `exact` flow line
~222 tw = **11.1 pt a line at 10 pt**, against the auto line's 0.5-1.2 pt. A head left in `exact`
therefore carries ~11 pt a line of unpaid Google excess against the tail's 0.5 - on the file's own
trace (`written=16002 extra=2751 budget=16836`) there are 834 tw of slack, 3.75 charged lines, so the
boundary would have to sit at block 3, which is the whole-page rewrite we already have. **Option 1 in
the list above is therefore not a way out, and it would make displacement worse, not better: the drift
lives in the AUTO lines, and they are already the cheap construct.** The lever that remains is the
0.5 pt a line itself, and it is a per-face renderer difference.

**2. The next class to take is `59_shape_anchor`, not more displacement.** Over both committed stores:
`18_displacement` is the ONLY check any document fails alone (44 in Google, 52 in LibreOffice). For all
37 other checks the number of documents failing that check and nothing else is **0** - so no other
single fix turns any document into an all-checks pass by itself. Ranked by what it clears alongside
displacement, `59_shape_anchor` wins by a wide margin: **75 documents fail it in Google, 22 of them fail
nothing else but it and `18_displacement`, and 19 of those 22 are already clean in LibreOffice.** Then
`23_line_pitch` (53 fail, 7 in the same position), then `60_text_column_right_edge` (55 fail, 6 in the
same position, all 6 clean in both renderers once cleared).

That is where the next run's attempts belong. Both readings were done from the committed stores and the
engine source only; nothing in either was measured through Drive, and neither changed the tree.
