# The table patch is measured in Google and rejected at corpus scale

08 Dec 2026 · agent · the whole corpus converted and measured, then reverted

## What it bought in Google

`16_right_aligned_amounts_txtpos`, 1 page in the source, 2 in Google. Same Drive path each
time: docx → `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` as
`application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` as `application/pdf`.

| build | Google pages | page 1 last text y |
|---|---|---|
| HEAD | 2 | 563.46 |
| table-row charge patch | 2 | **526.81** |

**36.65 pt recovered.** The footer's `w:before` is 320.25 pt and the sheet then has 315.08 pt
free, so the page misses by **5.17 pt**. The patch is directionally right and the arithmetic
behind it was confirmed by a renderer: 13 rows × 8.21 pt = 106.7 pt predicted against
+106.72 pt of drift measured independently.

## What it cost in LibreOffice

The whole corpus was converted on the patched engine (`e0bb2626`) and measured — 234 of 243
documents scored before the nine large ones stalled:

| | |
|---|---|
| compared | 195 |
| better | 38 (median 2.33, max 17.90) |
| worse | **69** (median 6.59, mean 12.25, max 45.12) |
| unchanged | 88 |
| debt vs the 15 Nov baseline | **62 → 85** |
| LO page counts | 194 of 195 held |

## The verdict: revert

A change that makes 69 documents worse, adds 23 to the debt, and still does **not** close the
page it was aimed at is a straight loss. It was reverted and the corpus restored to
`b9590f65`.

The reason is the same one that killed the ledger shave and the pitch-in-line construct: the
patch rewrites the cell's line box and the row's slack, and LibreOffice is the only renderer
that reads those bytes as written. Google gains 36.65 pt; LibreOffice loses the cell
baselines it had placed correctly.

## What this tells us about the shape of the remaining work

Four separate attempts have now been measured at corpus scale and all four lost on
LibreOffice:

| change | Google effect | LO cost |
|---|---|---|
| `autoflow` construct | page count fixed | 183 of 233 worse, median −4.96 |
| pitch-in-line construct | page count fixed | 48 of 49 worse, median −25.18 |
| page-ledger shave | none proven | debt 63 → 136, 89 up / 3 down |
| table-row charge | +36.65 pt, page still 2 | debt 62 → 85, 69 worse |

Every one of them writes different bytes. That is the whole problem: **LibreOffice is
scoring the bytes, Google is scoring the layout it derives from them, and no set of bytes
satisfies both.**

The one lever that does not write bytes is the engine's own accounting — and the two attempts
at that (the ledger shave, the fit reserve) both moved page breaks in the model without
moving them in the renderer, which is why they damaged pixels and fixed nothing.

## What is left, stated plainly

1. **The 191 cannot all be fixed in Google.** The construct analysis proved there is no
   OOXML line advance that both renderers honour, and the line grid — the last candidate —
   was measured in Google and is ignored to the hundredth of a point. Where the source pitch
   is tighter than one Google line height, no .docx keeps the page count.
2. **The documents that can be fixed are the ones with slack.** `19_hanging_indent_txtpos`
   and `315_gazette_notification` came out right. The ones that fail are flush to the paper
   and drift 100–210 pt, and no gap-trimming recovers that.
3. **The honest product decision** is therefore not "make 191 pages match" but "make the
   converter never produce a page that is over the paper in Google's model" — which means
   accepting a page break where Google will put one, and the gate has to be able to score
   that on Google rather than on LibreOffice.
4. **The gate hole is the blocker, and it has a verified patch.** `regress.py` judges a
   commit against the table that commit becomes, so a landing table can move the debt floor.
   The `debt-ratchet.patch` in `FINDINGS/patches/` closes it — reproduced, refused in every
   direction, and 13 of 13 tests. It should land before any further engine attempt, because
   until it does every "PASS" is unverifiable.

## Method

Engine builds 35–68 s; corpus convert 2.9–3.7 min for 244; measurement ~25 min across calls.
`benchmarks/RANKING.csv` at HEAD was the "before" table; `RANKING-BASELINE.csv` is the frozen
15 Nov reference.
