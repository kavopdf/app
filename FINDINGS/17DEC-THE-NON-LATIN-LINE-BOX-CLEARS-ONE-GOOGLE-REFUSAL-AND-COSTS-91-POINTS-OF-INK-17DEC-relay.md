# The non-Latin line box clears one Google refusal and costs 91.6 points of ink on the same document

**17 Dec 2026, relay slot, claimed 03:17 IST. Stage A. Engine in the tree at the start and at the
end: `cc26032089ec6e51`.** Attempt 98 against `00_page_count`, outcome `reverted`, 0 of 244 moved.

## 0. This class was refuted before this run, twice, and this run should have read it first

`FINDINGS/09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-GOOGLE-REFUTED-ON-LO-fixer.md` refuted it at
corpus scale on 09 Dec (Arm A 107 documents worse, net share5 +983.1). The 16 Dec relay re-derived it
and closed it a second time: `FINDINGS/16DEC-THE-LINE-BOX-ARM-IS-REFUTED-AT-CORPUS-SCALE-32-DOCUMENTS-
MOVE-16DEC-relay.md`, §6: **"Do not re-open this arm."** The mechanism is named there in §4: five
post-emission rewriters (`shaveToFit`, `shaveEvenly`, `shaveLastGap`, `shaveLastBodyGap`,
`shaveGapThatCanPay`) take their twips out of `w:before` alone, so every twip an arm charges into
`ctx.googleExtraTw` is spent out of the pool HEAD used to bring the page onto the paper, and the page
reflows.

This run's arm was a scoping of the same construct, not a new one. The finding is kept because it
measures the price on the ONE document this scope still touches, which no previous run had done.

## 1. What was built

`googleLineExcessTw(size)` charged a flat `GOOGLE_LINE_EM` = 1.18 em on every flow line. That constant
was measured on a LATIN page (`DocxWriter.java:186-192`: `41_coloured_headings_white_bg`, a 13 pt run
whose glyph box is 15.3 pt). Google Docs substitutes a face for any script it has no default for, and
a substituted Indic face does not lay 1.18 em.

    nonLatinText(t)  = any char in t with c > 0x024F and Character.isLetter(c)
    googleLineExcessTw(size, t) = nonLatinText(t)
                                   ? (1.75 * size - hairlinePt(size)) * 20
                                   : googleLineExcessTw(size)          // unchanged

Two flow call sites (`flowRow`, `flowFromBox`); the two cell call sites were left on the Latin
constant on purpose, because `cellGrowTw` is read by footer arms measured against it.

**The scope had to be narrowed once, and that is a measurement.** The first version fired on any
codepoint above U+024F and moved 11 documents. Five of them changed for one em-dash or one bullet:
`bus-timetable-station-left-times-right` (1 x U+2014), `one-page-rotated-180-degrees` (2),
`02_stamp_rotated_15deg_upleft` (1), `16_right_aligned_amounts_txtpos` (1 bullet, 8 em-dashes),
`22_invoice_four_columns_txtpos` (2 bullets). A letter is required; that cut 11 to 6.

## 2. Google — measured, unique upload name per document, release `p2w-glineem-nonlatin-17dec`

| document | source | HEAD | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | 2 | **1** | CLEARED |
| `76_devanagari_table` | 1 | 1 | 1 | unchanged |
| `77_arabic_rtl_document` | 1 | 1 | 1 | unchanged |
| `script-kannada-05` | 1 | 1 | 1 | unchanged |
| `script-mixed-indian-07` | 1 | 1 | 1 | unchanged |
| `script-telugu-03` | 1 | 1 | 1 | unchanged |

The other 238 documents are byte-identical (`word/document.xml` hash against
`benchmarks/GOOGLE-PAGES.json`), so they cannot have moved and were not re-rendered. Control: with
the property absent the build is byte-identical on **244 of 244**.

## 3. LibreOffice — and this is what closes the arm

`measure1.py` on `script-devanagari-heavy-08`, same engine, same corpus, only the property differs:

| | share5 | median pt | max pt |
|---|---:|---:|---:|
| control, `-Dp2w.googleLineEmNonLatin=1.18` | **1.69** | 0.96 | 21.12 |
| arm, 1.75 | **93.31** | 38.40 | 142.08 |

The control reproduces `benchmarks/RANKING.csv` exactly (share5 1.69), so the 93.31 is the arm.

One Google page count bought with 91.6 points of pixel debt on the same document is not a fix. The
page is rewritten by the break test the charge feeds, and the charge is paid out of the `w:before`
pool - §0's mechanism, observed directly on a single document for the first time.

## 4. What this closes

The non-Latin line box, as a charge into the page-break test, is refuted on its own best case. The
script scope makes the arm smaller; it does not make it different. **Do not re-open it as a
`ctx.googleExtraTw` charge.**

What it does NOT close: the observation in §1 is still true and still unexplained by any landed arm -
`script-devanagari-heavy-08` is refused because the model charges 2717 twips of Google excess where
Google lays about 4445. A future arm must deliver those twips WITHOUT re-laying the page: the dose
table (`SPILL-DOSE.json`) says 20 pt removed from `w:before` clears this document, and a shave that
runs after the rewrite decision, on a page that is not rewritten, is the shape that has not been
tried.

## 5. State left behind

Engine reverted, rebuilt, corpus reconverted on `cc26032089ec6e51`; **244 of 244 byte-identical to
the measured build**; `regress.py --check` **PASS**; `gverify.py --report` **236 current, 7 refused**.
Attempt 98 recorded against `00_page_count`, `reverted`, 0 of 244 moved.
