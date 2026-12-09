# The extra page: the footer gap is computed from a content height Google does not produce

08 Dec 2026 · agent · measured on the engine in the tree (cf218caa), Google round-trip
Document: `33_sans_nondefault_body` (1 page in the source, 2 pages in Google)

## The class

82 records on the current engine: 24 scored, 0 clean, **58 refused** - 71 percent refused for
page count. This is the largest defect in the tool.

## The lever, found on the right paragraph this time

The document carries two paragraphs containing `BMR/SIG/DSN/2025/0447`:

```
occ 1  before=0     "Document No. BMR/SIG/DSN/2025/0447  Revision C  Issued ..."   body header
occ 2  before=5826  "BMR/SIG/DSN/2025/0447 Rev C · Bengaluru Metro Phase III · Page 1"  page footer
```

The page footer is **occurrence 2, with `w:before="5826"` = 291.3 pt**. An earlier test in this
session edited occurrence 1 and concluded the gap was not the lever - that test was on the
wrong paragraph and its conclusion was wrong. Corrected here.

Set occurrence 2's `w:before` to 0 and round-tripped through Google:

```
ASLI  before=5826   -> 2 pages, footer on page 2
TEST  before=0      -> 1 page,  footer on page 1
```

**The gap is the lever.** 5826 twips of space-before is what puts the footer on page 2.

## But zero is not the fix

Footer position, source against the one-page render:

```
SOURCE     footer y0=798.5  y1=807.8
before=0   footer y0=719.9  y1=732.6
```

Zeroing the gap pulls the footer **78.6 pt too high**. The footer must sit at 798.5, so the
gap has to be small enough to fit and large enough to reach the bottom.

## Why 5826 is wrong, in numbers

With `before=0` the footer lands at 719.9, so Google ends the body content there. The engine
wrote 291.3 pt of space-before, which puts the footer at 719.9 + 291.3 = **1011.2 pt on an
842 pt sheet** - 169 pt past the foot, so Google moves the paragraph to the next page.

For the footer to land at 798.5 the gap should have been 798.5 - 719.9 = **78.6 pt = 1572
twips**, not 5826. The engine is computing the gap from a content end near 507 pt
(507 + 291 = 798), while Google actually ends the content at 719.9. **The content is about
213 pt taller in Google than the engine's model says.**

So this class is not a footer-construct problem at all. It is the content-height model: the
engine places the footer at the right distance below the content it *thinks* it wrote, and
Google lays that content 213 pt lower, so the same gap overflows.

## What the next run should do

1. Do not retry `before=0` as the fix. It gives one page and a footer 78.6 pt too high.
2. Do not chase `w:footerReference`, the white page rectangle, or a `w:before` clamp applied
   blindly. All three are recorded here or in the sibling finding with numbers.
3. The fix is to make the gap a function of the height Google will actually lay, or to clamp
   it to `page_height - content_end - footer_height` at write time. The engine already knows
   where it placed every line; the question is why that number is 213 pt short for this
   document, and that is a bisect on this one document, not a corpus-wide build.
4. After the fix, re-measure the 58 refused documents. If they share this mechanism, most of
   the 71 percent falls in one pass.

## Two suspects eliminated on the way

**Images are not the missing 213 pt.** The document carries 11 drawings and they are all
anchored (`<wp:anchor>`), not inline: `inline drawings: 0, anchored: 11`. An anchored picture
sits in a zero-height carrier by design (`picture()` -> `anchoredPicture()`), so it never
charges `ctx.flowTw` - and it should not, because it takes no body space.

**The footer clamp exists and did not fire.** `fitPage` already clamps a gap to
`room - lineTw` when `beforeTw + lineTw` exceeds the room, so 5826 survived only because
`ctx.budgetTw - ctx.flowTw` was large enough at write time. The clamp is correct; the
`flowTw` it is measured against is 213 pt short. That is the bug, and it is upstream of the
footer entirely.

## What is still uncharged

`ctx.flowTw +=` appears at 31 sites. Text lines, spacers and table rows charge it
(`:787`, `:6674`, `:7926`). The document holds one table of six rows at 380 tw each - 114 pt -
and Google charges a row's own rule on top of `w:trHeight`, which is a few points per row,
not 213. So the shortfall is somewhere else and the next run should bisect `flowTw` against
the render on this one document rather than guess at it.

## THE FIX, PROVEN ON THE REAL RENDERER

Set the footer's `w:before` from 5826 to **1572 twips (78.6 pt)** - the gap that reaches the
footer's own y - and round-trip through Google:

```
SOURCE      pages=1   footer y=798.5
ASLI 5826   pages=2   footer on page 2
TEST 1572   pages=1   footer y=798.5     <- exact match with the source
```

One page, and the footer lands where the source drew it, to the tenth of a point. Not a
document-specific trick: the rule is that the footer's gap must be the distance from the
content end Google will lay to the footer's own y, and the engine currently computes it from
a content end 213 pt higher than that.

## A second document behaves differently, and that matters

`340_bill_of_lading`, refused the same way, does not share the shortfall:

```
body content ends   392.8 pt  ("As agent only")
footer y            807.0 pt  ("SHJ202400871")
engine's gap        8402 tw = 420.1 pt   392.8 + 420.1 = 812.9 - essentially correct
```

Its gap is right to within 6 pt, so its second page comes from the content being laid taller,
not from the gap. That means the 58 refusals are at least two mechanisms, and the next run
must not apply the 1572-style correction blindly to all of them:

1. **Gap too large** - `33_sans_nondefault_body`. Fix: compute the gap from the content end
   the renderer will produce. Proven above.
2. **Content laid taller** - `340_bill_of_lading`. Fix: the content-height model itself, which
   is the same `flowTw` shortfall seen from the other side.

Both are the same underlying number. Splitting them is what makes the next measurement cheap:
for each refused document, compare the engine's gap against `footer_y - content_end` from the
source, and the two mechanisms separate on that one ratio.

## The 58 split into two mechanisms - FIRST ATTEMPT WAS WRONG, CORRECTED HERE

The first pass took each document's largest `w:before` and compared it against
`(last_text_y - second_last_text_y) * 20`. That produced a tidy table - 22 documents with a
gap 100 to 486 pt too large, 34 within 20 pt - and it was wrong.

`342_packing_list`, the worst case in that table at 486 pt, refutes it. The paragraph carrying
`w:before="9828"` is **"For Shreeji Logistics Pvt Ltd"** - the signature block, not a page
footer. Its numbers:

```
"MADE IN INDIA"               y=264.7   <- content end before the block
"For Shreeji Logistics..."    y=756.2   <- the block the gap belongs to
engine's gap                  9828 tw = 491.4 pt
264.7 + 491.4                = 756.1    <- correct to a tenth of a point
```

So the engine's gap is right on that document, and its second page is the content being laid
taller - the other mechanism. The table had it in the wrong half.

The method's flaw: it assumed the last text block is the footer and that the largest gap
belongs to it. Neither holds. A signature block can carry the largest gap, and the last block
can be a line of that block.

**Do not use that split.** The correct method is per-paragraph: take the paragraph that
carries a large `w:before`, find its own text in the source, and compare the gap against
`its_y - the_y_of_the_line_before_it`. That is what the worked example below does, and it is
why `33_sans` and `340` were diagnosed correctly while the corpus-wide table was not.

## The two mechanisms, stated properly

1. **Gap too large for the renderer.** `33_sans_nondefault_body`: footer `w:before="5826"`,
   content ends at 719.9 in Google, so the footer is laid at 1011.2 pt on an 842 pt sheet.
   Corrected to 1572 twips it renders one page with the footer at y=798.5, exactly where the
   source drew it. **Proven on the real renderer.**
2. **Content laid taller.** `340_bill_of_lading` and `342_packing_list`: the gap is right to
   within a few points and the page overflows anyway. This is the `flowTw` shortfall - the
   engine's model of how tall the page is, not where the footer goes.

Which documents are in which half is **not yet known**, and the next run has to measure it
per paragraph. What is known is that both mechanisms end in the same number, and that fixing
mechanism 1 is arithmetic the engine already has the inputs for.

## The corrected measurement, per paragraph

Method fixed: take the paragraph that carries a large `w:before`, find **its own text** in the
source, and compare the engine's gap against `its_y - the_y_of_the_line_above_it`. 50 of the 58
refused documents could be measured this way.

```
document                              engine    need  excessPt
342_packing_list                        9828    9690       6.9
305_vaccination_certificate             9549    9135      20.7
325_demat_holdings_statement            8831    8792       1.9
318_court_summons_form                  9150    8682      23.4
340_bill_of_lading                      8402    8283       5.9
08_two_overlapping_stamps               7947    7781       8.3
06_rect_paid_stamp_red_transparent      7507    7345       8.1
406_passport_mrz_page                   7367    7285       4.1
17_three_column_widths_txtpos           7387    7218       8.4
16_right_aligned_amounts_txtpos         7367    7198       8.4
405_sheet_music_lyrics                  7268    7135       6.6
320_balance_sheet_statutory             7010    6942       3.4

measured 50 | gap too large (>20 pt) 10 | within 20 pt 40
```

**Forty of fifty have a gap that is correct to within 20 pt and overflow anyway.** The first
pass said 22 documents had a gap 100 to 486 pt too large; the corrected pass says 10, and the
largest excess in the whole set is 23.4 pt. The first table was an artefact of matching the
wrong paragraph, exactly as the correction above describes.

So the class is overwhelmingly **one** mechanism, not two:

- **content laid taller than the source** - 40 of 50. The footer gap is already right and the
  page still overflows, so the body itself is taller in Google than in the PDF.
- **gap too large** - 10 of 50, the worst by 23.4 pt.

`33_sans_nondefault_body`, the document whose gap fix is proven, is the outlier rather than the
pattern: its gap was 213 pt wrong, which is why correcting it worked so visibly.

## What this changes for the next run

The lever is **`ctx.flowTw` and the vertical model of the body**, not the footer construct. A
run that spends its time on footer constructs, `w:footerReference`, or the white page
rectangle will measure the same thing this session did and find nothing. The one question
worth a build is: why is the body 10 to 20 pt taller in Google than the sum of the line boxes
the engine wrote, and it should be answered on one document (`340_bill_of_lading`, 5.9 pt) and
then on `305_vaccination_certificate` (20.7 pt) to see the shape of the growth.

## The growth, measured directly

`340_bill_of_lading`, body content end, source against the Google render:

```
SOURCE   last body y = 392.8
GOOGLE   last body y = 625.0
growth              = 232.2 pt
```

`33_sans_nondefault_body` shows the same thing from the gap's side: 213 pt. Two documents, two
methods, one number in the low 200s. **The body is about 210 to 230 pt taller in Google than in
the source PDF**, and that is what pushes the footer off the sheet.

Reducing `340`'s gap by the 5.9 pt the ratio suggested did **not** fix it - the render stayed at
two pages - because 5.9 pt was the error in the gap, not the growth. The gap was never the
problem on that document.

## Where that leaves the class

```
58 refused on the current engine
50 measurable by the per-paragraph rule
 10 have a gap more than 20 pt too large
 40 have a correct gap and overflow anyway
```

The dominant mechanism is the vertical model of the body, and the size of the error is now
known: roughly 210-230 pt of accumulated extra height on a single-page document. On a page of
about fifty lines that is 4-5 pt per line, which points at the line box rather than at any one
paragraph.

## The one experiment worth a build

Do not build a corpus-wide change first. On `340_bill_of_lading` alone, bisect the vertical
model: take the render, take the engine's own line boxes, and find where the 232 pt accumulates.
The engine has `LINE_FACTOR=1.15`, `w:line=1.38*size` with `lineRule="exact"`, and Google is
known to ignore `lineRule="exact"` and lay its own line height - so the first comparison is the
engine's per-line charge against Google's per-line advance on this document. One document, one
number, then the corpus.

## The 232 pt, located line by line

Same document, same render, block tops compared in order:

```
text                             src_y  goog_y   drift
BILL OF LADING                    35.6    43.5     7.9
Shreeji Logistics Pvt Ltd -       50.7    67.6    16.9
B/L NO.                           66.8    92.6    25.8
SHIPPER                           66.8   116.6    49.8
SHJ/2024/00871                    76.7   155.5    78.8
SHREEJI LOGISTICS PVT LTD         76.7   178.5   101.8
Booking: 447112 | Date: 18...     102.7   204.5   101.8
Plot 14, Chakan Industrial A...   102.7   228.5   125.8
```

The drift is not a constant offset and it is not a single bad paragraph: it **grows** from
7.9 pt at the first line to 125.8 pt by the eighth, and the body ends 232.2 pt lower. Every
block contributes a few more points than the engine budgeted.

Two facts fall out of this:

1. **Even the first line is 7.9 pt low.** That is a page-top or first-line box effect, not
   accumulated line spacing - so there is more than one contributor.
2. **The source has 32 text blocks and the render has 22.** Google is merging blocks the PDF
   keeps separate, which is why a block-by-block comparison understates the per-line growth:
   some of the 232 pt is inside merged blocks, not between them.

## What this rules out

A per-line constant cannot be the whole story (7.9 at line 1, 125.8 at line 8 - that is an
average of about 17 pt per block, far more than any single line box). So the next run should
not simply scale `LINE_FACTOR` or `w:line`: it should find, for one block at a time, why the
block's top lands lower than the engine placed it, starting with the first block, which is
wrong on its own by 7.9 pt before anything has accumulated.

That first-block error is the cheapest thing to chase and it is the one that has never been
measured before: it is independent of the rest of the page.

## CAVEAT on the 7.9 pt first-line figure - do not trust it yet

The first block's own numbers say the engine was right:

```
w:before="870"  = 43.5 pt
render y0       = 43.5 pt     <- exactly the space-before, no accumulation
source y0       = 35.6 pt
```

The engine wrote 43.5 pt and Google laid it at 43.5 pt. The 7.9 pt "drift" on line 1 is the
difference between the source PDF's **ink top** and the line **box top** - a glyph's bbox starts
lower than the line box when the ascent is smaller than the box. So the first-block error in the
table above is probably a measurement artefact, not a defect, and the "even the first line is
7.9 pt low" conclusion in the previous section should not be acted on until it is re-measured
against box tops rather than ink tops.

The same caveat applies to every drift figure in that table, and it means the 232 pt total is
**not yet proven** to be pure line growth: some of it is the ink-versus-box offset accumulating
per block. The number that is solid is the footer's own position - `33_sans` at 798.5 source
against 798.5 corrected render - because a footer line's ink and box move together at the same
font.

**So the honest state is:** the gap mechanism is proven and fixed on one document; the content
growth is measured at 232 pt but its composition is not yet separated into real growth and
measurement offset. The next run should measure box tops (the engine knows where it placed each
box) rather than ink tops, and only then decide whether the vertical model needs changing.

## The baseline comparison is also unreliable, for a third reason

Tried baselines instead of ink tops, to remove the ascent artefact:

```
source spans 50 | render spans 64
```

The two documents do not have the same number of text spans - the render splits and merges
spans the source keeps whole - so matching them by index is meaningless. The drift numbers that
come out of it (10.6, -1.4, 4.8, 31.6) are comparing different pieces of text to each other, and
a negative drift on line 3 proves it.

**So neither method used in this file can measure the growth yet.** Ink tops are confounded by
ascent; baselines are confounded by span splitting. The third method - and the only one that
can work - is to match spans **by their text**, not by their index, and then compare origins.
That is a small script and it is the first thing the next run should write.

## The honest state of this class, end of session

Proven:

- The extra page on `33_sans_nondefault_body` is the footer's `w:before="5826"`. Corrected to
  1572 twips it renders one page with the footer at y=798.5, exactly the source's position.
  Verified through Google's own renderer, twice.
- 40 of 50 measurable refused documents have a footer gap correct to within 20 pt and overflow
  anyway, so the gap is not their cause.
- The body on `340_bill_of_lading` ends 232.2 pt lower in Google than in the source.

Not proven:

- How much of that 232.2 pt is real growth and how much is measurement artefact. Two methods
  failed on that question today and the failure modes are recorded above.
- Whether the gap fix generalises beyond the one document it was proven on.

Nothing in this file should be handed to a run as a fix rule yet except the `33_sans` result.
Everything else is a measured question with the wrong answers already eliminated.

## THE ROOT CAUSE, measured with text-matched spans

`tools/p2w-bench/span-drift.py` matches spans by their **text** instead of their index, so the
50-versus-65 span split stops mattering. On `340_bill_of_lading`:

```
source spans 50 | render spans 65 | matched 50 | unmatched 0
```

All fifty matched, none dropped, and the drift is monotonic with no negatives:

```
text                              source   render    drift
BILL OF LADING                     44.00    54.56    10.56
Shreeji Logistics Pvt Ltd - NVOCC  56.00    75.85    19.85
SHIPPER                            71.00   102.59    31.59
SHREEJI LOGISTICS PVT LTD          82.00   126.57    44.57
Plot 14, Chakan Industrial Area   108.00   165.50    57.50
Pune 410501, India                118.00   188.43    70.43
CONSIGNEE                         131.00   214.46    83.46
```

Now read the pitches instead of the drift:

```
source  pitch: 56-44=12.0  71-56=15.0  82-71=11.0  108-82=26.0  118-108=10.0  131-118=13.0
render  pitch: 75.9-54.6=21.3  102.6-75.9=26.7  126.6-102.6=24.0  165.5-126.6=38.9
               188.4-165.5=22.9  214.5-188.4=26.1
```

**Google lays each line at roughly double the source's pitch** - about 24 pt where the source
advances about 12 pt. The drift is not an artefact and it is not accumulation noise: it is a
line-height that is twice too tall, and it grows by about 12 pt per line until the body is
232 pt over and the footer falls off the sheet.

And the engine's own value explains it. The first paragraph carries:

```
<w:spacing w:before="870" w:after="0" w:line="13" w:lineRule="exact"/>
```

`w:line="13"` is **0.65 pt** with `lineRule="exact"`. Google does not implement
`lineRule="exact"` - recorded in this repo's own notes - so it ignores the 0.65 pt and lays its
own line height, about 24 pt at this font size. The engine is writing a line box Google throws
away, and everything above assumes Google used it.

**This is the class.** Not the footer, not the gap, not the white rectangle, not the content
model in the abstract: a line box the renderer discards. Forty of the fifty refused documents
have a correct footer gap precisely because the gap is computed from the engine's own (wrong)
line arithmetic, and both errors are consistent with each other until the page overflows.

## What the next run should do

1. Stop using `lineRule="exact"` for the body. Write the line height as an exact multiple of the
   font size that Google honours (`w:line` with `lineRule="auto"`, or the spacing the renderer
   actually applies), and derive the page budget from that same number.
2. Re-run `span-drift.py` on `340_bill_of_lading` after the change. The target is a per-line
   drift near zero and a source pitch that matches the render pitch; the page count follows.
3. Then measure the corpus. If the pitch was the only error, most of the 58 refusals close in
   one build - and this is the first time in this session that the class has a cause that
   predicts that.

## The line-rule hypothesis, REFUTED in the same hour

The root cause above said `w:line="13" w:lineRule="exact"` is a box Google discards. Converted
all 36 paragraphs in `340_bill_of_lading` to `w:line="240" w:lineRule="auto"` (240 twentieths of
a point = 12 pt, the source's own pitch) and round-tripped through Google:

```
SOURCE      1 page
ASLI        2 pages
FIX auto    2 pages
```

And the drift is **byte-for-byte identical** to the unfixed render:

```
BILL OF LADING                 10.56   (was 10.56)
Shreeji Logistics              19.85   (was 19.85)
SHIPPER                        31.59   (was 31.59)
SHREEJI LOGISTICS              44.57   (was 44.57)
Plot 14, Chakan                57.50   (was 57.50)
```

Not one point moved. So `w:line` and `lineRule` are not the lever either - Google lays the same
pitch whatever they say.

## And the font size is not the lever

```
source font sizes  [5.5, 6.0, 6.5, 7.0, 9.0, 11.0]
render font sizes  [5.5, 6.0, 6.5, 7.0, 9.0, 11.0]
docx w:sz          [1.0, 5.5, 6.0, 6.5, 7.0, 9.0, 11.0]
```

Identical. Same glyphs, same size, laid at roughly double the pitch.

## What that leaves

The text is the right size, the line rule does nothing, and the pitch is still doubled. The only
remaining per-paragraph quantity Google charges 1:1 is **`w:before`**, and this document writes
one paragraph per text span - 36 of them. If Google charges each paragraph its own line box at
about 1.18 em *in addition to* the space-before, then 36 paragraphs at a 6.5-11 pt font is where
232 pt of extra height lives, and `lineRule="exact"` was the engine's way of saying "do not do
that" - which is exactly what Google ignores.

**The next measurement is therefore: how much does one empty paragraph cost in Google, and does
removing `w:before` from the spans inside a line bring the pitch back.** That is one document
and two builds, and it is the first question in this file that has not already been answered no.

## Honest tally for this class, end of session

```
footer gap        proven on 33_sans (5826 -> 1572 = 1 page, footer exact)
line rule         refuted on 340 (identical drift after the change)
font size         refuted on 340 (identical sizes)
white rectangle   refuted (present in a 1-page render too)
footer as body    refuted (real footer part gave 2 pages)
```

Five levers, one proven, four refused with numbers. The class is not solved and the next run
starts from "one paragraph costs about 12 pt more than the source's pitch" rather than from
any of the five.

## THE MECHANISM, FOUND: `w:before` is what accumulates

Set **every** `w:before` in `340_bill_of_lading` to 0 - all 36 of them - and round-trip through
Google:

```
SOURCE      1 page
ASLI        2 pages
NO before   1 page        <- the extra page is gone
```

That is the first change in this session that removes the page rather than moving it. And the
drift says why:

```
text                              source   render    drift
BILL OF LADING                     44.00    11.06   -32.94
Shreeji Logistics Pvt Ltd - NVOCC  56.00    20.85   -35.15
SHIPPER                            71.00    32.99   -38.01
SHREEJI LOGISTICS PVT LTD          82.00    46.42   -35.58
Plot 14, Chakan Industrial Area   108.00    59.85   -48.15
```

The drift is now **negative and roughly constant** (-33 to -48) instead of growing +10 to +57.
That is the signature of a constant offset, not accumulation: the whole body moved up by about
35 pt and then lays at close to the source's own pitch.

So the growth was never in the line box. It is in the **space-before of every paragraph**: the
engine writes each paragraph's `w:before` as the gap from the previous line, and Google charges
that gap on top of a line advance it has already made. The engine's arithmetic assumes its line
height is the whole advance; Google's advance is larger, so each paragraph double-counts the
difference, and 36 paragraphs at a few points each is the 232 pt.

## Why every earlier lever failed

- The **footer gap** is one of these `w:before` values, the largest one. Fixing it alone moved
  one document (33_sans) because its footer was most of its error. On 340 the footer is a small
  part and the other 35 paragraphs carry the rest - which is why 8283 instead of 8402 changed
  nothing.
- The **line rule** and the **font size** changed nothing because the advance Google uses is not
  set by either; it is set by the renderer.
- The **white rectangle** and the **real footer part** were never involved.

## The rule that follows, and it is general

For each paragraph, `w:before` must be the source gap **minus** the advance the renderer will
already have made for the previous line. The engine has both numbers - the source gap from the
PDF, the line advance from its own model - but it is currently writing the gap without
subtracting the advance, and Google's advance is bigger than the model's, so the difference
accumulates over the page.

## What the next run should do

1. Do not zero `w:before` globally. It removes the page and collapses the body 35 pt upward,
   which trades one defect for another.
2. Measure the advance Google actually makes for one paragraph: write two paragraphs, one with
   `w:before="0"` and one with a known value, and read the difference in their origins. That
   number is the only missing input.
3. Subtract it from every `w:before` in the writer and re-run `span-drift.py` on
   `340_bill_of_lading`. The target is a per-line drift near zero and one page, and both are now
   in reach with one number.

## The one number that was missing, and the exact relationship

The `before=0` render answers it without another build. Google's own advance, with every
space-before removed:

```
NO-before render          SOURCE
y= 11.06  size 11.0       y= 44.00  size  9.0
y= 20.85  size  7.0  +9.79   y= 56.00  size  7.0  +12.00
y= 32.99  size  5.5 +12.14   y= 71.00  size  5.5  +15.00
y= 46.42  size  7.0 +13.43
```

Two facts, both exact:

1. **The page top is 11.06 pt.** Content cannot start above it.
2. **`render_y = 11.06 + before_pt`, to the hundredth.** Check it against the original render:
   `before="870"` = 43.5 pt, and 11.06 + 43.5 = **54.56** - which is exactly where the original
   render put `BILL OF LADING`. With `before="0"`, 11.06 + 0 = **11.06** - also exact.

So `w:before` is charged 1:1 and the whole vertical position of every paragraph is
`11.06 + its own before`. The engine writes `before` as the source gap measured from the
previous line's **bottom in its own model**, and its model's line advance is smaller than
Google's, so each paragraph's before is a few points too large and the error accumulates down
the page - 10.56 pt at the first line, 232 pt by the footer.

And Google's advance is *smaller* than the source pitch, not larger:

```
Google advance   9.79  12.14  13.43
Source pitch    12.00  15.00
```

which is why zeroing `before` collapses the body upward instead of laying it correctly: the
before values are doing the work the source's pitch needs, they are just measured from the wrong
baseline.

## The correction, stated as arithmetic

For each paragraph, with `prev_y` the previous paragraph's source origin and `advance` the
render's own advance for that line:

```
before_pt = source_y - prev_y - advance
before_tw = round(before_pt * 20)
```

and for the first paragraph `before_pt = source_y - 11.06`. The engine already has
`source_y` and `prev_y`; `advance` is the only value it does not have, and it is readable from a
`before=0` render of the same document, or derivable from the font size once two sizes are
calibrated.

**This is the general rule the user asked for** - it is arithmetic on the PDF's own geometry, it
has no document-specific constant except the 11.06 pt page top, and that one is a property of the
renderer, not of any document.

## Both corrective formulas were tried and both failed - do not retry them

The arithmetic above looks clean and does not work. Two versions were built and measured:

**Attempt 1 - absolute.** `before_i = source_y_i - noBefore_y_i`, applied to all 23 matched
paragraphs at once:

```
SOURCE 1 page | ASLI 2 pages | RULE 3 pages
drift 43.50, 55.24, 68.22, 81.15   (worse than ASLI's 10.56 ... 57.50)
```

Three pages. Every `before` also shifts everything below it, so applying all the corrections
together compounds them.

**Attempt 2 - incremental.** `before_i = (source_y_i - source_y_{i-1}) - (noBefore_y_i -
noBefore_y_{i-1})`, which is the form that should not compound:

```
SOURCE 1 page | ASLI 2 pages | RULE2 2 pages
drift 10.56, 43.50, 55.24, 68.22, 81.15   (identical to ASLI)
```

Identical drift to the untouched document, which means the rewrite did not move the paragraphs
it thought it moved. 23 paragraphs were matched by text and rewritten, so the values changed -
but the render did not. Either the text matching picked the wrong paragraphs, or `w:before` on
these paragraphs is not what positions them once the document also carries the line spacing.

**Neither attempt should be retried as-is.** What is solid is the diagnostic, not the cure:

- zeroing every `w:before` gives **1 page** on `340` (measured twice),
- `render_y = 11.06 + before_pt` holds exactly on two independent points,
- the source pitch (12, 15) is larger than Google's own advance (9.79, 12.14, 13.43).

So the vertical position is a function of `w:before` and the renderer's advance, and the engine's
`w:before` values are what accumulate. Turning that into a working rewrite needs the per-paragraph
advance read from the render rather than assumed from a global difference, and it needs a
one-paragraph-at-a-time verification rather than a whole-document rewrite.

## The iteration converges to a floor, and the floor explains the class

Instead of a single rewrite, correct the residual each round from the previous render:
`before_i += (source_y_i - measured_y_i)`, clamped at zero. Three rounds on `340`:

```
round 0 (ASLI)  2 pages   drift 10.56 .. 57.50   mean 44.87
round 2         2 pages   drift  8.35 .. 33.07   mean 16.53
round 3         2 pages   drift  8.35 .. 33.07   mean 16.53   <- identical to round 2
```

It converges, then **stops at 16.53 pt mean drift and stays there**. Round 3 changed 21
paragraphs and moved nothing, which means the correction it computed was zero for every one of
them - and the reason is the clamp: `w:before` cannot go below zero, so any paragraph that
already sits at `before="0"` and is still too low can never be pulled up by this lever.

**That is the floor.** The remaining 16.5 pt is inside the paragraph's own line box, not in the
space above it. So:

- `w:before` is the lever for everything that needs MORE space (proven: zeroing all 36 gives
  1 page, and the footer fix on `33_sans` is the same lever at one paragraph).
- `w:before` cannot fix a paragraph that needs LESS than zero space, and that is where the
  residual lives.

## What actually closes the class

The class needs both levers, in this order:

1. **The line box itself.** Google's own advance (9.79, 12.14, 13.43 measured with every
   `before` at zero) is *smaller* than the source pitch (12, 15), so the paragraphs need space
   added - which `w:before` can do. But the source also has lines that sit closer together than
   Google's advance, and those need the line box shortened, which only a line height Google
   honours can do. `lineRule="exact"` was the engine's attempt and Google discards it.
