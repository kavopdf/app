# `defect-group-big:chars-missing`, attempt 6 arm — is there ONE additional guard that makes the in-place `wps:txbx` hoist landable in Google?

Read-only code read of `kavopdf/app` cloned at `38c46f9` (the findings in the tree were written against
engine `108b18688a15b3fc`, so the HEAD line numbers below are this clone's and may sit a few lines off
the ones the 26 Dec findings quote — I re-verified every number I use against the file, not against
the prose).

## Answer

**No. There is no single guard that makes attempt 6's arm landable.** There is a guard that clears the
one Google refusal (the page-slack gate below), and it is a clean, minimal, well-located change — but
it is a **provable no-op on all seven of the documents that lose a check**, so the arm would still be
refused by `regress.py --check` on the first of them. And the only guard that reaches the losers'
mechanism has already been measured in this row (attempt 5, variant C) and it **trades one refusal for
another** (`330_cad_drawing_sheet` refused, 2 pages for 1).

The two blockers are not one blocker with two symptoms:

| | refusal | 7 losses |
|---|---|---|
| documents | `Prakashan_Print_Fidelity_Handbook` (11 pages for 10) | 400, 65, 66, 69, eq-matrix-05, gst-invoice, magazine |
| quantity | `ctx.flowTw − ctx.budgetTw` on the page | rendered geometry of individual lines |
| measured page residual | **+975 tw** on page 10 (worst other doc: **+6 tw**, already +1 at HEAD) | every loser ends **at or under** its sheet: **−327 … −6932 tw** |
| checks lost | `01_page_count` (refused) | `26_text_overlap` (5 docs), `23_line_pitch` (65, 66), `47_margins` (400, magazine) |

A predicate over `ctx.flowTw` / `ctx.budgetTw` cannot change a byte of any of the seven losers: their
worst page is 16.4 pt (65) to 346 pt (eq-matrix-05) **under** budget, so the gate never shuts on them
(see the caveat on transient overrun below). Therefore a page-slack gate leaves 7 losses, and 7 losses
is not landable. Conversely no placement guard can clear the refusal, because the refusal page has no
placement defect: page 10's 9 in-place flushes are lines the flush condition already places at or
below the flow (`hoistTopY(ctx) >= flowTopPt(ctx)`), and the residual is what is left after `fitPage`
(`DocxWriter.java:1853`) has given up every gap on the page (step 3, `BREAK_WHEN_UNFITTABLE = false`
at `:633`, so the page overruns by design).

---

## 1. What is at HEAD and what the arm adds (line map)

The hoist is **not in HEAD** — it is `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` plus attempts 4/5/6.
Nothing in `DocxWriter.java` at HEAD matches `hoist`/`inHoist`. The sites the arm touches, at this
clone's HEAD:

