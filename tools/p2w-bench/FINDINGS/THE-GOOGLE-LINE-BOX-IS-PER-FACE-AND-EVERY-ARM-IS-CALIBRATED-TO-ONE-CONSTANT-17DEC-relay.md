# THE GOOGLE LINE BOX IS A PROPERTY OF THE FACE. THE ENGINE CHARGES ONE CONSTANT FOR ALL OF THEM, AND EVERY ARM IS CALIBRATED TO THAT CONSTANT

**17 Dec 2026 · relay run (01:20 IST slot, claimed after a 57-minute dead beacon) · engine
`b7c0aa5cdc44e916` · STAGE A · one engine change BUILT AND MEASURED AND REVERTED on the gate's own
number · the measurement it produced is kept here**

## What was asked, and what the numbers were when the run started

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

    benchmarks/gverify-lo: 244 rows, 68 pass every check, 0 refused

STAGE A. Google refused 7, LibreOffice refused 0, so the only legal row is `[page-count]` and the
work is the seven documents: `041122-Account_Opening_Form` 9→12, `Account_Opening_Form_Fillable_filled`
9→12, `Prakashan_Print_Fidelity_Handbook` 10→12, `330_cad_drawing_sheet` 1→2, `eq-matrix-05` 1→2,
`itr-computation-with-slab-table` 1→2, `script-devanagari-heavy-08` 1→2.

## 1. The measurement: Google's line box, per face, taken through Drive

`GOOGLE_LINE_EM = 1.18` (DocxWriter.java:192) is ONE constant for every face in the corpus. It was
measured on a Latin face (`41_coloured_headings_white_bg`, a 13 pt run: glyph box 61.9..77.2 = 15.3 pt
= 1.18 em). It is used by `googleLineExcessTw(size)` to predict how much taller Google lays a page
than the writer charged for it, and that prediction is what decides whether a page is rewritten.

A probe document was built this run: eight faces, three one-line paragraphs each, `w:before="600"
w:line="13" w:lineRule="exact"`, 11 pt, uploaded to the staging folder, converted to a Google Doc,
exported to PDF, and the baseline-to-baseline advance measured with PyMuPDF. Box = advance − 30 pt.

| face as the engine writes it | Google's face in the export | advance | box at 11 pt | em | charged today |
|:--|:--|--:|--:|--:|--:|
| Times New Roman | TimesNewRomanPSMT | 42.65 | 12.65 | **1.150** | 1.18 |
| Liberation Serif | ArialMT (substituted) | 43.20 | 13.20 | **1.200** | 1.18 |
| Liberation Sans | ArialMT | 43.20 | 13.20 | **1.200** | 1.18 |
| DejaVuSans | Verdana | 43.37 | 13.37 | **1.215** | 1.18 |
| NotoSans | NotoSans-Regular | 44.98 | 14.98 | **1.362** | 1.18 |
| NotoSansDevanagari | NotoSansDevanagari-Regular | 44.34 | 14.34 | **1.304** | 1.18 |
| NotoSerifDevanagari | NotoSerifDevanagari-Regular | 47.10 | 17.10 | **1.555** | 1.18 |
| NotoSerifTamil | NotoSerifTamil-Regular | 47.17 | 17.17 | **1.561** | 1.18 |

Confirmed on a real corpus document, not only on the probe. `script-devanagari-heavy-08` is
NotoSerifDevanagari at 11 pt; two consecutive one-line paragraphs carry `w:before` 601 tw (30.05 pt)
and 358 tw, and Google's baselines are 47.16 pt apart, so the box Google laid is 17.11 pt = **1.556
em** — the probe's number, to three digits, on a document nobody built for the probe.

So the charge is under by 4.1 pt a line on this face, and by 2.0 pt a line on NotoSans. The seven
refused documents are exactly the ones where that error is largest.

## 2. Why the under-charge is the whole defect on `script-devanagari-heavy-08`

Measured this run, one Drive round trip per arm, `gpage-local.py`:

| arm | Google pages | last page ink bottom |
|:--|:--:|--:|
| head, `out/script-devanagari-heavy-08.docx` | **2** | 83.6 pt (the trailing practice sentence, alone) |
| head with 400 tw (20 pt) removed from `w:before` proportionally | **1** | 834.5 pt of 842 |

The document is 5.8 pt over its sheet: page 1's last baseline is at 805.94, and the next paragraph
needs `before` 17.90 + box 17.11 = 35.0 pt, so 847.9 against 842. With the under-charge the writer's
model reads the page 67 pt SHORT of the paper (written 12791 + extra 2717 = 15508 tw = 775 pt against
16836), so no arm fires and the page is emitted exactly as written.

## 3. The change that was built, and the number that refused it

The change: `googleLineExcessTw(size)` → `googleLineExcessTw(size, face)` with a measured
`googleFaceEm(face)` table holding only the faces measured ABOVE the default (NotoSans 1.362,
NotoSansDevanagari 1.304, NotoSerifDevanagari 1.555, NotoSerifTamil 1.561; everything else 1.18, so
the table can only ever charge MORE, and only where the charge was too small). The cell charges
(`cellGrowTw`, `cellGrowPinnedTw`) were left on the default on purpose: their arms were measured
against 1.18 and this change is scoped to the FLOW line.

