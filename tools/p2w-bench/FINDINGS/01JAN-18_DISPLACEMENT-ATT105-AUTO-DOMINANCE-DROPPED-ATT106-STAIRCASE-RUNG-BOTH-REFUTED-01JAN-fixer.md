# 18_displacement, attempts 105 and 106 (01 Jan 2027) — both measured on the full corpus and both reverted

**One line.** Two arms on `18_displacement`, both on the whole corpus, both in Google and
LibreOffice: 105 drops the auto-dominance clause from the attempt-104 face-box document scope
(29 moved, 0 gained, 2 checks lost); 106 is the STAIRCASE RUNG, the `w:trHeight` declaration
chosen so its laid bucket is nearest the pitch the page drew (34 moved, 0 gained, 2 checks gained,
2 lost). Google clean **46 of 244** before and after each. Both reverted, engine back to
`0bb317f05f7da4c8`.

---

## Attempt 105 — the auto-dominance clause dropped. REFUTED.

Attempt 104's face-box document scope is

    autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= WIDE_MAX_PT (18) && autoDominant(documentXml)

Sub-agent A's census over the 46 documents that fail ONLY `18_displacement` measured that **37 of
the 46 are excluded ONLY by `autoDominant`** (40 of the 46 are exact-dominant), and **16 of those
37 would have at least one paragraph moved** by the face box (72 `w:before` values: 69 direct
shifts of +5..+10 twips, 3 page re-lays). The clause was added by attempt 103 for one document,
`balance-sheet-and-profit-loss` (17 auto vs 191 exact), which attempt 102 lost a check on when the
box was applied with **no guards at all** — the 4-twip shift floor and the pitch-exact chain bit
are in place now and were not then.

Change: `autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= WIDE_MAX_PT;` (one clause).

Engine `210a430af52a5fed`, 244/244 converted, **29 of 244 `word/document.xml` moved**, all 29
measured in Google and LibreOffice (release `p2w-att105-nodom-1jan`, suffix `att105nodom`).

| | before | after |
|---|---:|---:|
| Google clean, every check | 46 | **46** |
| LibreOffice clean, every check | 80 | **80** |
| checks gained / lost | — | 0 / **2** |

Both losses are `44_header_footer`: `balance-sheet-and-profit-loss` 46/47 -> 45/47 and
`landscape-page-inside-portrait-document` 46/47 -> 45/47 — the two documents whose face box flips
a paragraph across a page boundary (the census measured `w:before` 4591 -> 1303 tw and -1116 tw).
`regress.py --check` REFUSED. Reverted.

**What it proves.** The auto-dominance clause is not the lever. The documents it excludes move only
+5..+10 twips a paragraph, and their `18_displacement` residual is far larger: sub-agent B
classified the 46 solo-18 documents from the store and found only **4** are a per-line pitch
drift; **21 are table-ROW displacement** (out-runs in groups sharing one dy to 0.01 pt, stepping a
constant 0.15–1.45 pt per row), 7 a constant block offset, 10 a block move of 100–566 pt, 2 box
placement, 2 other.

## Attempt 106 — the STAIRCASE RUNG. REFUTED.

`laidTw(d) = (round(d/15) + 1) * 15` is the repo's measured law for the height Google lays a
declared `w:trHeight` at, so only multiples of 15 twips are ever laid and a declaration is a member
of a bucket. `393_spectrum_peak_table` declares 280 tw (14.0 pt) and is therefore **laid 300 tw** —
one full 1.00 pt per row, which is exactly what the store measures (out-runs 11.14 / 12.14 / 13.14
/ 14.14 pt, five cells a row, the five cells of one peak row each level). The fixed
`ROW_RUNG_UNDER_TW = 10` rung cannot repair it: `rungRepairs(280, 280)` asks for
`laidTw(270) <= 280` and 285 is not, so the rung is withheld.

Change: `staircaseRungTw(rowHeightTw, pitchTw)` — take `k = ceil(pitch/15)`, the smallest laid
bucket at or above the pitch, reached by any `d` in `[15k-22, 15k-8]`, and take the largest such
`d` (so LibreOffice and Word, which honour the declaration, lay as close to the pitch as the band
allows). 280 -> 277: laid 300 -> 285, error 20 -> 5 tw a row. Fires only where the error STRICTLY
falls and the laid height is never taken below the pitch.

Engine `f03ba16d9ab7e55b`, 244/244 converted, **34 of 244 moved**, all 34 measured in Google and
LibreOffice (release `p2w-att106-stairrung-1jan`, suffix `att106stair`).

| | before | after |
|---|---:|---:|
| Google clean, every check | 46 | **46** |
| LibreOffice clean, every check | 80 | **78** |
| checks gained | — | 2 (`bank-statement-5-pages`, `table-across-page-break-repeated-header`, both `59_shape_anchor`) |
| checks lost | — | 2 (`eway-bill` `25_invisible_text`, `purchase-order` `59_shape_anchor`) |

Reverted.

**What it proves.** The laid staircase is real and the arithmetic reaches the right documents, but
a row declared into the bucket BELOW the pitch is a row whose text then sits inside its own rule —
`25_invisible_text` on `eway-bill`, `59_shape_anchor` on `purchase-order`. The staircase is not
takeable without a per-document guard, and no guard was measured that separates the two gains from
the two losses.

## What the two sub-agents found (read-only, 2 deployed)

* **A — auto-dominance census** over the 46 solo-18 documents, with the engine's own predicates on
  its own first-pass bytes: 5 in scope today, 4 out on the 18 pt cap, 37 excluded only by
  `autoDominant`; 16 of those 37 move at least one paragraph, 21 move nothing. Ranked by gain:
  `purchase-order` 11, `gst-invoice-3line-items` 10, `balance-sheet-and-profit-loss` 7.
  `balance-sheet-and-profit-loss` is 12.0 pt, 17 auto vs 191 exact, and would move 7 paragraphs
  (6 face-box shifts +44 twips, and one `w:before` 4591 -> 1303 — a page re-lay). That re-lay is
  exactly the `44_header_footer` loss attempt 105 then measured.
* **B — residual cause** of the 46, from `benchmarks/gverify/*.json`: **only 4 of the 46 are a
  per-line pitch drift**. 21 are table-ROW displacement, 7 a constant block offset, 10 a block
  move of 102–566 pt on an 841.9 pt page, 2 box/paragraph-step placement, 2 other. The decisive
  evidence for "row, not line": `393_spectrum_peak_table` out-runs at 11.14 ×5, 12.14 ×5, 13.14 ×5,
  14.14 ×5 — five runs of different words and sizes cannot share a 0.01 pt error under a line-box
  model. Also: `18_displacement` scores only `dy`, `med_dx` never leaves -0.7..+1.2 pt across the
  46, and 13 of the 46 pass 18 in LibreOffice.

## Numbers left

Google clean **46 of 244**, LibreOffice **80 of 244**, refused **0 / 0**, .txt **243 of 244**.
Engine `0bb317f05f7da4c8`. Attempts 105 and 106 recorded on `18_displacement` as **reverted**,
29 and 34 of 244 moved.
