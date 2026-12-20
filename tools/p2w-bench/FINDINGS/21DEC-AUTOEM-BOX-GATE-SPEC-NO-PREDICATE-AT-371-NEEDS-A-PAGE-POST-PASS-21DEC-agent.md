# Patch spec: let `-Dp2w.autoEm=1.10` land without the 3 page-count refusals

Read-only analysis of `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` at
`kavopdf/app` (clone, depth 1). Nothing built, nothing converted, nothing modified.

## Verdict

**No predicate at `:371` can save a page.** The decision quantity is a sum over every line of the
page, and it does not exist until `:2736`. A per-paragraph test can only fire on the lines written
*after* the page's Google total crosses the paper, so it can stop a page getting worse but can never
claw back the height the earlier lines already gave away. The guard belongs at `:2736`, as a
per-page post-pass inside the existing rewrite block.

## What each site computes, and what state is in scope

| site | computes | state in scope |
|---|---|---|
| `:322-343` | `AUTO_LINE_EM` = static final, read once from `-Dp2w.autoEm`; `docSourcePages` set at `:1962` from the source's page count; `autoScopeOk()` = `docSourcePages == 1` under `-Dp2w.autoScope=single` | statics only |
| `:355-410` (`spacing`) | `boxTw = round(AUTO_LINE_EM * max(1,size) * 20)` (`:371`, **ungated**); optional `240` override (`:382`); `b = before + line - box` (`:383`); page-first correction (`:400`); floor `b<0 -> b=0, lineOut=pitch`; emits `w:line="240" w:lineRule="auto"` | **five scalars only** — `beforeTw, lineTw, size, auto, pageFirst`. No `Ctx`, no budget, no page. |
| `:2760-2810` | after the auto page is written: `autoTw = spacingTw(pg)` (`:2736`); `cellGrowTw` (charged growth), `cellGrowPinnedTw` (part a `trHeight` cannot absorb); `gaveTw` from `shaveBandGap`/`shaveLastGap`/`shaveFootRow`; `:2784`'s `autoTw <= pageBudgetTw` is the only "the page fits" test in the file, and it is **blind to the box**, because `spacingTw` reads `w:line="240"` as 12 pt whatever box was subtracted | full `Ctx`, `pageBudgetTw`, `writtenTw` (exact pass), `exactXmlBefore` |
| `:2855-2910` | `autoScopeTw = autoBoxDeficitTw(pg)` (mixed-size lines only) + unpaid growth; `pinnedOnlyRewrite` (`:2697`) = the flow alone fits; `:2897` reverts to `exactXmlBefore` when the rewrite paid nothing | same |
| budget vars | `pageBudgetTw = ctx.budgetTw` (`:2580`); `writtenTw = spacingTw` of the exact pass (`:2592`); `autoTw = spacingTw` of the rewritten page (`:2736`) | — |

## Step 4: computable at `:371`?

* **(a) `autoTw <= pageBudgetTw`** — **no.** `autoTw` is defined at `:2736`, after every paragraph of
  the page has been written. It is a page-level sum and needs a post-pass. (It is also, as written,
  blind to the box — see the predicate below.)
* **(b) `ctx.cellGrowPinnedTw * 4 >= ctx.cellGrowTw`** — **no.** Both accumulate during the page
  write and are complete only at the end; `spacing()` does not receive `Ctx`; and it answers a
  different question (is a table's charged growth real), not "does this page have room".
* **(c) `docSourcePages == 1`** — **yes**, computable at `:371` (static, no `Ctx`). Already measured
  to do nothing: same 185 change.
* **(d) available but unlisted:** `ctx.budgetTw`, `ctx.flowTw`, `ctx.pageInkBottomPt` and
  `ctx.measuring` are all in scope at the call sites (`:6344`, `:7303`) during the page write, so a
  monotone running test `ctx.flowTw + ctx.googleExtraTw + owedSoFar > ctx.budgetTw` *is* computable
  per paragraph. It is not sufficient — see the verdict.

## The predicate to build first

The growth the tighter box adds is **identical on both renderers**: the box is subtracted from
`before` and a fixed box put back (`240` tw in LO/Word, `r*size` in Google), so per line
`Δ = boxRef − box = (1.15 − AUTO_LINE_EM) * size * 20` twips — i.e. exactly `size` twips per
paragraph at 1.10. Total for the page = that sum over the page's auto paragraphs, skipping floored
ones (they emit their own pitch as `w:line`, not 240, and cost nothing).

**Site:** `:2736`–`:2762`, inside the rewrite block, immediately after `int autoTw = spacingTw(pg);`
and before the FOOTERGAP arm.

```java
// new helper, mirroring autoBoxDeficitTw (:843) but NOT restricted to mixed-size lines
private static int autoBoxGrowthTw(CharSequence xml) { /* Σ round((AUTO_BOX_REF_EM - AUTO_LINE_EM) * size * 20)
    over top-level paragraphs with lineRule="auto" and w:line="240" */ }

// :2737
int boxOwedTw = autoBoxGrowthTw(pg);
if (autoRewrote && boxOwedTw > 0 && autoTw + boxOwedTw > pageBudgetTw) {
    pg.setLength(0); pg.append(exactXmlBefore);
    ctx.autoPage = false; autoRewrote = false; autoScopeTw = 0; autoTw = writtenTw;
    // + zero cellGrowTw / gaveTw, the same five lines :2897 already uses
}
```

`AUTO_BOX_REF_EM` is `Float.parseFloat(System.getProperty("p2w.autoEm", "1.15"))` — the property's
own default, not a new constant.

**Why it is general, not a document rule:** it is `:2784`'s own discriminator made honest — "the
page's model fits the paper" — with the term the model cannot see added in, and it is the same
quantity on the LO leg and the Google leg. It is **inert at HEAD** (`AUTO_LINE_EM == 1.15` ⇒
`boxOwedTw == 0`), so it is byte-identical on all 244 at the current default and can only move the
documents the arm moves. Reverting to `exactXmlBefore` is provably no-worse-than-HEAD on every page
it fires on, which is what Stage A requires.

**Refined second form** (if the revert costs too many LO wins): instead of abandoning, re-write the
page once with the box raised by `(pageBudgetTw - autoTw) / nAutoParas`, capped at `240`. Same
predicate, spends exactly the slack the page has.

**Which of the 3 it plausibly saves**

* `Prakashan_Print_Fidelity_Handbook` 10→11 — 10 dense sheets, `med_dy -19`, and already the most
  boundary-sensitive document in the corpus (the page-first correction alone takes it 10→11 in LO).
  Flow-borne; saved if its breaking page's slack is under ~420 tw (≈21 pt over 40 lines).
* `bank-statement-horizontal-rules-only` 1→2 — one dense sheet, `med_dy 39.8`, `worst_dy 252.7`,
  ends near the paper's edge. Flow-borne; plausibly saved.
* `12_stamp_across_page_break` 2→3 — **probably not.** `med_dy 1.9`; the stamp is a positioned
  object and `spacingTw` deliberately excludes text boxes ("placed at a y, not flowed", `:750`), so
  its overflow is not in the sum this guard tests.

## The one measurement that would refute it

Print `AUTOEMFIT auto= owed= slack= budget=` for every rewritten page under `-Dp2w.debugFlow=1`,
then Google-render the 185. **Refuted if, on the breaking page of any of the 3, `owed <= slack`**
(the guard never fires) — the break is then not box growth, and the remaining case needs the
positioned-object extent the page sum does not carry.
