# The second LO regression: 39 documents, and shaveLastGap

Bisected 13 Dec, second boundary. The window is narrower than the first but not yet a single commit.

## The bisect

    09 Dec 16:17    engine 0ef903d2    244 rows    97 clean
    10 Dec 05:23    engine 76917330    244 rows    58 clean    <- dropped 39
    10 Dec 08:24    engine 6e8d2536    244 rows    58 clean
    10 Dec 12:58    engine 807d2127    244 rows    58 clean
    10 Dec 20:19    engine 077d6e87    244 rows    67 clean    <- 9 came back
    10 Dec 23:26    engine 689aeca8    244 rows    67 clean

So 97 -> 58 -> 67. Thirty-nine lost at the boundary, nine recovered later, net 30 - which is the
number the 26-day walk reported.

## The window holds two engine commits, not one

    e46dc8b21   10 Dec 01:11   the page-count lever LANDS - 7 of 8 documents stop being refused
    ad7004ec6   10 Dec 03:45   the footer's gap pays the table's growth

There is no LibreOffice snapshot between them. The Google leg at 02:11 sits on engine `1adc038a`,
which is e46dc8b21's engine, but LibreOffice was not measured on it. So the store cannot separate
the two without a fresh LO measurement on `1adc038a`.

## The evidence points at ad7004ec6

All 39 dropped documents fail the same check:

    18_displacement    39
    59_shape_anchor     8
    23_line_pitch       5
    44_header_footer    4

And `ad7004ec6` adds exactly the kind of code that produces it:

    private static int shaveLastGap(StringBuilder pg, int wantTw)

Its own comment says it gives up part of "the LAST paragraph gap in a page that is already
written ... a footer, a signature block, 'Authorised Signatory'. It is the only paragraph whose
position is measured from the paper rather than from the line above it."

That is a paragraph whose vertical position is deliberately moved. Thirty-nine documents failing
`18_displacement` after a commit that moves one paragraph per page is not a coincidence.

## What the fixer should do

1. **Measure LO on `1adc038a` to close the window.** One engine, one corpus, 244 rows. That
   separates e46dc8b21 from ad7004ec6 and names the cause outright. Everything else here is
   inference from a shape.
2. **Assume `shaveLastGap` until that measurement says otherwise.** It is the only change in the
   window that moves a paragraph's position on purpose.
3. **Do not shave a gap to pay a page count.** The page count is Google's; the gap is
   LibreOffice's. Paying one renderer's overrun out of the other renderer's geometry is how 39
   documents got displaced.
4. **Nine came back by 20:19 without a fix.** That means part of this is measurement noise or a
   partial rebuild, so measure before believing all 39.

## Where this leaves the 62

    first boundary    e3d0ac784    33 documents    named, one commit
    second boundary   two commits  39 documents    narrowed, needs one LO measurement

Thirty-three of the sixty-two are named outright. The rest are one measurement away.