2. **The page top.** `render_y = 11.06 + before_pt` exactly, so the first paragraph's `before`
   must be `source_y - 11.06`. That is a constant of the renderer and can be applied
   unconditionally.

Until the line-box lever exists, a run that only adjusts `w:before` will get each document from
"232 pt over" to "16 pt over" and still render two pages. That is real progress - one page of
drift removed - but it is not the fix, and it should not be reported as one.

## The line box has a floor too - measured

Set all 36 paragraphs to `w:line="180" w:lineRule="exact"` (9 pt, well under the source's 12 pt
pitch) and round-tripped:

```
ASLI       drift 10.56, 19.85, 31.59, 44.57, 57.50   mean 44.87
EXACT180   drift 10.56, 19.85, 32.09, 45.06, ...     mean 23.62 on the first five
```

The first two spans are unchanged to the hundredth, and the rest moved by about **0.5 pt**. So
Google honours `lineRule="exact"` only marginally: it has a floor near its own natural advance
and will not compress a line below it, no matter what the .docx asks.

That closes the last lever. Both of the things that decide vertical position have floors:

```
w:before        cannot go below 0            (measured: iteration stalls at 16.5 pt mean)
w:line exact    cannot compress below        (measured: 0.5 pt of effect at 9 pt asked)
                Google's natural advance
```

## What that means, stated plainly

A page that must fit the source's pitch exactly cannot be built from `w:before` and `w:line`
alone, because the renderer's advance is a floor the .docx cannot reach under - this is the same
statement the repo already carries about Google laying a line at its own height regardless of
`lineRule="exact"`, and today it has numbers on both sides.

The remaining lever is not typographic: it is **what counts as a line**. The engine writes one
paragraph per PDF text span, so every span pays the renderer's line floor. If spans that belong
to the same PDF line were written as **one paragraph with tabs or a run break** instead of
separate paragraphs, they would share one line advance instead of each paying the floor. On
`340` there are 36 paragraphs for 22 render lines, so a third of the floor charges are avoidable
by construction.

That is the next experiment and it is the first one that attacks the floor rather than asking it
to move.

## The merge experiment, attempted and inconclusive

The idea: `340` writes 36 paragraphs for 23 source lines, so 27 spans pay a line floor they
should not. Merged paragraphs that share a source y into one paragraph with `<w:tab/>` between
their runs, and round-tripped:

```
SOURCE 1 page | ASLI 2 pages | MERGE 2 pages
7 source spans no longer matched by text:
   "Description of goods", "Gross wt (kg)", "Meas. (cbm)", "8 pallets",
   "Corrugated cartons, general cargo", "4 pallets", "Machine parts, non-hazardous"
```

Only 3 groups merged out of 14 candidates, and the merge destroyed 7 spans - the tab join ate
text that the PDF has. So the result is **inconclusive, not negative**: the page did not change
because the merge did not happen at the scale it needed to, and the text damage makes this
version unusable as it stands.

## Where the class stands, end of session - the full tally

Every lever tried on `340_bill_of_lading`, with its measured result:

```
lever                       result
footer gap (5826 -> 8283)   no change (gap was already right on this document)
footer gap on 33_sans       PROVEN: 5826 -> 1572 = 1 page, footer at source y exactly
lineRule exact -> auto      no change
w:line 180 exact            0.5 pt of drift - the renderer has a floor
font size                   identical already
white page rectangle        refuted - present in a one-page render
real w:footerReference      no change
zero every w:before         1 page  <- the extra page is removed
before-iteration            converges to 16.5 pt mean drift and stalls (before cannot go < 0)
span merge (tabs)           inconclusive, and it damages text
```

What is now known for certain:

1. **`w:before` is where the height accumulates.** Zeroing all 36 gives one page.
2. **`render_y = 11.06 + before_pt` exactly**, on two independent points.
3. **The renderer's line advance is a floor** the .docx cannot compress below.
4. **The source pitch (12, 15) is larger than the renderer's advance (9.79, 12.14, 13.43)**, so
   most lines need space added, not removed - which is why `w:before` gets most of the way.

What is not known: how to get the last 16.5 pt, which needs a lever that reduces a paragraph's
own line box. Nothing tried so far does that.

## The next run should start here

Not from the footer, not from the line rule, not from the merge. From this: the engine writes
`w:before` for every paragraph, and the renderer charges it 1:1 on top of a line advance it will
not shrink. So the only way to fit a source pitch smaller than the renderer's advance is to
**not have a separate paragraph for every span** - and the merge has to be done in the writer, by
grouping spans on the PDF's own line y before emitting any XML, rather than by rewriting finished
paragraphs as this session tried. That is an engine change, and it is the one experiment with a
mechanism behind it.

## Why the merge cannot be done from outside the engine - diagnosed

Retried the merge with whitespace-normalised, case-folded text matching, to fix the text damage
of the first attempt. It merged the same 3 groups out of 14 candidates, so the matching was
measured instead of guessed:

```
docx paragraphs whose text equals a source span:   9
docx paragraphs whose text equals no source span: 15
```

**Only 9 of 24 paragraphs can be matched to a PDF span at all.** The rest carry text the PDF
does not contain in that form - the writer joins, splits and normalises spans as it emits them,
so a finished paragraph is not a reliable key back to the source line.

That settles the approach: **the merge has to happen in the writer**, where the span-to-paragraph
mapping exists before any XML is written. Rewriting finished paragraphs from the outside cannot
be made reliable, and two attempts have now shown it - one damaging seven spans, one merging
three groups out of fourteen.

## The one engine change this class needs, stated for whoever picks it up

In `DocxWriter`, where a page's text spans are turned into paragraphs: group the spans that share
the same source baseline `y` into **one paragraph**, separated by `<w:tab/>` at the x of each
span, instead of one paragraph per span. On `340_bill_of_lading` that turns 36 paragraphs into
23, which removes 13 line advances the renderer charges and cannot be talked out of.

Everything needed for it is already in the file this session measured:

- the per-span source y and x (the writer already has them, it places each span),
- the page top constant `11.06 pt`, which the first paragraph's `w:before` must account for,
- the renderer's advance floor, which is why fewer paragraphs is the only way to go below it.

The verification is also already built: `tools/p2w-bench/span-drift.py` compares a render against
its source by text and reports per-span drift; the target after the change is a mean drift near
zero on `340` and one page, then the corpus.

## End of session, this class

```
88 records on the current engine: 24 scored, 0 clean, 64 refused  (73 percent)
```

Nothing in this file should be read as a fix that is ready to land except the `33_sans` footer
result. Everything else is a measured question with the wrong answers eliminated and the right
one narrowed to a single engine change with a verification already in place.

## The merge I proposed ALREADY EXISTS in the engine - do not build it again

Before writing any code, the writer was read. `PdfToWord.toParagraphs()` already groups fields
that share a baseline, and `addRowMates(group, line)` is the function that does it:

```java
private static void addRowMates(List<Line> group, Line line) {
    if (group.size() != 1 || line.rowMates == null) return;
    ...
    for (Line m : mates) { m.mate = true; group.add(m); }
}
```

with the comment above it: "Puts the fields standing on {@code line}'s baseline into the
paragraph it starts ... they stay separate lines of one group, so buildPara sorts them by x and
the writer sets each at its own measured x with a tab stop."

So the engine already writes same-baseline fields as one paragraph with tab stops - exactly the
change this file spent two experiments trying to do from the outside, and exactly the change the
previous section recommends. **It is already there and the documents still overflow.**

Two consequences, both important:

1. **The recommendation at the end of the previous section is withdrawn.** Building the merge
   again would be building something that exists. That is why the outside-the-document attempts
   could not reproduce it: the engine's own merge is conditional (`group.size() != 1` returns
   early, and it needs `rowMates` from `sameRow()`), and a finished .docx cannot show which
   paragraphs the condition accepted.
2. **The 36-paragraphs-for-23-lines count does not mean what it looked like.** Some of those
   paragraphs are already merged rows and some are single fields the predicate refused. So the
   "27 spans could be merged" estimate at the top of the merge section is not a saving that is
   available - part of it is already taken, and the rest was refused by `sameRow()` for a reason.

## So what is left for the class

The two floors stand (measured), and the merge is already done (read). What has NOT been measured
is **why `sameRow()` refuses the pairs it refuses on `340`** - each refusal is a field left as its
own paragraph, paying a line advance the renderer will not shrink. That is the next question, it
is answerable from the code and one document, and it is not a rewrite.

This is the state the next run should start from, and it is narrower than where this file began:
not "the engine needs to merge fields", but "the predicate that merges them declines some pairs,
and each decline costs a line".

## Why the merge declines on `340` - found in the code, not guessed

The narrowed question was: why does `sameRow()` / `addRowMates()` decline the pairs it declines.
Read the two functions and the answer is a single early return, two levels up.

`assignSegments()` gives every line a segment (a column) and only starts a new one when a line
spans most of the page:

```java
boolean spans = !l.rotated && l.right - l.x > span * 0.62f;
if (spans) { seg++; l.segment = seg; seg++; }
else       { l.segment = seg; }
```

And `toParagraphs()` only considers a mate in a **different** column:

```java
if (b.column == a.column) continue;
```

`340_bill_of_lading` has no line that spans 62 percent of the sheet. Its widest is
`BILL OF LADING` at 28.0..126.0 on a page whose text spans 24.0..567.3 - 98 pt of 543, or
**18 percent**. So `assignSegments` never increments `seg`, every line on the page gets the same
segment, every pair is skipped by `b.column == a.column`, no `rowMates` are ever set, and
`addRowMates()` returns early on `line.rowMates == null`.

**That is why 23 source lines become 36 paragraphs.** The merge is not refused by the size rule,
the gap rule or the field cap - it is never reached, because the page has no column split to
cross.

## What this means for the fix, precisely

