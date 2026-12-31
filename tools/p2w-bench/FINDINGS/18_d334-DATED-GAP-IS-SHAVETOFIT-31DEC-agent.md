# 334_patent_document — why the "Dated this 18th day of March 2024" paragraph sits 25.93 pt high in Google

**One-line answer.** The gap is solved correctly (5644 tw = 282.2 pt); it is then **destroyed twice on
the way out**: page 1 is auto-rewritten to `w:line="240" w:lineRule="auto"`, the writer's own ledger
then reads the page 1621 tw (81 pt) taller than Google lays it, the squeeze ladder
(`DocxWriter.java:3913`) re-lays the sheet at `f ≈ 0.974` and the `fitReserveTw = 400` shave
(`:4057–4064`) takes another 400 tw out of the page's **largest** `w:before` — which is this
paragraph's. Net 5644 → 5089 tw, `w:before = 4938`. It is not the gap cap, not an anchor, and not the
8.5 pt line's box (that is 10 tw of the 555).

**Measured vs read.** *Measured:* the built `.docx` at `tools/engine-verify/--help/334_patent_document.docx`
— its `word/document.xml` sha256 is `e606dc51…704c`, **byte-identical to the `docxml` in the stored
Google verdict** `benchmarks/gverify/334_patent_document.json` (engine `dc5072e4a11656a6`, 27 Dec 2026)
— parsed with Python; plus the repo's own instrumented finding
`tools/p2w-bench/FINDINGS/18_dB-07-THE-AUTO-PAGE-LINE-OVER-READ-334-30DEC-agent.md`. *Read:*
`DocxWriter.java` at HEAD (all line numbers are HEAD). **Not measured:** no JDK and no source PDF here,
so nothing below is a fresh conversion or a fresh Google render.

---

## 1. The exact path that computes `w:before = 4938`

All in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

**(a) The gap solve — `flowFromBox()`, pitch branch.**

```java
7808:  float pitch = !ctx.newPage && ctx.lastBaseline >= 0f ? b.y - ctx.lastBaseline : -1f;
7812:  float linePt = hairlinePt(b.size);            // min(HAIRLINE_EM(0.069) * size, 0.6485)
7899:  float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;
7908:  if (!ctx.inColumn && extra * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)) {
7909:      ctx.positioned = true;  anchorBox(sb, p, b, ctx);  return;
7911:  }
7913:  beforeTw = (int) Math.round(extra * TWIPS_PER_PT);
```

Arithmetic: `pitch = 781.89 − 499.17 = 282.72 pt`; previous line 8.5 pt → `lastLinePt = 0.5865`,
this line 7 pt → `linePt = 0.483`; `LINE_BASE = 0.8` (`:936`).

    extra = 282.72 − 0.2×0.5865 − 0.8×0.483 = 282.2163 pt  →  ×20 = 5644 tw

So the solve is **exactly right** — 5644 tw is 282.2 pt of the 282.72 pt the page drew. (The
30 Dec instrumented run prints the same number: "the gap 5644".)

**(b) The construct — `spacing()`, the non-widget `auto` branch.**

