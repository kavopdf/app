# THE ANCHOR COMPENSATION IS NOT THE LANDABLE FORM — IT MOVES EVERY PAGE-RELATIVE BOX BY THE WHOLE MARGIN

**03 Dec 2026, fixer slot 12:00 IST. Outcome: refuted, measured on the instrument, three arms.**
The engine change is NOT committed; it is kept at `PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch`
so nobody rebuilds it.

## What was proposed

The previous run refuted carrying a page's top gap in `w:pgMar` (131 of 243 documents worse) and
named the landing: *"one rule — when pageTopTw > 0 subtract pageTopTw from every page-relative
anchor offset on that page"*. Its reasoning: 128 of the 131 worse documents carry
`wp:positionV relativeFrom="page"`, so the renderer must be resolving a page-relative offset from
the top of the TEXT AREA, and the anchor therefore has to pay for the margin.

**That premise is false, and this run measured it false in both directions.**

## Arm 1 — the rule is applied exactly (no rendering involved)

`DocxWriter.java` emits `wp:positionV relativeFrom="page"` at exactly three sites
(`anchoredPicture`, `shapeRun`, `anchorShape`). It emits no `w:framePr`, no `w:tblpPr vertAnchor`,
no VML page-relative anchor, and no `relativeFrom="margin"`. The rule therefore reaches every
page-relative box this writer can produce.

Twelve documents converted with the patched engine, every anchor offset compared against the
HEAD-built `.docx`:

| document | anchors | pgMar top (tw) | every offset moved by | verdict |
|:--|--:|--:|--:|:--|
| 375_attendance_register | 456 | 230 | 146050 EMU = 230 tw | EXACT |
| 390_wide_data_appendix | 400 | 230 | 146050 | EXACT |
| 351_omr_answer_sheet | 381 | 790 | 501650 | EXACT |
| 341_shipping_manifest | 301 | 270 | 171450 | EXACT |
| 305_vaccination_certificate | 276 | 590 | 374650 | EXACT |
| 403_crossword_puzzle | 169 | 870 | 552450 | EXACT |
| 405_sheet_music_lyrics | 144 | 990 | 628650 | EXACT |
| 333_datasheet_spec_tables | 132 | 350 | 222250 | EXACT |
| 330_cad_drawing_sheet | 115 | 590 | 374650 | EXACT |
| 323_credit_card_statement | 111 | 390 | 247650 | EXACT |
| 301_lab_report_panel | 108 | 430 | 273050 | EXACT |
| 306_clinical_protocol_synopsis | 95 | 310 | 196850 | EXACT |

2,888 anchor instances, 12 of 12 documents, every delta exactly `pgMar top × 635 EMU`, anchor
counts unchanged. **The rule works as specified. The specification is what is wrong.**

The control: the same twelve converted with the guarded page-top patch ALONE move **0** anchor
offsets while `w:pgMar w:top` is non-zero. So at HEAD-plus-guard the anchors are already correct
and already page-relative; nothing needs compensating.

## Arm 2 — what it does to the document

`p2w.measure_doc()` — the pipeline's own instrument, not a script written for this test — on the
four worst-anchor documents:

| document | HEAD | guarded only | guarded + compensation | vs guarded |
|:--|--:|--:|--:|--:|
| 375_attendance_register | 1.070 | 4.320 | **24.850** | +20.53 |
| 351_omr_answer_sheet | 0.010 | 1.690 | **36.250** | +34.56 |
| 305_vaccination_certificate | 0.000 | 18.640 | **34.920** | +16.28 |
| 403_crossword_puzzle | 0.380 | 4.130 | **40.100** | +35.97 |

(share@5px, lower is better. All four are single-page documents.)

The compensation is **3.7× to 20× worse than the patch it was meant to rescue**. The mechanism is
the mirror of the one the previous run assumed: LibreOffice resolves `relativeFrom="page"` from the
PAGE EDGE, exactly as OOXML says. Subtracting the margin from the offset therefore lifts every
floating box off the page by the full gap — 11.5 pt to 49.5 pt here — while the text underneath it
does not move.

**Conclusion: the page-top-margin family is closed at both ends now.** The margin cannot be paid for
by the anchors, because the anchors were never charged.

## What this says about the 131 documents (a new lead, not a re-argument)

Guarded-only already fails on documents with **one page and no page break at all**:
`305_vaccination_certificate` goes 0.000 → 18.640 with nothing to repair. That cannot be anchor
damage (arm 1 shows the anchors do not move), and it cannot be a gap lost at a page break (there is
no break). The margin changes the text layout by itself.

A census taken for this run over the whole corpus: **211 of the 220 documents that carry a
page-relative anchor would have the guard fire** (`uniformPageTopGapTw > 0`), and most of them are
single-page. So the guard fires on documents its own premise does not describe — the premise is
"a `w:before` at a page top after a hard break is dropped", and a single-page document has no such
break. **The next attempt is to gate the margin on the document actually having a page break with a
top gap, not on the document having a uniform top gap.** That is a narrower rule and it is testable
on 305 first: it must read 0.000 both arms.

## Reproduce