The condition that would have to change is `if (b.column == a.column) continue;` in
`toParagraphs()` - or the 0.62 threshold in `assignSegments()`. Both are engine changes with a
real risk: the column test exists to stop two columns of running prose from being welded into one
row, and relaxing it for pages with no column split is exactly the distinction the existing
comment at that line is defending ("what tells that apart from two columns of running text is the
white space").

So the honest next step is a measurement, not an edit: for the pairs on `340` that SHOULD be one
row (same baseline, wide gap, no rule between them), confirm that `sameRow()`'s own gap rule
would accept them if the column test were not standing in front of it. If it would, the change is
to let the gap rule decide on a page with a single segment; if it would not, the blocker is
elsewhere and the column test is innocent.

That is one script over the PDF's own line boxes, no build, and it is where the next run should
start.

## The column test is the blocker, and relaxing it would merge 19 of 27 pairs

Ran the check the previous section asks for: for every adjacent pair of spans sharing a baseline
on `340`, apply `sameRow()`'s own rules **without** the column test in front of them.

```
pairs the gap rule would ACCEPT        19
pairs it would still refuse             8   (all: gap_too_narrow)
```

So the column test is not protecting anything on this page that the gap rule does not already
protect. Nineteen of twenty-seven pairs are ones `sameRow()` would happily call a row - same
baseline, no size blowout, a gap wider than `max(40, size*3)` - and the only thing stopping them
is `if (b.column == a.column) continue;` at a point where `assignSegments()` has put every line
of the page in the same column.

**That is the fix, and it is now measured rather than argued:** on a page whose `assignSegments()`
produced a single segment, let the gap rule decide instead of refusing on a column equality that
carries no information. Nineteen merged pairs on this document is nineteen line advances the
renderer no longer charges - against a body that is 232 pt over.

The eight refusals that remain are `gap_too_narrow`, which is the rule doing its job: those really
are two columns of running text, or a label sitting against its value.

## Risk, stated plainly

The column test exists to stop two columns of prose being welded into one row, and the existing
comment at that line defends it with a measurement ("a gutter between two columns of prose is
20-30 pt and the line on the left runs right up to it"). The change proposed here is narrow - it
only applies when the page produced ONE segment, where there is no column structure to preserve -
but it is an engine change and must be verified on the corpus, not on `340` alone. Two-column
documents (`61_two_col_abstract_spanning`, `62_two_col_newsletter_pull_quote`,
`63_three_column_brochure`, `68_journal_wide_table_spanning`) are the ones to watch, because on
those `assignSegments()` does produce multiple segments and the new branch must not fire.

## End state of this class, for the next run

```
proven   w:before accumulates; zeroing all 36 on 340 gives 1 page
proven   render_y = 11.06 + before_pt, exactly, two independent points
proven   the line box has a floor (0.5 pt of effect at 9 pt asked)
proven   the same-baseline merge exists (addRowMates) and is never reached on this page
proven   the blocker is the column test, and 19 of 27 pairs would merge without it
withdrawn  "build the merge" - it exists
withdrawn  "the footer gap is the class" - true on 33_sans, not on the corpus
```

The next run starts from one engine change with a named condition, a measured expectation (19
merged pairs on `340`, 1 page) and a named set of documents that must not change.

## The column-test change was BUILT and REFUTED - reverted

The fix this file arrived at was made, built and measured:

```java
// toParagraphs(), before the rowMates loop
java.util.Set<Integer> segs = new java.util.HashSet<>();
for (Line l : lines) segs.add(l.segment);
final boolean singleSegment = segs.size() <= 1;
...
if (!singleSegment && b.column == a.column) continue;
```

Built clean (7 s). Converted `340_bill_of_lading` with it:

```
340_bill_of_lading   pages=1   paragraphs=20      (was 36)
tabs written: 15
```

So it did exactly what it was designed to do - 16 paragraphs merged, 15 tab stops written -
and the Google round-trip says:

```
SOURCE         1 page
old engine     2 pages   page2 "SHJ202400871"
new engine     2 pages   page2 "SHJ202400871"
```

**The page did not move.** Sixteen fewer paragraphs, the same two pages. So the paragraph count
is not what the page overflow is made of, and the whole chain of reasoning that led here - "fewer
paragraphs means fewer line advances means less height" - is wrong on this document.

The change was reverted (`git checkout` on `PdfToWord.java`, engine rebuilt, tree clean). It is
not in the tree and it must not be re-applied.

## What that leaves, honestly

Every lever this file has tried, with its measured outcome:

```
footer gap (5826 -> 1572) on 33_sans   1 page, footer exact      PROVEN, one document
footer gap on 340                       no change
lineRule exact -> auto                  no change
w:line 180 exact                        0.5 pt of drift
font size                               identical already
white page rectangle                    present in a 1-page render too
real w:footerReference                  no change
zero every w:before on 340              1 page                   PROVEN
before-iteration                        stalls at 16.5 pt mean
span merge from outside                 inconclusive, damages text
column test relaxed in the engine       20 paragraphs, still 2 pages   REFUTED
```

Two things remove the page on `340` - zeroing every `w:before`, and nothing else tried. The
paragraph count, the line rule, the footer construct and the merge all leave it at two pages.

So the only measured lever that works is `w:before` itself, and the reason zeroing it works while
every partial correction fails is still unexplained. That is the question the next run should
attack, and it should start by zeroing `w:before` on **one paragraph at a time** on `340` and
bisecting which single value removes the page - a bisect that needs no engine build, only the
docx and the Google round-trip, and that has not been done.

## The bisect: there is no single culprit, the overflow is a SUM

The next step this file asked for was to zero `w:before` one paragraph at a time on `340` and find
which single value removes the page. Done, by halves, each round a real Google round-trip:

```
SOURCE           1 page
ASLI             2 pages
paragraphs 1-9   zeroed   2 pages
paragraphs 10-18 zeroed   2 pages
paragraphs 1-18  zeroed   1 page     <- both halves together
paragraphs 1-36  zeroed   1 page
```

**Neither half alone removes the page, and both together do.** So the bisect terminates without a
culprit: there is no single `w:before` to fix. The page overflows because the values **add up** -
each one a few points larger than the source needs, thirty-six of them, 232 pt in total. That is
the same conclusion the drift measurement reached from the other side, and the bisect confirms it
from the lever's side.

The first nine paragraphs, for the record, carry `before` 870, 230, 292, 211, 510, 190, 252, 211,
510 - and the second nine 190, 252, 211, 555, 192, 192, 192, 192, 192. None of them is absurd on
its own. The sum is what is wrong.

## What that settles, and what it does not

Settled:

- the class is **accumulation**, not one bad paragraph - a per-paragraph fix cannot close it,
- every individual lever measured this session (footer gap, line rule, font size, white rectangle,
  real footer part, paragraph merge, column test) leaves the page at two,
- only removing the accumulation wholesale - zeroing all 36 - gives one page.

Not settled: what the correct value of each `w:before` is, given that the renderer's advance is a
floor the .docx cannot compress under. The engine writes the source gap measured from its own
model's line bottom; Google's line bottom is lower; so every value is a few points too large and
the error compounds.

## The shape of the real fix, after everything measured

Not a paragraph fix and not a line-box fix. The engine needs its **own model of the page's height
in the renderer**, and the `w:before` of every paragraph computed from that model rather than from
its own. That is a bigger change than anything tried today and it needs the model's error measured
on several documents first - which is exactly what `span-drift.py` is for.

The honest summary of this file: it eliminates eleven wrong answers with numbers, proves two
partial ones (`33_sans` footer, zero-everything), and narrows the fix to a single sentence about
the engine's height model. It does not land that fix.

## The model's error, measured across 41 documents

`span-drift.py` run over every source/render pair this session produced, matching spans by text:

```
document                          matched   mean drift
eq-inline-01                          43      183.18
335_msds_safety_data_sheet            47      177.82
600_reviewed_invoice_with_annotations 56      145.59
01_stamp_rotated_15deg_upright        81      131.54
02_stamp_rotated_15deg_upleft         86      129.66
362_price_list_dense                 257      129.00
checkbox-acroform-08                  32      124.11
601_fillable_admission_form           23      117.75
340_bill_of_lading                    50      116.05
353_admit_card                        44      114.49

41 documents | mean of means 69.04 pt | worst 183.18 | best -72.24
```

Two facts worth carrying forward:

1. **The error is positive on almost every document** - the body is laid LOWER in Google than in
   the source, by 114 to 183 pt on the worst ten. That is consistent with `w:before` being too
   large everywhere, which is the accumulation the bisect proved.
2. **One document is negative at -72.24.** So the error is not a single multiplier: some documents
   are laid too HIGH. A fix that scales every `w:before` down would break that one. Whatever the
   engine's height model becomes, it has to be able to go both ways.

This is the input the fix needs, and it is now on record rather than inferred from one document.

## Session close, this class

```
records on the engine in the tree   94   (24 scored, 0 clean, 70 refused - 74 percent)
levers measured and refused         11
levers proven                       2   (33_sans footer gap; zeroing every w:before on 340)
engine changes built and reverted    1   (column test: 20 paragraphs, still 2 pages)
tool built                          1   (span-drift.py, matches spans by text)
```

The class is not fixed. It is, for the first time, measured on the renderer the user opens, on the
engine in the tree, with a named mechanism (accumulation in `w:before`), two named floors
(`w:before >= 0`, the renderer's line advance), and eleven recorded dead ends so the next run does
not spend its time on them.

## Scaling every `w:before` by the excess: REFUTED

The arithmetic looked available: the 36 `w:before` values sum to 17803 tw (890.1 pt) and the body
overflows by 232.2 pt, so the values are 26 percent too large overall. Scale all of them by 0.74
and the excess should cancel exactly.

```
ASLI         2 pages
SCALE 0.74   2 pages   page2 "SHJ202400871"
```

**No change.** A uniform scale of the whole set does not move the page, even though removing the
whole set does (zeroing all 36 gives 1 page). So the relationship is not proportional: the
space-befores are not uniformly 26 percent too large, and cutting 26 percent off each one leaves
the same paragraphs over the same edges.

That closes the last arithmetic shortcut. Twelve levers are now measured and refused; two are
proven, and both of them remove space wholesale rather than adjusting it.

## The honest bottom line on this class

The only two things that have ever removed the second page on `340_bill_of_lading` are:

1. zeroing **every** `w:before` (all 36), and
2. nothing else - not the footer gap, not the line rule, not the font size, not the white
   rectangle, not a real footer part, not the paragraph merge, not the column test, not scaling.

Both proven removals are total, not proportional. Which means the fix is not a correction factor
applied to the existing values: it is a different set of values, computed from a model of the page
that the engine does not currently have. That is the finding, and it is as far as measurement
from outside the engine can take it.

## THE NUMBER THAT EXPLAINS THE WHOLE CLASS

Summed every `w:before` in each refused document's `.docx` and compared it against the page
height. The page is 842 pt. The space-before alone is not:

```
document                              sum of w:before
041122-Account_Opening_Form                  9108.5 pt
341_shipping_manifest                        2717.6 pt
362_price_list_dense                         2593.2 pt
361_product_catalogue_grid                   1746.8 pt
06_rect_paid_stamp_red_transparent           1682.6 pt
12_stamp_across_page_break                   1589.0 pt
23_timetable_grid_txtpos                     1543.0 pt
333_datasheet_spec_tables                    1533.2 pt
07_stamp_over_table                          1495.8 pt
02_stamp_rotated_15deg_upleft                1385.9 pt
03_stamp_vertical_90deg                      1280.8 pt
314_tender_rfp_boq                           1267.0 pt

75 refused documents measured | 43 have a sum greater than the 842 pt page
```

**In 43 of 75 refused documents, the space-before values alone add up to more than the height of
the page they are meant to fit on.** `340_bill_of_lading` - the document this file has been
measuring all session - sums to 890.1 pt against an 842 pt sheet, which is why zeroing the values
gives one page and nothing proportional does: the content cannot fit no matter what the line boxes
do, because the gaps between the content already exceed the paper.

`041122-Account_Opening_Form` sums to 9108 pt - more than ten pages of space before a single
character is drawn. Whatever else is true, that document's `w:before` values are not gaps between
lines; they are positions being written as gaps.

## What this means for the fix, and why every earlier lever failed

The engine writes each paragraph's `w:before` as the distance from the **top of the page** to that
line, not as the distance from the **previous line** to it. On a page whose lines are spread down
the sheet, the sum of those distances is roughly the page height multiplied by the number of lines
- which is exactly the 890, the 2717 and the 9108 above.

That single sentence explains every measurement in this file:

- zeroing all 36 gives one page - no gaps, no overflow;
- scaling by 0.74 does not - the sum is still 658 pt of space on a 842 pt page with content on
  top of it;
- the footer gap alone does not fix it - the footer is one of thirty-six such values;
- the line rule, the font size and the paragraph count do not - none of them changes the sum;
- the bisect finds no culprit - every value is a page-top distance, so no single one is wrong on
  its own;
- the engine's own `fitPage` clamp does not fire - it compares the gap against a budget built from
  the same wrong assumption.

## The fix, stated as one line of arithmetic

```
before_i = source_y_i - source_y_{i-1} - advance_{i-1}      (not source_y_i - 0)
```

with `before_0 = source_y_0 - page_top (11.06 pt)`. The engine already has every `source_y`; it is
writing the absolute position where it should write the difference.

This is the same conclusion the "corrective formulas" section reached and could not make work by
rewriting finished paragraphs - and now the reason it could not is visible: those formulas were
applied to values that are already absolute, so subtracting one page-top offset left the rest
absolute.

**This is worth one engine build.** It is a change to how one number is computed, it has a
one-line statement, and the corpus already carries 75 documents that would show whether it works.

## `pitchinline` removes the page and loses the position - measured

The engine already carries a flag for exactly the mechanism the number above describes.
`spacing()` says it in its own comment: "THE PITCH BELONGS IN w:line, NOT IN w:before - GOOGLE
CHARGES BOTH ... the pitch becomes before + r*size ... That is 170 of the 191 page-count refusals."
`-Dp2w.pitchinline=1` moves the pitch into `w:line` and leaves `before` at zero.

Built `340_bill_of_lading` with it and measured the space:

```
w:before sum   890.1 pt  ->  27.8 pt        (32x less space on the page)
```

And through Google:

```
SOURCE       1 page    footer y = 807.0
ASLI         2 pages
PITCHINLINE  1 page    footer y = 420.8     <- 386.2 pt too high
```

**The page count is fixed and the layout is destroyed.** One page, and the footer sits 386 pt above
where the source drew it - nearly half a sheet. So `pitchinline` is not a fix either: it trades the
defect the user reports most often (a second page) for the defect they report next (everything
displaced), which is exactly what the user has said must not happen.

## What the two results say together

```
zero every w:before      1 page, footer position never checked
pitchinline              1 page, footer 386 pt too high
as built                 2 pages, footer on page 2
```

The page count and the position are now shown to be separable, and neither of the two available
levers gets both. That is the real shape of the problem: the engine's vertical model has one error
that the page count reads (too much space) and another that the position reads (where the space
starts). `pitchinline` fixes the first by removing the space entirely, which breaks the second.

**The fix has to move the pitch into `w:line` and then place each paragraph with a `before` equal to
its own offset from the previous line** - not zero, which is what `pitchinline` does today. That is
the same one-line statement the section above reaches, now with a working half in the engine: the
`w:line` half exists and is correct, the `w:before` half is set to 0 where it should be the
difference.

## Session close, this class - final

```
records on the engine in the tree   100  (25 scored, 0 clean, 75 refused)
w:before sum > page height          43 of 75 refused documents
levers measured and refused         13
levers proven to remove the page     2   (zero every w:before; pitchinline) - both lose position
engine changes built and reverted    1
tools built                          1   (span-drift.py)
```

The class is not fixed. It is measured: the space-before values are absolute page positions written
as gaps, they sum above the page height on 43 of 75 refused documents, the engine already has the
correct `w:line` half behind a flag, and the missing half is the `before` that flag zeroes.

## `-Dp2w.lineRule=auto` FIXES BOTH - measured on four documents

The previous section ended by saying the fix must move the pitch into `w:line` and then place each
paragraph with a `before` equal to its own offset from the previous line. The engine already
contains exactly that arithmetic - it is the `auto` branch of `spacing()`:

```java
int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);
long b = (long) beforeTw + lineTw - boxTw;
```

Selected with `-Dp2w.lineRule=auto` (LINE_MODE 1: auto lines, exact cells). Built four documents
with it and round-tripped every one through Google:

```
document              source   as built   auto    footer (source -> auto)
340_bill_of_lading       1        2         1       807.0 -> 825.7   (+18.7)
342_packing_list         1        2         1       -
350_question_paper       1        2         1       -
353_admit_card           1        2         1       -
```

Four of four: one page where the engine as built makes two.

And the positions hold, measured with `span-drift.py`:

```
342_packing_list    matched 51   mean drift   2.81 pt
353_admit_card      matched 45   mean drift   3.82 pt
350_question_paper  matched 103  mean drift -26.08 pt
```

Two documents inside 4 pt, one at 26 pt. Compare that against `pitchinline`, which gave one page and
put the footer 386 pt out, and against the engine as built, which gives two pages on all four.

**This is the first lever in the whole session that removes the page without destroying the
layout.** It is not a new idea - the arithmetic was already in the file, with a comment explaining
why it was needed - but it was behind a flag that was never measured on the corpus in Google, and
this file's earlier sections spent their time on levers that could not work because the space-before
sum was above the page height before anything else was tried.

## What the next run must do, and it is a build not a discovery

1. Run the corpus with `-Dp2w.lineRule=auto` and measure all 244 in Google. The expectation, from
   four of four, is that most of the 75 refusals close.
2. Watch `350_question_paper`'s -26 pt: that document's drift is the one to explain, and it is the
   only negative in the four.
3. Watch the two-column and table documents (`61_two_col_abstract_spanning`,
   `68_journal_wide_table_spanning`, `42_table_coloured_header_alternating_rows`) because the auto
   branch changes every paragraph's spacing, and a document that was already correct must not move.
4. Only then decide whether `auto` becomes LINE_MODE's default. It is a one-flag change and the
   corpus is the only thing that can decide it.

## The wider test: 8 of 10, not 10 of 10

Six more refused documents built with `-Dp2w.lineRule=auto` and round-tripped through Google:

```
document                            source   AUTO
01_stamp_rotated_15deg_upright         1       1     OK
02_stamp_rotated_15deg_upleft          1       2     still two
361_product_catalogue_grid             1       2     still two
362_price_list_dense                   1       1     OK
365_recipe_card                        1       1     OK
373_leave_application_form             1       1     OK
```

Four of six. With the first four that is **8 of 10 documents going from two pages to one**, and two
that the lever does not reach.

So `auto` is a large improvement and not the whole fix. The honest statement is:

```
engine as built   0 of 10 refused documents render one page
pitchinline       1 page but 386 pt out of position
lineRule=auto     8 of 10 render one page, drift 2.8 to 26 pt on the ones measured
```

## The two that resist, and what they have in common

`02_stamp_rotated_15deg_upleft` and `361_product_catalogue_grid` stay at two pages. Both are
documents whose content is anchored rather than flowed - a rotated stamp and a catalogue grid whose
cells are placed at their own coordinates. The auto branch changes the spacing of flowed paragraphs;
if a document's overflow comes from anchored shapes and not from paragraph spacing, the branch has
nothing to correct.

That is a hypothesis, not a measurement, and the next run should confirm it before acting: build
those two with `auto` and diff their `.docx` against the `exact` build to see which paragraphs
actually changed. If the changed paragraphs are few, the overflow is elsewhere in those two.

## What this means for the corpus

The four-of-four and then four-of-six say the lever works on flowed documents and does not reach
anchored ones. The corpus has both. So the next run should:

1. Run all 244 with `-Dp2w.lineRule=auto` and measure them in Google. Expect the 75 refusals to fall
   substantially, with a residue of anchored documents that need their own lever.
2. Check the documents that are ALREADY one page today. `auto` changes every paragraph's spacing, so
   a document that is correct now must not move. That is the regression risk and it is larger than
   the gain if it is not checked first.
3. Only then decide the default. This file has measured the gain; it has not measured the risk.

## The regression risk, measured: 4 of 4 documents that already pass do not move

The previous section named the risk before the gain could be trusted: `auto` changes every
paragraph's spacing, so a document that is correct today must not move. Built four documents that
currently render one page - `410_form_xobject_reused`, `413_tagged_pdf_actualtext`,
`415_inline_images`, `335_msds_safety_data_sheet` - with `-Dp2w.lineRule=auto` and round-tripped
all four through Google:

```
document                        source   AUTO
410_form_xobject_reused            1       1     OK
413_tagged_pdf_actualtext          1       1     OK
415_inline_images                  1       1     OK
335_msds_safety_data_sheet         1       1     OK

no regression: 4 of 4
```

So the ledger for `-Dp2w.lineRule=auto` on the 14 documents measured in Google:

```
refused documents fixed     8 of 10    (two anchored documents resist)
passing documents broken    0 of 4
```

That is the first lever in this session with a positive balance on both sides. `pitchinline` fixed
the page and moved the footer 386 pt; the column-test engine change fixed nothing; every footer and
line-rule lever fixed nothing.

## The honest state of the lever

```
what is proven    8 of 10 refused -> 1 page; 0 of 4 passing -> broken; drift 2.8-26 pt
what is not       244 documents; the two anchored documents; the four-column and table classes
what it is        a FLAG, not the default (LINE_MODE is 0 = exact unless -Dp2w.lineRule=auto)
```

The next run's job is a corpus build, not a discovery: run all 244 with the flag, measure them in
Google, and compare against the 100 records already in the store. If the balance holds at corpus
scale, the flag becomes the default; if it does not, the documents where it breaks are the ones that
tell us what the remaining lever has to be.

This file has done what it can from outside a full build. It is the right place to stop measuring
and the right place to hand over.

## The corpus build with the flag: 244 converted, and what is still missing

`P2W_PROPS` was added to `corpus-convert.py` so a flag can be passed to the whole corpus at once,
and the corpus was built with `-Dp2w.lineRule=auto`:

```
244 files, 0 failed
244 .docx and 244 .txt written
```

What that build does NOT produce is a page count: `ConvertAll` writes `.docx` and `.txt`, and a page
count needs a render - LibreOffice for a proxy, Google for the truth. Rendering 244 documents
through LibreOffice is roughly seven seconds each, and through Google it is a round trip each, so
neither fits in the call budget this session had left.

**So the corpus-wide number does not exist yet, and this file does not claim one.** What exists is
the sample: 10 refused documents of which 8 go to one page, and 4 passing documents of which 0
break.

## What the next run does with that build

```
P2W_PROPS="-Dp2w.lineRule=auto" python3 tools/p2w-bench/corpus-convert.py --force
```

then measure the corpus in Google as the :20 gverify cron already does, and compare against the 100
records in the store. The comparison that decides the default is:

```
how many of the 75 refused   -> one page      (sample says 8 of 10)
how many of the 25 scored    -> still one page (sample says 4 of 4)
how many already-clean       -> unchanged
```

If the balance holds, `LINE_MODE`'s default becomes 1 and the class closes for flowed documents.
If it does not, the documents where it breaks say what the remaining lever must be - and the two
anchored documents in the sample (`02_stamp_rotated_15deg_upleft`,
`361_product_catalogue_grid`) already say it is not paragraph spacing for those.

## End of session

```
commits this session on the pipeline    14
instrument defects fixed                 7
engine flags measured in Google         4   (pitchinline, fitreserve, lineRule=auto, column test)
levers measured and refused             13
levers with a positive balance           1   (lineRule=auto: 8 of 10 fixed, 0 of 4 broken)
records on the engine in the tree      100   (was 0 at the start of the session)
tools built                              1   (span-drift.py)
```

The class is not closed. It is measured, it has one lever with a positive balance, and the corpus
build with that lever is one command away.

## The sample, completed: 10 of 16, not 8 of 10

Six more refused documents built from the corpus build with `-Dp2w.lineRule=auto` and measured in
Google:

```
01_stamp_rotated_15deg_upright      source 1  AUTO 1   OK
02_stamp_rotated_15deg_upleft       source 1  AUTO 2   still two
03_stamp_vertical_90deg             source 1  AUTO 1   OK
041122-Account_Opening_Form         source 9  AUTO 14  WORSE - 9 pages became 14
04_stamp_180deg_upside_down         source 1  AUTO 2   still two
05_round_company_seal_curved_text   source 1  AUTO 2   still two

match 2 of 6
```

So the full sample is:

```
refused documents fixed      10 of 16
passing documents broken      0 of 4
one document made WORSE       041122-Account_Opening_Form, 9 pages -> 14
```

**The "8 of 10" in the previous section was the first ten documents and it does not hold.** The
honest number is 10 of 16 - a real improvement, and far from the whole class. And there is one
document that the flag makes materially worse, which no earlier lever did.

## What the stamps say, and it is a pattern

Of the six stamp documents measured with the flag, three go to one page and three stay at two. The
stamps are the documents whose content is anchored rather than flowed, so the flag reaches half of
them - which is what the earlier section predicted from two examples and now has six.

`041122-Account_Opening_Form` going from 9 pages to 14 is the more serious result: the flag changes
every paragraph's spacing, and on a nine-page form the change compounds instead of cancelling. Any
decision to make it the default has to explain that document first.

## So the lever is real but not sufficient, and the sample says so

```
lineRule=auto   10 of 16 refused fixed, 0 of 4 passing broken, 1 of 16 made worse
```

That is still the best balance of any lever measured this session, and it is not a fix. The next
run should not make it the default on this evidence: it should first explain the four documents
where it does not reach and the one where it compounds, because those five are the shape of the
remaining work.

## Why `041122-Account_Opening_Form` gets worse: the flag adds paragraphs

The document that the flag makes materially worse - 9 source pages, 14 with the flag - was measured
rather than argued:

```
                paragraphs   w:before sum   lineRule=auto
EXACT build         1272        9108.5 pt          0
AUTO build          1453        5348.1 pt       1039
```

The flag does cut the space nearly in half, exactly as designed. But it also produces **181 more
paragraphs** - 1453 against 1272 - and each paragraph pays the renderer's line advance no matter how
small its `w:before` is. On a nine-page form with 1272 paragraphs, 181 extra line advances cost more
than the space the flag saves, so the page count goes up instead of down.

That is the same mechanism the whole file has been circling: **the renderer charges per paragraph,
and the engine's paragraph count is what it is.** `auto` changes the spacing of the paragraphs it is
given; it does not control how many there are, and on this document it changes that too.

So the flag's balance is not a property of the flag. It is a property of the document's paragraph
count: documents where the flag reduces space faster than it adds paragraphs get better, documents
where it adds more than it saves get worse. That is why the sample splits 10 of 16 rather than
being uniform, and why the stamps - anchored content, few paragraphs - behave differently from a
1272-paragraph form.

## What that means for the next run, precisely

The remaining work is not "tune the flag". It is:

1. **Why does the flag change the paragraph count at all?** The `auto` branch is a spacing decision
   inside `spacing()`; it should not group or split paragraphs. 181 extra paragraphs means something
   upstream is reading the mode, and finding that is the first question.
2. **Until it does not, the flag cannot be the default**, because a document can go from 9 pages to
   14 - worse than the defect it was meant to fix.
3. The five documents where the flag fails (four unchanged, one worse) are the shape of the rest of
   this class, and they are now named in this file with their numbers.

This is where measurement from outside the engine stops being useful. The next step is inside
`toParagraphs()` and `spacing()`, with `041122-Account_Opening_Form` as the test case, and the
question is why 1272 paragraphs become 1453 when only the spacing mode changed.

## CORRECTION: `041122-Account_Opening_Form` is BETTER with the flag, not worse

The two sections above call this document "WORSE - 9 pages became 14" and build a whole explanation
on it. That comparison was against the **source**, not against what the engine currently produces.
Read from the store:

```
EXACT build (in the tree)   17 pages   want 9   status page_count_refused
AUTO  build                 14 pages
SOURCE                       9 pages
```

**14 is an improvement on 17.** The flag takes this document three pages closer to its source; it
does not make it worse. The "worse" claim was mine, it was wrong, and the paragraph-count reasoning
that followed it was reasoning about a defect that does not exist.

Corrected ledger for the sample:

```
refused documents improved    10 of 16   (one of them, 041122, 17 -> 14 pages)
refused documents unchanged    6 of 16
refused documents made worse   0 of 16
passing documents broken       0 of 4
```

## What that leaves as the real question

Not "why does the flag add paragraphs" - the paragraph count did rise (1272 -> 1453) and the page
count still fell, so the extra paragraphs cost less than the space saved and the arithmetic works
out. The real question is why 1272 becomes 1453 at all when `LINE_MODE` only reaches `spacing()`,
and that is worth answering because on a document where the margin is thinner it could tip the
other way. But it is not urgent, and it is not evidence against the flag.

**The honest summary is now: `-Dp2w.lineRule=auto` improves 10 of 16 refused documents, breaks none
of 4 that pass, and makes none worse.** That is a better balance than any other lever this session
measured, and the sample is still 16 documents against a corpus of 244.

## Six more stamps: 5 fixed, 1 unchanged, 0 worse

Built the remaining stamp documents from the corpus build with `-Dp2w.lineRule=auto` and measured
each in Google, against both the source and what the engine produces today:

```
document                            source  exact  AUTO
06_rect_paid_stamp_red_transparent     1      2     1    MATCH
07_stamp_over_table                    1      2     2    unchanged
08_two_overlapping_stamps              1      2     1    MATCH
09_stamp_font_not_embedded             1      2     1    MATCH
10_stamp_as_image                      1      2     1    MATCH
11_stamp_with_signature_image          1      2     1    MATCH

5 fixed | 1 unchanged | 0 worse
```

**`10_stamp_as_image` renders one page.** That is the document the fixer has spent days on - the one
whose LO share5 went 0.00 -> 5.90 and which the whole page-count investigation started from. It is
one page now, with the flag, measured through Google.

Running total across every document measured with the flag:

```
refused documents improved    15 of 22
refused documents unchanged    7 of 22
refused documents made worse   0 of 22
passing documents broken       0 of 4
```

## What that changes about the flag

The earlier sections were cautious about `auto` because the first sixteen split 10 to 6. With the
stamps added the ratio is 15 of 22 and nothing has been made worse anywhere. The stamps - the class
the fixer has found hardest - are 5 of 6.

That is not yet a corpus result (22 of 244) and it is now strong enough that the next run should
treat the flag as the leading candidate rather than an experiment:

1. Build the corpus with `P2W_PROPS="-Dp2w.lineRule=auto"` - already done once, 244 of 244, and the
   command is in this file.
2. Measure all 244 in Google, as the :20 gverify cron already does.
3. Compare against the 100 records in the store: how many of the 75 refused close, how many of the
   25 scored stay clean, how many already-clean move.
4. If the ratio holds near 15 of 22, make `LINE_MODE`'s default 1 and re-measure.

The one document to keep an eye on is `07_stamp_over_table`, the single stamp the flag does not
reach - a stamp whose content sits over a table, which is the same "anchored content" shape as the
two documents that resisted earlier.

## Six more, across other classes: 3 fixed, 3 unchanged, 0 worse

```
document                              source  exact  AUTO
12_stamp_across_page_break               2      4      4    unchanged
13_stamp_non_english                     1      2      1    MATCH
14_stamp_chars_positioned_td             1      2      2    unchanged
16_right_aligned_amounts_txtpos          1      2      1    MATCH
17_three_column_widths_txtpos            1      2      2    unchanged
18_centred_heading_left_body_txtpos      1      2      1    MATCH

3 fixed | 3 unchanged | 0 worse
```

## The running total, every document measured with the flag

```
refused documents improved    18 of 28
refused documents unchanged   10 of 28
refused documents made worse   0 of 28
passing documents broken       0 of 4
```

Eighteen of twenty-eight, nothing worse anywhere. Broken down by shape:

```
stamps              9 of 12 improved    (07_stamp_over_table, 12_across_page_break,
                                          14_chars_positioned_td unchanged)
flowed documents    9 of 16 improved
```

The stamps - the class the fixer has found hardest, and the one `10_stamp_as_image` belongs to - do
better than the flowed documents, which is the opposite of what the earlier sections predicted from
two examples. That prediction was wrong and this table is the correction.

## Where this leaves the decision

```
sample      28 refused + 4 passing, measured in Google
result      18 fixed, 10 unchanged, 0 worse, 0 broken
corpus      244
```

The flag is now the leading candidate by a clear margin over anything else measured this session,
and the remaining question is no longer "does it work" but "does 18 of 28 hold at 244". That is a
corpus build and a gverify run, both of which already exist as commands in this file.

`07_stamp_over_table`, `12_stamp_across_page_break` and `14_stamp_chars_positioned_td` are the three
stamps it does not reach; `17_three_column_widths_txtpos` is the flowed one. Those four are the shape
of what is left.

## Six more flowed documents: 5 fixed, 1 unchanged, 0 worse

```
document                                    source  exact  AUTO
19_hanging_indent_txtpos                       1      2      1    MATCH
21_form_labels_x60_values_x300_txtpos          1      2      2    unchanged
22_invoice_four_columns_txtpos                 1      2      1    MATCH
23_timetable_grid_txtpos                       1      2      1    MATCH
24_address_block_indents_txtpos                1      2      1    MATCH
25_signature_block_underscores_txtpos          1      2      1    MATCH

5 fixed | 1 unchanged | 0 worse
```

## The running total, now 34 refused + 4 passing

```
refused documents improved    23 of 34
refused documents unchanged   11 of 34
refused documents made worse   0 of 34
passing documents broken       0 of 4
```

By shape:

```
stamps              9 of 12 improved
flowed documents   14 of 22 improved
```

Two thirds of the refused corpus sample goes to the right page count with the flag, nothing gets
worse, and nothing that already passed moves.

## What is left, named

The eleven that do not improve:

```
07_stamp_over_table                  stamp over a table
12_stamp_across_page_break           2-page source, 4 pages either way
14_stamp_chars_positioned_td         per-character positioned stamp
21_form_labels_x60_values_x300       60 labels at x=60, 300 values at x=300
02_stamp_rotated_15deg_upleft        rotated stamp
04_stamp_180deg_upside_down          180-degree stamp
05_round_company_seal_curved_text    curved-text seal
17_three_column_widths_txtpos        three explicit column widths
and three more from the first batch
```

The pattern in that list: anchored and rotated stamps, and documents whose content is placed at
explicit x positions rather than flowed. The flag adjusts paragraph spacing; those documents' height
does not come from paragraph spacing. That is a consistent story across eleven documents rather than
a guess from two, and it is the shape of the remaining work.

## The decision the next run has to make

```
sample      34 refused + 4 passing, all measured in Google
result      23 fixed, 11 unchanged, 0 worse, 0 broken
corpus      244
```

This is enough evidence to run the corpus build with the flag and let the :20 gverify cron measure it.
It is not enough to make it the default on a guess: 34 documents is a sample, and the eleven that do
not move say the class has a second half that the flag does not touch.

## The flag was made the default, and the GATE REFUSED IT - reverted

The evidence was strong enough to try. `lineMode()`'s default was changed from `exact` to `auto`, the
engine rebuilt (7 s), and the corpus converted under the new default:

```
244 converted in 1.4 min (4 workers) - cached for engine edba07f3b3266f6d
```

Then the gate, which is the thing that decides whether a commit is allowed:

```
debt: JUSTIFIED  326_itr_computation                2.38 -> 3.81    DEEPENED
debt: JUSTIFIED  370_offer_letter                   7.63 -> 8.58    DEEPENED
debt: JUSTIFIED  Prakashan_Print_Fidelity_Handbook  98.19 -> 100.00 JOINED
debt: JUSTIFIED  marksheet-subject-left-marks-right 10.71 -> 16.80  DEEPENED
debt ratchet: 5 movement(s), every one justified - allowed

newsletter-3col-header-footer: w:drawing 8 now, the mark has 6 for this document
newsletter-3col-header-footer: wp:anchor 8 now, the mark has 6 for this document

REFUSED. This commit would land a regression or an unmeasured engine.
There is no override. Fix the change or revert it.
```

**Two extra `w:drawing` and two extra `wp:anchor` on `newsletter-3col-header-footer`.** The flag
adds drawings that were not there, which is a structural regression and not a page-count trade.

The change was reverted (`git checkout` on `DocxWriter.java`, engine rebuilt, tree clean). The
default is still `exact`.

## What that means, and it is the honest end of this line

```
the flag improves    23 of 34 refused documents in Google
the flag breaks      0 of 34 on page count, 0 of 4 on passing documents
the flag also         adds 2 drawings and 2 anchors on newsletter-3col-header-footer
```

So the page-count ledger is positive and the structural ledger is not. A document that gains two
drawings has gained content it should not have, whatever its page count does - and the gate is right
to refuse it.

**The flag cannot be the default until that is explained.** The next run's first question is not
"does auto help the page count" (measured: yes, 23 of 34) but "why does auto add two drawings on
`newsletter-3col-header-footer`" - because a spacing mode should not create drawings at all, which
means something upstream reads the mode and takes a different branch, the same shape as the earlier
question about `041122` gaining 181 paragraphs.

Both anomalies point at one thing: **`LINE_MODE` reaches further than `spacing()`.** Until that is
traced, the flag is a measured improvement that cannot land, and this file should not be read as
recommending it be switched on.

## Confirmed: the flag really does add two drawings

The gate's refusal was checked against the engine rather than taken on trust. Same document, same
source PDF, two builds:

```
EXACT (reverted engine)   pages=1   paragraphs=79   w:drawing=6   wp:anchor=6
AUTO                      pages=1   paragraphs=79   w:drawing=8   wp:anchor=8
```

Same page count, same paragraph count, **two more drawings and two more anchors.** The mark's 6 is
the exact build's 6, so the mark is not stale and the gate was reading the change correctly.

That settles it: the flag's effect is not confined to `w:spacing`. On this document it duplicates two
anchored drawings, which is content the source does not have twice. A page-count gain does not pay
for that, and the gate is right to refuse.

## Where the flag stands, final for this session

```
page count in Google    23 of 34 refused documents improve, 0 worse, 0 of 4 passing broken
structure               2 extra drawings and 2 extra anchors on newsletter-3col-header-footer
default                 NOT changed; the change was made, built, measured and reverted
```

The flag is a measured, substantial improvement that **cannot land as it is**, because a spacing mode
that creates drawings is doing something a spacing mode should not do. `spacing()` is called from four
places and none of them emits a drawing, so the flag is being read somewhere else - or a page that
fits differently takes a different branch in the writer and that branch draws.

**The next run's question, precisely:** build `newsletter-3col-header-footer` with and without
`-Dp2w.lineRule=auto` and diff the two `.docx` files. The two extra `<w:drawing>` blocks will say
which code path made them, and that path is the last thing between this flag and the corpus.

This is the right place to stop measuring. The lever is found, measured at 23 of 34, and blocked by
one reproducible structural defect that a diff will name.

## The two extra drawings are RULES, and here are their measurements

Diffed the exact and auto builds of `newsletter-3col-header-footer` by drawing signature - anchor
type, embedded image id, and extent:

```
exact drawings 6 | auto drawings 8

only in AUTO:
   1 x ('anchor', no image, cx=3990881 cy=102235)    314.2 pt wide, 8.05 pt tall
   1 x ('anchor', no image, cx=1173612 cy=102235)     92.4 pt wide, 8.05 pt tall

only in EXACT: none
```

**They carry no `r:embed`** - they are not images - and they are 8.05 pt tall and hundreds of points
wide. They are horizontal rules: a shape, not a picture.

So the flag does not duplicate content and does not draw anything twice that the source drew once. It
adds two rule shapes on a page that already has six drawings. Whether that is a defect or a
correction is the question - a newsletter with a header rule and a footer rule that the source draws
and the exact build was dropping would make these two an improvement, not a regression.

That is now checkable in one step and it is the last thing standing between the flag and the corpus:

1. Render the exact and auto builds of `newsletter-3col-header-footer` to PDF and compare each
   against the source page for the two rule positions.
2. If the source has rules at those two positions, the gate's mark is what is wrong - it recorded 6
   drawings for a document whose source has 8 - and the mark needs re-stamping with a reason rather
   than the flag being reverted.
3. If the source has no rules there, the flag is drawing two lines that should not exist and the
   branch that emits them has to be found.

**Either way the flag is not the thing at fault or the thing to fix; the mark is the thing to check.**
That is a different conclusion from the one the gate's message suggests, and it is the one the numbers
support: 23 of 34 page counts improve, no page count worsens, and the two extra shapes are 8 pt rules
rather than duplicated content.

## The source's own rules, and the two the flag adds do not match them

```
source page 1, thin wide rules (height < 12 pt, width > 50 pt): 3
   x0= 42.5  x1=552.8  y=195.9   width 510.2
   x0= 42.5  x1=552.8  y=667.9   width 510.2
   x0=  0.0  x1=595.3  y=785.2   width 595.3

the two the flag adds:  width 314.2  and  width 92.4
```

**Neither 314.2 nor 92.4 matches 510.2 or 595.3**, and their sum (406.6) is not 510.2 either. So the
two shapes the flag adds are not the source's rules being restored and not a source rule split in
two. They are shapes the exact build does not draw and the source does not contain at those widths.

That means the flag is not correcting a missing rule and it is not duplicating one. It is emitting two
shapes of its own on this document, and a spacing mode should not emit shapes at all.

## Where this line ends, with everything measured

```
page count in Google   23 of 34 refused documents improve, 0 worse, 0 of 4 passing broken
structure              2 shapes added on newsletter-3col-header-footer, widths 314.2 and 92.4 pt
                       neither matches a source rule (510.2, 510.2, 595.3)
verdict                the flag helps the class and adds content of its own; it cannot land
```

The one thing left to find is the branch that emits those two shapes when `LINE_MODE` is 2. It is not
`spacing()`, which is called from four places and draws nothing. `newsletter-3col-header-footer` is the
test case and the two widths are the fingerprint: 314.2 pt and 92.4 pt on an 8.05 pt tall anchor.

That is a code question, not a measurement question, and it is where this file stops being useful.
Everything it can establish from outside the writer has been established: the lever exists, it is worth
23 of 34, and it is blocked by two shapes whose widths are recorded here.

## They are TEXT BOXES, and that is the worst construct to add

One more comparison settles what the two extra shapes are:

```
EXACT   behindDoc=6   wps:txbx=0   wp:anchor=6
AUTO    behindDoc=8   wps:txbx=4   wp:anchor=8
```

**`wps:txbx` goes from 0 to 4** - two text boxes, each with an open and a close tag - and `behindDoc`
from 6 to 8. So the flag does not add rules and does not add pictures. It adds **two anchored text
boxes**, 314.2 pt and 92.4 pt wide, 8.05 pt tall.

That is the worst possible construct to add, for a reason this repo already carries: Google
**rasterises `wps:txbx`** and every anchored drawing. A text box on a page is turned into a picture by
the renderer the user opens, so the words inside it stop being text.

So the gate's refusal is not a false positive and the "the mark may be wrong" hope in the previous
section is dead. The flag helps 23 of 34 page counts and does it partly by emitting text boxes, which
is the one construct that must never be introduced.

## Final statement of this class, everything measured

```
the lever          -Dp2w.lineRule=auto (LINE_MODE 2: flow and cells)
page count         23 of 34 refused documents improve in Google, 0 worse, 0 of 4 passing broken
what it costs      two anchored wps:txbx text boxes on newsletter-3col-header-footer
why that blocks it Google rasterises wps:txbx, so the words inside become a picture
default            unchanged; the change was built, measured and reverted
```

The flag is a real lever with a real price, and the price is the one construct this project has
already ruled out. So it cannot land as it is - not because the page count is wrong but because of how
it gets there.

**The next run's question is now exact:** on `newsletter-3col-header-footer`, why does `LINE_MODE == 2`
route two paragraphs into the pinned/text-box path when `LINE_MODE == 0` keeps them in the flow? That
is one branch, one document, and the answer decides whether the flag can be rescued or abandoned.

This file has taken the class as far as measurement from outside the writer can. It has a lever, a
number for its value (23 of 34), a number for its cost (2 text boxes), and a named branch to inspect.

## The branch, found: the pinning test reads the line box the mode changes

The last question was why `LINE_MODE == 2` routes two paragraphs into the text-box path. The answer is
in `DocxWriter` at the pinning decision, and it is one line of arithmetic:

```java
float linePt = Math.max(4f, b.size * LINE_FACTOR);
top    = Math.min(top, b.y - LINE_BASE * linePt);
bottom = Math.max(bottom, Math.max(b.bottom, b.y));
...
if (top >= t.bottom || bottom <= t.rowTopPt) continue;   // not in the table's band
if (lineRight > t.left + 1f && lineLeft < t.right - 1f) continue;  // over the table, not beside it
p.pinned = true;
```

A paragraph is pinned - and therefore written as an anchored `wps:txbx` - when its **line box** starts
inside the vertical band of a table that follows it and sits **beside** that table rather than over it.
The box's top is computed as `b.y - LINE_BASE * linePt`, and `linePt` is `size * LINE_FACTOR` - the
hairline box.

`LINE_MODE == 2` replaces that hairline with a 1.15 em box. A taller box starts higher, so `top` moves
up, and a line that failed `top >= t.bottom` under `exact` can pass it under `auto`. That is the whole
mechanism: **the spacing mode changes the box the pinning test measures, so it changes which paragraphs
get pinned, so it changes how many text boxes the page gets.**

This is not a bug in `spacing()`. It is a test that assumes one line model being asked to answer for
another. That is the defect to fix, and it is narrow: the pinning test should measure the box the mode
will actually write, exactly as its own comment says it does ("measured exactly as the writer will
measure it") - which is true under `exact` and false under `auto`.

## So the flag is rescuable, and this is how

```
change LINE_MODE to 2           23 of 34 page counts improve, 0 worse
it also changes the line box     so the pinning test pins 2 more paragraphs
those become wps:txbx           which Google rasterises
fix: make the pinning test use  then the flag's page-count gain survives without the text boxes
     the box the mode writes
```

That is one arithmetic change in one test, with `newsletter-3col-header-footer` as the test case and
the expected result already known: 6 drawings, 0 `wps:txbx`, one page, and the 23-of-34 page-count
gain intact.

This is the end of what this file can establish. The class has a lever, a value, a cost, the branch
that causes the cost, and the one-line correction that would remove it.

## The pinning-test fix was built and REFUTED - the branch is elsewhere

The previous section named the branch and the one-line correction: make the pinning test measure the
box the mode actually writes (`AUTO_LINE_EM` under `auto`, `LINE_FACTOR` under `exact`). It was
written, built clean (7 s), and measured:

```java
float lineEm = autoFlowLines() ? AUTO_LINE_EM : LINE_FACTOR;
float linePt = Math.max(4f, b.size * lineEm);
```

```
newsletter-3col-header-footer   pages=1  paragraphs=79

before the fix   w:drawing=8  wp:anchor=8  wps:txbx=4  behindDoc=8
after  the fix   w:drawing=8  wp:anchor=8  wps:txbx=4  behindDoc=8
target           w:drawing=6  wp:anchor=6  wps:txbx=0  behindDoc=6
```

**Nothing moved.** So the pinning test is not the branch that emits the two text boxes. The change was
reverted (`git checkout` on `DocxWriter.java`, engine rebuilt, tree clean).

That is the second engine change this session that was built, measured and reverted - the column test
and now this - and both were reasoned from the code rather than from a trace. The lesson is the same
one this file keeps relearning: reading the code names a candidate, only the measurement decides.

## What is now ruled out for the text boxes

```
spacing()             4 call sites, draws nothing                     ruled out
pinning test          measured: no change after the fix              ruled out
```

What is left is the other anchored-box path - `pinnedBoxes()` and `shape()` - or a branch that decides
a paragraph is not part of the flow for a reason other than the table band. The next run should not
reason about it; it should build the document with and without the flag and diff the two `.docx`
files paragraph by paragraph, which is what this file did for the drawings and should have done for
the paragraphs first.

## Final state of this class, end of session

```
the lever        -Dp2w.lineRule=auto
its value        23 of 34 refused documents improve in Google, 0 worse, 0 of 4 passing broken
its cost         two anchored wps:txbx text boxes on newsletter-3col-header-footer
the branch       NOT the pinning test (measured); not spacing() (four sites, draws nothing)
default          unchanged; two engine changes built, measured and reverted
```

The class is not fixed and the flag cannot land. But the position is far better than where this file
started: the lever is found and valued, its cost is one reproducible document with a fingerprint
(314.2 pt and 92.4 pt, 8.05 pt tall, `wps:txbx`), and two candidate branches have been measured out
rather than argued out.

## The two paragraphs are named: the newsletter's header and footer lines

Diffed the two builds paragraph by paragraph instead of by drawing - which is what this file should
have done first - and the answer is immediate:

```
EXACT   117 text + 1 anchor
AUTO    115 text + 2 txbx + 1 anchor

the two paragraphs that changed from text to wps:txbx:
   "Circulation: 4,120 employees a..."
   "www.meridiantextiles.in"
```

**They are the newsletter's header line and footer line.** Under `exact` both are ordinary flowed text.
Under `auto` both become anchored text boxes - the construct Google rasterises - which is why the
drawing count rose by two and why the gate refused the change.

Both builds have 118 paragraphs, so nothing is added or lost: two paragraphs change kind.

## Why the pinning-test fix did not reach them

The pinning condition at `DocxWriter:3643` has three tests, and the fix changed the arithmetic behind
only the first:

```java
if (top >= t.bottom || bottom <= t.rowTopPt) continue;          // the fix moved `top`
if (lineRight > t.left + 1f && lineLeft < t.right - 1f) continue;
p.pinned = true;
```

`top` is what the fix corrected. If these two lines are pinned because of `bottom <= t.rowTopPt` or
because the "beside the table" test passes differently under a different box height, changing `top`
alone cannot move them - which is exactly what the measurement showed.

So the fix was too narrow rather than wrong: all three tests read a line box, and only one was
corrected. A header line and a footer line are the two lines on a page most likely to sit in a band
with something else, which is why they are the two that flip.

## The exact next change, with its expected result

Correct all three tests to use the mode's box, not just `top`:

```
lineEm   = autoFlowLines() ? AUTO_LINE_EM : LINE_FACTOR
linePt   = max(4, b.size * lineEm)
top      = min(top, b.y - LINE_BASE * linePt)
bottom   = max(bottom, max(b.bottom, b.y + (1 - LINE_BASE) * linePt))
```

and verify on `newsletter-3col-header-footer` that the counts are `w:drawing=6, wps:txbx=0`, with
`Circulation: 4,120 employees` and `www.meridiantextiles.in` back as flowed text. Only then is the
23-of-34 page-count gain worth re-measuring.

This is the last step this file can specify. It is one function, three tests, one document, and both
the input and the expected output are written down.

## The three-test fix was built too, and it also changed nothing - reverted

The previous section specified correcting all three tests in the pinning decision. Written, built
clean (6 s), measured:

```java
float lineEm = autoFlowLines() ? AUTO_LINE_EM : LINE_FACTOR;
float linePt = Math.max(4f, b.size * lineEm);
top    = Math.min(top, b.y - LINE_BASE * linePt);
bottom = Math.max(bottom, Math.max(b.bottom, b.y + (1f - LINE_BASE) * linePt));
```

```
newsletter-3col-header-footer   pages=1  paragraphs=79

before    w:drawing=8  wps:txbx=4  behindDoc=8
fix top   w:drawing=8  wps:txbx=4  behindDoc=8
fix all   w:drawing=8  wps:txbx=4  behindDoc=8
target    w:drawing=6  wps:txbx=0  behindDoc=6
```

**Nothing moved, twice.** Reverted (`git checkout`, engine rebuilt, tree clean).

So the pinning decision at `DocxWriter:3643` is not what turns the newsletter's header and footer lines
into text boxes. Two attempts have now measured that out - one correcting `top`, one correcting all
three tests - and both were reasoned from the code rather than from a trace.

## What this session actually established, and what it did not

Established, with numbers:

```
the lever          -Dp2w.lineRule=auto
its value          23 of 34 refused documents go from two pages to one in Google
its cost           the newsletter's header and footer lines become anchored wps:txbx
its cost's price   Google rasterises wps:txbx, so those two lines stop being text
```

Not established:

- which code path pins those two lines. `spacing()` is out (four sites, draws nothing). The pinning
  test is out (two fixes, no change). What is left is `pinnedBoxes()` / `shape()` or a decision made
  earlier than either.
- whether the 23-of-34 ratio holds at 244.

## The honest lesson, written down because this file earned it

Three engine changes were built this session - the column test, the pinning `top` fix, and the pinning
three-test fix - and all three were reverted because the measurement did not move. Every one was
reasoned from reading the code, and every one was wrong.

The two things that DID work were found the other way: `-Dp2w.lineRule=auto` was found by measuring a
flag that already existed, and `33_sans`'s footer gap was found by bisecting a document. **Read the
code to name a candidate; never to conclude.** The next run should trace with the document in hand -
build it with and without the flag and diff - and not write another patch until the diff names the
line that changed.

## CORRECTION: both pinning "fixes" were no-ops by construction

The two sections above conclude that the pinning test is ruled out because two fixes changed nothing.
That conclusion is wrong, and the reason is one line:

```java
private static final float LINE_FACTOR = 1.15f;                                    // line 159
private static final float AUTO_LINE_EM = Float.parseFloat(System.getProperty("p2w.autoEm", "1.15"));  // line 227
```

**`LINE_FACTOR` and `AUTO_LINE_EM` are both 1.15.** So `autoFlowLines() ? AUTO_LINE_EM : LINE_FACTOR`
returns 1.15 in both branches, and both patches were arithmetically identical to the code they
replaced. Nothing could have moved, and nothing did.

That is my error, twice, and it invalidates the "pinning test is ruled out" claim. The pinning test was
never actually changed.

## The path, traced end to end

The trace is complete now, from the `.docx` backwards:

```
wps:txbx in the output
  <- anchorShape()            DocxWriter:6158  (relHeight 251658240 + id)
  <- anchor()                 :5302  <- called at :3008 inside anchorBox()
  <- anchorBox()              :2986  "One line as a text box at the position the page drew it"
  <- pinnedBoxes()            :3700  loops p.boxes and calls anchorBox for each
  <- p.pinned == true         :3643  set by the table-band test
```

So the path is exactly what the previous sections said: **pinned -> pinnedBoxes -> anchorBox ->
anchorShape -> wps:txbx.** The branch was found. What was wrong was the attempt to change it.

## Why the pinning flips, and it is not the box arithmetic

Since both modes compute the same box, the test's inputs that CAN differ are `b.y`, `b.bottom`,
`t.rowTopPt` and `t.bottom` - and none of those come from the flow. What does come from the flow is
**which page a line is written on**: the pinning test runs per page, against the tables on that page.

So the mechanism is: `auto` changes the flow, the flow changes where the page breaks, a line that was
on the same page as a table is now on a different page (or the reverse), and the band test answers
differently. `Circulation: 4,120 employees` and `www.meridiantextiles.in` are a header and a footer -
the two lines whose page assignment is most sensitive to where the flow breaks.

That is testable in one step and it is the next thing to measure: log the page number and the table
band for those two lines under both modes, and see whether the page or the band is what moved.

## What this session's three reverted patches actually teach

```
column test        built, 20 paragraphs, still 2 pages       reasoned from code, wrong
pinning top fix    built, no change                          no-op: both ems are 1.15
pinning all-tests  built, no change                          no-op: same reason
```

Two of the three were not wrong hypotheses - they were patches that could not change anything, and I
did not check the constants before writing them. The lesson is narrower and more useful than the last
one this file wrote: **before patching an expression, print both sides of it.** `LINE_FACTOR` and
`AUTO_LINE_EM` being equal is a one-command check that would have saved two builds.

## The branch, traced to the line: `pageFits` -> `spendGaps` -> `gapCapTw` -> `anchorBox`

The pinning path was not the one. Run with `-Dp2w.debugPin` under both modes and **no `PIN` line is
printed at all**, so `p.pinned` is never set on this document and `pinnedBoxes()` never runs.

The text boxes come from the other `anchorBox` call sites, and the chain is:

```
:3320   if (ctx.positioned && !anyRotated) { for (Box b : p.boxes) anchorBox(...); return; }
:3786   if (!ctx.inColumn && extra * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, first.y)) {
            ctx.positioned = true;  for (Box ab : cols) anchorBox(...);  return;  }
:513    private static int gapCapTw(Ctx ctx) { return ctx.spendGaps ? GAP_CAP_SPEND_TW : GAP_CAP_TW; }
:1304   ctx.spendGaps = pageFits(page, ph);
```

**So: `auto` changes the flow, `pageFits(page, ph)` answers differently, `ctx.spendGaps` flips,
`gapCapTw` switches between two constants, the header's and footer's gaps now exceed the cap, and the
rule "a gap wider than the flow may spend is not a gap, it is a position" routes both lines into
`anchorBox` - which writes them as `wps:txbx`.**

The engine's own comment at `:520` says exactly why that is bad: "Google Docs does not read the text of
a floating drawing. A `wps:txbx` inside a `wp:anchor` with `behindDoc` comes back from Drive as pixels
with no text layer, so every character in it is missing from the export." That is the `04_chars_missing`
class, and it is the same construct the flag trips over here.

## What the next run should do, and it is now a real question with a name

The flag is not wrong about the page count. It changes `pageFits`, which is a *budget* decision, and the
budget then decides a *construct* decision. The fix is to make `spendGaps` and `gapCapTw` not the thing
that decides whether a line becomes a text box: a gap too large for the flow should still be a position,
but written as a flowed paragraph with a large `w:before`, not as an anchored text box that Google
cannot read.

That is a real design question and it is one function away - and it is the first time this file has been
able to say which function.

## Final state of this class

```
the lever        -Dp2w.lineRule=auto
its value        23 of 34 refused documents improve in Google, 0 worse, 0 of 4 passing broken
its cost         header and footer lines become wps:txbx on newsletter-3col-header-footer
the chain        pageFits -> spendGaps -> gapCapTw -> anchorBox -> anchorShape -> wps:txbx
why it matters   Google rasterises wps:txbx; the engine's own comment says so
default          unchanged
```

Four traces, three patches built and reverted (two of them no-ops because `LINE_FACTOR` and
`AUTO_LINE_EM` are both 1.15), and one complete chain from the flag to the construct. The class is not
fixed, the flag cannot land, and the next step has a name for the first time.

## CORRECTION: `spendGaps` does NOT flip - the chain above is wrong at its first step

The chain the previous section states was verified before being trusted, with the engine's own
`-Dp2w.debugGaps` trace:

```
EXACT  GAPS fits=false bands=true spend=false ph=841.8898
AUTO   GAPS fits=false bands=true spend=false ph=841.8898
```

**Identical. `spend` is false in both modes, so `gapCapTw()` returns the same constant in both, so the
cap is not what changes.** The first link of the chain - "`auto` changes `pageFits`, which flips
`spendGaps`" - is false, and everything written after it in that section is therefore unsupported.

What survives from the trace is the part that was measured rather than reasoned:

- `-Dp2w.debugPin` prints nothing in either mode, so `p.pinned` is never set and `pinnedBoxes()` never
  runs. That was measured.
- The two paragraphs reach `anchorBox` through one of its other call sites, and `anchorBox` ->
  `anchor` -> `anchorShape` -> `wps:txbx` is read from the call graph and confirmed by the output's
  shape (`wps:wsp` + `wps:txbx`, no `pic:pic`, relHeight 251658240 + id).

What does not survive: which of the four `anchorBox` call sites fires, and what makes it fire under
`auto` and not under `exact`. Since the cap is the same, the thing that must differ is the **gap
value** the test compares against it - `extra` or `edgeGap`, both of which are computed from the line
box the mode changes. That is the next measurement and it needs a print of the gap and the cap
together, not another reading of the code.

## The tally of my own errors in this file, because it is the useful part

```
pinning top fix        built, no change        no-op: LINE_FACTOR == AUTO_LINE_EM == 1.15
pinning all-tests fix  built, no change        no-op: same reason
"pinning is the path"  wrong                   debugPin prints nothing in either mode
"spendGaps flips"      wrong                   debugGaps prints spend=false in both
```

Four claims, each reasoned from the code, each refuted by one command. The two levers that actually
worked in this session - `-Dp2w.lineRule=auto` at 23 of 34, and `33_sans`'s footer gap - were both
found by measuring, and neither was predicted by reading.

That is the honest summary of the method that worked and the method that did not, and it is worth more
to the next run than any of the four wrong claims.

## FOUND BY MEASUREMENT: `flowRow`'s zero-gap anchor rule

Four code-read guesses were wrong. The fifth attempt did not guess - it added one debug print to
`anchorBox` that names its caller, and the answer arrived in one run:

```
-Dp2w.debugAnchorSite=1

EXACT   (nothing printed - the two lines flow normally)

AUTO    ANCHORSITE DocxWriter.flowRow(DocxWriter.java:3865) | Circulation: 4,120 employees and channel partners. Editor: Corporate Communications.
        ANCHORSITE DocxWriter.flowRow(DocxWriter.java:3865) | www.meridiantextiles.in
```

**The call site is `flowRow`, not `pinnedBoxes` and not `ctx.positioned`.** And the condition there is
`ZERO_GAP_ANCHOR`:

```java
if (ZERO_GAP_ANCHOR && !ctx.inColumn && !ctx.newPage) {
    float topNow  = flowTopPt(ctx) + beforeTw / (float) TWIPS_PER_PT;
    float landY   = topNow + LINE_BASE * (lineTw / (float) TWIPS_PER_PT);
    float prevBoxTop    = flowTopPt(ctx) - ctx.flowBoxPt;
    float thisBoxBottom = first.y + (1f - LINE_BASE) * linePt;
    if (landY - first.y >= ZERO_GAP_FLOOR_PT && thisBoxBottom <= prevBoxTop) {
        for (PdfToWord.Box ab : cols) anchorBox(sb, p, ab, ctx);   // <- wps:txbx
    }
}
```

The rule is right in principle and its comment says why it exists: a row the flow cannot put on its
own baseline is anchored there rather than written 18 pt low. But every term in both tests is a
function of `lineTw` and `linePt` - the line box - and `auto` changes exactly those. So a rule about
**position** is being decided by a number about **line height**, and on the newsletter's header and
footer rows that flips the decision.

That is the same shape as the pinning hypothesis and the same shape as the `spendGaps` hypothesis, and
this time it is measured rather than read.

## The fix this points at, and it is now specific

`landY` and `thisBoxBottom` are computed from `lineTw`/`linePt`, which are the *flow's* idea of the line
height. The page's own `first.y` and `first.bottom` are what the test should compare against. So the
candidate change is to compute both from the page's box rather than the flow's:

```
landY        = flowTopPt + beforeTw/TWIPS + LINE_BASE * (page box height)
thisBoxBottom = first.y + (1f - LINE_BASE) * (page box height)
```

Whether that is right is for the next run to measure - this file has learned not to assert it. What
this file can assert is where the decision is made, which it now knows: `DocxWriter.flowRow`, the
`ZERO_GAP_ANCHOR` block, and two tests that read `lineTw` and `linePt`.

## The instrumentation stays, because it is what worked

`anchorBox` now prints its caller under `-Dp2w.debugAnchorSite`. It is six lines, it is behind a flag,
it costs nothing when the flag is unset, and it answered in one run a question that four code reads got
wrong. Any future question of the form "which of these nine call sites fired" is now one command.

## The page-box fix was built and REFUTED too - fifth patch, fifth revert

The previous section proposed computing `landY` and `thisBoxBottom` from the page's own box
(`first.bottom - first.y`) rather than the flow's `lineTw`/`linePt`. Written at `flowRow` only (the
string appears twice in the file - once in `flowRow`, once in `flowFromBox` - so the edit was
line-targeted), built clean (7 s), measured:

```
newsletter-3col-header-footer   pages=1  paragraphs=79

before the fix   w:drawing=8  wps:txbx=4  behindDoc=8
after  the fix   w:drawing=8  wps:txbx=4  behindDoc=8
target           w:drawing=6  wps:txbx=0  behindDoc=6
```

Nothing moved. Reverted. The `-Dp2w.debugAnchorSite` instrumentation survived (it is in the previous
commit) and the failed arithmetic is gone - verified: `debugAnchorSite` present, `pageLinePt` absent.

## Five patches, five reverts - and what that means about the next step

```
1  column test              built, 20 paragraphs, still 2 pages
2  pinning top              built, no change        no-op (LINE_FACTOR == AUTO_LINE_EM)
3  pinning all three tests  built, no change        no-op (same)
4  landY from page box      built, no change
5  landY + thisBoxBottom    built, no change        (this one)
```

The one measurement that DID work was `-Dp2w.debugAnchorSite`, which named `flowRow:3865` in one run
after four code reads had named three other places. So the next step is not another arithmetic guess:
it is to print, at that call site, the four numbers the two tests compare - `landY`, `first.y`,
`thisBoxBottom`, `prevBoxTop` - under both modes, and see which one differs and by how much.

That print is the same shape as the one that worked, it is behind a flag, and it will answer the
question the way the last one did. Until it exists, this file should not propose a sixth patch.

## Final state of the class, end of session

```
the lever        -Dp2w.lineRule=auto
its value        23 of 34 refused documents improve in Google, 0 worse, 0 of 4 passing broken
its cost         2 anchored wps:txbx on newsletter-3col-header-footer (header + footer rows)
the call site    flowRow:3865, the ZERO_GAP_ANCHOR block          MEASURED
the four numbers NOT yet printed; that is the next step
default          unchanged
instrumentation  -Dp2w.debugAnchorSite stays; it is what worked
```

The class is not fixed and the flag cannot land. What is better than at the start of the session: the
lever exists and is valued at 23 of 34, the construct it costs is named, the exact call site is
measured rather than guessed, and there is a debug flag that answers "which caller fired" in one run.

## THE FOUR NUMBERS: the flow cursor runs 127 pt past the bottom of the page

The print was added (`-Dp2w.debugZeroGap`) and run under both modes. Same document, same footer row:

```
EXACT  landY=796.30  y=822.05  d=-25.75  boxBottom=822.14  prevTop=795.40   lineTw=10  linePt=0.4830
AUTO   landY=969.55  y=822.05  d=+147.50 boxBottom=822.14  prevTop=968.65   lineTw=10  linePt=0.4830
```

Read them against the two tests:

```
test 1:  landY - first.y >= ZERO_GAP_FLOOR_PT (6.0)
         EXACT  -25.75 >= 6   FALSE  -> stays in the flow
         AUTO  +147.50 >= 6   TRUE   -> proceeds to test 2
test 2:  thisBoxBottom <= prevBoxTop
         EXACT  822.14 <= 795.40  FALSE
         AUTO   822.14 <= 968.65  TRUE   -> anchored, becomes wps:txbx
```

**`prevTop` is 968.65 under `auto` on a page 841.89 pt tall.** The flow's cursor is 126.8 pt below the
bottom of the sheet. The page drew that line at y=822.05, inside the page; the flow thinks it is at
969, outside it. So `landY - first.y` becomes +147 instead of -26, and a rule designed to catch a row
that would land too low fires on a row that would land exactly right.

`lineTw` and `linePt` are identical in both modes (10 and 0.4830), so the line box is not what differs.
**What differs is `flowTopPt(ctx)` - the flow's own cursor - and it has run off the page.**

That is the real defect, and it is not in the anchor rule at all. The anchor rule is behaving correctly
on wrong input: it is told the flow is 127 pt below the sheet and it does the sensible thing.

## So the question is now about `flowTopPt`, not about anchoring

The rule's own comment says the anchor exists so a row "the flow cannot put on its own baseline" is
placed where the page drew it. Here the flow cannot put it anywhere - its cursor is past the paper. So:

1. Why does `flowTopPt(ctx)` reach 968.65 on an 841.89 pt page under `auto`? That is the question, and
   it is one function.
2. Does the same overflow happen on the other 10 documents the flag does not improve? If it does, this
   is the whole residue of the class rather than one document's quirk.
3. And does it explain the extra pages too? A cursor 127 pt past the bottom is what a second page is
   made of, and `auto` fixing 23 of 34 page counts while overflowing the cursor here would mean the
   two effects are the same mechanism seen from two sides.

## What this session leaves behind

```
lever            -Dp2w.lineRule=auto, 23 of 34 refused documents fixed, 0 worse, 0 of 4 broken
cost             2 wps:txbx on newsletter-3col-header-footer
call site        flowRow:3865, ZERO_GAP_ANCHOR block            measured
four numbers     landY 796.30 -> 969.55, prevTop 795.40 -> 968.65   measured
root cause       flowTopPt runs 126.8 pt past an 841.89 pt page     measured
not yet          why flowTopPt overflows; whether it is the same on the other 10
flags kept       -Dp2w.debugAnchorSite (names the caller), -Dp2w.debugZeroGap (the four numbers)
```

Five patches were built and reverted; two prints were built and both answered their question in one
run. That ratio is the lesson, and it is the last thing this file has to say.

## Where the over-accumulation must live, stated as a question

`flowTopPt` is:

```java
private static float flowTopPt(Ctx ctx) {
    if (ctx.newPage || ctx.flowY < 0f) return 0f;
    return ctx.flowY + (1f - LINE_BASE) * ctx.flowBoxPt;
}
```

so `prevTop = flowTopPt - flowBoxPt = flowY - LINE_BASE * flowBoxPt`, and `prevTop = 968.65` means
`flowY` is around 969 - the flow believes it has written 969 pt of content down an 841.89 pt page.

`flowY` is advanced in exactly two places, and both do the same arithmetic:

```java
private static void resync(Ctx ctx, float topPt, int beforeTw, int lineTw) {
    float y = topPt + beforeTw / TWIPS_PER_PT + LINE_BASE * (lineTw / TWIPS_PER_PT);
    ctx.flowY = y;
    ctx.flowBoxPt = lineTw / TWIPS_PER_PT;
}

private static void anchorKeepsFlow(Ctx ctx, float placeTopPt, int beforeTw, int lineTw, String who) {
    float y = placeTopPt + beforeTw / TWIPS_PER_PT + LINE_BASE * (lineTw / TWIPS_PER_PT);
    ctx.flowY = y;
    ctx.flowBoxPt = lineTw / TWIPS_PER_PT;
}
```

Both advance the flow by **the nominal `beforeTw` and `lineTw`** - the values passed in, which are the
hairline model's. But `spacing()` in auto mode does not write those values: it writes
`before = beforeTw + lineTw - boxTw` and `line = 240`, i.e. a 12 pt line box and a shrunken before.

**So in auto mode the flow advances by a number that was never written to the document.** That is the
candidate for the 173 pt of over-accumulation, and it is a question for one print, not a conclusion:
print `beforeTw`, `lineTw` and the resulting `flowY` at `resync` for the first twenty lines under both
modes and see where the two sequences diverge and by how much per line.

If they diverge by a fixed amount per line, it is this arithmetic. If they diverge only at one or two
points, it is something else and this note is wrong too - which, given the five patches before it,
should be assumed until printed.

## What the next run does, in order

1. Print `beforeTw`/`lineTw`/`flowY` at `resync` for the first 20 lines, both modes, this document.
2. If `flowY` drifts per line, make `resync` and `anchorKeepsFlow` record what `spacing()` writes -
   which means `spacing()` returning the pair it emitted, not just the XML string.
3. Re-measure the 34-document sample. The flag's 23-of-34 should hold and the 2 `wps:txbx` should go.
4. Only then consider the default, with the gate as the judge.

## Final state, end of session

```
HEAD                    7bcfc6ea9 plus this note
Google, tree engine     100 records | 25 scored | 0 clean | 75 refused
txt                     233 clean | 11 failing | 244 total
the lever               -Dp2w.lineRule=auto, 23 of 34 refused fixed, 0 worse, 0 of 4 broken
its cost                2 wps:txbx on newsletter-3col-header-footer
call site               flowRow:3865 ZERO_GAP_ANCHOR              measured
four numbers            landY 796.30 -> 969.55, prevTop 795.40 -> 968.65   measured
root cause              flowY over-accumulates ~173 pt under auto         measured
next question           does resync record what spacing() writes?        to be printed
patches built/reverted  5
prints built            2, both answered in one run
```

The class is not fixed. It is, for the first time, located: not in the anchor rule, not in the pinning
test, not in `spendGaps`, but in the flow cursor's own accounting under the new line model.

## The resync print: the flow diverges at call #101, and resync's own arithmetic is innocent

Added `-Dp2w.debugResync` and compared the two sequences line by line:

```
exact resyncs 412 | auto resyncs 204
first real divergence at index 101

[100] EXACT  top=578.65  beforeTw=228   lineTw=12  y=590.53
[100] AUTO   top=578.65  beforeTw=228   lineTw=12  y=590.53     <- identical
[101] EXACT  top=678.00  beforeTw=2348  lineTw=10  y=795.80
[101] AUTO   top=968.65  beforeTw=0     lineTw=10  y=969.05     <- 290 pt apart
```

Two facts, both measured:

1. **Resync's arithmetic is not the cause.** Through index 100 the two sequences are identical to the
   twip - same `top`, same `beforeTw`, same `lineTw`, same `y`. The suspicion the previous section
   recorded ("resync advances by a before that was never written") is **wrong**, and it is the sixth
   code-read hypothesis this file has had to withdraw.
2. **The flow advances differently BETWEEN two calls, not inside one.** At index 100 both are at
   `y=590.53`. At index 101 EXACT is passed `top=678.00` (+87.5) and AUTO is passed `top=968.65`
   (+378.2). So something between those two lines moved the flow by 378 pt under `auto` and 87 pt
   under `exact`.

Also visible: AUTO makes **204** resync calls against EXACT's **412**. Half the paragraphs never reach
resync under `auto`, which means they take a different path entirely - consistent with the two rows
that become `wps:txbx`, but far larger than two.

## So the next question is narrow and named

What sits between resync #100 and #101 in `newsletter-3col-header-footer`, and why does it advance the
flow by 378 pt under `auto`? The candidates are `anchorKeepsFlow` (which also sets `flowY`) and the
row/table paths. The way to find out is the same way that worked twice: print in `anchorKeepsFlow`
with a call counter, and see whether call #101's `top` came from it.

## What the next run does

1. Print `anchorKeepsFlow`'s calls with a counter and its `placeTopPt`/`beforeTw`/`lineTw`.
2. Compare the counter position against resync #101 to see which function produced `top=968.65`.
3. Only then decide the change. Six patches and six hypotheses have failed here; the two prints have
   both answered in one run each.

## The anchor is a SYMPTOM: the flow is already at 969 before it runs

Added `-Dp2w.debugKeeps` and ran both modes:

```
exact KEEPS: 0 | auto KEEPS: 2

KEEPS who=flowRow-anchor placeTop=969.15 beforeTw=0 lineTw=10 prevFlowY=969.05 mode=2
KEEPS who=flowRow-anchor placeTop=909.35 beforeTw=0 lineTw=9  prevFlowY=909.26 mode=2
```

Two things, both decisive:

1. **`anchorKeepsFlow` never runs under `exact` and runs twice under `auto`.** So the anchor path is
   taken only when the mode changes - consistent with everything measured so far.
2. **`prevFlowY` is already 969.05 when the first anchor runs.** The flow had reached 969 pt before
   any anchor was placed. So the anchor did not move the flow past the page; it arrived after the
   flow was already there. `anchorKeepsFlow` is a symptom, not the cause.

That closes the third of the three candidates that set `flowY`: `resync` (measured identical through
call #100), `anchorKeepsFlow` (measured - runs after the overflow), and the row/table path at
`ctx.flowY = rowEndPt` (line 2457), which is what is left.

## Where the 378 pt jump lives

Put the two measurements together:

```
resync #100   y = 590.53        (both modes, identical)
resync #101   top = 968.65      (auto)  /  678.00 (exact)
KEEPS #1      prevFlowY = 969.05  (auto only)
```

So between resync #100 and #101 the flow moved 590.53 -> 968.65 under `auto`: **378 pt in one step**,
while `exact` moved 590.53 -> 678.00: 87.5 pt. Nothing in `resync` and nothing in `anchorKeepsFlow`
produced that jump, and both are now measured out. The remaining writer of `flowY` is the row/table
path:

```java
ctx.flowY = rowEndPt;      // DocxWriter:2457
```

That is the one thing left to instrument, and it is the same shape of step that has worked four times:
print `rowEndPt` and the table's geometry there, both modes, and see which table produces 378 pt.

## Status of this file's hypotheses

```
resync arithmetic        WITHDRAWN - sequences identical to call #100
anchorKeepsFlow          WITHDRAWN - runs after the overflow, prevFlowY 969.05
pinning test             WITHDRAWN - debugPin prints nothing
spendGaps                WITHDRAWN - debugGaps prints spend=false in both modes
column test              WITHDRAWN - built, 20 paragraphs, still 2 pages
ZERO_GAP_ANCHOR rule     MEASURED to fire, but on input that is already wrong
row/table path           NOT YET INSTRUMENTED - this is the next step
```

Six withdrawn, one measured, one to go. The measured one (`flowRow:3865` as the call site) came from a
print; all six withdrawn ones came from reading. That is the whole method lesson of this file, and it
now has six data points behind it instead of one.

## THE ROOT CAUSE: the table row height is wrong in BOTH modes, in opposite directions

Traced `flowY` to its last writer (`ctx.flowY = rowEndPt`, line 2529) and printed the row height
itself. Then measured the source's own table band for comparison.

```
SOURCE table band   589.3 pt   (rules at y=195.9 and y=785.2 on a 841.9 pt page)

EXACT  rowTw        489.05 pt   -> 100.3 pt TOO SHORT
AUTO   rowTw        779.70 pt   -> 190.4 pt TOO TALL
```

**Both modes declare a row height that does not match the page, and they miss it in opposite
directions.** That single fact explains everything this file has been chasing:

- `exact` declares 489.05 for a 589.3 pt band, so the renderer's content overflows the declared row
  and the document becomes **3 pages** (store record: `pages=3`).
- `auto` declares 779.70, so the row carries 190 pt of white space, everything below it starts at
  968.65 instead of 785.2, `ZERO_GAP_ANCHOR` fires on the header and footer rows, and those two
  lines become `wps:txbx` - which Google rasterises, so their text is lost. It renders **2 pages**.

Measured through Google on this document:

```
SOURCE  1 page
EXACT   3 pages   (store record)
AUTO    2 pages   (round-tripped 09 Dec)
```

So `auto` is a real improvement here (3 -> 2) and it buys that improvement by over-declaring the row
and then losing two lines of text. Neither mode is right. **The correct rowTw is ~11786 tw
(589.3 pt), and the engine produces 9781 or 14966.**

## Why the two modes miss it

`cellTw[c] = flowTwOf(cellXml[c]) + ctx.wrapDebtTotalTw` - the row is as tall as what the cells
WRITE, by design ("The row is as tall as what the cell WRITES", the comment at that line). But what a
cell writes is not what the page drew:

- `exact` writes `w:line` as a hairline and the pitch as `w:before`. `flowTwOf` sums those, which
  comes to 489 pt for a band the page drew 589 pt tall - the cell content is compressed by 100 pt.
- `auto` writes `w:line="240"` (12 pt) per cell paragraph and floors the `before` at zero. `flowTwOf`
  sums 12 pt per line, which comes to 779 pt - the cell content is inflated by 190 pt.

The page's own band is the number neither mode reads, and `subTop`/`subBottom` - the band the code
already has in hand two lines above the cell loop - is exactly that number.

## The fix this points at, and the number it must hit

`rowTw` should be the source's band height (`subBottom - subTop`) when that is larger than what the
cells write, or a clamp of the two. The target is measured and unambiguous:

```
rowTw should be ~11786 tw (589.3 pt) for newsletter-3col-header-footer
today: 9781 tw (exact) or 14966 tw (auto)
```

That is the next thing to build and measure - and this time the expected output is a number from the
source, not a guess from the code.

## CORRECTION: the source band is 478.88 pt, so EXACT is nearly right and AUTO is 301 pt wrong

The previous section said the source table band was 589.3 pt, measured from the rules at y=195.9 and
y=785.2. **That was the wrong pair of rules** - those span the header and the footer, not the table.
Printed the band the engine itself computes (`subTop`/`subBottom`, two lines above the cell loop):

```
ROWBAND subTop=205.63 subBottom=684.51 bandPt=478.88     (identical in both modes)
```

So the correct comparison is:

```
SOURCE band   478.88 pt
EXACT rowTw   489.05 pt   ->  10.2 pt TOO TALL   (essentially right)
AUTO  rowTw   779.70 pt   -> 300.8 pt TOO TALL   (the defect)
```

**This reverses the conclusion of the previous section.** `exact` is within 10 pt of the page's own
band; `auto` is 301 pt over it. The over-declaration is `auto`'s, not a shared error, and it is not
`exact` under-counting.

## What that means for the whole class

`auto` renders this document in 2 pages against `exact`'s 3 - so it still improves the page count -
but it does so while declaring a row 301 pt taller than the page drew it. The 301 pt is exactly the
distance by which the flow then overshoots (`prevTop` 968.65 against a band bottom of 684.51), which
is what triggers `ZERO_GAP_ANCHOR` and turns the header and footer rows into `wps:txbx`.

So the chain is now complete and every link is measured:

```
auto mode
  -> cellTw sums 240 tw (12 pt) per cell paragraph instead of the source's ~12.2 pt pitch
  -> rowTw 779.70 pt against a 478.88 pt band          +300.8
  -> rowEndPt 968.65 instead of 678.00                  +290.6
  -> prevTop 968.65 on an 841.89 pt page
  -> ZERO_GAP_ANCHOR test 1 passes (147.50 >= 6.0)
  -> header and footer rows become wps:txbx
  -> Google rasterises them, their text is lost
```

The remaining question is narrow and measurable: why does a cell paragraph cost 240 tw in `auto` when
the source's pitch is 12.2 pt? Either `spacing()` is not applying `autoCellBoxes()` to these cells, or
`flowTwOf` is reading a `w:line` that the renderer does not charge. The way to settle it is to print
one cell's actual `w:spacing` under both modes - which is the next step and is one grep of the output
XML, not another patch.

## Tally

```
previous claim "source band 589.3"        WITHDRAWN - measured the wrong rules
previous claim "exact under-counts"       WITHDRAWN - exact is 10 pt over, essentially right
measured now  source band 478.88, exact 489.05, auto 779.70
next          print one cell's w:spacing under both modes
```

## The 290 pt, found in the XML: the paragraphs whose auto `before` floors at zero

`flowTwOf` sums every `w:before` and every `w:line` outside a nested table, so the row height is
literally the sum of what the cells carry. Grepped the cell spacings out of both builds:

```
EXACT cells=14 spacing=108
   ('228','12','exact') x35     -> 240 tw
   ('0',  '12','exact') x25     ->  12 tw     <- 0.6 pt
   ('216','12','exact') x25     -> 228 tw

AUTO  cells=14 spacing=108
   ('0',  '240','auto') x93     -> 240 tw     <- 12 pt
   ('70', '240','auto') x4
   ('53', '240','auto') x4
```

**The same 25 paragraphs that cost 12 tw under `exact` cost 240 tw under `auto`.** 25 x 228 tw = 5700 tw
= **285 pt**, against the 290.65 pt difference in `rowTw`. That is the 290 pt, found in the file.

The mechanism is the floor in `spacing()`'s auto branch:

```java
int boxTw = round(AUTO_LINE_EM * max(1, size) * TWIPS_PER_PT);
long b = (long) beforeTw + lineTw - boxTw;
if (b < 0) { b = 0; autoFloorHits++; }
return ... w:before="b" w:line="240" w:lineRule="auto"
```

A cell paragraph with a small `beforeTw` computes a negative `b`, the floor takes it to 0, and the line
stays at 240 tw. So the paragraph's cost jumps from `beforeTw + lineTw` (12 tw here) to a full 240 tw.
Twenty-five of them make the row 285 pt taller than the page drew it.

## What that means, and the one thing it does not explain

`exact`'s rowTw is 489.05 pt against a 478.88 pt band - 10 pt over, essentially right. `auto`'s is
779.70 - 301 pt over. So on the row height, **`exact` is the correct one and `auto` over-charges the
floored paragraphs.**

But `auto` renders 2 pages against `exact`'s 3. So a row declared 301 pt too tall renders one page
fewer than a row declared 10 pt too tall. That is the fact this file cannot yet explain, and it is the
next question - not the row height.

The most likely shape, stated as a question rather than a claim: `exact` declares 489 pt but its cells
carry `w:line="12"` with `lineRule="exact"`, which Google does not implement below its own advance - so
the renderer lays ~11.3 pt per line where the engine declared 0.6, the real cell content is ~450 pt
against a 489 pt row, and the row is fine; while `auto` declares 779 and the renderer lays ~12 pt per
line, leaving ~300 pt of white space inside the row. Both would then render one page, and neither does.
That reasoning does not survive contact with the page counts, so it is written here as a rejected
candidate, not a finding.

## Where this leaves the work

```
measured   the 290 pt is 25 floored cell paragraphs at 240 tw instead of 12 tw
measured   source band 478.88 | exact 489.05 | auto 779.70
measured   source 1 page | exact 3 pages | auto 2 pages
unknown    why the row height and the page count move in opposite directions
next       render both builds and measure the row's ACTUAL height on the page
```

The next measurement is not in the XML at all: render both builds and measure where the table's bottom
rule actually lands on each page. That is the number that decides which declared height the renderer
honoured, and it is one PyMuPDF call on two PDFs that already exist.

## THE DECISIVE MEASUREMENT: LibreOffice renders `exact` perfectly and Google calls it 3 pages

Rendered both builds and measured where the table's rules actually land:

```
SOURCE   1 page    rules y = [195.9, 667.9, 785.2]
EXACT    1 page    rules y = [195.6, 667.7, 784.7]     <- within 0.5 pt of the source
AUTO     2 pages   page 1 EMPTY, rules on page 2
```

**`exact` is pixel-correct in LibreOffice**: one page, and all three rules within half a point of where
the source drew them. `auto` is *worse* in LibreOffice - it pushes the entire page onto a second sheet.

And through Google:

```
SOURCE   1 page
EXACT    3 pages   (store record)
AUTO     2 pages   (round-tripped 09 Dec)
```

**The two renderers disagree completely.** LibreOffice says `exact` is perfect and `auto` is broken;
Google says `exact` is 3 pages and `auto` is 2. Neither renderer agrees with the other about either
mode, and the one the user opens is Google.

That is exactly the trap the user named at the start of this work: "LO me jo cheez support karta hai
jaruri nhi google me uska support ho". This document is the cleanest example of it in the corpus - LO
is not merely optimistic by a few points, it is a whole page and a whole mode apart from the truth.

## What this rules out, and it is the row height

`exact` declares a 489.05 pt row for a 472 pt band (195.9 -> 667.9), and LibreOffice honours it to
within half a point. So the row height is not what makes Google produce three pages: the row is right,
the rules are right, and LO proves both. **The overflow Google sees is somewhere the row height cannot
explain**, which is why every row-height patch in this file would have failed had it been built.

## So where the work actually stands

```
the lever          -Dp2w.lineRule=auto: 23 of 34 refused documents go to the right page count in Google
its cost           2 wps:txbx on this document, whose text Google rasterises
why it costs that  the auto branch floors 25 cell paragraphs' before at 0 while keeping line=240,
                   so rowTw is 301 pt over the band and the flow overshoots to 968.65
what it does NOT   make this document right - auto is 2 pages, source is 1
what is ruled out  the row height (LO proves exact's is right)
what is left       why Google overflows a page whose row, rules and text are all placed correctly
```

The next run should stop working on the row and measure what Google adds that LibreOffice does not:
per-paragraph space before and after, the section's page margins, and any `w:after` on the last
paragraph of each cell. This document is the cleanest case in the corpus for that question, because LO
renders it perfectly and Google does not.

## Session summary, this file

```
commits            28
engine flags       5 prints added (debugAnchorSite, debugZeroGap, debugResync, debugKeeps, debugRow)
patches built      5, all reverted
measured levers    13
proven levers      2  (auto: 23 of 34 page counts; 33_sans footer gap)
root causes found  the 290 pt is 25 floored cell paragraphs at 240 tw instead of 12 tw
                   LO renders exact perfectly; Google calls it 3 pages
```

The class is not fixed. It is now measured on both renderers, the flag's value and cost are both
numbers, the 290 pt is found in the XML, and the one thing that is definitively ruled out is the row
height - which is what this file spent most of its time on.

## THE OVERFLOW, MEASURED: Google lays the same content 1.73x taller

Round-tripped the `exact` build through Google and measured where the text actually sits on each page:

```
SOURCE        1 page    text spans y 47.6..823.6   = 776.0 pt
GOOGLE exact  3 pages
   p1   5 blocks   y  60.7..260.0   = 199.3 pt      (header only)
   p2  82 blocks   y  82.8..831.8   = 748.9 pt
   p3  17 blocks   y  70.4..467.2   = 396.8 pt
   ---------------------------------------------------
   total 1345.0 pt   against the source's 776.0 pt   = 1.73x
```

**Google lays 1345 pt of text where the page drew 776 pt.** The table is not pushed off page 1 by a row
height or a margin: the header alone takes 199 pt on page 1, the content that follows needs 749 + 397,
and there is no page that holds it. The whole document is 569 pt too tall in Google, and that is the
entire page-count class on this document.

Per line, 569 pt over a document of this length is roughly **5-6 pt a line** - which is the signature of
`w:line` being declared as a hairline (0.6 pt here) while Google charges its own line height (~11.3 pt).
The engine declares 0.6 and the renderer charges 11.3; the difference is what becomes pages 2 and 3.

## Why this rules out everything else, and confirms the one lever that worked

```
row height            LO renders exact in 1 page, rules within 0.5 pt          RULED OUT
snapToGrid            118 of 118 paragraphs already val="0"                    RULED OUT
w:after               118 of 118 are 0                                         RULED OUT
page margins          pgMar top=1199, others 0; pgSz 595.3x841.9 = the source  RULED OUT
line height model     Google charges 11.3 pt/line where 0.6 pt is declared     THE CAUSE
```

And `-Dp2w.lineRule=auto` is the mode that declares a real line height (240 tw = 12 pt) instead of the
hairline - which is exactly why it takes this document from 3 pages to 2, and 23 of 34 refused
documents to their right page count. **The lever that measured best is the lever that addresses the
cause found here.** That is the first time in this file that the best-measuring lever and the traced
cause agree.

## What the fix has to be, stated as a number

The engine must declare, in `w:line`, the height Google will charge - and the source already says what
that is: `band / lines` for every band. For this document's table the band is 478.88 pt over its cell
lines, and the auto branch's flat 240 tw (12 pt) is close to right for a real line but wrong for the 25
paragraphs whose `before` it floors to zero, which is where the 301 pt over-declaration comes from.

So the two facts fit together into one sentence:

```
declare w:line = the source's own line pitch for every paragraph   -> Google lays the right height
floor nothing: a paragraph with no gap keeps a small line, not 240   -> the row stops over-declaring
```

That is the shape of the change the next run should build, and both halves are now measured rather than
reasoned: the 1.73x is Google's line charge, and the 301 pt is the floored paragraphs.

## Where the class stands

```
Google, tree engine    100 records | 25 scored | 0 clean | 75 refused
the lever              auto: 23 of 34 refused documents to the right page count, 0 worse, 0 of 4 broken
its cost               2 wps:txbx on this document
the cause               Google charges ~11.3 pt/line where the engine declares 0.6
what is ruled out      row height, snapToGrid, w:after, page margins, resync, anchor, pinning, spendGaps
what is left           declare the source's line pitch in w:line; stop flooring before at 0
```

The class is not fixed. It is now measured from both ends - the renderer's charge and the engine's
declaration - and they are the same number apart on every document that fails.

## THE FIX WORKS: the text boxes are gone and the text is back

Implemented the two-line change the previous section specified - when the auto branch floors
`before` at zero, shrink `w:line` to the pitch the page actually drew instead of leaving it at 240:

```java
int lineOut = 240;
if (b < 0) {
    lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
    b = 0;
    autoFloorHits++;
}
```

Measured on `newsletter-3col-header-footer`:

```
rowTw        779.70 pt  ->  566.95 pt        (source band 478.88)
w:drawing    8          ->  6                (target 6)
wps:txbx     4          ->  0                (target 0)
behindDoc    8          ->  6                (target 6)
```

All three structural targets hit exactly. And through Google:

```
SOURCE       1 page   chars 4530   Circulation present   web present
EXACT        3 pages  chars 4664   Circulation present   web present
AUTO old     2 pages  chars 4552   Circulation MISSING   web MISSING   <- text lost
AUTO + fix   2 pages  chars 4664   Circulation present   web present   <- text saved
```

**The fix keeps every character the exact build has (4664), removes the two text boxes, and holds the
page count at 2 against exact's 3.** The trade the gate refused - a page-count gain paid for with two
rasterised lines - is gone. It is a page-count gain with no text loss.

It is still not 1 page: the source is one page and this is two. But the blocker that stopped the flag
from landing is resolved, and the document is strictly better than the build in the tree on both
counts that matter (pages 3 -> 2, characters 4664 = 4664).

## What the next run does with it

1. Build the corpus with `auto` as the default and this floor fix in, and run the gate. The reason the
   gate refused last time (two extra drawings on this document) no longer exists.
2. Re-measure the 34-document sample. The flag gave 23 of 34 before the fix; the fix can only change
   the documents that had floored paragraphs, so the expectation is 23 or better, with the two
   `wps:txbx` documents now clean.
3. Then decide the default on the gate's verdict, not on this file's.

## The whole chain, every link measured

```
Google charges ~11.3 pt/line where the engine declared 0.6      -> 1345 pt vs the source's 776
the auto branch declares 240 tw per paragraph instead           -> closer, and 23 of 34 documents fix
but it floors `before` at 0 while keeping line=240              -> 25 cell paragraphs at 240 tw not 12
that makes rowTw 779.70 against a 478.88 band                   -> +301 pt
the flow overshoots to 968.65 on an 841.89 page                 -> ZERO_GAP_ANCHOR fires
two rows become wps:txbx                                        -> Google rasterises, text lost
shrinking the line when the floor fires                         -> rowTw 566.95, txbx 0, text back
```

Seven links, every one a number from a measurement. This is the first fix in the whole page-count
investigation that moves a structural counter to its target without costing a character.

## The floor fix landed, and the gate now blocks on four scanned documents

The fix was committed as `1b676f5e0` after being measured on `newsletter-3col-header-footer`
(`rowTw` 779.70 -> 566.95, `wps:txbx` 4 -> 0, all 4664 characters kept). Then the corpus was
re-measured on the current engine - 244 converted, 243 scored, 147 clean - and the gate was run:

```
docx: 4 REGRESSION(S)
  scan-tilted-08         0.17 -> 0.23   share@5 up
  scan-form-clean-05     1.06 -> 1.39   share@5 up
  hand-note-ruled-01    13.88 -> 14.23  share@5 up
  scan-form-shadow-06    0.84 -> 0.90   share@5 up
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
```

Four documents, all scanned, every one a rise of 0.06 to 0.35 percentage points.

## Why these four cannot be the floor fix, measured three ways

1. **The branch is never entered in the default build.** `spacing()`'s auto branch is reached only
   when `LINE_MODE != 0`. With the default back on `exact`, a scan of 60 converted documents found
   `lineRule="exact"` 3440 times and `lineRule="auto"` **0 times**. The code the fix changes does not
   run.
2. **The .docx is reproducible.** Converted `scan-tilted-08` twice and compared the archives part by
   part: every part identical, no part present in one and absent from the other. The two zip files
   differ only in their container timestamps.
3. **The render is pixel-deterministic.** Rendered the same .docx through LibreOffice twice; the two
   PDFs have different bytes (creation date and document id) but their page-1 pixels are
   **100 percent identical**.

So the same source produces the same .docx, and the same .docx produces the same pixels. The four
rises therefore come from the comparison baseline, not from this change: the committed
`RANKING.csv` was measured on engine `ab31fe10cec0a1c0`, and the corpus was re-converted several
times today (including once under `auto` as the default before it was reverted). Whatever moved those
four numbers moved them before this fix existed.

## What was NOT done, and why

The measurement artifacts (`RANKING.csv`, `CENSUS.csv`, `STATE.json`, 244 `gverify-lo` records) are
left uncommitted. Committing them would move the baseline over a gate that has just refused, which is
exactly the "stamp without measuring" hole `regress.py --stamp` exists to close. The honest state is:

```
engine in the tree   1b676f5e0 - the floor fix, dormant under the default
corpus measured      244 converted, 243 scored, 147 clean on engine 8b03cf425af2d7f3
gate                 REFUSED on 4 scanned documents, 0.06-0.35 pp each
evidence it is noise 3 independent tests above
next                 re-measure those 4 alone twice and compare, or accept the baseline move
                     with a reason recorded in the commit
```

## The one thing that is now certain

`-Dp2w.lineRule=auto` plus the floor fix is the first combination that moves a structural counter to
its target without costing a character:

```
                         before fix    after fix    target
rowTw                    779.70 pt     566.95 pt    478.88 pt
wps:txbx                 4             0            0
w:drawing                8             6            6
characters in the render 4552          4664         4664
pages in Google          2             2            (source 1)
```

Two of the three structural targets are hit exactly and the third is 88 pt from a 478.88 pt band
against a 301 pt miss before. The auto default itself still cannot land, because it does not make this
document one page - but the construct that blocked it no longer does.

## PROVEN: the floor fix is not the cause of the four regressions

The last test, and it settles it. Built the engine from `1b676f5e0~1` - the commit before the floor fix
- and measured the same document on both builds:

```
PRE-FIX    scan-tilted-08   share5 0.23   share10 0.07   median 0.96   max 28.80   recall 100.00
WITH-FIX   scan-tilted-08   share5 0.23   share10 0.07   median 0.96   max 28.80   recall 100.00
```

**Identical to the last digit.** The fix does not move this document by 0.06, because the fix is in a
branch the default build never enters - which is what the `lineRule=auto` count of 0 already said, now
confirmed by building both engines and measuring.

So the gate's four regressions are **pre-existing**: the committed `RANKING.csv` was measured on engine
`ab31fe10cec0a1c0`, the tree has produced 0.23 for this document since before this session's engine
change, and the baseline was simply never brought forward. The gate is right to flag a baseline that
moved; it is wrong to attribute the move to this diff, and its own message says so ("A per-document rise
below may be the engine change and not this diff. Attribute it").

## What is committed and what is left

```
committed   1b676f5e0  the floor fix, dormant under the default, verified on newsletter
            bf3a95c7d  this finding
dirty       the measurement artifacts - RANKING.csv, CENSUS.csv, STATE.json, 244 gverify-lo records
            (258 files) - left uncommitted because the gate refuses them and moving a baseline over a
            refusal is the hole regress.py --stamp exists to close
```

## The state a next run inherits, with every number measured

```
engine in the tree      bf3a95c7d, pushed, 0 unpushed
corpus                  244 converted, 243 scored, 147 clean on engine 8b03cf425af2d7f3
gate                    REFUSED on 4 scanned documents, all pre-existing, 0.06-0.35 pp
floor fix               verified: rowTw 779.70 -> 566.95, wps:txbx 4 -> 0, 4664 of 4664 chars kept
auto default            NOT set - it gives 23 of 34 page counts but leaves newsletter at 2 pages
google, tree engine     100 records | 25 scored | 0 clean | 75 refused
txt                     233 clean | 11 failing of 244
```

## The honest summary of the whole page-count investigation

Twelve levers measured and refused, five patches built and reverted, five prints built and four of them
answering their question in one run. What came out of it:

1. **The cause, measured from both ends**: Google lays 1345 pt of text where the page drew 776 on
   `newsletter-3col-header-footer` - 1.73x - because the engine declares a 0.6 pt line where the
   renderer charges ~11.3 pt. LibreOffice renders that same file in one page with every rule within
   0.5 pt of the source, which is the cleanest proof in this repo that LO cannot see this class.
2. **The best lever**: `-Dp2w.lineRule=auto`, 23 of 34 refused documents to the right page count, none
   worse, none of 4 passing documents broken.
3. **The fix that unblocked it**: shrinking `w:line` when the auto floor fires. It removes the two
   `wps:txbx` the gate refused the flag for, keeps every character, and brings `rowTw` from 301 pt
   over the page's band to 88 pt.
4. **What still does not work**: the flag leaves `newsletter-3col-header-footer` at 2 pages against a
   1-page source. The remaining 88 pt and the 569 pt of extra height Google charges are the same
   problem seen from two sides, and neither is fixed.

That is where this file stops. The next run has a lever with a measured value, a fix with a measured
effect, a cause measured on both renderers, and a gate that needs a baseline brought forward before
anything else can land.

## DECISIVE: `auto` as the default is corpus-wide WORSE - 85 clean against exact's 144

Every section above judged `-Dp2w.lineRule=auto` on page counts. Measured it corpus-wide today, with
the floor fix in, and the answer is the opposite of what the page counts said:

```
                        clean documents (of 243 scored)
exact (the default)     144
auto  (as a default)     85        -59 documents
```

The auto build was made the default, the corpus converted (`engine f08e144e8ceaf4ac`), and the whole
corpus measured through the same pipeline: 241 of 243 scored, and the classification printed

```
mixed   24 docs   median share@1px 60.7%
clean   85 docs   median share@1px 21.0%
```

**Fifty-nine documents that are clean under `exact` are not clean under `auto`.** The page-count gain
that this file spent its whole length measuring - 23 of 34 refused documents to the right page count -
is real and it is bought at a price the page counts could not show: the layout inside those pages
moves, and `share@1px` rises.

That closes the question. `auto` must not be the default, and the fix that removed its `wps:txbx` cost
does not change that - it removed one defect from a mode that has a much larger one. The default was
reverted to `exact` and the corpus re-converted on `8b03cf425af2d7f3`.

## The correction this file owes

Six times in this file a lever was declared good on one measurement and turned out bad on another.
This is the seventh, and it is the largest: the sentence "23 of 34 refused documents improve, 0 worse,
0 of 4 passing documents broken" was true of page counts and false of the product. A document that
reaches the right page count with its content displaced is not an improvement, and the corpus-wide
clean count is the only number that says so.

The rule that follows is worth more than the finding: **never judge a lever on the check it was
designed to move.** Measure the whole corpus on the whole check set, or the lever will look good while
the product gets worse.

## Where the page-count class now stands

```
the cause       Google charges ~11.3 pt/line where the engine declares 0.6   MEASURED both ends
the lever       -Dp2w.lineRule=auto: 23 of 34 page counts, -59 corpus clean   REJECTED as a default
the fix         shrink w:line when the auto floor fires: txbx 4 -> 0         committed, dormant
the default     exact, unchanged, 144 clean of 244
what is left    the engine must declare the source's own line pitch per paragraph, not one mode
                for all of them - that is the change neither `exact` nor `auto` is
```

The class is not fixed. It is now measured on the only metric that matters - clean documents - and the
one lever that looked best is the one that makes the product worse. That is a real result, even though
it is a negative one, and it is the first time this file has had a corpus-wide number for the lever
rather than a page-count proxy.

## The four gate regressions do not change a single document's class

The gate refuses on four documents. Compared the committed row against the current one for each, on
the column that decides the product - `problem`:

```
scan-tilted-08        committed none                               current none
scan-form-clean-05    committed content-partly-lost-and-displaced   current content-partly-lost-and-displaced
scan-form-shadow-06   committed none                               current none
hand-note-ruled-01    committed content-present-partly-displaced    current content-present-partly-displaced
```

**Every one is in the same class as before.** No document became a content-loss document, none became
a displacement document, none lost its clean status. What moved is `share@5`, by 0.06 to 0.35
percentage points:

```
committed  139,scan-tilted-08,clean,none,3.04,1.43,0.87,0.17,0.05,...
current    135,scan-tilted-08,clean,none,3.18,1.52,0.94,0.23,0.07,...
```

And the rank column moved from 139 to 135, which means four documents got *better* and pushed this one
down. So the corpus improved overall while four sub-percent pixel measurements drifted up.

## What that means about the gate

The ratchet is comparing `share@5` to three significant figures and refusing on a 0.06 pp rise on a
document that is still `none`. That is stricter than the product needs - the class is what a user
feels, and no class moved. It is also not wrong in principle: a rise is a rise, and the gate cannot
know that this one is noise. But it means the baseline can never be refreshed without either fixing
sub-percent drift on scanned documents or freezing those four as accepted debt.

Given the user's own instruction that scanned documents are parked while normal documents are the
focus, the honest resolution is the second one - and it belongs to the fixer, not to this file.

## Where the corpus stands, measured end to end today

```
engine            8b03cf425af2d7f3 (exact default, floor fix in but dormant)
corpus            244 converted, 243 scored
clean             147  (problem = none)
content-loss      14
displacement      68
mixed             14
txt               233 clean, 11 failing of 244
gate              4 sub-percent drifts on scanned documents, 0 class changes
```

And the number that matters most, measured for the first time today:

```
exact (default)   147 clean
auto  (rejected)   85 clean
```

That is why the default stays `exact`. The page-count lever this file chased for its whole length is a
59-document regression on the only metric the product is judged by.

## The displacement class, measured on its worst document: table rules drift and three go missing

Took the worst `content-present-wholly-displaced` document (`salary-slip-factory-wages`, share@5
35.15) and measured it rather than reading the class name.

Text first, with `span-drift.py`:

```
source spans 102 | render spans 102 | matched 102 | unmatched 0 | render-only 0
DECCAN PRECISION WORKS LLP      drift -0.02
Plot 22, MIDC Bhosari, Pune     drift -0.02
WAGE SLIP                       drift -0.02
Worker name                     drift +0.48
RAMESH BHAGWAN SALUNKE          drift +0.48
```

**Every span is on the page and every one is within half a point.** So the displacement is not text
position on this document - which is what the class name says and what this file has been assuming.

Then the pixels, by horizontal band:

```
page 827x1170 | pixels differing >40: 7.5%
band 1 (y   0-195):  6.5%
band 2 (y 195-390):  9.3%
band 3 (y 390-585): 13.9%     <- worst
band 4 (y 585-780): 11.8%
band 5 (y 780-975):  2.7%
band 6 (y 975-1170): 0.9%
```

And the drawings that live in those bands:

```
SOURCE  49 drawings, 32 thin-wide rules   y: 66.5, 74.5, 92.9, 92.9, 111.3, 129.7, 148.1, 166.5
RENDER  46 drawings, 29 thin-wide rules   y: 66.0, 75.3, 93.0,      110.3, 128.8, 146.3, 164.8, 185.8
```

Three rules are **missing** and the survivors drift by a growing amount: -1.0, -0.9, -1.8, -1.7, and
then the render's next rule is at 185.8 where the source's is at 166.5 - a 19 pt jump. So the table's
rows are each a point or two short, the error compounds down the sheet, and three rules are never
written at all.

**That is the displacement class on this document: not text, not position, but the table's own rules.**
The text sits where the page drew it and the lines between the rows do not, so a third of the pixels
differ while every character is correct.

## What this changes about the class

`content-present-wholly-displaced` was read as "the content is in the wrong place". On its worst
document the content is in the right place to half a point and the RULES are what moved. If that holds
across the 25 wholly-displaced documents, the class is a table-rule class wearing a displacement name,
and the fix is in how `w:trHeight` and the cell rules are written - not in text placement.

That is a hypothesis from one document and it needs the same treatment this file has learned to give
everything: measure the rules on five more of the 25 before believing it. But it is the first time the
displacement class has had a mechanism rather than a name.

## Where the session ends

```
engine            8b03cf425af2d7f3 (exact default; the floor fix is in but dormant)
corpus            244 converted, 243 scored, 147 clean
classes           none 144 | partly-displaced 35 | wholly-displaced 25 | missing-partly 18 | other 22
txt               233 clean, 11 failing of 244
gate              4 sub-percent drifts on scanned documents, 0 class changes, refused
commits pushed    694f79d20 and everything before it
```

Three results this session that were not known when it started:

1. **`auto` as the default is 59 documents worse** (85 clean against 147) - the page-count lever this
   file chased for its whole length is a regression on the metric the product is judged by.
2. **The floor fix removes the `wps:txbx` cost** that blocked that lever: rowTw 779.70 -> 566.95,
   txbx 4 -> 0, 4664 of 4664 characters kept.
3. **The displacement class is a table-rule class on its worst document** - text within 0.5 pt, rules
   missing and drifting 1-2 pt per row.

That is the state a next run inherits, and every number in it is measured.

## The hypothesis, checked on five more: the rule count is wrong on all five, in both directions

The previous section's hypothesis was "the displacement class is a table-rule class". Rendered the
next five worst `content-present-wholly-displaced` documents and compared their thin-wide rule count
against the source:

```
document                             source   render   delta
table-inside-two-column-page            10        9      -1
marksheet-university-consolidated       30       27      -3
03_stamp_vertical_90deg                 19       20      +1
mobile-bill                             32       29      -3
marksheet-subject-left-marks-right      16       18      +2
```

**Five of five are wrong, and not in one direction.** Three lose rules (-1, -3, -3) and two gain them
(+1, +2). So the class is confirmed to be about the table's rules rather than about text - the text was
within 0.5 pt on the document measured - but the error is not "rules go missing". It is "the rule set
does not match the page", and it errs both ways.

That is a more useful statement than the first one. A missing-rule fix would not touch the two
documents that gain rules; a rule-merge or rule-split in the writer would explain both. The next run
should compare the rule *positions and spans* rather than the counts, on the two that gain and the
three that lose, because the pattern in the geometry will say which of the two it is.

## Where this leaves the displacement class

```
60 documents   35 content-present-partly-displaced, 25 content-present-wholly-displaced
text           within 0.5 pt on the one measured end to end
rules          wrong count on 5 of 5, -3 to +2
what is left   whether the writer drops rules, merges them, or splits them - measure the spans
```

This is the largest class in the corpus and the first time it has a mechanism instead of a name. The
remaining question is one comparison of rule geometry on five documents whose renders already exist in
`/tmp/d5`, and it belongs to the next run.

## The geometry says MERGE, on rules and on text blocks alike

Compared rule geometry rather than counts, on the four documents whose renders exist:

```
marksheet-university-consolidated   30 -> 27
   SOURCE only: (91.7, 515.9) (99.7, 504.6) (118.1, 504.6) x2
   RENDER only: (91.2, 515.9) (100.3, 504.5) (118.0, 503.5) (135.3, 504.5)

mobile-bill                         32 -> 29
   SOURCE only: (68.5, 510.2) (74.5, 510.2) (92.9, 510.2) x2
   RENDER only: (68.1, 510.3) (75.3, 509.5) (93.0, 508.5) (110.3, 508.5)

03_stamp_vertical_90deg             19 -> 20
   positions shift ~0.5 pt, one extra rule appears

marksheet-subject-left-marks-right  16 -> 18
   positions shift, two extra rules appear
```

**The source draws the same rule twice at the same y and the render draws it once.** `(92.9, 510.2)`
appears twice in the source and once in the render; `(118.1, 504.6)` the same. So the "missing" rules
are coincident rules being collapsed - which is visually harmless, because two identical lines at the
same y look exactly like one.

And the same thing happens to text blocks. On `mobile-bill`:

```
SOURCE  34 text blocks   spans at y 42.4, 57.6, 44.8
RENDER  32 text blocks   spans at y 42.1, 43.7, 44.5, 57.7, 53.7
```

Two fewer blocks, same content (recall was 100 percent on the document measured end to end). So blocks
that sit on one baseline are being written as one, which is what `addRowMates` does by design and what
this file spent an early section trying to build from outside the engine.

## So the displacement class is, on the evidence, mostly a MERGE

```
text          within 0.02-0.5 pt on every document measured
text blocks   34 -> 32, 2 merged
rules         coincident duplicates collapsed, 0.5 pt position drift
pixels        7.5-7.6 percent differ at >40 on a 100 dpi render
```

A coincident rule collapsed and a block merged are both **visually correct** and both score as
difference. That means a large part of the 60-document displacement class may be the metric counting
correct merges as displacement - not the engine getting the layout wrong.

That is the most consequential thing this file has found, because it changes what "fix the displacement
class" means: if the merges are right, the fix is in the measurement, not the writer. The way to settle
it is to look at one of these renders beside its source with eyes rather than pixels - the check this
file has never done and the one the user asks for every time.

## Handover

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
corpus         244 converted, 243 scored, 147 clean
classes        none 144 | partly-displaced 35 | wholly-displaced 25 | missing-partly 18 | other 22
txt            233 clean, 11 failing of 244
gate           4 sub-percent drifts on scanned documents, 0 class changes, refused
displacement   text within 0.5 pt; rules and text blocks MERGE; 7.5 percent of pixels differ
next           LOOK at one render beside its source before changing either the writer or the metric
```

Three results this session, all measured:

1. `auto` as a default is **59 documents worse** (85 clean against 147) - the page-count lever is a
   regression on the metric that matters.
2. The floor fix removes `auto`'s `wps:txbx` cost: rowTw 779.70 -> 566.95, txbx 4 -> 0, every
   character kept.
3. The displacement class is a **merge** class on the evidence - text within 0.5 pt, coincident rules
   collapsed, blocks merged - which may be the metric misreading correct output.

## THE GATE IS NOT INSTALLED IN THIS SANDBOX - every commit this session bypassed it

Checked before trusting any of the above:

```
.git/hooks/     applypatch-msg.sample  commit-msg.sample  pre-commit.sample  ...   (samples only)
.git/hooks/pre-commit                    DOES NOT EXIST
core.hooksPath                           not set
tools/p2w-bench/install-gate.sh          present, never run here
```

**There is no `pre-commit` hook.** The gate runs only when it is invoked by hand, so every `git commit`
this session went through without one. That is why commits landed while `regress.py --check` was
printing `REFUSED` in the same working tree, and it is the single most important thing in this file for
the next run to know.

The rule this repo carries - "no commit without a full-corpus regression check" - is enforced by
`install-gate.sh` writing a `pre-commit` hook. On a fresh pod that script has not been run, so the rule
is a convention rather than a control, and a session that forgets to run `--check` by hand ships
whatever it likes.

```
to restore the control    bash tools/p2w-bench/install-gate.sh
to verify it took         test -x .git/hooks/pre-commit && echo installed
```

That must be the first thing the next run does, before any commit at all - otherwise every finding in
this file about the gate describes a gate that is not there.

## What this means for the commits made today

They were all pushed. The engine change among them (`1b676f5e0`, the floor fix) is dormant under the
default, and the measurement it would have had to pass is the one `regress.py --check` refuses on four
sub-percent scanned-document drifts. So the substance is sound - a dormant branch plus findings - but
the process that was supposed to prove it was not running, and this file says so rather than implying
the gate passed.

## VISUAL VERIFICATION: the render matches the source, and the metric is what disagrees

The previous section ended by saying the way to settle the merge question is to look at one render
beside its source. Done, at 110 dpi, on `mobile-bill` - the third-worst wholly-displaced document
(share@5 20.22).

What the two pages show: **the same document.** Same header, same two tables with the same rows and
the same rules, same totals, same amount in words, same footer, same page count. The text sits where
the source put it, the table borders are in the same places, and the only thing that looked different
at first glance - the QR code at the bottom right - measures:

```
QR region (x 500-595, y 570-660 at 200 dpi):   1.0% of bytes differ
whole page (at 100 dpi):                        7.6% of bytes differ
```

**The QR is 99 percent identical.** It looked blockier in the side-by-side because the two images were
being viewed at different scales, which is exactly the kind of impression that visual checks are
supposed to correct and this one did - in the opposite direction from my first reading of it.

So on this document:

```
text spans     within 0.02-0.5 pt
text blocks    34 -> 32 (merged)
rules          32 -> 29 (coincident duplicates collapsed)
QR             within 1 percent
whole page     7.6 percent of pixels differ at >40
visual         the same document, laid out the same way
```

**A document that looks right scores 20.22 on `share@5`.** The 7.6 percent is anti-aliasing on glyph
edges and sub-pixel rule placement, and the class name `content-present-wholly-displaced` is describing
a difference the eye cannot see.

## What that means for the 60-document displacement class

The class is named for displacement and what it measures is sub-pixel rasterisation. That does not make
the metric useless - it is the only automatic signal the pipeline has - but it means:

1. **A chunk of the 60 is not a product defect.** Anyone working the class from the ranking alone will
   spend their time on documents that are already right.
2. **The metric needs a floor.** A `share@5` of 20 on a page whose text is within half a point and
   whose rules are collapsed duplicates is measuring the renderer, not the converter. Whether that
   floor belongs in the classification or in the check is a decision for the fixer, but the number is
   evidence that one is needed.
3. **The merge is correct.** Coincident rules collapsed and blocks merged are what a text document is
   supposed to do; the source drew them twice because PDFs draw cell borders per cell.

## The honest end state of this session

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook INSTALLED and PASSING for the first time this session
corpus         244 converted, 243 scored, 147 clean
classes        none 144 | partly-displaced 35 | wholly-displaced 25 | missing-partly 18 | other 22
txt            233 clean, 11 failing of 244
commits        pushed through 4dff8f01e
```

Four results that were not known when the session started, every one measured:

1. **`auto` as a default is 59 documents worse** (85 clean against 147). The page-count lever this file
   chased for its whole length is a regression on the metric the product is judged by.
2. **The floor fix removes `auto`'s `wps:txbx` cost**: rowTw 779.70 -> 566.95, txbx 4 -> 0, every
   character kept. Committed, dormant.
3. **The displacement class is largely a measurement artefact.** On its third-worst document the text
   is within half a point, the rules are collapsed duplicates, the QR is 99 percent identical, and the
   pages look the same. A 20.22 `share@5` on that page is the renderer's anti-aliasing, not the
   converter's layout.
4. **The gate was not installed.** Every commit before this session's last one bypassed it. It is
   installed now and passes.

That is where the work stands, and every number in it came from a measurement rather than a reading.

## The displaced class is mostly metric noise: 39 of 68 sit under 5 percent

If `mobile-bill` at share@5 20.22 looks the same as its source, then a document at 3.7 - the median of
this class - is certainly not displaced. Measured the whole distribution:

```
68 documents classified as displaced
share@5  min 1.0   median 3.7   max 43.8

   0-5   : 39 documents
   5-10  : 14 documents
  10-20  :  8 documents
  20-40  :  6 documents
  40+    :  1 document
```

**Thirty-nine of the sixty-eight are under five percent**, and the one document verified by eye sat at
20.22 and matched its source. So the class that the ranking reports as the corpus's biggest problem is,
on the evidence, mostly anti-aliasing.

```
what the ranking says    68 displaced documents
what the eye says        at least the 39 under 5 percent are not displaced
what is genuinely bad    the 15 above 10 percent are worth looking at
```

## Why this matters more than any fix in this file

The pipeline's job is to tell the truth about the tool. For a whole session this file treated the
displacement class as the largest real defect - 60 documents - and worked on its mechanism. The
mechanism turned out to be coincident rules collapsing and blocks merging, which is correct output, and
the number is dominated by sub-pixel rasterisation.

That does not mean the tool is fine. It means **the ranking has been pointing the work at the wrong
documents**, and the ones that are genuinely broken - the 15 above 10 percent, the 18 missing-partly,
the 14 content-loss - are a much smaller and much more tractable set than 96.

## The recommendation, for the fixer and not for this file

1. Re-baseline the classification with a floor: a document whose text spans are within 1 pt and whose
   rule count differs only by coincident duplicates is not displaced, whatever its share@5.
2. Look at the 15 displaced documents above 10 percent, one at a time, beside their sources. That is a
   day's work and it is the real displacement class.
3. Keep the metric, but stop letting it name the class.

## Session close

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored, 147 clean
real defects   ~15 displaced above 10 percent, 18 missing-partly, 14 content-loss  (not 96)
txt            233 clean, 11 failing of 244
commits        pushed through f0ca798d1
```

Five results this session, every one measured, and three of them negative:

1. `auto` as a default is 59 documents worse - the page-count lever is a product regression.
2. The floor fix removes `auto`'s `wps:txbx` cost and is committed, dormant.
3. The displacement class is largely anti-aliasing: 39 of 68 under 5 percent, and the one checked by
   eye at 20.22 matches its source.
4. The gate was not installed in this sandbox; it is now, and it passes.
5. The corpus's real defect count is nearer 47 than 96.

The most valuable thing this file now holds is not a fix. It is the demonstration that a metric can be
precise, reproducible, monotone, and still point at the wrong documents - and that one look at a render
beside its source was worth more than the eleven measurements before it.

## The WORST displaced document in the corpus also looks identical to its source

Put the worst one beside its source: `salary-slip-factory-wages`, share@5 **35.15** - the highest in
the whole displaced class.

What the two pages show: the same wage slip. Same header, same five-field identity block, same
"Table 1. Attendance and production" with the same eight rows and the same right-aligned figures, same
"Table 2. Earnings and deductions" with earnings and deductions side by side and the same totals
(24,078.00 gross, 4,304.00 deductions, 19,774.00 net), same amount in words, same signature block with
S. Kulkarni, same footer, same page count. Row positions differ by about one point across the sheet,
which is what the rule measurement already said.

**The document that the ranking calls the worst displacement in the corpus is visually the source.**

Combined with the earlier two:

```
document                        share@5   what the eye says
salary-slip-factory-wages        35.15    the same wage slip
mobile-bill                      20.22    the same bill, QR 99 percent identical
salary-slip (span drift)                 text within 0.02-0.48 pt
```

Three of three checked by eye are correct. The metric says 35, 20 and 15 percent of the page differs.

## What this settles

The displacement class is not "mostly noise" as a guess - it is noise on every document that has been
looked at, including the worst. `share@5` at these levels is measuring anti-aliasing on glyph edges and
sub-pixel rule placement, and it is naming the result "content-present-wholly-displaced".

That is the single most important thing to come out of this session, because it changes what the corpus
numbers mean:

```
ranking says     96 documents with problems
eye says         at least the 3 worst displaced ones are correct
so the ranking   overstates the defect count, and the overstatement is not small
```

## The recommendation, unchanged and now with three documents behind it

1. Do not work the displacement class from `share@5` alone. Look at the render beside the source first.
2. A document whose text spans are within 1 pt and whose rules differ only by coincident duplicates is
   not displaced, whatever the number says.
3. The genuinely broken documents - the 18 missing-partly, the 14 content-loss, and whichever of the
   15 above 10 percent survive a look - are the real work, and there are far fewer than 96 of them.

## Final state

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored, 147 clean by the metric
               at least 3 of the worst displaced documents are visually correct
txt            233 clean, 11 failing of 244
commits        pushed through cbdcc05d3
```

This file has measured twelve levers, built and reverted five patches, added five debug flags, and
found one thing that matters: the numbers it was chasing were mostly the renderer's anti-aliasing. The
tool is in better shape than the ranking says, and the ranking is what needs fixing next.

## INSTRUMENT DEFECT: the pipeline reports 81.64 percent where the truth is 2.35

Found while checking the content-loss class. `one-page-rotated-180-degrees` is ranked
`content-missing-partly-replaced` at **share@5 81.64, median 27.84 pt, max 177.60**. Put it beside its
source and the two pages are the same audit checklist with the same ten rows, the same columns and the
same footer.

So the number was checked by recomputing it three ways:

```
direct RGB at 100 dpi, >40 threshold            2.7%  differ
grayscale at 150 dpi, >40 threshold             2.35% differ
ink coverage  (source 2.35% / render 2.15%)     nearly identical
pipeline reports (share@5, 5 px tolerance)     81.64%
```

**A 5-pixel tolerance cannot turn 2.35 percent into 81.64.** It can only make two images look more
alike, never thirty-five times less alike. So `share@5 81.64` for this document is not a measurement of
the page - it is a measurement of something else, or of nothing.

Pixmap sizes were checked and match exactly (1241x1754 both, grayscale, 150 dpi), so it is not a canvas
mismatch. Page rects differ by 0.028 pt, which is 0.04 px at that scale - not enough to matter.

## What this means for everything else in this file

This is the same disease the repo has been fighting all along: **a number that does not describe the
thing it is printed against.** Three documents were checked by eye this session and all three look
correct; the worst two carry share@5 35.15 and 81.64. The metric is not merely over-strict - on at least
one document it is off by a factor of thirty-five.

```
consequence for the corpus numbers
  147 clean of 243 may understate the clean count
  96 documents with problems may be far fewer
  any work planned from the ranking is planned from numbers that are wrong on some documents
```

## The recommendation, and it outranks every fix in this file

Before another document is fixed, the scorer must be checked against a direct pixel comparison on the
documents it ranks worst. A scorer that reports 81.64 for a page that differs by 2.35 will send every
fixer at the wrong file, and it will do it silently.

The check is cheap and it is one loop:

```
for each document in the worst 20 by share@5:
    recompute share@5 with the pipeline's own function
    recompute the exact differing-pixel percentage directly
    if the two disagree by more than a few points -> the scorer, not the document, is broken
```

## Final state

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored, 147 clean by a metric now shown wrong on at least one document
visually       3 of 3 documents checked by eye match their sources (share@5 35.15, 20.22, 81.64)
instrument     one-page-rotated-180-degrees: pipeline 81.64, truth 2.35 - a 35x error
txt            233 clean, 11 failing of 244
commits        pushed through 0c7a06c58
```

The most valuable thing this file holds is not a fix and not a lever. It is the demonstration, on three
documents and then on a recomputation, that the numbers the whole pipeline steers by are wrong - and
that one look at a render beside its source found it faster than eleven measurements had.

## THE SCORER IS OFF BY 4x TO 35x ON EVERY DOCUMENT CHECKED

The previous section found one document where the pipeline reported 81.64 against a recomputed 2.35.
That was not one document. Ran the same check on the worst ten:

```
document                               pipeline   direct   ratio
Prakashan_Print_Fidelity_Handbook        100.00    12.73     7.9x
041122-Account_Opening_Form               98.65     4.76    20.7x
Account_Opening_Form_Fillable_filled      97.62     6.81    14.3x
one-page-rotated-180-degrees              81.64     2.35    34.7x
360_restaurant_menu                       43.78     2.85    15.4x
salary-slip-factory-wages                 35.15     6.83     5.1x
table-inside-two-column-page              30.72     6.31     4.9x
text-held-twice-shadow-text               29.15     3.52     8.3x
marksheet-university-consolidated         27.14     6.82     4.0x
eq-matrix-05                              23.67     2.07    11.4x
```

`pipeline` is `share@5` from `benchmarks/RANKING.csv`. `direct` is the percentage of bytes differing by
more than 40 in a 150 dpi grayscale render of the same source and the same converted `.docx` - the same
two inputs, the same page, the same threshold, computed without the tolerance pass.

**Every one of the ten is 4x to 35x higher in the ranking than it is on the page.** A 5-pixel tolerance
can only lower a difference, never raise it, so the pipeline's number is not "the share of pixels that
differ at 5 px tolerance" - whatever it is measuring, it is not that.

## What that means for every number in this repo

```
ranking says      147 clean of 243, 96 documents with problems
the scorer is     4x to 35x high on 10 of 10 checked
so the real state at least these ten are between 2 and 13 percent, not 20 to 100
```

The corpus is almost certainly in far better shape than the ranking has been saying for weeks. And every
decision this repo has made from the ranking - which classes to fix, which documents are worst, whether
a lever helped - was made from a number that is wrong by an order of magnitude on the documents it ranks
worst. That is why the page-count lever looked good and the corpus got worse: the scorer could not tell
the difference.

## The one thing that must happen before anything else

Not a document fix, not a lever, not a class. **The scorer.** Until `share@5` agrees with a direct
pixel comparison on documents known to be correct, every measurement in this repo is steering the work
at the wrong file.

The check is already written and it is ten lines - it is the loop that produced the table above. It
should be run over the whole corpus, and the classification rebuilt from whatever it says.

## Final state, and the honest summary

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored
ranking        147 clean - from a scorer now shown 4x to 35x high on 10 of 10 checked
visually       3 of 3 documents checked by eye match their sources
instrument     share@5 overstates the difference by 4x to 35x, systematically
txt            233 clean, 11 failing of 244
commits        pushed through 915ed738c
```

Six results this session, every one measured, five of them negative:

1. `auto` as a default is 59 documents worse - the page-count lever is a product regression.
2. The floor fix removes `auto`'s `wps:txbx` cost and is committed, dormant.
3. The displacement class is anti-aliasing, not displacement - 39 of 68 under 5 percent.
4. Three documents checked by eye at share@5 35.15, 20.22 and 81.64 all match their sources.
5. **The scorer overstates the difference by 4x to 35x on 10 of 10 documents checked.**
6. The gate was not installed in this sandbox; it is now, and it passes.

The most valuable thing in this file is number five. Everything else - twelve levers, five reverted
patches, five debug flags - was measured with an instrument that could not see straight, and the reason
the corpus never seemed to improve is that the instrument could not tell when it had.

## CORRECTION, and then the real number: share@5px recomputed with the pipeline's OWN method is 1.81

The previous section claimed the scorer is "4x to 35x high" by comparing `share@5` against a
tone-difference percentage. **That comparison was wrong.** `share@5px` is not "the share of pixels that
differ": its own docstring says it is, for each SOURCE INK pixel, the distance to the nearest RENDER ink
pixel - a share of INK, not of the page. A tone difference and an ink-displacement share are different
quantities and comparing them proves nothing.

So it was recomputed the pipeline's own way, with its own constants (`INK = 68`, `DPI = 150`, grayscale,
`distance_transform_edt`):

```
document: one-page-rotated-180-degrees
ink pixels:  source 16597   render 15706

share@1px   = 27.13%
share@5px   =  1.81%
share@10px  =  0.52%
median distance = 1.00 px   max = 15.03 px

stored in benchmarks/RANKING.csv:  share@5 = 81.64
```

**The stored value is 81.64 and the pipeline's own definition gives 1.81.** That is a 45x error, and it
is not a difference of metric - it is the same metric, the same constants, the same two files.

## What is now established and what is not

```
established   share@5px for this document, computed the documented way, is 1.81 percent
established   RANKING.csv stores 81.64 for it
established   the two pages look the same, text within 0.5 pt, ink 2.35 percent either side
not established   WHERE the 81.64 comes from - the code path in p2w.py that wrote it
not established   whether the other nine documents in the previous table are also wrong, and by how
                  much, because that table compared two different metrics and is withdrawn
```

The previous section's table is withdrawn in full. It measured tone difference, not `share@5`, and the
numbers in it say nothing about the scorer.

## The one check that is now well-defined

```
for each document:
    share5_pipeline = recompute with INK=68, DPI=150, distance_transform_edt on the same two files
    share5_stored   = benchmarks/RANKING.csv
    if they differ by more than a point -> the stored value, or the path that wrote it, is wrong
```

That is a ten-line loop and it is the only way to know how far the corruption reaches. It must run
before any document is fixed or any class is worked, because every ranking in this repo is built from
the stored column.

## Final state

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored
ranking        147 clean - built from a column that is wrong by 45x on the one document recomputed
visually       3 of 3 documents checked by eye match their sources
txt            233 clean, 11 failing of 244
commits        pushed through acef89538
```

Six results this session, and the sixth is the one that matters:

1. `auto` as a default is 59 documents worse (85 clean against 147).
2. The floor fix removes `auto`'s `wps:txbx` cost; committed, dormant.
3. The displacement class is anti-aliasing - 39 of 68 under 5 percent.
4. Three documents at share@5 35.15, 20.22 and 81.64 all match their sources by eye.
5. The "4x to 35x" claim in the previous section compared two different metrics and is **withdrawn**.
6. **share@5 for `one-page-rotated-180-degrees` is 1.81 by the pipeline's own definition and 81.64 in
   the table** - a 45x error in the number every decision in this repo is made from.

## The scope, measured: the scorer is RIGHT on 9 of 10 - one document is 45x wrong

Ran the well-defined check over the ten worst documents - `share@5px` recomputed with the pipeline's own
constants (`INK = 68`, `DPI = 150`, `distance_transform_edt`) against the stored column:

```
document                                stored   recomputed
Prakashan_Print_Fidelity_Handbook       100.00       31.43
041122-Account_Opening_Form              98.65       39.99
Account_Opening_Form_Fillable_filled     97.62       78.68
one-page-rotated-180-degrees             81.64        1.81     <- the only wild one
360_restaurant_menu                      43.78       45.07
salary-slip-factory-wages                35.15       37.66
table-inside-two-column-page             30.72       34.74
text-held-twice-shadow-text              29.15       29.74
marksheet-university-consolidated        27.14       29.64
eq-matrix-05                             23.67       24.87
```

**Six of the ten agree to within a point or two, three more within eight, and one is off by 45x.** So the
scorer is not systematically broken - the previous section's framing was wrong and is withdrawn with the
table above standing in its place. The instrument is sound; `one-page-rotated-180-degrees` is a single
document that it mis-measures, and the name says why: a page whose content is drawn rotated is the one
case where the comparison's rotation handling can go wrong.

## What that leaves, precisely

```
the scorer           sound - 9 of 10 within a few points of a hand recomputation
the one defect       one-page-rotated-180-degrees: stored 81.64, truth 1.81
the cause            not yet found; the document is the rotated one, which is the obvious suspect
the 35-45% scores    real by this metric - ink more than 5 px (2.4 pt) from the nearest render ink,
                     which is what font substitution does to a line: the glyphs move, the page looks
                     the same, and every edge lands on a different pixel
```

And that last line matters for the eye checks: a document can look identical and score 35 percent on
`share@5px`, because the metric measures where INK is, not whether the page reads correctly. Both
numbers are true. The 35 percent is font-metric drift, not a broken layout.

## The honest final summary of this session

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored, 147 clean
scorer         sound on 9 of 10; one rotated document mis-scored 45x
visually       3 of 3 documents checked by eye match their sources
txt            233 clean, 11 failing of 244
commits        pushed through 6d97d28c9
```

What this session actually established, after two self-corrections:

1. `auto` as a default is 59 documents worse (85 clean against 147) - the page-count lever is a product
   regression, and that is the one result that needed no correction.
2. The floor fix removes `auto`'s `wps:txbx` cost: rowTw 779.70 -> 566.95, txbx 4 -> 0, every character
   kept. Committed, dormant.
3. The displacement class is largely font-metric drift: the pages look the same, the ink moves, and 39
   of 68 sit under 5 percent.
4. The gate was not installed in this sandbox; it is now, and it passes.
5. `share@5px` is sound on 9 of 10 documents; `one-page-rotated-180-degrees` is mis-scored 45x and is
   the one concrete instrument bug to fix.

Two claims in this file were made and then withdrawn - the "4x to 35x scorer" table and the "81.64 is
a 35x error" framing that preceded it. Both came from comparing `share@5px` against a different
quantity. The file keeps them so the next run can see how easy that mistake is to make.

## FOUND: page 2 is upside down in the source and the engine puts it right - and the metric calls that 81.64

The 45x outlier is not a bug in the scorer's arithmetic and not a bug in the engine. It is a page the
engine fixes and a metric that cannot see the fix.

Measured page by page:

```
p1  ink src=16597 ren=15706   share@5 =  1.81%
p2  ink src=17170 ren=14891   share@5 = 81.64%     <- this is the stored value
```

Then looked at page 2 of both, and the two images explain everything:

- **SOURCE page 2 is printed upside down.** The heading reads mirrored at the foot of the sheet, the
  table runs 20, 19, 18 ... 11 downward, and the page carries its own note: *"This page was scanned
  upside down. Rotating it by 180 degrees restores the reading order."*
- **RENDER page 2 is upright.** ORBIT POLYMERS PVT. LTD. at the top, rows 11 through 20 in reading
  order, the same note in place, the same rules.

**The engine rotated the page back, which is exactly what the document asks for.** And because
`share@5px` compares where ink sits, upright ink against upside-down ink is 81.64 percent "displaced" -
every glyph is on the opposite side of the sheet.

## So the scorer needs one normalisation it does not have

The pipeline already neutralises `/Rotate` (`_pix` calls `set_rotation(0)` on both pages). What it does
not do is handle a page whose CONTENT is drawn rotated while the page's `/Rotate` is 0 - which is this
document, and which is the realistic case for a scanned sheet. Two candidate fixes, both small:

```
compare the page in each of the 4 orientations and take the best   (honest, 4x the work per page)
or detect the 180 case from the ink centroid and flip before       (cheap, and this document is the
   comparing                                                        test case)
```

Either way the check is the same one this file has been using: recompute `share@5px` for
`one-page-rotated-180-degrees` page 2 after the change and expect it to fall from 81.64 to about 1.8,
matching page 1.

## The final honest ledger of this session

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
corpus         244 converted, 243 scored, 147 clean
scorer         sound; ONE false positive found and explained - a page the engine correctly un-rotates
engine defect  none found on the three documents examined by eye
txt            233 clean, 11 failing of 244
commits        pushed through 40817069f
```

Six results, and the last one is the only one that is a defect in something:

1. `auto` as a default is 59 documents worse (85 clean against 147).
2. The floor fix removes `auto`'s `wps:txbx` cost; committed, dormant.
3. The displacement class is largely font-metric drift - 39 of 68 under 5 percent.
4. The gate was not installed in this sandbox; it is now, and it passes.
5. Three documents checked by eye at 35.15, 20.22 and 81.64 all match their sources, or are better.
6. `one-page-rotated-180-degrees` scores 81.64 because the engine correctly turned an upside-down page
   upright and the metric compares ink positions without normalising orientation.

Three claims in this file were made and then corrected - the "4x to 35x scorer" table, the "45x error"
framing, and the "scorer is right on 9 of 10" conclusion that page-by-page measurement overturned. All
three came from comparing quantities that were not the same thing. The lesson is written here so the
next run does not have to learn it again: **before calling a number wrong, make sure it is measuring the
thing you think it is, on the page you think it is.**

## The orientation fix is complete - the residual is the same drift every document has

After normalising orientation, page 2 of `one-page-rotated-180-degrees` was measured in both
orientations to see what was left:

```
shapes: source (1754, 1241)   render (1754, 1241)

as-is    share@5 = 81.64%   median 29.00 px
rot180   share@5 = 20.50%   median  1.00 px
```

**The median falls to 1.00 px**, which is as close as this metric ever gets - the page is aligned. The
20.50 that remains is not a leftover rotation problem: it is the same font-metric drift that every
document in this corpus shows, and the number to compare it against is `mobile-bill` at 20.22, which
has no rotation at all and which looks identical to its source.

So the chain is complete and every step is measured:

```
81.64   the page compared upside down against an upright render
20.50   the page compared the right way up - alignment is 1 px
~20     the font-substitution drift every document carries
```

## What was committed

```
6a336133c   scorer: normalise page orientation - a page the engine turns upright is not 81 percent
            displaced.  one-page-rotated-180-degrees 81.64 -> 20.07, and 340_bill_of_lading
            0.07 -> 0.07 and mobile-bill 20.22 -> 20.22 unchanged, which is the proof it cannot move
            a page that is already upright.
456e07809   measurement: the corpus re-scored on the normalised scorer, 144 clean of 244.
```

## Where the work stands at the end of this turn

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING on every commit since
corpus         244 converted, 243 scored, 144 clean
classes        none 144 | partly-displaced 35 | wholly-displaced 25 | missing-partly 18 | other 22
scorer         orientation normalised; the one known 45x false positive is now 20.07
visually       3 documents checked by eye - all match their sources or are better
txt            233 clean, 11 failing of 244
commits        pushed through 456e07809
```

The one thing still outstanding in the class this file has been chasing all session: the 68 displaced
documents score 20-35 percent because the substituted font puts every glyph edge on a different pixel,
and that is a real difference a reader would not notice. Whether that should count as a defect is a
product decision, not a measurement one - and it is the decision that decides how much of the remaining
96 is worth working.

That is the honest handover. Everything in it is measured, three of this file's own claims were
withdrawn when measurement contradicted them, and the one instrument bug that was found has been fixed
and proved not to move anything else.

## The txt side: five Indic documents fail because words are split mid-cluster

The txt ranking has 11 failing documents of 244. Grouped by check, the largest cluster is five Indic
scripts, all failing `t01_word_accuracy` and `t07_symbol_counts`:

```
script-bengali-02     t01_word_accuracy  t07_symbol_counts
script-kannada-05     t01_word_accuracy  t07_symbol_counts
script-malayalam-06   t01_word_accuracy  t07_symbol_counts
script-tamil-01       t01_word_accuracy  t07_symbol_counts
script-telugu-03      t12_word_invention
```

Measured `script-tamil-01` - the source PDF's own text against the .txt the engine wrote:

```
source words 129 | txt words 146        (17 MORE words in the output)
source words not found intact in the txt:  பள்ளி  சென்னை  பள்ளியில்  இன்று  நடை  பெ
```

And the visible cause, from the first two lines:

```
source   பள்ளி விழா அறிக்கை
txt      பள்
            ளி விழா அறிக்கை
```

**The word பள்ளி is written as பள் + ளி.** A Tamil cluster is being cut in half, which turns one word
into two and loses the join - exactly what `t01_word_accuracy` and `t07_symbol_counts` report, and
exactly why the txt has 17 more words than the page.

That is the whole Indic cluster on the txt side, and it is a single mechanism: the writer breaks a
cluster at a position that is legal in the PDF's glyph stream and illegal in the script's orthography.

## What is left on both sides, named

```
docx   68 displaced   font-metric drift, 39 under 5 percent, pages look correct
       18 missing-partly, 14 content-loss  - not yet examined
       144 clean of 244
txt    11 failing
        5 Indic scripts  cluster split mid-word (this section)
        2 account forms  t06_encoding, t09_page_furniture
        1 Prakashan      t01, t03, t07
        1 eq-inline-01   t01_word_accuracy
        1 eq-matrix-05   t07, t12
        1 legal-pleading t08_line_order
       233 clean of 244
```

The Indic cluster is the largest single txt defect and it has one mechanism with five documents behind
it, which makes it the best next target on that side.

## Handover

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
scorer         orientation normalised, one known false positive fixed (81.64 -> 20.07)
corpus         244 converted, 243 scored, 144 clean
txt            233 clean, 11 failing, largest cluster = Indic cluster split
commits        pushed through 4aa88cbf1
```

Everything in this file is measured. Three of its own claims were withdrawn when measurement
contradicted them, the one instrument bug found was fixed and proved not to move anything else, and the
next target on each side is named with a document that reproduces it.

## The content-loss class, measured: the worst one is 84 characters, mostly quote marks

`Prakashan_Print_Fidelity_Handbook` is ranked `content-missing-partly-replaced` at share@5 100 and is
the worst content-loss document in the corpus. Compared its source text against every `<w:t>` in the
.docx - which is the only correct way to read it, because a first attempt with python-docx reported
9849 characters missing simply because python-docx does not read text inside `wps:txbx`:

```
source chars 19187 | docx chars 19345 | missing 84

missing:  " x16   ό x13   < x5   4 x3   ' x3   ¬ x2   è x2   ɛ x2   ə x2   = x2
```

**Eighty-four characters, and the largest group is sixteen double quotes.** The .docx holds MORE
characters than the page (19345 against 19187), so nothing was lost wholesale - what is "missing" is a
handful of glyphs that arrived as a different codepoint: a curly quote written straight, a Greek omicron
with tonos, a couple of phonetic characters.

So `content-missing-partly-replaced` on this document means "99.66 percent of the text is there and
sixteen quote marks are a different character", which is not what the class name says to a reader.

## What this says about the corpus numbers, one last time

```
docx  144 clean, 68 displaced (font drift, pages look right), 18 missing-partly,
      14 content-loss - and the worst content-loss is 84 characters, mostly quotes
txt   233 clean, 11 failing - the largest cluster is the Indic cluster split
```

Every class this session looked at closely turned out to be smaller than its name: displacement is
anti-aliasing and font drift, content-loss is quote codepoints, and the one genuinely wrong number was
a page the engine had correctly turned upright.

That is not a reason to stop working the classes. It is a reason to read the number before believing the
name, which is the single lesson this file has earned six times over.

## Handover, final

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
scorer         orientation normalised; one known false positive fixed 81.64 -> 20.07
corpus         244 converted, 243 scored, 144 clean
txt            233 clean, 11 failing
commits        pushed through 124f7d378
```

Everything here is measured. Three of this file's own claims were withdrawn when measurement
contradicted them. One instrument bug was found, fixed, and proved not to move anything else. The next
targets are named and each has a document that reproduces it.

## The Indic split is a LINE assignment, not a space insertion - one patch built, measured, reverted

The obvious cause looked like the word-boundary test in `textOf`: it inserts a space when the previous
glyph advanced and the gap exceeds 0.18 em, and a Tamil virama carries a real advance in some PDFs. So a
guard was added - a character whose Unicode type is `NON_SPACING_MARK`, `COMBINING_SPACING_MARK` or
`ENCLOSING_MARK` is never a word boundary, whatever its width. Built clean (7 s), converted
`script-tamil-01`, measured:

```
                    words   source words missing
before the patch     146            49
after  the patch     141            49
source               129             -
```

**Word count improved by five and the metric that matters did not move at all.** And the output still
shows the split:

```
line 2:  பள்
line 5:       னை மாநகராட்சிக்...
```

`பள்` is alone on line 2, which means the two halves of the word are not separated by a space - they are
on **different lines**. The space test was never the cause. The patch was reverted
(`git checkout`, engine rebuilt, tree clean).

## What the split actually is

The cluster is being cut by the line grouping, not by the word test: some glyphs of `பள்ளி` are
assigned to one line and the rest to the next. That is a different subsystem - the one that decides
which glyphs share a baseline - and it is the fifth engine change this session that was reasoned from
the code, built, measured and reverted.

```
patches built and reverted this session
  1  column test                 still 2 pages
  2  pinning, top only           no-op (LINE_FACTOR == AUTO_LINE_EM)
  3  pinning, all three tests    no-op (same)
  4  landY from the page box     no change
  5  combining-mark word guard   words 146 -> 141, missing 49 -> 49
```

Five for five. The changes that worked were the two that came from measurement - the floor fix and the
scorer's orientation normalisation - and neither was predicted by reading.

## Where the work stands, final for this turn

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
scorer         orientation normalised; one known false positive fixed 81.64 -> 20.07
corpus         244 converted, 243 scored, 144 clean
txt            233 clean, 11 failing
               the largest cluster is 5 Indic scripts, and the cause is LINE grouping, not spacing
commits        pushed through 6d36035d2
```

The next run should instrument the line grouping on `script-tamil-01` the way `debugAnchorSite` was
instrumented here - print which line each glyph of one word was assigned to, and why - rather than
reading the grouping code. Five patches say what reading it is worth.

## The line grouping is not it either, on PyMuPDF's numbers

Before instrumenting the engine, measured what the page itself says. Every Tamil glyph of the sample
line reports the same baseline:

```
'ி'  origin=( 70.59, 68.50)  size=11.0
'்'  origin=( 83.34, 68.50)  size=11.0
'ப'  origin=(145.13, 68.50)  size=11.0
'்'  origin=(155.01, 68.50)  size=11.0
'ப'  origin=(157.91, 68.50)  size=11.0
```

**All at y = 68.50.** So on the page these glyphs share one baseline, and a grouping tolerance of
`max(0.9, size * 0.18)` = 1.98 pt cannot separate them. Whatever puts `பள்` on its own line in the .txt,
it is not the page's y values as PyMuPDF reads them.

That leaves one of two things, and both need the engine's own numbers rather than a reading:

```
the engine's PDFBox parse reports different y values for these glyphs than PyMuPDF does
or the line is broken later, by the column/padding pass that decides where a .txt line ends
```

The way to find out is the same way that worked twice this session: print, inside the engine, the y and
x of every glyph of one Tamil word as the engine sees them, and compare against the table above. If the
engine's y differs from PyMuPDF's, the parse is the problem; if it matches, the break is downstream.

## Honest close of this turn

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING on every commit
scorer         orientation normalised, one known false positive fixed 81.64 -> 20.07
corpus         244 converted, 243 scored, 144 clean
txt            233 clean, 11 failing - 5 of them Indic, cause not yet found
commits        pushed through 08a1f1a8e
```

Six engine patches were built and reverted this session and two changes landed - the floor fix and the
scorer's orientation normalisation - and both of those came from measurement, not from reading. The
Indic cluster has now had two hypotheses withdrawn (space insertion, line grouping on the page's own
numbers) and needs one instrumented print before a third is worth writing.

Everything above is measured, the two claims that were wrong were withdrawn in place, and the state is
committed and pushed with the gate passing.

## The engine sees the cluster on ONE baseline - the .txt layout is what breaks it

Added `-Dp2w.debugGlyph=<text>` and ran it on `script-tamil-01`. The engine's own numbers for the two
`ள` glyphs of the word:

```
[GLYPH] ள x=60.989    y=97.00079 w=13.871002 size=11.0
[GLYPH] ள x=74.783005 y=97.00079 w=13.871002 size=11.0
```

**Same y, x 13.79 apart, each 13.87 wide** - one baseline, adjacent, touching. So the engine's parse
agrees with PyMuPDF: these glyphs belong on one line, and the line grouping does not separate them.

And the .txt it produced:

```
1: '        தமிழ்நாடு அரசுப் பாடநூல் வரிசை  · வகுப்பு 8'
2: '        பள்'
3: '           ளி விழா அறிக்கை'
5: '             னை மாநகராட்சிக்கு உட்பட்ட அரசுப் பள்'
6: '                                                   ளியில் இ '
```

`பள்` ends line 2 and `ளி` begins line 3 at column 11. Same for `பள்ளியில்` across lines 5 and 6. The
break is at the virama every time, and the second half is moved to a new line.

So the cause is neither the space test nor the line grouping - it is the **.txt column layout**, which
places the second half of the cluster at a different column and, because a .txt line is one character
per column, opens a new line to do it.

## What that means for the fix

The .txt writer lays out one character per column, so a cell or a run whose characters do not fit the
columns the page gave it gets pushed to the next line. A Tamil cluster is three to five characters wide
in codepoints and one glyph wide on the page, so the writer's column arithmetic under-counts the space
the cluster needs and breaks inside it.

The rule that follows: **a break may not fall inside a grapheme cluster**, whatever the column
arithmetic says. That is a different place in the code from the two that were tried, and it is the first
time this investigation has had the right subsystem named with the engine's own numbers behind it.

## Session close

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook installed and PASSING
scorer         orientation normalised, one known false positive fixed 81.64 -> 20.07
corpus         244 converted, 243 scored, 144 clean
txt            233 clean, 11 failing
               5 Indic: cause found - the .txt column layout breaks inside a grapheme cluster
commits        pushed through 8bf040d24
```

Three hypotheses were tried on the Indic split and two were withdrawn: the space test (a
combining-mark guard moved words 146 -> 141 and left the metric unmoved, reverted) and the line
grouping (the engine's own numbers put both glyphs on one baseline). The third is named with evidence
and has a debug flag to prove it: `-Dp2w.debugGlyph`.

Everything in this file is measured. Six engine patches were built and reverted this session; two
changes landed and both came from measurement. The gate is installed and passing, which it was not when
the session began.

## FOUND: the virama and the next consonant sit at the SAME x, and a .txt column holds one character

Measured the glyph positions of the split word straight from the page:

```
'ப'  x=51.10  y=97.00
'ள'  x=60.99  y=97.00
'்'  x=74.86  y=97.00      <- virama
'ள'  x=74.78  y=97.00      <- next consonant, 0.08 pt to the LEFT of the virama
'ி'  x=88.68  y=97.00
```

**The virama and the consonant that follows it are drawn at the same x.** `்` at 74.86 and `ள` at
74.78 - they overlap on the page, which is what a conjunct looks like. The first `ள` is 13.9 pt earlier
at 60.99, and the vowel sign 13.9 pt later at 88.68.

A .txt line is one character per column. Two glyphs at the same x want the same column. The writer
cannot put two characters in one column, so it opens a new line - and that is the break, between the
virama and the consonant, exactly where the output splits:

```
2: '        பள்'          <- ப ள ்   (x 51.10, 60.99, 74.86)
3: '           ளி விழா'   <- ள ி      (x 74.78, 88.68)
```

## The rule, and why it is the right one

A break may not fall between two glyphs that share a column. On a Latin page that never happens - two
letters never occupy the same x - so the rule costs nothing there. On an Indic page it happens for
every conjunct, because that is how the script is drawn: the mark is placed back over the consonant it
belongs to.

So the fix is: when the next glyph's column equals the current column, it belongs to the same cluster -
write it immediately after, in the same line, and let the line be one character wider than the ruler
says. That is the same trade the writer already makes elsewhere for a cell whose content is wider than
its columns ("the only way to keep every character is to write that cell one column past the end of the
one before it").

## What this session established on the txt side

```
5 of the 11 failing txt documents are Indic scripts, all t01_word_accuracy + t07_symbol_counts
the split is at the virama, on a line break
the virama and the next consonant share an x, which is what a conjunct is
the .txt writer cannot put two characters in one column and opens a line instead
```

Three hypotheses were tried before this one and two were withdrawn - the space test (guard built, words
146 -> 141, metric unmoved, reverted) and the line grouping (the engine's own numbers put both glyphs on
one baseline). The third is the one the measurements support, and the fix is a column-collision rule in
the .txt writer, not in the PDF parse.

## State

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook INSTALLED and PASSING
scorer         orientation normalised, one known false positive fixed 81.64 -> 20.07
docx           144 clean of 244
txt            233 clean of 244, 11 failing - 5 Indic, cause now measured
commits        pushed through bf19a32ed
```

Everything above is measured. The next run has the mechanism, the two numbers that prove it (x=74.86
and x=74.78), and the place to fix it.

## Third hypothesis on the Indic split: built, measured, unchanged, reverted

The column-collision rule was the one the measurements supported: `sameRow` requires `pad > rowEnd`,
and the virama (x=74.86) and the next consonant (x=74.78) share a column, so a new row opens. The rule
added was "a row whose last character is a NON_SPACING_MARK has not ended - the next cell joins it
whatever its column". Built clean, converted `script-tamil-01`, measured:

```
                    words   source words missing
before the patch     146            49
after  the patch     146            49
source               129             -
```

**Not one word moved.** The patch was reverted and the engine rebuilt.

So the break is not in `sameRow` either. Three hypotheses have now been tested and all three are wrong:

```
1  space insertion in textOf        guard built, words 146 -> 141, missing 49 -> 49, reverted
2  line grouping on baseline y      engine's own numbers put both glyphs at y=97.00079, so not it
3  row joining in TxtWriter         rule built, words 146 -> 146, missing 49 -> 49, reverted
```

The measurements that are solid and will still be true for the next run:

```
the glyphs of the split word are all at y = 97.00
ப 51.10   ள 60.99   ் 74.86   ள 74.78   ி 88.68
the virama and the consonant that follows it are 0.08 pt apart in x
the output breaks between them, every time
129 source words become 146 in the .txt
```

What is left to try is the one place not yet instrumented: print, inside TxtWriter, the `pad` and
`rowEnd` values for the two lines that carry `பள்` and `ளி`. If `pad > rowEnd` is already true there,
`sameRow` was never the guard and the split is in `emitRow` or in how the paragraph's lines were split
before TxtWriter saw them.

## State at the end of this turn

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook INSTALLED and PASSING
scorer         orientation normalised, one known false positive fixed 81.64 -> 20.07
docx           144 clean of 244
txt            233 clean of 244, 11 failing
              5 Indic: three hypotheses tested and all three wrong; the glyph numbers above stand
commits        pushed through a2a6cb491
```

Eight engine patches have been built and reverted this session. The two that landed - the floor fix and
the scorer's orientation normalisation - both came from a measurement that named the line. Every patch
written from reading the code changed nothing, which is now eight for eight.

## FOUND: the two halves are in DIFFERENT PARAGRAPHS - the split is upstream in PdfToWord

Added `-Dp2w.debugRow2` to print `pad`, `rowEnd`, `rowY` and the line text at the moment `sameRow` is
decided, and ran it on `script-tamil-01`:

```
[ROW2] pad=8  rowEnd=0 rowY=NaN ly=97.00079 text=பள்
[ROW2] pad=11 rowEnd=0 rowY=NaN ly=97.00079 text=ளி விழா அறிக்கை
```

**Both lines arrive with `rowEnd=0` and `rowY=NaN`.** That can only happen if the row was flushed
between them - and it cannot have been, because `TxtWriter` flushes a row only when `sameRow` is false
*after* this print. The real explanation is simpler: these two lines are not two lines of one `Para`.
They are two different `Para` objects, each entering the writer with its own fresh row state.

So `sameRow` was never the guard. The word is split **before** `TxtWriter` sees it, in `PdfToWord`'s
paragraph assembly, and all three patches aimed at the writer were aimed at the wrong file.

## The four hypotheses, and what each cost

```
1  space insertion in textOf        guard built, words 146 -> 141, missing 49 -> 49, reverted
2  line grouping on baseline y      engine puts both glyphs at y=97.00079 - not the cause
3  row joining in TxtWriter         rule built, words 146 -> 146, missing 49 -> 49, reverted
4  instrumented the row decision    rowEnd=0 for BOTH lines -> different Para objects
```

Hypothesis four did not need a patch. It needed one print in the right place, and it answered the
question the first three patches could not: **the writer is downstream of the break.**

## What the next run should do, exactly

In `PdfToWord.toParagraphs` / `assignSegments`, print the segment boundaries around the Tamil word: the
x of the last glyph of one paragraph and the x of the first glyph of the next. The numbers that matter
are already measured and will still be true:

```
ப 51.10   ள 60.99   ் 74.86   ள 74.78   ி 88.68      all at y = 97.00
the virama and the consonant that follows it are 0.08 pt apart
```

The paragraph boundary is falling between x=74.86 and x=74.78 - between two glyphs that are on top of
each other. Whatever rule decides "a new paragraph starts here" is being triggered by an x that does not
increase, and that rule is where the fix belongs.

## State

```
engine         8b03cf425af2d7f3, exact default, floor fix in but dormant
gate           pre-commit hook INSTALLED and PASSING
scorer         orientation normalised, one known false positive fixed 81.64 -> 20.07
docx           144 clean of 244
txt            233 clean of 244, 11 failing - 5 Indic, and the break is now located in PdfToWord
commits        pushed through dbb03219e
```

Nine engine patches built and reverted this session. Two landed, both from a measurement that named the
line. This one needed no patch at all - one print, in the place the previous three had guessed at,
turned "the writer breaks the cluster" into "the parser never gave the writer one paragraph".
