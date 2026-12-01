# 18_displacement: the row pitch Google lays is a STEP FUNCTION on a 0.75 pt grid, and three of the four levers are inert

**01 Dec 2026, fixer slot 13:19 IST. Engine HEAD `2d7332b40254490c`. Eleven Google round-trips. No engine change.**
Measurement: upload -> Google Doc -> export PDF -> PyMuPDF baselines and `verify_google.py` / `dy.py`.

This file supersedes nothing. It adds the numbers the class has never had: **what pitch Google lays, per
row, and which `.docx` attribute moves it.** The answer to the second is: of the three attributes the
engine controls, only one does anything, and it does it in steps too coarse to hit the target.

## 1. The four documents, re-measured in Google on this engine (the before-state)

Four of the nine documents whose stored failure is `18_displacement` alone and whose stored row is already
on this engine. Each was converted from `out/`, exported through Drive and scored fresh this slot. All four
reproduced their stored verdict exactly, which is the control:

| document | score | `n_out / n` | budget `max(2,ceil(5%n))` | FIT dy (pt) | rms |
|:--|:--|--:|--:|:--|--:|
| 303_discharge_summary | 46/47 | 4 / 45 | 3 | -0.39 + 0.00328 y | 1.01 |
| 320_balance_sheet_statutory | 46/47 | 54 / 73 | 4 | +10.32 + 0.02899 y | 3.20 |
| 341_shipping_manifest | 46/47 | 194 / 304 | 16 | +4.38 + 0.03597 y | 2.00 |
| 403_crossword_puzzle | 41/42 | 14 / 27 | 2 | -8.44 - 0.02703 y | 2.93 |

Three of the four are a **slope**, not an offset: the error grows with y, which is the signature of a
per-row pitch error and not of a block being placed wrong. 303 is the exception and is nearly clean: its
four out-runs are one table row (`Medicine/Dose/Frequency/Duration`) at dy -2.97 pt against a 2.80 pt
tolerance - **out by 0.17 pt, one run over a budget of three.**

## 2. The pitch, source vs render

Distinct consecutive-baseline deltas in page order, most common value:

| document | source pitch | render pitch | error / row |
|:--|--:|--:|--:|
| 320_balance_sheet_statutory | 14.00 (15 rows) | **15.00** | +1.00 |
| 320_balance_sheet_statutory | 13.00 (4 rows) | **13.50** | +0.50 |
| 341_shipping_manifest | 13.00 (24 rows) | **13.50** | +0.50 |
| 403_crossword_puzzle | 22.00 (10 rows) | 22.01 | +0.01 |
| 403_crossword_puzzle | 11.00 (5 rows) | 11.25 | +0.25 |

24 rows x 0.50 pt is 12 pt of drift down a page, which is the `+4.38 + 0.036 y` fit on 341. The class is
not 100 documents with 100 bugs; on these it is **one arithmetic error repeated once per row.**

## 3. Which attribute moves the pitch: three probes, one live lever

Every probe below changes ONE attribute of `341_shipping_manifest`'s 25 identical rows (or of all four
documents, for the engine build) and is measured the same way.

### 3a. `w:hRule` - INERT here. `atLeast` and `exact` lay the identical row.

A patched engine (`DocxWriter.java:6688`, `atLeast` -> `exact`) was built, and 4 documents converted with
it. `diff -rq` on the unzipped packages: **`word/document.xml` only**, and inside it only the 21/25
`w:hRule` attributes. Exported through Google and measured:

| document | HEAD `atLeast` pitch | PATCHED `exact` pitch | verdict |
|:--|--:|--:|:--|
| 320_balance_sheet_statutory | 15.00 / 13.50 | 15.00 / 13.50 | identical |
| 341_shipping_manifest | 13.50 | 13.50 | identical |
| 403_crossword_puzzle | 22.01 / 11.25 | 22.01 / 11.25 | identical |

All three render PDFs are byte-different and line-for-line identical. **This contradicts
`18-DISPLACEMENT-TRHEIGHT-ATLEAST-IS-CONTENT-28NOV-fixer.md`, which measured 18.75 -> 19.14 on
`35_four_typefaces_one_page`.** Both measurements stand: that document's cells carry `before=368 line=12`
under a 12 pt face, these carry `before=165..187 line=9..10` under a 6-7.5 pt face. The construct is
document-dependent, exactly as that file warned - so `hRule` is not a corpus rule, and a patch in it buys
these three documents nothing.

### 3b. the cell's `w:before` - INERT on the row, 1:1 on everything else

300 cell paragraphs, `before="165"` replaced by `155` and `145` (nothing else changed):

| cell `before` | row pitch laid | last body gap |
|--:|--:|--:|
| 165 (shipped) | **13.50** | 23.96 |
| 155 | **13.50** | 23.46 |
| 145 | **13.50** | 22.96 |

The body gap moves **1:1** (-10 twips, -0.50 pt) - so the edit landed and Google honours `w:before` where
it is a paragraph gap. The table row does not move at all. The cell's spacing is not the row's height.

