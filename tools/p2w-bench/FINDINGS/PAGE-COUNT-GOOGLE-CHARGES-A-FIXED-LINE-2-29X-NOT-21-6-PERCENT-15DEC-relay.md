# PAGE-COUNT — Google charges a fixed line box at 2.29×, not at 21.6 %; the writer's spacer split is built on the wrong sign

**Run:** relay (`:10`), 15 Dec 2026, slot claimed 15:15 IST on `574f5e4b1eddaf85`.
**Stage:** A. Live numbers at claim: Google **9** refused of 243, LibreOffice **5** of 244.
**Row worked:** `page-count:330_cad_drawing_sheet` (Google renders 2, source 1; attempt 4 of 5 → 5 of 5).
**Outcome:** the arm is measured, general and directionally right; it **does not close the row** and it did **not land** (the gate refuses an engine change whose LO table is not re-measured, and `gate.py --budget 275` does not finish inside a 290 s call — measured this run).

---

## 1. What the document does, measured on both renderers

`330_cad_drawing_sheet` is a landscape A4 CAD sheet (16838 × 11906 tw, margins top 395 / 0 / 0 / 0). Its whole drawing is **115 anchored shapes** (`behindDoc=1`, `wrapNone`, `posOffset` from the page), all inside the page box (max bottom 7 439 350 EMU against a page height of 7 560 310). The flow is 11 blocks: 8 paragraphs and the two tables of the title block.

Google's own export (kept: `benchmarks/gverify/330_cad_drawing_sheet.refused.pdf` is not kept in the tree; re-measured this run through `gpage-local.py`) puts page 1's ink down to y=584 and carries **5 rows of the second table** onto page 2 — `REVISION / SCALE / DATE / DRAWN BY / CHECKED BY`, ink bottom 106.7 pt. LibreOffice draws the same table on one page.

| element | LibreOffice y | Google y | Δ |
|---|---:|---:|---:|
| `30000` (last flow line above the title block) | 255.6 | 266.4 | +10.8 |
| table 1 `Rev/Date` header | 409.9 | 490.6 | **+80.7** |
| table 2 `PROJECT` row | 456.7 | 543.9 | **+87.2** |

The gap that opens between the last flow line and table 1 is **154.3 pt in LibreOffice and 224.2 pt in Google**. That 69.9 pt is the whole refusal: the title block's 8 rows need ~102 pt and the page has ~97 left.

The block in that gap is the writer's **table spacer** (`DocxWriter.java` ~8373-8460): an empty paragraph carrying the gap split 70 % into `w:before` and 30 % into a tall `w:line`, here

```
<w:spacing … w:before="2015" w:after="0" w:line="865" w:lineRule="exact"/>
```

2015 tw = 100.75 pt, 865 tw = 43.25 pt, sum 144.0 pt.

---

## 2. The law: Google charges `w:before` 1:1 and a fixed line box 2.29×

Four arms on the real document, each a byte-edit of its `.docx`, each exported through Google with `gpage-local.py` (unique tag per arm) and rendered locally with `soffice`:

| arm | p6 written as | Google, `30000` → `Rev` | LO, `30000` → `Rev` |
|---|---|---:|---:|
| head | before 2015 + line 865 | 224.26 | 154.3 |
| p6 deleted | — | 24.52 | 10.3 |
| line 865 → 0 (before kept) | before 2015 + line 0 | 128.01 | 111.0 |
| before 2015 → 0 (line kept) | before 0 + line 865 | 123.51 | 55.8 |

From these, exactly:

* Google charges `w:before` **1:1** — removing 2015 tw moved Google by **100.75 pt**, the declared value to the hundredth.
* LibreOffice charges the whole block at its declaration — 144.0 pt asked, 144.0 pt laid.
* The 43.25 pt line box is charged **96.25 pt by Google (2.225×)** and 43.25 pt by LibreOffice.

A clean sweep (runless `sz=2` spacer paragraphs, `snapToGrid=0`, marker paragraph after each, same Drive round trip) makes it a law rather than one document:

| `w:line` asked | 12.0 | 24.0 | 36.0 | 48.0 | 60.0 pt |
|---|---:|---:|---:|---:|---:|
| **Google lays** | 29.7 | 54.9 | 82.4 | 109.9 | 137.3 pt |
| **LibreOffice lays** | 12.0 | 24.0 | 36.0 | 48.0 | 60.0 pt |

Linear at **2.2888 × the declaration** with a ~2.5 pt floor, over 12-60 pt. `lineRule="atLeast"` behaves identically to `exact` (same five numbers to the tenth, both renderers); `lineRule="auto"` (a multiple) is the one form both renderers agree on.