| what | HEAD location |
|---|---|
| `Ctx` fields the arm adds (`hoistY`, `hoistB`, `inHoist`) | next to `ticks` at `:2075` (`Ctx` starts `:2061`; `flowTw` `:2134`, `googleExtraTw` `:2140`, `budgetTw` `:2178`) |
| hoist hook: a box is consumed instead of written as `wps:txbx` | inside `anchorAt(...)`, before `int id = ctx.shapeSeq++;` at **`:8819`** (the `wps:txbx` itself is written at `:8882`) |
| page-end flush of the held lines | just before `flushShapes(sb, ctx);` at **`:4005`** (`pageBody` `:3894`), and in the column path at **`:3931`** |
| **in-place flush site (the guard's home)** | in the block loop of `pageBody`, **`for (int bi …)` at `:3954`**, immediately before **`emitBlock(sb, block, ctx);` at `:3978`** (the `Shape` branch above it ends at `:3977`) |
| the four gap-cap anchor branches the arm disables with `&& !ctx.inHoist` | `flowRow` `:6224` and `:6248`; `flowFromBox` `:7238` and `:7272` |
| `fitPage` (clamp that shaves the gap first) | `:1853`, called from `flowRow` `:6273` and `flowFromBox` `:7320` |
| `anchorBox` (the construct the hoist removes) | `:5433` |
| `pageFits` — **cannot see a hoisted line**: it walks `page.blocks` | `:6543` |
| helpers a gate would reuse | `blockTop` `:4132`, `flowTopPt` `:7056`, `hairlinePt` `:6765`, `googleLineExcessTw` `:6760`, `gapCapTw` `:677` (`GAP_CAP_TW = 2400` tw = 120 pt at `:529`) |

The arm's in-place condition (attempt 5) is, in HEAD coordinates, at `:3975–3978`:

```java
if (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f
        && hoistTopY(ctx) < blockTop(block)
        && hoistTopY(ctx) >= flowTopPt(ctx)) {
    flushHoist(sb, ctx);
}
```

## 2. The guard that DOES clear the refusal — exact site and exact predicate

Put it in **`flushHoist0`** (the arm's method, called from the flush at `:3975–3978` and the two
page-end sites `:3931`/`:4005`), as the first statement after the `ctx.inHoist` set-up, so all three
flush sites are covered by one predicate:

```java
/** Twips the held lines will charge THIS page if they are flushed now. */
private static int hoistNeedTw(Ctx ctx) {
    float top = flowTopPt(ctx);                 // DocxWriter.java:7056
    float lastTop = top;
    float lastLinePt = 0f;
    int need = 0;
    for (PdfToWord.Box b : ctx.hoistB) {
        float linePt = hairlinePt(b.size);       // :6765 — the box flowFromBox really writes
        float bTop = b.y - LINE_BASE * linePt;   // the top of this line's box, as place() measures it
        if (bTop > lastTop) { lastTop = bTop; lastLinePt = linePt; }
        if (!ctx.autoPage) need += googleLineExcessTw(b.size);   // :6760, charged at :7417
    }
    need += (int) Math.max(0L, Math.round((lastTop - top) * TWIPS_PER_PT));
    need += (int) Math.max(1L, Math.round(lastLinePt * TWIPS_PER_PT));
    return need;
}
```

and in `flushHoist0`:

```java
if (ctx.budgetTw - ctx.flowTw < hoistNeedTw(ctx)) {   // the page-slack gate
    anchorHoist(sb, ctx);                             // write the held boxes as boxes, as HEAD did
    return;
}
```

with

```java
/** The refusal action: the construct HEAD wrote for these lines, wps:txbx via anchorBox. */
private static void anchorHoist(StringBuilder sb, Ctx ctx) {
    for (PdfToWord.Box b : ctx.hoistB) {
        PdfToWord.Para p = new PdfToWord.Para();      // align 0, as flushHoist0 builds it
        anchorBox(sb, p, b, ctx);                     // DocxWriter.java:5433
    }
    ctx.hoistB.clear();
    ctx.hoistY.clear();
}
```

Three things make this the right shape and not just a sketch:

* **The refusal action must be "anchor", not "postpone".** A gate that only *skips* the in-place
  flush leaves the buffer to the page-end flush at `:4005`, which is attempt 4's placement — the line is written below its own baseline, `pitch = b.y − ctx.lastBaseline` is negative, the
  `pitch > 0f` branch (`:7256`) is not taken, the absolute-gap fallback clamps to 0 and the whole
  Google height lands on a full page. That is what produced attempt 4's five refusals.
* **Anchoring from inside the flush is safe because `flushHoist` sets `ctx.inHoist`**, and the hoist
  hook at `:8819` is `… && !ctx.inHoist && hoistTxbx(…)`. A box written by `anchorBox` from inside
  the flush is not re-hoisted — the same flag the patch introduced to stop the recursion.
* **`anchorBox` writes no construct the document did not already have.** These lines are `wps:txbx`
  at HEAD, so `google_safe.py`'s ratchet ("refuses a document that GAINS a construct it did not
  have") sees nothing new; the arm simply declines to spend its own gain on that page.

Predicted effect, from the measured numbers, without any new Google render: Prakashan page 10 has
1258 tw of slack at HEAD and the hoist adds 2233 tw (the discriminator's page table), so
`budgetTw − flowTw < hoistNeedTw` is true on pages 10, 2 (+130) and 5 (+30), the gate shuts, those
lines stay boxes, the page returns to HEAD's 15578 tw flow and **10 pages** at HEAD's 29/47. Every
gainer's page finishes **at or under** its budget, so `flowTw + need ≤ budgetTw` at every flush on
those pages and the gate never shuts: the gains, `20_numbered_list`'s CLEAN 42/42, and the
28 → 29 clean count are all kept. **Refusals 0 → 0. Clean 29. And seven documents still lose a check.**

One honest caveat on "provable no-op": `flowTw` is not monotone down a page — the squeeze/shave
paths subtract from it (`:3072`, `:3124`, `:3267`). The per-document figure the discriminator reports
is the **max over pages** of `flowTw − budgetTw`, so it bounds the *final* flow; it does not prove no
intermediate flush on a loser's page ever projects over budget and is later shaved back. If it does,
the gate would anchor a few lines on a loser's page and could in principle change that document. That
is the one thing a run would have to print (`FLOW page=… overTw=…` plus a `GATE shut` line) rather
than assume.

## 3. Why no placement guard closes the gap either

The 7 losses are the second blocker the attempt-6 finding names, and the code shows the mechanism:
with `&& !ctx.inHoist` on the gap-cap branches (`:6224`, `:6248`, `:7238`, `:7272`) a hoisted line
whose gap exceeds `GAP_CAP_TW` (120 pt, `:529`) is **not** anchored and its **whole** gap is written
as `w:before` (`beforeTw = extra * TWIPS_PER_PT`, `:7275`). `fitPage` (`:1853`) then gives that gap
back first (step 1) and, past the squeeze floor, shortens the box (step 2) — so the line lands high,
on or into the line above (`26_text_overlap`), and a column of shaved lines moves the document's
median paired baseline delta past 1.0 pt (`23_line_pitch`).

Three reasons that this cannot be one guard either:

1. **The one predicate that targets it has been measured and fails.** Attempt 5's variant C — "leave
   a box a box when its top sits further below the flow than `gapCapTw`" — cleared Prakashan
   (10 pages, 29/47) and **refused `330_cad_drawing_sheet`, 2 pages for 1**, a document that gains
   in attempt 6 (43 → 45). `330`'s arm page has 232 tw (11.6 pt) of slack and its five hoisted boxes
   sit 160–199 pt below the flow, so any "afford the gap or anchor it" form of the same predicate
   shuts on `330` too. One refusal in, one refusal out.
2. **The loss set is three unrelated checks, not one defect.** `26_text_overlap` counts rendered
   run-on-run overlaps against a budget of `max(source, 2, runs//50)`; `23_line_pitch` is a
   **document-wide median** of paired baseline gaps that must stay within 1.0 pt; `47_margins` is a
   **horizontal** check (per-page worst median dx and unregistered-run count). No predicate over the
   hoisted line's *vertical* placement is a proxy for the third, and a local guard is a poor proxy for
   a median. `400` and `magazine` lose only `47_margins`; `66` loses only `23_line_pitch`; `65` loses
   both `23` and `26`. (`47_margins` is plausibly the hoisted run's `w:w` character scaling — the
   hoist writes `stretchTw(b)` (`:7748`) into `w:spacing`, which `google_safe.py` lists as a construct
   Google ignores entirely — but that mechanism is **not measured** in any finding; I state it as a
   candidate, not a result.)
3. **Nothing in the row's measured history separates the losers from the gainers before the render.**
   Attempts 2, 3, 5(B), 5(C) and 6 each tried a pre-render predicate (gap cap dose, band-row latch,
   dropping the cap guard, gap scope, hoist count, per-flush gap) and every one either moved no
   document or traded a refusal. The discriminators that *do* separate the 32 — `flowTw − budgetTw`,
   the per-flush gap — separate the **refusal** only; on the losers they are all negative or common
   to the gainers.

## 4. What a landable attempt 7 therefore needs

Two guards, not one, and they are independent:

* **the page-slack gate above** at `flushHoist0` (clears the refusal; leaves the 7 losses); and
* **a placement guard for the flushed line** at `flowFromBox`'s pitch branch (`:7272`) — or, better,
  the arm attempt 5's finding names and nobody has tried: hoist into real `PdfToWord.Para` blocks in
  a per-page copy of `page.blocks`, so `pageFits` (`:6543`) and the writer see the same page. That is
  the only remaining change that could fix both at once, and it is not a guard, it is a different arm.

If the row's 4 remaining attempts have to be spent, the slack gate alone is not one of them: it buys
a clean 29 and a 0-refusal arm that `regress.py --check` still refuses.

## Method and what was not verified

* Read: the six named findings, `ATTEMPTS.json` (all six history reasons for
  `defect-group-big:chars-missing`), `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`,
  `DocxWriter.java` at the sites above, `verify_google.py` for the definitions of `23_line_pitch`
  (`pitch_pairs` `:6630`, verdict `:6656–6671`), `26_text_overlap` (`:6821`), `47_margins`
  (`:4839`), `google_safe.py`'s ratchet.
* **Not done:** no build, no conversion, no Google measurement. There is no JDK on this sandbox
  (`java`/`javac` absent; a fetch from `api.adoptium.net` is allowed but the arm would have to be
  re-typed from prose — the attempt-6 `hoistRuns` edit exists in no patch file — and the findings
  already record that the cached `.docx` do not rebuild byte-identically), and there is no Drive
  access, so no verdict here is a new Google verdict. Every number quoted is from
  `26DEC-hoist-inplace-refusal-discriminator-agent.md` (the page-flow table) or
  `26DEC-CHARS-MISSING-ATTEMPT-6-…-fixer.md` (the per-document gains/losses), and every line number
  is from this clone's `DocxWriter.java` at `38c46f9`.
* Line numbers in the 26 Dec findings (e.g. `:3963`, `:3990`, `:7305`) are one to fifteen lines off
  this clone's; use the numbers in the table above.

## Open questions

* Whether `hoistNeedTw`'s projection ever shuts on a loser's page at an intermediate flush that a
  later shave (`:3072`, `:3124`, `:3267`) would have recovered — needs one instrumented run printing
  the gate decision per flush, not a code read.
* Which sheet Google adds for Prakashan (the discriminator's own open question: its model says page
  10, LibreOffice spills after its pages 1 and 3). The slack gate is written to hold all three pages,
  so the answer does not change the predicate — but it does change whether a gate on page 10 alone
  would have sufficed.
* The mechanism behind `47_margins` on `400` and `magazine` (`w:w` from `stretchTw`, `:7748`, is the
  candidate; unmeasured).
* The actual cause of variant C's `330` refusal (2 pages for 1) — anchoring five boxes adds five
  paragraphs on a page with 11.6 pt of slack is the hypothesis; attempt 5's finding records only the
  verdict, not the page.
