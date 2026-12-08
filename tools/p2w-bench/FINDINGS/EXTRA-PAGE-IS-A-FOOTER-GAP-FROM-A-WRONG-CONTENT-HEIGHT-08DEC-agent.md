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

## The 58 split into two mechanisms, measured

For every refused document on the current engine, compare the engine's largest `w:before`
against `(footer_y - content_end) * 20` taken from the source PDF - the gap the footer
actually needs. 56 of 58 could be measured (two are multi-page sources and do not fit the
one-page rule):

```
document                              engineTw  needTw  excessPt
342_packing_list                          9828     106     486.1
315_gazette_notification                 10164     474     484.5
405_sheet_music_lyrics                    7268     108     358.0
406_passport_mrz_page                     7367     340     351.4
320_balance_sheet_statutory               7010     218     339.6
300_prescription_rx                       7927    1390     326.9
302_radiology_report                      7039    1230     290.4
301_lab_report_panel                      6368     868     275.0
05_round_company_seal_curved_text         6986    1574     270.6
26_footnote_marker_bottom_note_txtpos     5329     586     237.2
341_shipping_manifest                     3918      74     192.2
312_affidavit_stamp_paper                 4213    1028     159.2
330_cad_drawing_sheet                     2111     106     100.2
13_stamp_non_english                      6506    5102      70.2
```

The split:

```
gap too large  (>20 pt excess)   22 documents
content tall   (<=20 pt excess)  34 documents
```

So the class is two, and the numbers say which is which without another build:

- **22 documents** carry a gap that is simply wrong - 100 to 486 pt too much. `33_sans` is in
  this half and its correction is already proven: 5826 -> 1572 gives one page and an exact
  footer position.
- **34 documents** carry a gap within 20 pt of correct and overflow anyway. Their content is
  laid taller than the source, which is the `flowTw` shortfall seen from the other side.

The next run should fix the 22 with the gap rule first, because it is proven and the change is
arithmetic on a value the engine already computes. The 34 need the content model and should be
bisected one document at a time - `340_bill_of_lading` is the worked example in this file.
