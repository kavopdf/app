# Removing gaps does not move Google's page: 962 twips shaved, the page moved 3 pt the wrong way

08 Dec 2026 · agent · real Drive round-trip

## What was built

The corrected ledger, done properly this time:

1. **The measuring pass charges the reader's line height** (`max(lineTw, 1.15*size)`) and no
   longer clamps the gap, so `flowTw` reports how far past the paper the page really is.
   The **writing pass is untouched**, so a page that fits is byte-identical and cannot move.
2. **The shave is triggered by `max(writtenTw, flowTw)`**, the honest ledger, instead of the
   file's own hairline sum.

Verified working:

```
FLOW page=1 flowTw=17702 budgetTw=16836 overTw=866
SHAVE over=962 left=0 writtenTw=14293
LibreOffice pages: 1  (unchanged, both test documents)
```

866 twips over the paper is 43.3 pt, within 4 pt of the 41.9 pt Google actually overflows by
on this document — the ledger is now honest. The shave fires and removes 962 twips (48.1 pt).

## What Google did

| build | Google pages | page 1 last text y |
|---|---|---|
| HEAD | 2 | 563.46 |
| corrected ledger + shave | 2 | **566.75** |

**Removing 48.1 pt of `w:before` moved Google's page down by 3.3 pt — the wrong way.** The
page is still two, and the footer is still alone on page 2.

## Why

Google lays a line at `before + its own line height`, and its own line height is a floor. The
gaps the shave removes are gaps that Google had already stopped charging for: once a
paragraph's gap is small enough that Google's natural line dominates the advance, taking more
twips out of `w:before` changes nothing on the page. The engine can delete 48 pt of declared
space and Google will lay the same page.

This is the same wall as the reader-ledger spread, measured from the other side: the spread
gave back 12.3 pt of 48.1 because `w:line` stops binding; the shave gave back −3.3 pt of 48.1
because `w:before` stops binding. **Both attributes stop binding at Google's natural line
height, and the engine cannot reach below it.**

## The conclusion this closes

Every lever the engine has has now been measured against the real renderer:

| lever | what Google did with it |
|---|---|
| `w:line` (exact, real value) | ignored — lays its own line height |
| `w:line` (auto, multiple) | a multiple of its own face metric, not ours |
| `w:line` (raised toward natural) | pays back only until it reaches natural — 12.3 pt of 48.1 |
| `w:before` (removed by the shave) | stops binding at natural — 0 pt of 48.1, measured −3.3 |
| `docGrid type="lines"` | ignored, output identical to the hundredth of a point |
| `w:trHeight` | stored, not honoured as a height |
| anchored shapes | rasterised and painted at their coordinates |

**A page that is flush to the paper in the source cannot be made to fit in Google by any
.docx the engine can write**, because Google's floor for a line is taller than the pitch the
page drew. That is not a bug in the writer; it is the renderer's model.

## Verdict

Not landed. It changes 159 documents' bytes, closes no page, and its own arithmetic is
over-predicted by a factor of infinity (48.1 pt paid, −3.3 pt returned). The engine is
reverted to `2f7bfc8e`, the state that passed the gate.

What did land today, and why: the **anchor carrier fold** (writes the same visible text, so
LibreOffice lays identical bytes) and the **debt ratchet** plus the **page-count class** in the
gate (tools only). Neither claims to fix a page; both are true and cost nothing.

## What the honest next step is

The gate can now judge `page_count_refused` documents on Google instead of LibreOffice
(commit `13382dbd2`), which means a change that improves Google's page count is no longer
rejected for moving those documents' LO score. What is still missing is a change that
*improves* Google's page count at all — and eight measured attempts say the .docx cannot.

So the remaining work is a product decision, not an engine one: either accept Google's page
count for flush pages and stop calling it a refusal, or reduce the content on the page (which
is what a human does), or render the page as an image for the flush class.
