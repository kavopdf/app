# 22 Dec (relay) — the FOOTERGAP shave cannot be gated on the pinned charge: it clears two LO checks and moves the pixel score the gate reads

**Row:** `open:table-across-page-break-repeated-header` (pending row 1, 2 of 3 attempts spent).
**Outcome:** two attempts, both **reverted**. No engine change landed. The row is exhausted (3 of 3).

---

## 1. What was tried

One statement in the FOOTERGAP arm, `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:2784`,
inside the per-page fit block:

```diff
-                int cellGrowTw = ctx.cellGrowTw;
+                int cellGrowTw = ctx.cellGrowPinnedTw * 4 >= ctx.cellGrowTw ? ctx.cellGrowTw : 0;
```

The reasoning is sound and comes from the arm's own sibling test at the same line: `cellGrowTw` is
what the writer *charges* for a table's cell growth, `cellGrowPinnedTw` is the part a row's own
`w:trHeight` cannot absorb. On this document the charge is wholly invented — `-Dp2w.debugBudget`
prints `pinned=0 cellGrow=3171` and `-Dp2w.debugFlow` prints `FOOTERGAP grow=3171 gave=3171` — so the
arm pays a debt no renderer charges, out of the only gap the page has (the foot line), and the foot
lands 158 pt high. The quarter test is the constant the band-gap shave below already uses and it is
measured ("a quarter is the line between 1.6 and 38 percent").

## 2. What it measured — the check level says fix, the gate says regression

Measured on this pod, one build each side, the 13 documents whose `word/document.xml` moves:

| document | LO before | LO after (quarter form) |
|---|---|---|
| `table-across-page-break-repeated-header` | 45/47 — 18, 44 | **47/47** |
| `bank-statement-5-pages` | 45/47 — 18, 44 | **46/47** — 18 |
| the other 11 | — | identical, failing set unchanged |

Two better, none worse at the check level. **And the same 13 measured by `share5`, which is what
`regress.py` gates on, on the same build pair (`measure1.py`, HEAD bytes vs patched bytes):**

| document | share5 before | share5 after |
|---|---:|---:|
| `purchase-order` | 18.44 | **51.43** |
| `form16-part-b` | 3.74 | **33.85** |
| `boq-tender-bill-of-quantities` | 2.01 | **31.51** |
| `balance-sheet-and-profit-loss` | 2.79 | **22.60** |
| `mutual-fund-statement` | 19.50 | **24.23** |
| `electricity-bill` | 28.83 | **34.63** |
| `insurance-policy-schedule` | 3.65 | **9.71** |
| `two-tables-stacked-with-no-gap` | 2.80 | 0.77 (better) |
| the other 5 | — | unchanged |

Seven documents worse on the gate's own instrument. The change is reverted: no document gets worse,
on either renderer, and there is no exception for a change that also improves something else.

The instrument was controlled: the same HEAD bytes measured twice in two separate `measure1.py` runs
gave share5 identical to the digit on all 13 (`table-across` 2.01 both times, `purchase-order` 18.44
both times), and the docx each run scored was hash-checked against the bytes it claimed to score
(`before13/` = HEAD `word/document.xml`, `measure1/out/` = the patched build).

## 3. The narrower form, and it also regresses

`cellGrowTw = ctx.cellGrowPinnedTw == 0 ? 0 : ctx.cellGrowTw` — skip the shave only where *nothing*
is pinned. Twelve of the 13 documents are unchanged in the pixel score; `mutual-fund-statement`
alone gets worse, 19.50 → 24.23. Reverted.

So the arm is closed in both forms. The finding is the mechanism, not the document: **on a repeated-
header table that breaks across pages, the FOOTERGAP shave and the pixel score are coupled — the
shave is paying a real displacement somewhere on the page even when the twip it is charged is
invented, and removing it moves a third of the page's ink on six documents.** Any future arm on this
row has to pay the foot line back from something other than `cellGrowTw` (the page's own bottom slack,
or a source anchor), not by switching the shave off.

## 4. What this leaves open

`table-across-page-break-repeated-header` also fails `18_displacement` in **Google** on a *different*
mechanism: the stored Google row (44/47, engine `bd92cc904b0c`, 22 Dec 07:06) shows pages 2 and 3
shifted a uniform −39.06 pt at the **top** while page 1 is not — Google dropping the page-top
`w:before`. That is the construct recorded in
`FINDINGS/18_displacement-page-top-before-DROPPED-105000-f1x.md` and repaired by a per-page
`w:pgMar w:top` in `…-page-top-gap-sectmargin-PROVEN-075600-f1x.md` (37/42 → 40/42, cleared
27/44/59). The row needs that change, not this one.

## 5. State left behind

Tree at `bd92cc904b0c3beb` with no engine diff; corpus reconverted to it (244 of 244, 0.4 min);
`gverify.py --lo` re-measured on the reverted bytes for the two documents this run had measured on
the patched engine (`table-across` 45/47, `bank-statement` 45/47 — both restored to their true
values); `regress.py --check` exit 0, no document worse in either format.
