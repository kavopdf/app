# 11 Dec 2026 (fixer, 03:22-06:20 IST) — the page that ends in a table: the foot's gap is a `w:trHeight`, and Google charges it twice

**Stage A.** At the claim: `benchmarks/gverify` 22 `page_count_refused`, `benchmarks/gverify-lo` 8.
`gverify.py --report` read 22 refused, 13 clean of 244. Both counts above zero, so the only row kind
taken was `[page-count]`. Nothing else was worked.

## 1. What the last row of a refused page actually is

`07_stamp_over_table` renders 2 pages for a 1-page source. Page 2 carries 10 words, 1 drawing and 18
images — the two foot lines and the stamps anchored to them. Read off the emitted `.docx`, the last
table's third row is:

    <w:trPr><w:cantSplit/><w:trHeight w:val="6318" w:hRule="exact"/></w:trPr>
      p0  w:before="6078"  "Kaveri Textiles  •  Invoice KT/JW/2025/2211  •  GSTIN ..."
      p1  w:before="0"     ""                      (a 1-twip spacer)
      p2  w:before="6078"  "Page 1"

The source puts both foot boxes on ONE baseline at 798.8 pt and the last body line ("Partner") at
482.8. So the row is the gap: 6318 tw = 315.9 pt, and the 6078-tw `w:before` inside it is the same
gap written a second time, measured from the row's own top.

Three things follow, and only the first is the arm this run landed:

* `-Dp2w.debugRow` puts that row's top at 492.9 pt and its bottom at 808.8 — inside the sheet. Google
  puts the same row's top at **597 pt**, because every row above it is laid taller than the model
  charges, and 597 + 315.9 = **913 pt of an 842 pt sheet**. The row does not fit, `cantSplit` forbids
  splitting it, and the renderer answers with a second sheet.
* `cellGrowTw` on that page reads **1701 tw** and `-Dp2w.debugFlow` prints `FOOTERGAP grow=1701
  gave=14`: `shaveLastGap` found 14 tw of the 1701 because the last `w:before` on the page is a `0`
  inside that same row. The gap that can pay is not the last paragraph's — it is the row's.
* The two `6078`s are one baseline written twice (the page's left and right foot boxes). Nothing in
  the writer collapses them, so the second line is placed a whole gap below the first.

## 2. Landed: `shaveFootRow` — the row's height and the gap inside it both give the growth up

`DocxWriter.shaveFootRow(pg, wantTw)` runs inside the existing guard (`cellGrowTw >=
FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw`), after `shaveLastGap` and only for the
part it could not pay. It takes the last `w:trHeight … hRule="exact"`, requires that row to carry a
`w:before >= FOOTER_SHAVE_MIN_TW` (a foot gap, not a content row), and then subtracts `wantTw` from
**the row height and from that gap**, so the row's bottom moves up by the growth while the foot line
keeps its place at the row's own foot. A second line carrying the *same* gap is the same baseline
written twice and is collapsed to 0; two *different* gaps are left alone. It refuses a partial
payment, like `shaveLastBodyGap`.

Measured on `07_stamp_over_table`, one real Drive round trip per row, on the tree engine:

| variant | Google page count | checks |
|:--|:--|:--|
| as built (HEAD) | 2 | refused |
| foot `w:before` 6078 -> 4377, second -> 0, row left at 6318 | **2** | 31/42 |
| foot `w:before` -> 0, second -> 0, row left at 6318 | **2** | 31/42 |
| foot `w:before` -> 1200, row left at 6318 | **2** | 31/42 |
| **row 6318 -> 4617, foot `w:before` 6078 -> 4377, second -> 0** | **1** | **35/42** |
| row 6318 -> 4060, foot `w:before` -> 4036, second -> 0 | **1** | 35/42 |
| **the engine change, converted by `ConvertOne`** | **1** | **35/42** |

The three middle rows are the measurement that matters: moving the gap alone closes nothing while the
row keeps its 315.9 pt, because the *row* is what overruns the sheet. The foot line lands at 789.8 pt
against the source's 798.8 — 9 pt high, from `shaveLastGap` taking 14 tw first.

## 3. What it did not do

Only **3 of the 22** refused documents carry the construct at all (last exact row + a gap >= 1500 tw):
`07_stamp_over_table`, `363_warranty_card`, `newsletter-3col-header-footer`. Of the other two,
`363_warranty_card` was measured through Drive on the new engine and is **still 2 pages** (36/42, up
from refused) — its row is 8076 tw with a 7505-tw gap and the growth there is not the whole 104 pt.
`newsletter-3col-header-footer` was not measured in Google this run.

**Eight more refused documents were re-measured through Drive and are still 2 pages**: 300, 301, 320,
330, 341, 344, 360 and 52. Their records were written into the store and then **reverted**, because
`verify_google.py` scores them and reports `01_page_count` FAIL where the store's collector writes
`page_count_refused` — landing them would have moved the refused count without fixing a page, which is
silencing a detector. That measurement is evidence for the next run, not a store update.

## 4. Full corpus, both legs

    corpus-convert.py --force -j 6          244 converted in 1.4 min
    benchmarks/gate.py --budget 240 x3      243 of 243 measured, engine 689aeca8027c0078
    regress.py --stamp                      stamped docx, txt to engine 0dd4278545b68560
    regress.py --check                      PASS - nothing got worse in both formats

Four documents move the debt and all four are justified in `DEBT-JUSTIFIED.json` in this commit; three
of them are page-count class and score nothing today. `07_stamp_over_table` goes 2.70 -> 4.05 on the
LibreOffice leg, which is the price of the arm and is named there.

## 5. The txt gate fails, and it failed before this commit

`regress-txt-gate.sh`: `GATE: FAIL (244 documents compared against 244 in the baseline)`, 3 regressed —
`601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled`, `checkbox-acroform-08`, all on
t08/t02 **population** counts.

Proved not to be this change, not argued: `tools/p2w-bench/txt/ENGINE-STAMP.json` says the txt table was
measured on `d4a98ed8996f9fa1` while the tree is `689aeca8027c0078`. And the three documents were
converted twice — with this patch and with it stashed — and their `.txt` is **byte-identical** both
ways (`cmp` on all three). The txt baseline is one engine behind; re-scoring it is its own row.

## 6. What the next `[page-count]` run should take

The residual on `363_warranty_card` is the same shape and a bigger number: row 8076 tw, gap 7505 tw,
growth short of the drift. The question is no longer whether the row is the right place to pay — it is
whether `cellGrowTw` is the right *amount*, since the drift measured on `07_stamp_over_table` is 104 pt
(2080 tw) against a `cellGrowTw` of 1701 tw. A per-row measurement of the drift (the model's row top
against the row top Google lays) would pay it exactly instead of approximately.