```
cp /scratch/input/DocxWriter.java app/src/main/java/com/kavopdf/app/engine/DocxWriter.java  # or:
git apply PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch
bash tools/p2w-bench/build-engine.sh
python3 /scratch/work/subset.py 375_attendance_register 351_omr_answer_sheet \
        305_vaccination_certificate 403_crossword_puzzle        # converts + diffs offsets
cd benchmarks && python3 -c "import p2w; print(p2w.measure_doc(pdf,dx)['share5'])"
```

## Instrument notes (two faults, both real)

* `regress.py --check` reports `google-safe : SKIPPED — no .docx output directory` and then prints
  `PASS`. A PASS with a skipped check is not a pass on that check; it is stated in the output and
  it is still a hole in the gate.
* The finding named in the previous run's LAST-MESSAGE,
  `FINDINGS/PAGE-TOP-MARGIN-IS-NOT-FREE-...-03DEC-fixer.md`, **does not exist in the tree**. The
  numbers it reports (131 worse / 128 anchored) survive only inside LAST-MESSAGE.md. A refutation
  whose evidence file was never committed cannot be re-checked by the next run.

---

# SECOND ATTEMPT — THE NARROWER RULE, ALSO REFUTED

The census above named the next attempt: gate the margin on the document having more than one page,
so the 199 single-page documents the guard was firing on stop paying for a gap they cannot lose.

## Arm 3a — single page: the patch becomes a structural no-op, and that is proved, not sampled

`uniformPageTopGapTw` returns 0 when `result.pages.size() < 2`. `word/document.xml` from the
multi-page-gated engine against the HEAD build:

| document | document.xml | pgMar top |
|:--|:--|--:|
| 305_vaccination_certificate | **IDENTICAL** (sha1 a810def83efb) | 0 |
| 375_attendance_register | **IDENTICAL** (sha1 d57976704624) | 0 |
| 351_omr_answer_sheet | **IDENTICAL** (sha1 657b0d79c02f) | 0 |
| 403_crossword_puzzle | **IDENTICAL** (sha1 35f9ef8a5f8d) | 0 |

Byte-identical output cannot regress, on any instrument. **199 of the 211 documents the guard fired
on are one page**, so this one line takes 199 documents out of the blast radius.

## Arm 3b — multi page: the 12 that remain all get worse

The guard now fires on 12 documents. All twelve measured both arms with `p2w.measure_doc()`
(share@5px, lower is better):

| document | pages | pgMar top (tw) | HEAD | multi-page-gated | delta |
|:--|--:|--:|--:|--:|--:|
| 58_header_rule_footer_rule | 2 | 951 | 0.000 | 0.000 | 0.000 |
| bank-statement-5-pages | 5 | 1103 | 14.140 | 17.720 | **+3.58** |
| very-long-single-column-table | 6 | 1210 | 41.140 | 46.360 | **+5.22** |
| table-across-page-break-repeated-header | 6 | 983 | 33.520 | 61.670 | **+28.15** |
| landscape-page-inside-portrait-document | 3 | 1097 | 7.150 | 38.590 | **+31.44** |
| legal-indian-court-03 | 6 | 827 | 0.010 | 35.430 | **+35.42** |
| gst-invoice-multipage-item-table | 4 | 1023 | 11.560 | 47.590 | **+36.03** |
| mutual-fund-statement | 2 | 983 | 27.800 | 66.610 | **+38.81** |
| form16-part-b | 2 | 1000 | 26.450 | 73.050 | **+46.60** |
| legal-pleading-us-02 | 2 | 1510 | 0.040 | 53.360 | **+53.32** |
| legal-pleading-us-01 | 2 | 1510 | 0.000 | 54.910 | **+54.91** |
| balance-sheet-and-profit-loss | 2 | 1040 | 36.690 | 60.690 | **+24.00** |

**11 of 12 worse, one unchanged, none better.** Two documents that were CLEAN at HEAD
(`legal-pleading-us-01` 0.000, `legal-pleading-us-02` 0.040) are wrecked by the margin.

Note `legal-pleading-us-01` and `-02` carry the largest gap in the set, 1510 tw (75.5 pt), and lose
the most. The loss is roughly the gap itself on the pages after the first — the margin is NOT
delivering what the suppressed `w:before` delivered.

## What the family now costs and why it is closed

Three carriers, all measured on this engine on 03 Dec:

| carrier | outcome |
|:--|:--|
| gap → `w:pgMar` (guarded, all documents) | 131 of 243 worse (previous run); 142 on the guard-only build |
| + anchor compensation on every page-relative box | **worse still**: 3.7×–20× the guard alone, because the anchors never needed compensating |
| gap → `w:pgMar`, multi-page documents only | 11 of 12 worse, 2 clean documents destroyed |

The margin is not a substitute for a page-top `w:before` in either renderer, and no amount of
compensation or gating changes that. **The page-top-margin family is closed.** The two documents it
was built for — 412_page_labels_roman and 416_many_tiny_pages — are the only place the Google gain
was ever seen, and they cannot be bought this way without costing 11 measured documents and
2 clean ones.

The next attempt on `18_displacement` must start from the line's own placement, not from the
section margin. Do not rebuild any of these three patches; they are kept, refuted, at
`PATCHES/PAGE-TOP-MARGIN-03DEC.patch`, `PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch`,
`PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch` and
`PATCHES/PAGE-TOP-MARGIN-MULTIPAGE-GATED-03DEC-REFUTED.patch`.
