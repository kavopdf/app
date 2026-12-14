# `-Dp2w.anchorLine` - one exact line per anchor paragraph, instead of a modelled constant

**Status: NOT LANDED, deliberately. The patch applies clean and is proven inert by default.**

    PATCHES/14DEC-ANCHOR-LINE-TERM-EXACT-NOT-MODELLED-GATED-OFF.patch

## What it does

Adds a term to the Google height budget: the height of one line for every top-level paragraph that
carries a `w:drawing`, computed from the bytes the pass actually emitted (`anchorLineTw(pg)`), and
subtracts it where the writer judges whether a page fits (`judgedSlackTw` at ~2572 and the anchor
judgement at ~2618). Default OFF; `-Dp2w.anchorLine=1` turns it on.

## Why it exists

Measured this run through Google Docs renders on `401_trifold_brochure`: Google flows a page-relative
anchored object **inline**, so it charges a line for it, while LibreOffice and Word do not. `401`'s
page 1 ends at 595.5 pt of 596.0 pt - 0.5 pt of slack - so that one line is the entire surplus sheet.
The engine's current term is the modelled constant `GOOGLE_UNDERCOUNT_TW = 1531` (DocxWriter.java:1319),
which this repo has already measured to over-estimate on healthy pages. This term is exact and
countable.

## The measurement that makes it safe to land later

Built with the flag OFF, the engine produces **byte-identical `word/document.xml` on all 244
documents** against the unpatched build:

    identical document.xml: 244   differing: 0   missing: 0

(Whole-file md5 differs on every document because `docProps/core.xml` carries a timestamp; the
content part does not.)

## Why it is not landed now

Landing an engine commit resets the measurement clock (`OWNERSHIP.md` 4b): the store holds 244 rows on
`ee5a5b45773ee07f` and the tree would hash something else, so **no number about the corpus would be
true** until all 244 were re-measured through Google - which does not fit in this slot. Landing it
for zero document movement would leave the next run unable to claim the slot until it had spent its
whole budget re-measuring.

**The next run should apply this patch, build with `-Dp2w.anchorLine=1`, and re-measure the corpus in
the same run.** That re-measurement is needed to land the change at all, so it is not wasted work -
and if `401` and the other shape-heavy refusals drop to their source page count, this is the change
that closes them.
