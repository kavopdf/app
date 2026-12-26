# 26 DEC — agent: is an in-place flush the right next change for the text-box hoist?

Read-only clone of kavopdf/app @ HEAD `067c9ba` (engine `108b18688a15b3fc`) + `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` applied locally to read the patched code. Nothing built, nothing pushed. **HEAD** = committed file; **P** = HEAD + patch (+20/+23/+24; HEAD `emitBlock` 3963 = P 3986). The hoist exists only in the patch.

## Verdict — right place, wrong condition, and not sufficient on its own

The flush belongs inside the block loop, before `emitBlock`. The proposed one-liner is not the edit: it does not compile, it compares a baseline with a box top, and it has no flow-position test. Even fixed, it cannot do the job alone — on the pages that produce the 5 refusals the flow has already frozen, so the first flushed line is re-anchored into a `wps:txbx` by the gap-cap rule (HEAD:7255-7259) and the hoist is undone for the lines it exists to move.

## 1. The insertion point and the exact code

The block loop, HEAD:3939-3963 (unchanged in P at 3962-3986):

    3939        for (int bi = 0; bi < page.blocks.size(); bi++) {
    3940            Object block = page.blocks.get(bi);
    3941            ctx.nextIsPara = bi + 1 < page.blocks.size() ...
    ...  (Shape branch, 3945-3962, ends `continue; }`)
    3963            emitBlock(sb, block, ctx);

Insert immediately before line 3963 (after the `}` at 3962):

            if (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f
                    && hoistTopY(ctx) < blockTop(block)
                    && hoistTopY(ctx) >= flowTopPt(ctx)) {
                flushHoist(sb, ctx);
            }

and add the helper beside `flushHoist` (P:9011). It is needed because **`minY(ctx)` does not exist** — the only `minY` is a local in `hoistTxbx` (P:8999-9000: `float minY = Float.MAX_VALUE;`):

    /** Top of the highest held hoisted line's box, or MAX_VALUE when nothing is held. */
    private static float hoistTopY(Ctx ctx) {
        float t = Float.MAX_VALUE;
        for (int i = 0; i < ctx.hoistB.size(); i++) {
            float h = ctx.hoistY.get(i).floatValue()
                    - LINE_BASE * Math.max(4f, ctx.hoistB.get(i).size);
            if (h < t) t = h;
        }
        return t;
    }

Why the proposed line is wrong as written: (a) `minY(ctx)` — no such method, does not compile; (b) `while` should be `if` — `flushHoist0` empties both lists (P:9056-9057), so it iterates once; (c) `ctx.hoistY` holds **baselines** (P:9007) while `blockTop` returns a **box top** (`z.y - LINE_BASE * z.size`, P:4145) — a 0.8 em error, ~9 pt at 11 pt, above `ZERO_GAP_FLOOR_PT = 6.0` (P:602), i.e. big enough to fire the zero-gap anchor rule; (d) no flow-position test, so it can flush a line the flow has already passed; (e) `blockTop` answers `-1f` for non-Para/Table (P:4150), so the last Para and the Shape/Picture tail still fall to the end-of-pageBody flush (P:4013).

Where the buffer fills matters: text boxes are written by `anchorBox` (P:7247, :7281, :7376; field-by-field from `para()` at P:5787-5792) **inside** the block loop — `anchorBox -> anchor -> anchorAt -> anchorShape`, hook at P:8829. So `ctx.hoistB` is non-empty mid-loop and the condition can fire. The prior read's "the buffer only fills from Shape blocks at the end of `page.blocks`" is not the mechanism: Shape blocks carry no text.

## 2. Does the page-fit budget then see the hoisted lines?

Partly — and it already charges them; what changes is the gap. Trace:

- `fitPage` (HEAD:1853, unpatched) is called from `flowFromBox` at P:7329 with `twScale(beforeTw, ctx.squeeze), twScale(lineTw, ctx.squeeze)`. Today a hoisted line arrives with `beforeTw == 0` (abs fallback clamped to 0, `absTop < ctx.flowY`, P:7293-7297) and still does `ctx.flowTw += beforeTw + lineTw` (P:1895/1900). **The line was always charged; the gap is new.**
- `ctx.flowTw` grows by the real pitch gap; `spacingTw(pg)` (HEAD:775) grows by the same `w:before` in the written XML, so `writtenTw` (P:2667) grows.
- `ctx.googleExtraTw` is charged **only on the flow path**: P:7426 `if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size);`, after the anchor branches have `return`ed. A line the zero-gap rule anchors charges nothing (P:7376). Once it stays a flow line it charges `googleLineExcessTw(size)` (~246 tw at 11 pt, P:6769-6772) — the number the guard tests at P:2773/P:2806. So yes: the hoisted lines finally reach the budget that refuses pages, and they reach it as a new cost.
- `pageFits` (HEAD:6528) walks `page.blocks` only and never sees a hoisted line, so `ctx.spendGaps` (HEAD:2588) is unchanged — an inconsistency, since `spendGaps` selects `GAP_CAP_SPEND_TW = 20000` vs `GAP_CAP_TW = 2400` (P:529/551 via `gapCapTw` P:677-679): a hoisted line can face the 120 pt cap on a page `pageFits` calls fitting.

## 3. What else has to change (lastBaseline / flowY / resync)

`recordBaseline` (P:7394) and `resync` (P:7400) are inside `flowFromBox`, so a mid-page flush does advance `ctx.lastBaseline`, `ctx.flowY`, `ctx.flowBoxPt`. Nothing to add there.

The pitch base is the problem. On these pages `ctx.positioned` is already true (`ctx.positioned = true; anchorBox(sb, p, b, ctx); return;`, HEAD:7222-7224, :7255-7259) and `anchorBox` does not advance `flowY`. The flow is frozen at the first cap-anchored line, so the first flushed line measures `pitch = b.y - ctx.lastBaseline` of tens or hundreds of points and `extra * TWIPS_PER_PT > gapCapTw(ctx)` (P:7279) fires: anchored again, hoist undone. So a second edit is required — add `&& !ctx.inHoist` to both cap branches:

    P:7242  if (!ctx.inColumn && edgeGap * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)) {
    P:7279  if (!ctx.inColumn && extra * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)) {

`ctx.inHoist` is true for the whole flush (P:9014-9018, try/finally), so this suppresses re-anchoring for hoisted lines only. The trade is explicit: a hoisted line far below the flow then gets a huge `w:before` that `fitPage` gives back (step 1, P:1905-1908) and lands wherever the room is — or it is anchored and its characters stay missing.

## 4. Idempotency across the five passes

The reset is at the top of `pageBody`, P:3928-3930: `flushHoist(sb, ctx); ctx.hoistY.clear(); ctx.hoistB.clear();` — plus the clears at the end of `flushHoist0` (P:9056-9057) and `inHoist` in a try/finally (P:9012-9020). Callers are P:2644 (measuring), P:2789 (rewrite), P:3322 (three squeeze attempts); none of the caller-side reset blocks (P:2783-2800, P:3318-3334) touches the hoist buffers, so the pageBody-top clear is the only reset — and it runs on every pass. The decision is a pure function of the model (`hoistTxbx` reads only `inner`; the `sb` test is dead: `if (false && inFlowText(sb, text)) return true;`), so each pass re-derives the same boxes, and the flush points key on `blockTop` (model geometry, not `flowY`) so they are stable under `ctx.squeeze`.

**The in-place flush does not break the reset.** Two caveats: the flush at P:3928 runs *before* the clears, so a buffer left non-empty by an early-returning pass would be written at the top of the next pass's sheet (a duplicate) — today every exit flushes (P:3939 column path, P:4013 end) and the in-place flush only adds flush points; and `ctx.positioned` is reset per pass (P:2559, :2799, :3334) but **not** mid-page (see §5.4).

## 5. What could make it worse

1. **Zero-gap anchor rule, HEAD:7334-7366** (P:7358-7392). A flush that lands the line at or above the flow gives `beforeTw == 0` and `absTop < ctx.flowY`, then `if (err >= ZERO_GAP_FLOOR_PT && thisBoxBottom <= prevBoxTop) { ... anchorBox(sb, p, b, ctx); ... return; }` (HEAD:7350-7352) — a `wps:txbx` for a line the hoist just removed: `04_chars_missing` back, one more `w:drawing`.
2. **Batch overshoot.** `flushHoist0` writes the whole buffer in y order (P:9022-9057); the condition tests only the minimum y, and every held line within `HOIST_REORDER_PT = 24` (P:8943) is written too — any of them can sit below `blockTop(block)` → negative pitch → rule 1.
3. **Re-anchor path, HEAD:7221-7224 / :7255-7259** — the source of the +24 `w:drawing` on 041122 and Account_Opening_Form_Fillable_filled. An in-place flush *increases* its reach: today a hoisted line has `beforeTw == 0` and cannot hit the cap branch; with a real gap it can, and each hit is one more anchored box. Hence §3 is not optional.
4. **`ctx.positioned` poisoning.** The cap branch sets `ctx.positioned = true` (P:7246, :7280), after which `para()` writes every remaining line as its own box (`if (ctx.positioned && !anyRotated) { ... anchorBox ... }`, P:5787-5792, and P:5805). Today that happens only at the end of the page where no blocks are left; fired mid-page it converts the rest of the sheet into text boxes, each hoisted into `hoistB` and flushed at the end.
5. **`26_text_overlap`** (lost on 69_two_col_legal_numbered_clauses and gst-invoice-horizontal-rules-only in attempt 4). The only collision test is `thisBoxBottom <= prevBoxTop` inside the zero-gap branch (P:7372); a positive-pitch write has none. A hoisted line inserted between two blocks the page drew flush has nothing stopping it landing on the line above.
6. **Inert for the tail.** Lines hoisted from the page's last Para, and any line whose next block is a Shape or Picture (`blockTop` = -1), still go to the end flush and keep today's negative pitch. The five refusals are 2-page-for-1 documents; the overflowing lines are the bottom ones.

## What I would do next

Apply all three edits (§1 helper + guarded `if` before HEAD:3963, §3 `&& !ctx.inHoist` on the two cap branches) and measure the same 32 moved documents on Google with `-Dp2w.hoistDbg=1`, reading `ctx.zeroGapAnchored` and `ctx.cenAnchor` per page. Prediction to falsify: refusals fall only where the hoisted lines sit within `gapCapTw` (120 pt) of the last flowed baseline; on 330_cad_drawing_sheet and 331_pid_diagram (10 pt of room, labels spread) nothing changes.

Not verified: no build, no render, no measurement — all code reading.

## Open questions:

- Whether the real fix is instead to hoist into real `PdfToWord.Para` blocks inserted in y order into a per-page copy of `page.blocks` (which would also fix `pageFits`, HEAD:6528). Larger change; neither arm measured here.
- Whether the 5 refused documents' hoisted lines fall within `gapCapTw` of the flow after the frozen point — only a run with `-Dp2w.hoistDbg=1` plus a `ctx.positioned` print answers it.