### 3c. `w:trHeight` - LIVE, and quantised to 0.75 pt

| `w:trHeight` | asked | laid pitch | error |
|:--|--:|--:|--:|
| 260 `atLeast` (shipped) | 13.00 | **13.50** | +0.50 |
| 260 `exact` | 13.00 | **13.50** | +0.50 |
| 250 `exact` | 12.50 | **13.50** | +1.00 |
| 240 `exact` | 12.00 | **12.75** | +0.75 |

260 and 250 land on the same row; 240 lands 0.75 pt lower. **The map is a step function with a step of at
least 0.75 pt, and 0.75 pt is exactly 1 px at 96 dpi** - the same 0.75 pt grid the 28 Nov run found on
`35_four` (19.00 is not a multiple of 0.75; 18.75 and 19.24 are). The two findings are one law.

**The targets are off the grid.** 341 needs 13.00 (=17.33 px) and 320 needs 14.00 (=18.67 px). Neither is
a whole number of pixels, so no value of `w:trHeight` expresses it, and the nearest reachable rows are
0.50 and 1.00 pt out. That is why the class has survived 57 attempts: the engine asks for the right number
and the renderer rounds it up, every row, forever.

## 4. The lever this opens, and the falsifier that settles it

The error is **one-signed and accumulating**. It does not have to be. If the engine cannot ask for 13.00
pt, it can ask for 12.75 on two rows and 13.50 on the third: the running mean is exactly 13.00, the error
sawtooths inside 0.75 pt instead of ramping to 12 pt, and `18_displacement` judges the count of runs out
per page, not the sign of the drift. For 320 (14.00 = 18.67 px) the pattern is two rows at 14.25 and one
at 13.50.

    for each row i:  ask = quantise(pitch * i) - quantise(pitch * (i-1))

i.e. track the ideal cumulative row bottom and give each row the difference, rather than asking every row
for the pitch. This is one rule, computed from the page's own pitch, true of every document - not a
per-document sweep, which the class has already ruled out.

**Falsifier, ~8 minutes, and it must be run before any build:** hand-edit `341_shipping_manifest`'s 25
`w:trHeight` values to the dither pattern `240, 240, 260` repeating, export it to Google, and read the row
baselines. If the dy span collapses from 26.5 pt to under 1 pt, the dither is real and worth an engine
build. If Google normalises the rows back onto one height, the pattern is being read as a minimum and the
axis is closed for good.


## 4b. The dither was built and measured. It kills the slope and leaves a constant offset.

Two more builds of `341_shipping_manifest`, both changing only the 25 `w:trHeight` values:

| build | asks | laid pitch | `n_out/304` | FIT dy | span | score |
|:--|:--|:--|--:|:--|--:|:--|
| HEAD | 260 `atLeast` x25 | 13.50 x24 | 194 | +4.38 + 0.03597 y | 26.50 | 46/47 |
| D1 naive repeat | 240,240,260 | 12.75 x16, 13.50 x8 | 302 | -5.23 - 0.00042 y | 3.74 | 41/42 |
| D2 cumulative | 240,260,240,240,260... | as D1 | 302 | -4.98 - 0.00029 y | 3.74 | 41/42 |

**The slope is gone.** 0.03597 -> 0.00042 on D1 and -0.00029 on D2, with rms residual 2.00 -> 0.30 pt
and the dy span 26.50 -> 3.74 pt. Rows alternate between the two grid values exactly as asked, and the
running mean is the page's own 13.00 pt. This is the first build in the class's history that stops the
drift instead of trading one sign of it for the other.

**What it does NOT fix is a constant offset, and that offset was already there.** `dy.py` reports
`top-of-page dy -3.28` for HEAD **and** for both dithered builds - the same number - so the table sits
~3-5 pt high independently of its row heights. D1 and D2 differ only in phase (which row gets the short
height first) and their constants differ by 0.25 pt, confirming the offset is not a dither artefact.
That is why the score got WORSE, 46/47 -> 41/42: a flat -5 pt against a 2.1-2.5 pt tolerance puts every
run out, while HEAD's error was still small at the top of the table.

So the class decomposes into **two independent defects on this document**:

1. a constant offset of about -4 pt, present in HEAD, untouched by anything in the row-height axis;
2. a per-row pitch error that accumulates to +12 pt down the page, killed by the dither.

Fix (1) and the document is clean: probe 3b proved a cell's `w:before` moves 1:1, so ~4 pt of `before`
above the table is expressible. Fix (2) alone moves the document from 46/47 to 41/42 - a regression -
which is why the two must land together, and why "the dither works" is not by itself a reason to ship it.

## 5. What was NOT claimed

No document moved this slot. The dither (4b) is a lead with a measured
mechanism and a measured blocker, not a kept change: it removes the drift and exposes a constant offset
that must be corrected in the same patch or the document gets worse. The four before-measurements reproduce the store exactly, so nothing was
recorded to it. The engine patch in 3a was reverted (`app/` is clean) and is preserved as the recipe
above, not as a patch file, because it was refuted.
