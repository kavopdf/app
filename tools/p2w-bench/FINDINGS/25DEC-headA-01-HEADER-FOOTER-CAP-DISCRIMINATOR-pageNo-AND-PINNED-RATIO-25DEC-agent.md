# headB-01 — Is there a discriminator for the FOOTERGAP shave cap? (`balance-sheet-and-profit-loss` vs `360_restaurant_menu`)

**Repo read (read-only):** `kavopdf/app` @ `7e3de6c` (`git clone --depth 1`, no edits, nothing pushed).
**Row:** `defect-group-big:header-footer` (5 attempts recorded, all reverted).

## The question

A cap on the FOOTERGAP shave —

```
shaveCapTw = max(0, min(cellGrowTw, min(overrunTw,
                 footBottomTw - round(0.90*pageBudgetTw) - (pageNo>1 ? pageTopGapTw : 0))))
```

— clears `44_header_footer` on `balance-sheet-and-profit-loss` (45/47 → 46/47) but turns
`360_restaurant_menu` into a Google page-count refusal (1 → 2 pages). Is there an existing Ctx
field, per-page quantity, or emitted attribute in the FOOTERGAP block (or one cheaply derivable
from what the block already computes) that separates the two documents, so the cap fires on
balance-sheet and not on 360?

## What I read

| file | lines | what |
|:--|:--|:--|
| `tools/p2w-bench/FINDINGS/defect-group-big:header-footer-25DEC-ATTEMPT-4-THE-CAP-CLEARS-BALANCE-SHEET-AND-REFUSES-360-RESTAURANT-MENU-25DEC-fixer.md` | 19–46, 55–62 | the cap build, the 4-document debugFlow table, the Google verdicts, the "no separation" fractions |
| `.../defect-group-big:header-footer-25DEC-ATTEMPT-5-THE-PINNED-RESIDUE-GATE-REMOVES-THE-REFUSAL-AND-THE-GAIN-25DEC-fixer.md` | 9–18, 20–46, 48–54 | the `pinned` numbers for all five pages, the gate that was tried, where the gain lives |
| `.../defect-group-big:header-footer-25DEC-THE-OVERRUN-TERM-DOES-NOT-BIND-THE-BAND-FLOOR-DOES-25DEC-fixer.md` | 22–40, 80–90 | overrun/topGap numbers, Variant B (band-only cap), the `w:before-any` ratchet |
| `tools/p2w-bench/ATTEMPTS.json` | key `defect-group-big:header-footer` | attempts 2–5, outcomes, reasons |
| `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` | 2061–2400 (Ctx), 2610–2660, 2700–2930 (rewrite + FOOTERGAP block), 3885–3895 | the block and every field in scope at that point |
| `tools/p2w-bench/verify_google.py` | 4357–4420 | what `44_header_footer` actually measures |

## Evidence

### 1. The recorded debugFlow numbers (all twips; `footBottomPt` in points)

| document / page | grow (`cellGrowTw`) | cap | pinned (`cellGrowPinnedTw`) | pinned/grow | cap/grow | footBottomPt / 841.89 pt |
|:--|--:|--:|--:|--:|--:|--:|
| `326_itr_computation` p1 | 2848 | 288 | 2344 | 0.823 | 0.101 | 0.9170 |
| `360_restaurant_menu` p1 | 2336 | 568 | 2005 | **0.858** | 0.243 | 0.9336 |
| `381_incident_report_timeline` p1 | 2004 | 488 | 1388 | 0.693 | 0.244 | 0.9288 |
| `balance-sheet-and-profit-loss` p1 | 4000 | 1177 | 446 | **0.112** | 0.294 | 0.9698 |
| `balance-sheet-and-profit-loss` p2 | 3520 | 137 | 377 | **0.107** | 0.039 | not stated |

grow/cap/footBottomPt from attempt 4 (table at :25–33); grow/cap/pinned from attempt 5 (table at
:24–30); p1 topGapTw 1040, 360 topGapTw 1190, 326 350, 381 270 (attempt 3, :30–34; attempt 4, :25–33).
Ratios computed from those printed integers (not printed in the findings).

### 2. What the block already has in scope

