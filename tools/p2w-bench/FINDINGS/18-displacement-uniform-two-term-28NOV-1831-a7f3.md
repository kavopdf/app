# 18_displacement, the uniform component: two terms, and the spacer fraction is not the sign carrier

**28 Nov 18:31, fixer subagent A (`18_displacement|A`). Read-only on the engine. Nothing under `app/` was changed.**

## The question

`18_displacement` fails with a roughly uniform displacement down the page, with opposite signs across
documents: `eway-bill` −2.7 pt, `bus-timetable-station-left-times-right` +4.2 pt,
`306_clinical_protocol_synopsis` needs ≈ +6.3 pt. What single quantity sets the sign *and* the size?

## The answer: there is no single quantity, and `SPACER_SPEND_FRAC` cannot be it

The uniform part is **two additive terms**, and the sign is carried by the second one, not by the spacer.

**Term A — spacer delivery deficit (the "table top edge" error).**
`DocxWriter.java:6088` `float extraAbs = t.rowTopPt - flowTopPt(ctx);` → `spacerTw` → `:6162` `wantTw`
→ `:6171` `int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);` (`SPACER_SPEND_FRAC` at `:58`),
emitted at `:6185-6195` as `w:before=spendTw`, `w:line=max(1, spacerTw-spendTw)`. The engine resyncs its
own `flowY` at `:6222-6226` as if the whole gap `G = spacerTw/20` pt had been laid. Google delivers
`spendTw/20` from `w:before` (1:1, already measured in the repo) **plus** an exact-line box of
`2.5873*max(L/240, 0.06)` pt for `w:line=L` — 0.421 pt at L=39 tw. So

    Term A = (before/20 + box(line)) − (before+line)/20      always negative, size set by how much
                                                             of the gap was left in w:line

**Term B — first-row baseline placement.**
`cellBaseY = yOf(t,r,c)` at `:6869`, `wantPt = cellBaseY - rowTopPagePt` at `:6887`, fill rule at
`:7010-7013`: `deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw; if (deficitTw*4 <= rowHeightTw)
cellBeforeTw = rowHeightTw - cellBoxTw;`. When the page's first baseline sits high in its row (short
content) that rule silently replaces the page's baseline with the row's foot. The `wantPt` it is
measured against is only as good as `rowTopPt`, and on the **unruled** path `rowTopPt` is **invented**:

    PdfToWord.java:9502   t.rowTopPt = rowEdge[0] - 0.8f * lastPitch;     // 0.8 × row PITCH, not the face's ascent
    PdfToWord.java:7961   t.rowTopPt = rowEdge[0];                        // ruled path: the real top rule

## The arithmetic on the two documents

| | `eway-bill` table 1 (11 rows, ruled) | `bus-timetable` (33 rows, unruled) |
|:--|--:|--:|
| spacer emitted `w:before`/`w:line` | 89 / 39 tw | 88 / 39 tw |
| engine's believed gap `G` | 6.40 pt | 6.35 pt |
| Google delivers `89/20 + 0.421` | 4.871 pt | 4.821 pt |
| **Term A** | **−1.53 pt** | **−1.53 pt** |
| `rowEdge[0]` vs `rowTopPt` | 169.00 vs 169.00 (real) | 106.52 vs 93.40 = 106.52 − 0.8·16.40 (invented) |
| row 0 want vs emitted | 9.92 vs 10.00 → **+0.08 pt** | 13.12 vs 16.40, fill rule fires → **+3.28 pt** |
| **predicted uniform** | **−1.45 pt** | **+1.75 pt** |
| measured `med_dy` | **−2.7 pt** | **+4.2 pt** |

`306_clinical_protocol_synopsis`: table 1 spacer 264/114 → G 18.90, delivered 14.43 → Term A −4.47;
table 2 110/48 → −1.88; Term B +0.10 → predicted −1.78 against a measured −0.4. Sign right, magnitude
wrong; it is the weakest of the three and the third term below is why.

