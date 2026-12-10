# The foot band is a GROUP, and footPart() judges it by its last member — measured on 300_prescription_rx

**11 Dec 2026, fixer slot 01:02 IST.** Engine `077d6e8750ab51e4` (the footPart `hasFlowText()` fix
landed this run, `c33ccedc2`). This is the lead for the 22 refusals that fix does not reach.

## What the census says about the 22

All 22 are one page over (21 at 2 for 1, `59_landscape_mixed_portrait` at 3 for 2). The last flow
paragraph on every one of them carries a **small** `w:before` — 0 to 548 tw — so
`footPart()`'s test

```java
// the foot band: the same 0.90 of the sheet inFootBand() uses, and the same floor the
// 10 Dec arms used so that a body line 41 pt down the sheet is never taken for a foot line
if (before < (int) (0.04 * pageHeightTw)) return xml;
```

declines: `0.04 * 16838` = 673 tw, and the last paragraph's own gap is under that on every one of
them. That reads as "the page is simply too tall", which is why the last three runs went looking for
slack in `fitPage()`.

**It is not too tall. The band is a group and the gap is on its first member.**

`300_prescription_rx`, top-level body blocks, `w:before` in twips:

```
 12 p  before=   36  • Review after 5 days or earlier if fever persists
 13 p  before= 7754  Dr. Meera Krishnan              <- the gap, 387.7 pt
 14 p  before=   51  MBBS, MD - Reg. KMC/44821/2009
 15 p  before= 1371  Not valid for medico-legal purposes...
 16 p  before=   31  pharmacy along with a photo ID. Medicines once sold...
```

The trailing group is 13-16: signature, designation, disclaimer. The gap that places it in the foot
band is on **13**, and `footPart()` never looks at it — it looks at 16, whose own gap is 31 tw.

## Measured on the .docx bytes, in Google, this run

| arm | bytes | Google |
|:--|:--|--:|
| control | the document as the engine wrote it | **2 pages** (want 1) |
| `w:before` on block 13 → 0, nothing else changed | one attribute | **1 page** |

So the surplus sheet on this document is the foot band's gap, exactly as it was for the 23 documents
the `hasFlowText()` fix closed — and the reason this one was not closed is the *test*, not the
document.

## What the next attempt should be, and what would overturn it

`footPart()` should pick the **first** paragraph of the trailing group — the last paragraph whose own
`w:before` is at or above the 0.04-of-sheet floor — and move that paragraph **and every flow
paragraph after it** into the section footer, with each gap zeroed. That is the same transform that
landed twice already, widened from one paragraph to the group it belongs to.

It must be measured the way this run measured its own change: the entry-content hash of all 244
`.docx` before and after, every moved document rendered through Drive on **both** byte sets, and
`regress.py --check` on the full corpus. `DocxWriter.footPart()`'s existing guards — `onlyUserOfAFace`,
the box-vs-flow-bottom test, the 0.90 foot-band test — all still apply to the group as a whole.

**It would be overturned by**: a document whose group does not fit the footer's own height (the
`302_radiology_report` failure mode already documented in the code comment at `footPart()`), a
document that loses an embedded face, or any document that gains a refusal. Zeroing the gap in place
is NOT the fix — it moves the signature 387 pt up the sheet; the arm above is the diagnosis, not the
patch.

## Second measurement, same run: one refusal was a stale record, not a document

`08_two_overlapping_stamps` was in this run's touched set and rendered **1 page** on a fresh Drive
round trip while its store record still said 2. Re-scored: 34 of 42 checks, no refusal. The store now
says 22 refused, not 23. A refusal record on an older engine is a claim about bytes, and the bytes
have to be rendered before the number is believed.
