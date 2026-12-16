# THE +1 `w:before` IS `footPart()` KEEPING THE FOOT LINE IN THE BODY

**16 Dec 2026, Explore agent on the relay slot. Read-only: no build, no commit.**

## Question

The crossing-gap clamp raised `google_safe.py`'s `w:before-any` carrier count by exactly 1 on six
documents (`brochure-3col-with-sidebar-box` 83 -> 84, `gst-invoice-with-qr-code` 92 -> 93,
`question-paper-marks-right-margin` 40 -> 41, `report-2col-table-spanning-both-columns` 87 -> 88,
`table-inside-two-column-page` 63 -> 64, `table-of-contents-dot-leaders` 54 -> 55). Clamping a gap
can only remove twips from an element that is already there. Which code path emits one more?

## Verdict

**`DocxWriter.java:3160`, inside `footPart()`, reached from the call at `:3091`.**

```java
3156|  java.util.regex.Matcher mb = java.util.regex.Pattern.compile("w:before=\"(\\d+)\"").matcher(foot);
3157|  int before = mb.find() ? Integer.parseInt(mb.group(1)) : 0;
3160|  if (before < (int) (0.04 * pageHeightTw)) return xml;
```

`before` is read straight out of the emitted bytes - it is the very attribute the clamp rewrites. On
an 842 pt sheet the floor is 673 twips. At HEAD a foot line whose gap clears 673 is lifted into
`word/footer1.xml` and **leaves** `word/document.xml`; with the clamp that gap drops below 673, the
guard returns the page untouched, and the foot paragraph stays in the body. `google_safe.py` counts
`w:before-any` over `word/document.xml` only, so a paragraph `footPart` declines to move is exactly
one more counted element - +1, with no other structural change.

`DocxWriter.java:3179` and `:3212` push the same way: a smaller `before` also fails the
`footBottomTw >= 0.90 * pageHeightTw` fallback, again keeping the paragraph in the body.

## Why nothing earlier in the page loop can be responsible

* Every paragraph the page emits goes through `spacing(...)`, which always writes a `w:before`
  (`:301-306`, `:353-355`), and every structural decision in `pageBody()` - `breakPage()` at `:1702`,
  the empty-page/section-break carriers at `:2226`/`:2246`, the table spacer at `:8749-8766` - is
  gated on `ctx.budgetTw`, which the clamp never writes. The clamp runs after the page is written.
* The only two transforms that mutate the finished XML are `foldTopGapIntoMargin` (`:3089`) and
  `footPart` (`:3091`), both gated on `result.pages.size() != 1` (`:3088`). `foldTopGapIntoMargin`
  (`:3360-3392`) rewrites the first paragraph's `w:before` to 0 - it never adds or removes an element.
  `footPart` moves a paragraph out (`:3217` into `:3215-3216`).

## Ranked alternatives

1. **`footPart` `:3160`** - the only count-changing path downstream of the clamp, and its first test
   is literally the clamped attribute.
2. **The squeeze ladder, `:2805` `if (writtenTw > pageBudgetTw)`** - the biggest behavioural flip (a
   shortened page skips the ladder entirely) but not a count changer: every candidate is the same
   block list re-run with only `ctx.squeeze` differing (`:2833-2881`), and squeeze moves twips between
   `w:before` and `w:line`, never removes a paragraph.
3. **Value-only shaves** - AUTOSLACK (`:2705-2745`), BODYGAP (`:2750-2766`), EVENSHAVE (`:2791-2804`),
   AUTOSCOPE-PAY (`:2936-2950`), SHAVE (`:2952-2962`), LO-FIT (`:3045`). Each flips off or shaves less
   when the page gains slack. None can add an element - every shave function only decrements integers.
4. **`autoRewriteTw > pageBudgetTw` at `:2907`** - cannot flip: `autoRewriteTw` is assigned before the
   clamp (`:2681`).

## What would confirm it

Convert `gst-invoice-with-qr-code` on both builds and inspect the ZIP, not the console:

1. `unzip -l` both: at HEAD expect `word/footer1.xml`; with the patch expect it **absent** and
   `word/document.xml` longer by exactly one `<w:p>`.
2. Diff the last top-level `<w:p>`: at HEAD it is missing; with the patch it is present and its
   `w:before` is **< 673**, which is precisely why `:3160` returned.
3. Instrumentation: `System.err.println("FOOTBAND before=" + before + " floor=" + (int)(0.04*pageHeightTw));`
   next to the existing `p2w.tracefoot` block (`:3187`), run with `-Dp2w.tracefoot=1 -Dp2w.debugFlow=1`.
4. **No build needed:** re-count with `-Dp2w.nofootpart=1` (`:3090`). That skips `footPart`, so the +1
   must disappear on both engines. If the six deltas vanish, the carrier is `footPart`'s; if they
   persist, this finding is wrong and the flip is in the page loop.

## Not established

That on all six documents the clamped gap IS the foot paragraph's `w:before`. That depends on which
gap the clamp selected on each page, and no per-gap ledger for these six exists in the tree - only
counts and `docxml` hashes. Step 2 above settles it.