**The decisive point:** both target documents carry a nearly identical spacer (89/39 and 88/39) at the
same 70 % spend, yet their displacements have opposite sign. A single multiplicative constant on the
same input cannot flip a sign. The sign is Term B, i.e. the invented top edge at `PdfToWord:9502` plus
the full-row fill rule at `DocxWriter:7013`.

## What would prove this wrong

1. Rewrite only the spacer split on the shipped `bus-timetable` `.docx`, keeping `before+line` constant
   (127/1 → 88/39 → 40/87). If `med_dy` tracks `before/20 + box(line)` Term A is right; if it stays
   flat at +4.2 it is not.
2. Hand-edit that file's first-row `w:before` from 317 to 262 tw (13.12 pt). Prediction: +4.2 → ≈ +0.9.
   If it does not move, Term B is wrong.
3. Give the unruled path a measured top edge (`firstBaseline − ascent`) on `bus-timetable`:
   prediction +4.2 → ≈ +1.7 with nothing else changed.
4. Any document where two tables with *different* spacers show the *same* `med_dy` refutes Term A.

## Ruled out, with the line that rules it out

- **`SPACER_SPEND_FRAC` as the constant** — `:6171` multiplies `wantTw` by 0.70 in one direction for
  every table; the two documents have identical spacers and opposite `med_dy`. Ruled out by their XML.
- **The table's top edge alone** — `:6088`/`:6171` give −1.53 pt on *both*; the remaining 3–4 pt is at
  `:7010-7013`, inside the rows.
- **`ROW_RUNG_UNDER_TW`** (`:54`, applied `:6601`) — the declared pitch already equals the page's on
  both (eway 17.50 vs 18.00 is the per-row ramp; bus 16.40 = 16.40), so it contributes nothing uniform.
  Consistent with the 17:41 run's Google refutation.
- **Row pitch / `w:trHeight`** — eway's 350 tw against an 18.00 pt pitch is a 0.5 pt/row ramp, the
  already-documented shape B, not the uniform term.

## What a correct fix computes

Not a constant and not a fraction: **the delivered-gap identity, inverted.**
`w:before := spacerTw − box(w:line)` so that `before/20 + box(line) = G` exactly — the engine already
knows both `G` and `line` — instead of spending a fixed 70 % of the gap. And place row 0 from the
page's measured top edge: replace the `0.8f * lastPitch` guess at `PdfToWord:9502` with the face's
ascent (`LINE_BASE * size`) or the top rule, so the fill rule at `:7010-7013` stops firing on a row
whose baseline the page drew high. Both are per-document quantities; neither is a constant.

## Coverage and uncertainty — read this before trusting the table

- Read: `DocxWriter` `:54, :58, :4208-4226, :4390, :6088-6226, :6330-7060`; `PdfToWord` `:648, :7961,
  :9502`. Converted and probed all three documents plus 20 others.
- **An exact predictor was NOT achieved.** A 23-document sign test agreed on 16 of 23. The misses
  (`320_balance_sheet_statutory` +7.2 vs −2.7, `341_shipping_manifest` +2.4 vs −4.4,
  `362_price_list_dense` −1.3 vs +1.7) are documents where a third term — Google's whole-CSS-pixel row
  quantisation and the 10-twip rung — dominates. That term is not separated here.
- No Google render was taken by this agent (a subagent cannot take the `s3key` upload step). Every
  `med_dy` quoted is from `benchmarks/gverify/*.json` at engine `a05b20eb05fe0fc8`, not a fresh export.

## The next test, stated so it can fail

Change `PdfToWord.java:9502` from `rowEdge[0] - 0.8f * lastPitch` to the face ascent, convert
`bus-timetable-station-left-times-right`, and measure it in Google. Prediction: `med_dy` +4.2 → ≈ +1.7
and `18_displacement` still fails but by less; `eway-bill` (ruled path, `:7961`) must not move at all —
if it moves, the change is not confined to the unruled path and is wrong.