* `ctx.cellGrowTw` — `DocxWriter.java:2151`; read into a local at `:2812`.
* `ctx.cellGrowPinnedTw` — `:2163` ("the part of `cellGrowTw` a row's own `w:trHeight` cannot
  absorb", i.e. the growth the renderer actually applies). It is **already compared to
  `cellGrowTw` as a ratio** at `:2835`:
  `if (autoTw <= pageBudgetTw && ctx.cellGrowPinnedTw * 4 >= cellGrowTw) { gaveTw = shaveBandGap(...); }`
  — the comment above it (`:2822–2834`) states the quarter as the corpus-measured line between
  invented growth (1.6 %) and real growth (38 %).
* `ctx.pageNo` — `:2386`, incremented once per page at `:2522`; the cap formula itself already
  branches on `pageNo>1`.
* `ctx.footBottomPt` — `:2107`; `ctx.budgetTw` — `:2175`; `ctx.flowTw` — `:2133`;
  `ctx.autoPage` — `:2173`.
* Per-page quantities set before the passes at `:3891–3893`: `ctx.pageInkBottomPt` (`:2182`),
  `ctx.pageRowCount` (`:2194`), `ctx.pageRuledRowCount` (`:2206`). **No recorded values for any of
  the four documents — not stated in FINDINGS.**
* Locals in the block: `cellGrowTw` (`:2812`), `autoTw` (`:2787`), `pageBudgetTw` (`:2631`),
  `gaveTw`, and after the shave `owedTw` (`:2882`) / `overTw` (`:2885`).

### 3. What does NOT separate (each fails on the recorded numbers)

* **footBottomPt as a fraction of the sheet** — attempt 4's own closing paragraph (:57–62) records
  97.0 % (balance) vs 93.4 % (360), 92.9 % (381), 91.7 % (326): no line.
* **cap/grow** — 360 0.243 vs 381 0.244 are indistinguishable, and balance p1 (0.294) sits *above*
  both while balance p2 (0.039) sits far below; same attempt-4 paragraph.
* **The pinned gate attempt 5 actually built** (`if (shaveCapTw < ctx.cellGrowPinnedTw) shaveCapTw = cellGrowTw;`
  — finding :18) separates 360 from balance **p1** but drops balance **p2** (cap 137 < pinned 377),
  which is the page the gain lives on (attempt 5 :38–42, :50–54). Measured: 14 documents moved,
  **0 gained, 0 lost, 0 refused**, balance-sheet back to 45/47.
* **overrunTw** — does not bind (attempt 3 :36–40: 1963 vs cap 288 on 326; 1486 vs 488 on 381).
* **topGapTw** — 360 1190 vs balance p1 1040: 150 twips apart, and it is only subtracted when
  `pageNo>1`, so it is inert on the page that refuses.
* **Which shave branch paid** — attempt 3's Variant B (:80–90) records that balance-sheet's shave is
  the `shaveLastGap` path (`FOOTERGAP grow=4000 gave=4000`, band branch did not fire) while 381's is
  the band branch. That is a *consequence* of the same quarter test, not an independent separator;
  no branch value is recorded for 360.

### 4. Two predicates that DO separate the pair

**(a) `ctx.pageNo > 1`** — an existing Ctx field (`:2386`), already inside the cap expression.

* `360_restaurant_menu` is a one-page document; its FOOTERGAP line is page 1 (attempt 4 :45–50:
  "a one-page document whose foot sits 785.98 pt down a 841.89 pt sheet"). Not fired → HEAD's full
  `grow=2336` shave stands → the refusal is gone.
* The gain is on `balance-sheet-and-profit-loss` **page 2** (attempt 5 :50–54: "The cap's gain is on
  balance-sheet page 2 (pinned 377, cap 137)"; attempt 2's ledger, ATTEMPTS.json: "page 2 788.4
  (0.936, in band, was 623.5)"). Fired → gain kept.
* It also leaves `326` and `381` uncapped, both **one-page** documents whose only cost was the
  `w:before-any` ratchet rise (attempt 2 ledger; attempt 3 :42–52) — the ratchet blocker falls out
  for free.
* `44_header_footer` (`verify_google.py:4357–4419`) judges a band line (frac < 0.10 or > 0.90) by
  whether it is still on **its own page**, so the page identity of the gain is exactly what this
  check reads.

**(b) `ctx.cellGrowPinnedTw * 4 < cellGrowTw`** — the negation of the block's own band-branch gate
at `:2835`, using two fields already read at `:2812`/`:2835` and the quarter constant the block
already documents at `:2822–2834`.

* fires on balance-sheet p1 (446×4 = 1784 < 4000) and p2 (377×4 = 1508 < 3520);
* does not fire on 360 (2005×4 = 8020 ≥ 2336), 326 (9376 ≥ 2848), 381 (5552 ≥ 2004).
* Semantics: cap only where the charge is *mostly invented* (pinned/grow ≤ 0.112 against 0.693 at
  the nearest other page) — where the renderer applies little, giving the gap back costs nothing;
  on 360, 86 % of the charge is real growth the renderer applies, so capping the shave is what
  pushes the foot to a second sheet.

## Verdict

**YES — predicate `ctx.pageNo > 1` on field `ctx.pageNo` (DocxWriter.java:2386), or equivalently
`ctx.cellGrowPinnedTw * 4 < cellGrowTw` on fields `ctx.cellGrowPinnedTw` (:2163) and
`ctx.cellGrowTw` (:2151).**

Both are available in the FOOTERGAP block today, need no new twip constant, and separate the pair on
the recorded numbers with a wide margin (pinned/grow 0.107–0.112 on balance-sheet against 0.858 on
360; pageNo 2 against 1). Neither has been measured in Google: attempt 5 gated on
`shaveCapTw < cellGrowPinnedTw` (a different predicate, measured dead), and no attempt has gated on
`pageNo` or on the quarter test. Two caveats:

* **A sentence in attempt 5's finding contradicts its own table.** :52–54 says "both pages are page
  1-or-2 of a 1-2 page document, so neither `pageNo` nor the pinned gate separates them" — but the
  table above it puts the cost on 360 page 1 and the gain on balance-sheet page 2, and the pinned
  values (2005 vs 377) differ by a factor of five. Both stated separators hold on the numbers.
* The predicate fires the cap only on balance-sheet page 2; whether the page-1 cap (1177 tw, gave
  1177) contributes anything to the 46/47 is not stated in FINDINGS — attempt 5's text attributes
  the whole gain to page 2, so `pageNo > 1` should retain it, but that is an inference from the
  finding, not a measurement.
