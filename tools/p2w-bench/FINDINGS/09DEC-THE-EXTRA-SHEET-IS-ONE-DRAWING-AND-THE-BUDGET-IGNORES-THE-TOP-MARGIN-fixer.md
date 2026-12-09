# The extra sheet is one drawing, and the budget ignores the top margin

**09 Dec 2026 · fixer run 19:59 · attempt 4 of 10 on `defect-group:page-count`, attempt 1 of 5 on `page-count:55_sidebar_box_beside_body`**

Hard rule 0 put this run on a `[page-count]` row and nothing else. `gverify.py --report` on the
engine in the tree: **56 refused**. This is what the 56 are made of, and the one change that was
built, measured in Google, and **not landed**.

## The shape of the class

Read off the 56 `page_count_refused` records stamped `0ef903d28c9bf6dd`:

| | count |
|:--|:--|
| `want` 1 page, Google renders 2 | 55 |
| `want` 9 pages, Google renders 17 (`041122-Account_Opening_Form`) | 1 |
| extra sheet carries **exactly one drawing** | 56 of 56 |
| extra sheet carries 12-174 chars | 49 of 56 |

So this is not a document that reflows. It is **one object, pushed onto a sheet of its own**, on a
document whose text otherwise fits. The largest outlier is `041122-Account_Opening_Form`, which
adds 8 sheets and 16 708 chars - a different defect wearing the same status.

## Two hypotheses this refutes

**`<wp:inline>` pictures are not the carrier.** `FINDINGS/00_page-count-350-INLINE-PICTURE-CARRIES-
THE-LINE-1120-agent.md` proposes that an inline picture is a page-tall box in the flow that
`spacingTw()` cannot see. Counted on all 56 refused `.docx`: **0 contain `<wp:inline`**. The class
does not contain the construct, so that patch cannot be what closes it.

**No anchor is outside the page.** Every `wp:positionV` + `wp:extent cy` on
`401_trifold_brochure` (26 anchors), `353_admit_card` (70) and `36_embedded_subset_font` (11) was
compared with the page box. The closest is `offY 0 + cy 7 560 000` against a 7 560 310 EMU page -
**310 EMU inside**. Google is not moving an object that hangs off the paper.

## The auto-page rewrite is being discarded

`-Dp2w.debugFlow=1`, one document at a time:

| document | exact | + Google excess | budget | auto rewrite | what was written |
|:--|--:|--:|--:|--:|:--|
| `353_admit_card` | 15 841 | 19 438 | 16 836 | 16 840 | **15 841 (the refused layout)** |
| `340_bill_of_lading` | 16 221 | 19 225 | 16 836 | 17 920 | **16 221 (the refused layout)** |
| `350_question_paper` | 16 755 | 29 249 | 16 836 | 19 632 | 16 740 |
| `36_embedded_subset_font` | 16 118 | 18 953 | 16 836 | 16 317 | 16 317 (kept) |
| `320_balance_sheet_statutory` | 15 640 | 16 911 | 16 836 | 16 008 | 16 008 (kept) |
| `07_stamp_over_table` | 16 031 | 19 433 | 16 836 | 16 181 | 16 181 (kept) |

On `353_admit_card` the Google-safe rewrite lands at 16 840 twips against a 16 836 budget - **four
twips over** - so the squeeze ladder treats it as the worse candidate and emits the 15 841 layout
that Google refuses. Four twips is the whole of that document's defect. The same discard happens on
`340` and `350`.

But keeping the rewrite is **not** sufficient either: `36`, `320` and `07` keep it and Google still
answers with two pages. So there are at least two causes behind the 56.

## The change that was built and measured, and why it did not land

`flushShapes()` appends the page's shape-carrier paragraph - one paragraph holding every anchored
shape and picture - at the **end** of the page. A page whose text reaches the paper's edge has no
room for one more line box, so the carrier broke to the next sheet and took every anchored object
with it. Built: carrier inserted after the page's first paragraph instead of appended
(`flushShapes`, `orphanShapeRuns`, and `anchorShape`'s run routed into the carrier).

Measured with `probe-docx.sh`, three documents, before and after:

| document | before | after |
|:--|:--|:--|
| `401_trifold_brochure` | sheet 2: 0 chars, 1 drawing, **21 images** | sheet 1 now carries the 21 images; sheet 2 still 1 drawing, **2 pages** |
| `353_admit_card` | 2 pages, sheet 2: 12 chars, 1 drawing | **2 pages**, unchanged |
| `36_embedded_subset_font` | 2 pages, sheet 2: 81 chars, 1 drawing | **2 pages**, unchanged |

It moved 21 images onto the right sheet and flipped **no check on any document**. It is not landed:
a change that improves fidelity but closes no row is a finding, not a fix, and it would need a
full-corpus ratchet to land on its own account.

## The leading arithmetic hypothesis, stated and not yet tested

`pageBody` sets

```java
ctx.budgetTw = (int) Math.max(1L, Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW);
```

- the **whole page height**, not the page height less its top margin. `foldTopGapIntoMargin()` then
  moves the first paragraph's `w:before` into `w:pgMar w:top` *after* the page has been written
  (350 twips on `353_admit_card`, 870 on `340_bill_of_lading`, 944 on `36_embedded_subset_font`),
  and nothing takes that amount back off the budget. The flow then starts at the top margin and is
  still allowed a full page height below it, so the guard permits content `before` twips past the
  paper's bottom edge - 47 pt on `36`, 17.5 pt on `353`, which is the one or two lines the extra
  sheet carries.

This is arithmetic from the code and the numbers above, **not a measurement**. The test is one
document: build with the budget reduced by the folded top gap and probe it. It was started and did
not complete - `ConvertOne` threw under `-Dp2w.fitreserve`, and the probe that followed scored the
previous `.docx`, so the two rows in that check are not evidence and are not recorded as any.

## What the next attempt on this row is

1. **Budget = page height minus the folded top gap.** One line, one document, one probe. If
   `36_embedded_subset_font` (944 twips) and `353_admit_card` (350) both come back one page, the
   cause is named and the sweep is the whole 56.
2. **Do not discard the auto-page rewrite for four twips.** `353_admit_card` needs the 16 840
   layout kept and shaved, not the 15 841 layout it refuses. This is a second, independent four
   twips of the class.
3. `041122-Account_Opening_Form` is 8 sheets and 16 708 chars - work it as its own row, not as a
   member of this one.
