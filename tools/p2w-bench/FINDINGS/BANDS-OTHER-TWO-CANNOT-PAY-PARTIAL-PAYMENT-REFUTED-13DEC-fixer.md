# BAND's other two documents cannot pay: the gap after their last table is 6 percent and 25 percent of the debt

**13 Dec 2026, fixer run 05:00 IST · STAGE A · engine in the tree `a8562a56bb5e7cb3`**

The band-gap arm landed this run (`cb833d054`) clears four of the twenty Google page-count refusals
by paying the growth out of the gap that PLACES the foot band. The mechanism map left exactly two
more documents in the same bucket - `bus-timetable-station-left-times-right` and
`price-list-right-aligned-amounts` - and proposed reaching them by allowing a PARTIAL payment
(`min(gap, debt)`).

**That proposal is refuted by arithmetic on the emitted bytes, before any build.** The gap that would
have to pay, measured on the tree's own output (`word/document.xml`, first `w:before` after the last
`</w:tbl>`), against the debt the page owes (`-Dp2w.debugBudget=1`):

| document | written | budget | cellGrow (debt) | pinned | pinned/grow | band gap | gap / debt |
|:--|--:|--:|--:|--:|--:|--:|--:|
| bus-timetable-station-left-times-right | 16159 | 16836 | 6303 | 4224 | 67% | **414** | **6.6%** |
| price-list-right-aligned-amounts | 16056 | 16836 | 7448 | 6128 | 82% | **1898** | **25.5%** |

Both pass the arm's two scopes - the model fits, and the growth is real - and both still decline,
because `shaveBandGap` refuses a partial payment and the gap cannot hold the whole debt. Paying 414
of 6303 or 1898 of 7448 leaves the band 5889 and 5550 twips low: the paragraph still lands on the
next sheet, and the document's bytes move for no page. That is the trade `shaveLastBodyGap`'s own
comment refuses, and it is why the arm is right to refuse it.

For contrast, the four documents the arm did clear, with the same measurement, before the shave:

| document | debt | band gap | gap / debt |
|:--|--:|--:|--:|
| 320_balance_sheet_statutory | 3507 | 6847 | 195% |
| 341_shipping_manifest | 3450 | 3767 | 109% |
| 360_restaurant_menu | 2336 | 4759 | 204% |
| 390_wide_data_appendix | 2280 | 5153 | 226% |

A page clears when the gap that places its band is at least the growth the model failed to charge -
109 percent at the thinnest. On the two that remain the gap is a fifth and a sixteenth of that. No
amount of scoping inside this construct reaches them: **the construct is exhausted for the BAND
bucket, and the next run should not spend a build, a conversion or a Drive upload on it.**

What they need instead is the thing the 13 Dec relay already measured on `320`: the writer's flow sum
is short of the renderer's by the table growth, so the band is placed from a position the page never
had. The gap is not the lever on these two - the flow is. Charging the flow is the arm the 03:51 run
refuted on the LibreOffice leg
(`FINDINGS/13DEC-THE-REWRITE-IS-JUDGED-OVER-BY-A-TERM-IT-IS-NEVER-ASKED-TO-PAY-AND-PAYING-IT-COSTS-23-DOCUMENTS-fixer.md`),
and it cost 23 documents because the engine cannot tell a page Google refuses from one it does not.
Nothing found this run separates them; that is the open question, and it is worth more than another
gap arm.
