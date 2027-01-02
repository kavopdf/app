# attempt 139 — the rung asked of every table, and only where it lands the row nearer the page's pitch

**02 Jan 2027 · fixer slot 14:14 IST · REVERTED — one document worse in Google**

## What was known before this attempt

Sub-agent `LO18-01` (`FINDINGS/LO18-01-WHERE-THE-DECLARED-LAYOUT-DIVERGES-IN-LIBREOFFICE-02JAN-agent.md`)
measured the LibreOffice side of `18_displacement` (139 of 244 fail there; LibreOffice honours the
declaration, so an LO failure is the engine's declared layout, not a renderer disagreement):

    declared row pitch (pt) = w:trHeight[k]/20 + ( w:before[k+1] - w:before[k] )/20

On a source row pitch of 18.40 pt (368 twips) the engine declares **17.90 pt** — 0.50 pt short —
on electricity-bill table 1 (trHeight 350/370, before 62/70/78/66/74), marksheet-university-consolidated
table 1 and salary-slip-corporate table 1. LibreOffice lays the declaration, so the shortfall
accumulates 0.50 pt per row (electricity-bill dy -1.71 -> -3.71 over four rows, n_out 85 of 125).
Mutating only the `w:trHeight` values of salary-slip-corporate to the source pitches moved its
LibreOffice `18_displacement` from n_out 138 / worst 70.6 / med -4.0 to 44 / 5.2 / -1.3.

The engine's rung (`ROW_RUNG_UNDER_TW = 10`, DocxWriter.java:76) subtracts 10 twips from a
pitch-bound row's `w:trHeight` so that Google's 15-twip staircase (`laidTw`) lands the row on the
pitch. It was gated on `rungRepairs()` **only on a uniform grid** (`!rungGridRows || rungRepairs(...)`,
DocxWriter.java:11516); on a mixed-height table the rung was taken unconditionally, and
`rungRepairs()` — the only test that asks whether the rung lands the row on the page's own pitch —
was never consulted.

## The change (one predicate, two lines)

`rungRepairs()` now also requires that the runged declaration be the **nearer** of the two buckets
to the page's pitch (`|laidTw(rowH - 10) - pitch| < |laidTw(rowH) - pitch|`), and the call site asks
`rungRepairs()` of every table, not only a uniform grid.

## Measured

* engine built in 8 s; corpus converted 244/244 in 2.1 min; **30 of 244** `word/document.xml` moved
* release `p2w-att139-rungnear-02jan`, suffix `att139rn` / `att139rn2`, `gcheck.py` — all 30 scored
* LibreOffice (`gverify.py --lo-stale 40`, 38 re-measured): **81 -> 82 clean**, 2 documents improved,
  0 worse — insurance-policy-schedule 46/47 -> 47/47 (18_displacement cleared),
  gst-invoice-with-qr-code 43/47 -> 44/47 (23_line_pitch cleared)
* Google (`gcheck.py`, all 30 scored): **0 improved, 1 worse** — script-tamil-01 40/47 -> 39/47,
  gained `25_invisible_text`

## Why it is refused

`25_invisible_text` on script-tamil-01 is a regression: no document may get worse, in either
renderer. `regress.py --check` refuses an unmeasured or regressing engine and there is no override.
The engine is reverted, the corpus reconverted at HEAD (`2b499e4bd64c16df`), the store restored.

## What this run leaves

* the rung is the carrier of the LibreOffice row-pitch shortfall, measured on 30 documents: the
  change is LO-positive (81 -> 82, 2 up, 0 down) and Google-neutral on 29 of 30.
* the blocker is one document's `25_invisible_text`, which no predicate tried here separates.
* **not** re-opened: anything the earlier findings closed.