**This is the opposite of what the writer believes.** `DocxWriter.java:8425-8445` states, as the reason for the 70/30 split, "Google lays an exact line box at `2.5873 * max(L/240, 0.06)` pt … **21.6 % of what is asked**", and that belief is what justifies leaving 30 % of every table gap in `w:line`: "a gap written as `w:line` is a gap Google never draws". For `L = 865` that formula predicts 9.33 pt; Google lays 96.25 pt. The constant is wrong by **10.3×, and in sign** — the split does not make Google draw less of the gap, it makes Google draw **1.29× the line part more** than the page drew.

`GOOGLE_LINE_EM = 1.18` is not the same question: it predicts the overrun of a *flow* line (hairline in `w:line` + pitch in `w:before`), and the hairline is inside the floor where both renderers agree. The defect is specific to a **tall** `w:line`, i.e. the spacer.

---

## 3. The arm that follows from it, built and measured

`spendTw = wantTw` instead of `Math.round(0.70 * wantTw)` — the whole gap in `w:before`, one twip left in `w:line`, so `before + line` still equals the spacer to the twip. Built (`build-engine.sh`, 7 s), `330` converted with `ConvertOne`, measured through the same Drive round trip:

| | LO | Google |
|---|---:|---:|
| head | 154.3 pt, 1 page | 224.3 pt, **2 pages** |
| arm | **154.3 pt, 1 page** (identical: `30000` 255.6, `Rev` 409.9, `CHECKED` 558.7 vs 558.8) | **171.2 pt, 2 pages** |

Google's drawn gap falls by **53.1 pt** and LibreOffice's page is unchanged to 0.1 pt, as the arithmetic promises. The refusal survives by about **22 pt**: after the arm, `CHECKED BY` sits 23.6 pt onto page 2.

**The remaining 22 pt is a second divergence, measured but not yet armed:** the title block's 8 rows are 14.6 pt each in LibreOffice and **18.4 pt each in Google** — 30 pt over 8 rows, which is the same shape as the 14 Dec finding (`GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT…`) but with the opposite sign from what that finding concluded for cells: here the cell box is `w:before=43 + w:line=153` (7.65 pt asked) and Google lays 16.25 pt of it, i.e. **the same 2.1-2.3× law applied to a cell**. 330 needs the spacer arm (53 pt) **and** the cell arm (30 pt) to fit 46 pt of overflow.

---

## 4. Why it did not land

1. **The gate is right to refuse it.** `regress.py --check` on the rebuilt corpus (244 converted in 1.6 min on the new engine `7a5437217998f166`) answers `ENGINE CHANGED (docx): table measured on 574f5e4b1eddaf85, the tree is 7a5437217998f166 — An unmeasured change is not a pass.` The LO table (`RANKING.csv`) is on the old engine, and OWNERSHIP 4b is explicit: a change may not land on an unmeasured tree.
2. **The measurement does not fit a slot.** `benchmarks/gate.py --budget 275` was killed at 290 s with no output written (`RANKING.csv` and `STATE.json` unchanged — checked with `git status`). That is the same wall the briefs name; it is why the row has now spent all five attempts.
3. **It does not close the row anyway**, so landing it would trade an unmeasured corpus for no closed row. Reverted; the corpus cache was rebuilt back onto `574f5e4b1eddaf85` so the next run does not inherit `out/` from an engine the tree does not contain.

**What is measured and safe to land by whoever has the measurement budget:** the arm above, verified Google-neutral on the four documents with the largest spacer lines — `360_restaurant_menu` 38/42 → 38/42, `68_journal_wide_table_spanning` 40/42 → 40/42, `374_org_chart` 40/42 → 40/42, `403_crossword_puzzle` 40/42 → 40/42, **same failing check ids, same page count, on every one** — and Google-improving on 330 by 53.1 pt with LO byte-identical. 27 documents in the corpus carry a split spacer.

**What would overturn it:** a document where Google's drawn gap must be *larger* than the page drew it, i.e. where the 1.29× over-draw was compensating for an under-drawn gap somewhere else on the same page. None of the five measured documents shows that; a corpus-wide Google leg would settle it.

---

## 5. Instruments used, and one gap in them

* `gpage-local.py --keys` — the only tool that can put a locally built `.docx` in front of Google Docs (`upload` tool → s3key → upload/copy-to-Doc/export/delete), one unique tag per arm. 15 arms this run, every one measured, none re-used a name.
* `verify_google.py <src> <export> --json` — scores an export that `gpage-local.py` left on disk, which is what makes an A/B of *checks* possible without a second Drive round trip.
* `gverify.py --report` prints the **LibreOffice** refused list by name and never prints the **Google** one, though Google is primary and the count is in the same line. Four of this run's nine Google refusals (`041122-Account_Opening_Form`, `Prakashan_Print_Fidelity_Handbook`, `eq-matrix-05`, `script-devanagari-heavy-08`) appear in no `pending.py` row at all — they are at 5 of 5 attempts, so nothing can pick them up, and a run reading only `pending.py` cannot see that they are still refused. Recorded here rather than fixed: it is a report-tool change, and this run had no measurement budget left to verify one.