```java
 811:  long b = (long) beforeTw + lineTw - boxTw;
 838:  int lineOut = 240;
 890:  return "... w:before=\"" + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

`boxTw = round(AUTO_LINE_EM(1.15) × 7 × 20) = round(161.0) = 161` (`:322`, `:740`);
`lineTw = max(1, round(0.483×20)) = 10`.

    w:before = beforeTw + 10 − 161  =  beforeTw − 151

So **`w:before = 4938` ⟺ `beforeTw = 5089 tw`** — i.e. the emitted gap is 5089, not 5644. 555 tw
(27.75 pt) were removed after the solve. `auto` is true here because `ctx.autoPage` is
(`:8153–8155`, `autoFlowLines() || ctx.autoPage || arialAutoFace(...)`); all 28 paragraphs of the
built document carry `w:line="240" w:lineRule="auto"`, which is that branch and nothing else
(verified by parsing the file).

**(c) Where the 555 tw went — the page guard, not the solve.**

1. Page 1 is rewritten: `writtenTw + googleExtraTwSeen > pageBudgetTw` → `ctx.autoPage = true`
   (`:3363–3377`). Budget = `round(841.9×20) − 2 = 16836` tw (`pgSz h="16838"`, `PAGE_ROUNDING_TW`
   `:1134`, `:3141`).
2. `spacingTw()` reads `w:line="240"` as 240 tw per paragraph whatever the rule says, so the
   rewritten page reads **17268** tw against 16836 (the 30 Dec finding measures 1621 tw = 81.05 pt of
   pure over-read: 240 − round(1.15×size×20) per line — 8 pt→56, 7 pt→79, 6 pt→102).
3. The squeeze ladder (`:3913`) re-lays the page at `f = min(1, max(SQUEEZE_FLOOR, budget/bestWritten))`
   (`SQUEEZE_FLOOR = 0.85`, `:1104`) and sets `ctx.squeeze = f` (`:3926`), which is applied to the
   gap at `:7967` — `fitPage(ctx, twScale(beforeTw, ctx.squeeze), ...)`. 5644 → ≈5490 tw (≈155 tw).
4. The page still reads over `pageBudgetTw − fitReserveTw`, so `shaveToFit(pg, over)` runs
   (`:4057–4064`) with `fitReserveTw = 400` — set for exactly this case, an auto-rewritten page whose
   rewrite overruns (`:3995–3998`). `shaveToFit` (`:1552`) takes from the **largest top-level
   `w:before` on the page**, and this paragraph's is the largest by 4× (next is 1202). It pays the
   full 400 tw.

Reconstruction from the emitted bytes: Σ`w:before` = 9121, Σ`w:line` = 6720 → 15841; adding back the
595 tw top gap that `foldTopGapIntoMargin` (`:4465`) moved into `w:pgMar w:top="595"` gives
**16436 = 16836 − 400 exactly** — the shave paid to the twip. Simulating the ladder over the 28
reconstructed gaps converges at `f ≈ 0.974`, `written = 16836`, shave 400, and reproduces the
observed 4938 (±8 tw, the ±1-tw rounding of the back-out). Total loss **555 tw = 27.75 pt**.

**(d) Why Google shows 25.93 and not 27.75.** Google charges `w:before` 1:1 but lays its own box for
the substituted face: advance = `w:before + r_g×size`, `r_g = 1.215` em for DejaVuSans (`:528`).
246.9 + 1.215×7 = **255.4 pt** against the page's 282.72 → −27.3 pt relative to the line above. The
page's other runs sit at +1.2 pt median (the verdict's `med_dy`), so −27.3 + 1.4 = **−25.93** ✓.

---

## 2. Is there a construct that puts the baseline on 781.89 without moving other documents' bytes?

**Not capped, not anchored, not the box model — all three ruled out by the code:**

* `gapCapTw` = `GAP_CAP_TW = 2400` tw / 120 pt (`:1018`, `:1166`). 5644 tw **is** over the cap, so the
  anchor rule at `:7908` would have fired — except it is gated on `!inFootBand(ctx, b.y)`, and
  `inFootBand` is `y > 0.90 × 841.9 = 757.71 pt` (`:1187–1192`); b.y = 781.89. The exemption is
  deliberate (Google does not read text in an anchored box → the 04_chars_missing class). So the gap
  is spent as **space**, not as a position. `firstGapCapTw` only applies to the first line of a page
  (`ctx.newPage`) and never runs here.
* `ctx.positioned` stays false and `anchorBox` is not called: all 28 paragraphs are top-level flow
  paragraphs (0 `<w:txbxContent>`, 0 `<w:tbl>`); the 10 `wp:anchor` blocks are the figure's shapes
  (`wps:wsp`, no text inside them).
* The 8.5 pt line's box: `0.2×0.5865 + 0.8×0.483 = 0.504 pt = 10 tw` — 1.8 % of the 555 tw.

**The construct that does exist in the tree** is the box-exact line box. `spacing()`'s exact branch
(`:713–720`) writes `w:before = (before + line) − r_g·size`, `w:line = r_g·size`,
`w:lineRule="exact"`, with `boxExactExactEm()` returning **1.215 for DejaVuSans** (`:528`). Google then
advances `before + r_g·size` = the page's own pitch to the twip, and the ledger charges 172 tw
instead of 240 — so the 81 pt phantom that triggers the ladder **disappears** and the 5644-tw solve
survives intact.

**And it is admitted for this document on the current tree, but not on the measured one.** The scope
at `:2486–2510`: branch 1 requires no `wps:wsp` (334 has 20 → fails); branch 2 requires
`!anchoredText(documentXml)` — 334's ten anchors carry **zero** `w:t`/`a:t` (checked) — so
`boxExactDocOk = true; boxExactWideOnly = true`, and its paragraphs are 6–9 pt (under
`WIDE_MAX_PT = 18`, `:427`), `widgetAuto()` false (no form widgets). That scope was added by
attempts 71/81 on **30–31 Dec**; the measured bytes are engine `dc5072e4` of **27 Dec**, when the
scope was still "no anchored shape at all". So the 4938 you see is what the pre-30-Dec engine emits.

---

## 3. Proposal (falsifiable)

**P0 — verify first, zero code change.** Build the current tree, convert 334, and read the `w:spacing`
of the "Dated this…" paragraph. Prediction, from the code above:

| | measured bytes (27 Dec) | current tree (predicted) |
|---|---|---|
| `w:spacing` | `before="4938" line="240" lineRule="auto"` | `before≈5484 line≈172 lineRule="exact"` |
| Google advance for the run | 255.4 pt (page: 282.72) | 274.2 + 8.5 = **282.7 pt** |
| dy on this run | −25.93 pt | **≈ 0 pt** (page drift goes to ≈0: every line advances its own pitch) |
| `FIG. 1` (+2.63, tol 2.45) | out | in (≈ +1.4 pt after the −1.2 pt page shift) |
| page 1 | n_out 2, worst_over_tol 10.58 → **FAIL** | n_out 0 (≤1), worst_over_tol ≤1.1 → **PASS**, 42/42 |

Falsified by: a `lineRule="auto"` / `w:line="240"` paragraph still present, or any dy > 2.45 pt.

**P1 — if P0 shows the auto construct still present**, the one-line change is to admit this document
to the box-exact arm, i.e. relax `:2489` from `!documentXml.contains("wps:wsp")` to the widened
predicate that already exists below it (`!anchoredText(documentXml)`, no `w:tbl`) — no new constant.
Predicted dy: −25.93 → **≈ +1.8 pt** (the gap restored from 5089 to 5644 tw: +27.75 pt), n_out 2→1,
worst_over_tolerance 10.58 → **1.07**, 18_displacement PASS.

**Do not** take the ledger correction of attempt 74 (subtract the over-read from `spacingTw` at the
ten call sites) as the fix: it was measured at corpus scale on 30 Dec — 35 of 244 documents moved,
3 new page-count refusals (300_prescription_rx, 332_bom_on_drawing, 52_one_cm_margin_wide_body),
334 lost 59_shape_anchor, 382 lost 59_shape_anchor, 0 documents became clean — and reverted. The
reason is in the arithmetic above: un-squeezing this page moves every line down by
`(1−f)×Σpitch ≈ 0.026×499 = 13 pt` at the bottom, because the squeeze is currently what compensates
Google's 1.215 em box against the model's 1.15 em. The box-exact construct replaces that
compensation instead of removing it.

---

## Confidence, and what is open

* **High (measured):** the emitted bytes, the 5644-tw solve, the 5089-tw emitted gap, the 400-tw shave
  (the page reads 16436 = budget − 400 to the twip), `f ≈ 0.974`, the 1.215 em compensation, and
  −25.93 as their composite.
* **Medium (read, not run):** that the current tree's box-exact scope reaches 334 and emits the
  exact-branch spacing. Every predicate holds in the measured bytes, but I could not compile the
  engine or convert the PDF here.
* **Not determined:** whether the current tree's 334 has been re-measured in Google (the verdict is
  27 Dec / engine `dc5072e4`), and whether 59_shape_anchor survives the construct on this document
  (312_affidavit_stamp_paper lost 59 on the same arm).
* `f` is pinned only to ≈0.974 (±0.003), since the ladder's three attempts depend on pre-squeeze gaps
  recoverable from the emitted bytes only to ±1 tw each. The totals (16436, 400, 15841) are exact.
* **Needed next:** one build of the current tree plus one Google round trip on 334 (P0).
