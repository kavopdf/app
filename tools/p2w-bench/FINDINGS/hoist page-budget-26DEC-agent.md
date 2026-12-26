# 26 DEC — agent read: does the page's fit budget see the lines the text-box hoist flushes?

Agent (Explore), 26 Dec 2026, read-only clone of kavopdf/app at HEAD. Nothing built, nothing edited.
Question: `defect-group-big:chars-missing` attempt 4 (26DEC-CHARS-MISSING-ATTEMPT-4-...md) hoisted
text-box lines into the flow and took Google page-count refusals 0 -> 5. Is the cause that the page's
fit budget never sees the hoisted lines?

## Verdict — the hypothesis as stated is wrong, the placement is the defect

The hoisted lines ARE charged: `flowFromBox` calls `fitPage` (`DocxWriter.java:7305`, `:7320`),
`ctx.flowTw`, `ctx.googleExtraTw` (`:7402`, `googleLineExcessTw` `:6745-6748`) and `spacingTw`
(`:775-810`) counts them at depth 0. `pageFits` (`:6528-6610`) is the one budget that walks only
`page.blocks` — it sets `ctx.spendGaps` (`:2588`), not whether the page fits.

What breaks: the hoisted lines are flushed at the END of `pageBody` (patched `:4013`, HEAD `:3990`,
just before `flushShapes`). `attachShapes` appends every Shape at the end of `page.blocks`
(`PdfToWord.java:7890`), so the hoist buffer only fills after every paragraph and table is written.
Then `pitch = b.y - ctx.lastBaseline` is negative (`:7155`), the `pitch > 0f` branch (`:7241`) is not
taken, and the absolute-gap fallback clamps to zero (`:7271-7276`) because `absTop < ctx.flowY`.
`beforeTw` stays 0 and `resync` (`:6855-6874`) advances by the hairline alone — so the line is
written immediately below the page's last block and its real Google height (~246 tw at 11 pt) lands
in `googleExtraTw`, which only switches the page into the auto construct (`:2753-2754`). The 15 %
squeeze (`:615`, `:3288-3344`) and `shaveToFit` (`:3432-3445`) cannot recover it;
`BREAK_WHEN_UNFITTABLE == false` (`:633`) emits the page over its paper and Google answers with a
second sheet.

Also: the only hoisted lines the budget genuinely never sees are the ones re-anchored at `:7224` /
`:7258` (`anchorBox`) — the +24 `w:drawing` the google-safe ratchet caught.

## The smaller change

Feeding the height into the budget: zero lines and no effect (it is already charged).
In-place flush: the right change, but not a moved call. Smallest form — keep the end flush, add
inside the block loop before `emitBlock` (HEAD `:3963`):

    while (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f && minY(ctx) < blockTop(block)) flushHoist(sb, ctx);

`blockTop(Object)` already exists (`:4117-4128`). Cleaner: hoist into real `PdfToWord.Para` blocks
inserted in y order, which also fixes `pageFits` (`:6528`) — but `TxtWriter` walks the same list
(`:785`, `:1300`, `:1407`, `:1983`) so the .txt leg would move too; a per-page copy avoids that.

## Risk

- google-safe: in-place flushing makes the zero-gap anchor rule (`:7334-7366`) MORE likely to fire.
- `26_text_overlap` is the check to watch (the arm lost it on 69_two_col_legal_numbered_clauses).
- `pageBody` runs up to five times per page (measuring `:2644`, rewrite `:2789`, three squeeze
  attempts `:3322`); anything mutating `page.blocks` must be idempotent.

## Not verified

Code reading only. The prediction (refusal iff the hoisted height exceeds the room below the page's
last block) was not measured.
