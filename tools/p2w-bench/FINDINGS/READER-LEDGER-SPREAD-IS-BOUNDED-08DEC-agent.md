# The reader-ledger spread is bounded: 48.1 pt paid, Google gave back 12.3 pt

08 Dec 2026 · agent · real Drive round-trip, engine change not landed

## What was built

The idea from the corpus analysis: pay Google's surplus in the one attribute it ignores and
LibreOffice reads as pitch, instead of in `w:before` (which is what the reverted
`1893242da` did, and what cost 89 documents).

Implemented in `DocxWriter`:

- `Ctx.readerExtraTw` accumulates `max(0, 1.15*size*20 - lineTw)` for every line placed.
- `spreadIntoLine(pg, excess)` rewrites every `lineRule="exact"` spacing so that `d` twips
  move from `w:before` into `w:line`. The pitch LibreOffice lays is `before + line`, which is
  unchanged by construction; Google's charge was supposed to drop by exactly `d`.
- It runs before the shave, so the shave only ever sees what the spread could not pay.

Verified working on `16_right_aligned_amounts_txtpos`:

```
SPREAD excess=962 paid=962 writtenTw=16121
LibreOffice pages: 1   (unchanged)
```

962 twips = **48.1 pt** of Google charge paid, entirely in `w:line`, with LibreOffice's
pitch untouched. On paper that is the cleanest trade available.

## What Google actually did

| build | Google pages | page 1 last text y |
|---|---|---|
| HEAD | 2 | 563.46 |
| reader-ledger spread | 2 | **551.15** |

**Google gave back 12.3 pt for 48.1 pt paid — about 26 %.** The page is still two.

## Why the arithmetic was wrong

The model assumed Google charges `before + (its own line height)` and that `w:line` is
outside that expression, so moving twips from one to the other would be a straight
transfer. The measurement says otherwise: raising `w:line` reduces Google's charge only
until `w:line` reaches Google's own natural line height, and past that the extra is free to
Google — it simply lays its natural line and keeps charging `w:before` on top.

The headroom is therefore `natural - line`, not `before`, and on this document that headroom
is worth ~12.3 pt while the page needs 124 pt.

This is the same wall as everything else today, reached from a different direction: the
engine can move a number from one attribute to another, and Google's layout stops
responding once the attribute stops binding.

## Verdict

**Not landed.** It costs 168 documents' bytes, it does not close a single page that was
refused, and its own arithmetic is now known to over-predict by 4x. The engine is reverted
to the state that passed the gate this morning (`2f7bfc8e`, carrier fold only).

Recorded so that the next attempt does not rebuild it: the `w:line` route has ~12 pt of
headroom on a flush page, not the 48 pt the ledger thinks.

## The full table of attempts, for whoever picks this up

| change | LibreOffice | Google page count |
|---|---|---|
| `autoflow` construct | 183 of 233 worse | fixed on the sample |
| pitch-in-line construct | 48 of 49 worse | fixed on the sample |
| page-ledger shave (`1893242da`) | debt 63 → 136, reverted by the fixer | not proven |
| table-row charge | debt 62 → 85 | +36.65 pt, still 2 pages |
| line grid | none | **ignored by Google, identical output** |
| anchor carrier fold | **none (debt 63 → 63)** | still 2 pages |
| reader-ledger spread | not measured at corpus scale | +12.3 pt, still 2 pages |
| debt ratchet (gate, not engine) | none | — |

Two of these cost nothing and are committed: the carrier fold and the debt ratchet.
Nothing that costs LibreOffice has survived, and nothing that does not cost LibreOffice has
closed a page.