Built, 244 documents converted (`corpus-convert.py --force`, 1.6 min), `word/document.xml` compared
against HEAD's bytes: **3 of 244 documents changed** — `76_devanagari_table`,
`77_arabic_rtl_document`, `script-mixed-indian-07`. No refusal cleared: `script-devanagari-heavy-08`
does not cross its own threshold (model 16411 of 16836 after the correction — 21 pt of slack, still
under the paper).

Then the three were measured on the LibreOffice leg, head and arm, same instrument, same pod
(`benchmarks/p2w.py:measure_doc`; the head column reproduces the committed `RANKING.csv` to the digit
— 12.25, 73.12, 6.39):

| document | share@5px head | share@5px arm | |
|:--|--:|--:|:--|
| `76_devanagari_table` | 12.25 | **12.97** | **WORSE +0.72** |
| `77_arabic_rtl_document` | 73.12 | 71.81 | better −1.31 |
| `script-mixed-indian-07` | 6.39 | 2.80 | better −3.59 |

`76_devanagari_table` is not one of the seven; Google renders it correctly today. The corrected
charge takes its page from 12447+~3000+1319 to 12447+3836+1319 = 17602 against a 16836 budget, the
pinned-growth arm fires, and it shaves 978 tw (49 pt) of ink on a page that was already right:

    BUDGET written=12447 flow=12567 extra=3836 pinned=1319 cellGrow=1729 budget=16836
    AUTOPAGE exact=12447 google=16283 extra=3836 budget=16836 auto=12265
    AUTOPAGE ABANDONED - the rewrite paid nothing
    FLOW page=1 flowTw=12567 budgetTw=16836 overTw=-4269 needTw=12567 writtenTw=11469

**Reverted. No document gets worse, and one did.** Tree restored to `b7c0aa5cdc44e916`, corpus
re-converted, 0 of 244 `word/document.xml` differ from HEAD's.

## 4. What this establishes, and what it does not

Established, by measurement:

1. **Google's line box is 1.15 em for Times, 1.20 for Arial (what Liberation Serif/Sans are
   substituted with), 1.215 for Verdana (DejaVuSans), 1.362 for NotoSans, 1.304 for
   NotoSansDevanagari, 1.555 for NotoSerifDevanagari, 1.561 for NotoSerifTamil.** The corpus's single
   1.18 is right for Times and wrong for everything else, worst on the two Indic serif faces.
2. **The under-charge, not the layout, is what makes `script-devanagari-heavy-08` a two-sheet
   document in Google**: 20 pt of gap clears it and the page then ends at 834.5 of 842.
3. **The arms are calibrated to 1.18, not to the truth.** Raising the charge alone does not clear a
   single refusal and damages a document that was fine, because four arms read the same number and
   three of them were tuned against the old value.

Not established: the CM faces (`CMR10`, `CMMI10`, `CMEX10`, `CMSY10`, `CMR8`, `CMSY8`, and the
unmapped `F34`/`F36`) that carry `eq-matrix-05`'s last equation were not measured, so that document's
151 pt model error is still unexplained rather than explained. No Google render was taken of the
three changed documents.

## 5. The next run's order of work, in the order the numbers put it

1. **Re-base the arms on the per-face charge, one arm at a time, each with its own Google render.**
   The pinned-growth arm (DocxWriter.java:2476) is the one that cost `76_devanagari_table`: its
   trigger `written + extra + cellUnpaid > budget` now fires 766 tw earlier. Give that arm the
   default charge and the flow charge only the arms whose dose is measured per face, or widen
   `GOOGLE_UNDERCOUNT_TW`'s scope at the same time. One arm per commit, `regress.py --check` after
   each, and the three documents above are the ones to watch — they are the only three the charge
   moves at all.
2. **Measure the CM faces** (`CMR10`, `CMMI10`, `CMEX10`, `CMSY10`, `CMR8`, `CMSY8`) on the same
   probe. `eq-matrix-05` is 191 pt of model slack against 205 pt of spilled content, so its model
   error is 14 pt of which the CM faces are the obvious remainder, and the document is one probe
   away from a charge that sees it.
3. **`script-devanagari-heavy-08` is a 20 pt gap and a 5.8 pt overrun.** Any arm that reaches it
   must shave 400 tw on a page whose model says it has 425 tw of slack — i.e. an arm keyed to the
   boundary constant rather than to an overrun. Do not fire the auto rewrite on it to get there: the
   rewrite's own sum on this document is 8324 against 8447 and it was abandoned as "paid nothing".

## 6. Files

    /scratch/work/gpage-local-r17a-probe-faces.pdf          the per-face probe, Google's export
    /scratch/work/gpage-local-r17a-sd-head.pdf              sd head: 2 pages, page 2 ink 83.6
    /scratch/work/gpage-local-r17a-sd-shave400.pdf          sd at −400 tw: 1 page, ink 834.5
    /scratch/work/measure3.json                             the three documents, head vs arm
    PATCHES/17DEC-per-face-google-line-box-REVERTED.patch   the reverted change, for the next run
