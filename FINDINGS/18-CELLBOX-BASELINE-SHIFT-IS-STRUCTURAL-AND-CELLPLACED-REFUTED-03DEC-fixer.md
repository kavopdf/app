# 18_displacement / CELLBOX — THE CONSTRUCT MOVES THE BASELINE UP 6.3 pt IN LIBREOFFICE BY DESIGN, AND `!cellPlaced` IS NOT THE SEPARATOR

**02 Dec 2026 · fixer run, slot 00:05 IST · measured on engines 2d7332b4 (HEAD), 12330a3f (scoped+`!cellPlaced`), e3cd1f96 (scoped)**

Two results, both measured, both negative. They close the two directions the 02 Dec handoff
left open, and they cost no score pass and no Google round trip to obtain.

---

## Method (repeatable, ~6 min, no score pass)

The corpus .docx is a deterministic function of the engine and the PDF. `word/document.xml`
hashed per document is therefore a **byte-level blast radius**: it says exactly which documents
an engine edit touches, and it is cheap (214 conversions, 1.1 min at 8 workers).

    # HEAD reference — 214/214 hashed, and cross-checked against an independent agent's file:
    #   agent head_hashes.json vs this run's: 214 of 214 identical
    /scratch/work/head_hashes_now.json

    # the tool does NOT rebuild. corpus-convert.py caches on the SOURCE fingerprint and will
    # happily convert with stale classes under a new engine name. pod-prep.sh compiles;
    # corpus-convert.py --force does not. Always pod-prep after a source edit.

## Result 1 — `!cellPlaced` is refuted. It kills the win.

Hypothesis (from this run's sub-agent, from reading the guard order): a cell placed from the
page's own measured baseline has nothing for the construct to recover, so adding `!cellPlaced`
to the predicate should drop the cost documents and keep `74_balance_sheet_indented_subitems`.

Measured, engine `12330a3f549f5b4f`, full corpus converted, hashes diffed against HEAD:

| | |
|:--|:--|
| documents changed | **4 of 214** |
| `74_balance_sheet_indented_subitems` (the only Google-proven win) | **NOT changed — win lost** |
| `71_invoice_space_aligned_no_rules` (cost +1.71) | not changed |
| `purchase-order` (cost +0.63) | not changed |
| `600_reviewed_invoice_with_annotations` (cost +0.46) | changed |
| `itr-computation-with-slab-table` (cost +0.12) | changed |

The variant is a near-no-op that still pays two of the six known costs and forfeits the one
document the construct was ever proven on. **The win comes from cells that ARE placed from the
page's own baseline.** Placement state does not separate the win from the cost; it separates
almost nothing at all. Recorded as a lead, not a failure — it took 6 minutes and it saved a
28-minute score pass on a predicate that would have been refused anyway.

## Result 2 — the LibreOffice cost is structural, not selective. Measured cell by cell.

The scoped predicate (`...CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay`) changes **66 of 214**
documents, and that set contains the win and all six known cost documents. Cell-level
`w:spacing` diff, HEAD vs scoped, on the five documents that matter:

| document | cells rewritten | before/line HEAD | before/line scoped | baseline shift |
|:--|--:|:--|:--|--:|
| 74_balance_sheet_indented_subitems | 15 | 328 / 12 | 170 / 170 | **-6.32 pt** |
| 71_invoice_space_aligned_no_rules | 14 | 348 / 12 | 180 / 180 | **-6.72 pt** |
| salary-slip-corporate | 36 | 311 / 9 | 160 / 160 | **-6.04 pt** |
| purchase-order | 2 | 230 / 10 | 120 / 120 | **-4.40 pt** |
| 362_price_list_dense | 255 | 230 / 10 | 120 / 120 | **-4.40 pt** |

(shift = Δbefore + 0.2·Δline, twips/20 → pt; LINE_BASE = 0.2, read from the source.)

The rewrite **lowers `w:before` and raises `w:line` in the same step**, and `before` is what
LibreOffice charges. Every rewritten cell therefore moves its baseline **up 4.4–6.7 pt in
LibreOffice**, on every document, including the one it fixes. The construct cannot be
LibreOffice-neutral: the whole point is to move the baseline out of `w:before` (which Google
floors at 0.069 em) and into the line box, and LibreOffice reads `before`.

**That is why three consecutive runs have refused it, and why `regress.py --check` will always
refuse it.** The gate's zero-tolerance rule runs on the LibreOffice proxy, and for this construct
the proxy does not merely hide the Google truth — it **inverts** it. `74` is the proof: the same
bytes take it 41/42 → 42/42 in Google (reproduced twice) and move its baseline 6.32 pt up in
LibreOffice.

## Result 3 — the shift is uniform over the whole population. Whole-population test, not a sample.

The five documents above were chosen because they are the ones with a known outcome. The claim they
support is universal, so it was tested on all of them: **all 66 changed documents, every rewritten
cell, 2160 cells in total.**

| | |
|:--|:--|
| documents measured | **66 of 66** changed |
| documents whose median baseline shift is UP | **66** |
| documents whose median shift is DOWN or zero | **0** |
| median shift across documents | **-6.02 pt** |
| range of per-document medians | **-8.28 pt … -1.66 pt** |
| rewritten cells | **2160** |

Not one document, and not one cell, moves the other way. This is what "structural" means here: the
predicate is uniform because the transform is a fixed substitution (`before ← rowHeight − row/2`,
`line ← row/2`) applied to every cell it selects, so the sign of the LibreOffice cost cannot vary.
A selector can only choose **which** documents pay it, never **whether** they do.

Census in `18-cellbox-baseline-shift-census-66docs-03DEC.json` (document → cells, median, min, max).

## Result 4 — the scoped predicate reaches only 8 of the 20 documents it exists for.

`benchmarks/gverify/*.json` holds 20 documents whose stored Google failure is `18_displacement`
and nothing else. Cross-referenced against the 66-document accept set:

| | |
|:--|:--|
| documents failing ONLY `18_displacement` | **20** |
| of those, reached by the scoped patch | **8** |
| of those, **not reached at all** | **12** |

Reached (the entire possible upside): `403_crossword_puzzle`, `71_invoice_space_aligned_no_rules`,
`72_bank_statement_no_rules_right_amounts`, `74_balance_sheet_indented_subitems`,
`bus-timetable-station-left-times-right`, `eway-bill`, `gst-invoice-3line-items`,
`price-list-2col-dense-right-aligned`.

**Not reached** — the predicate never fires on them, so no version of this construct can fix them:
`303_discharge_summary`, `306_clinical_protocol_synopsis`, `320_balance_sheet_statutory`,
`325_demat_holdings_statement`, `341_shipping_manifest`, `342_packing_list`,
`70_magazine_drop_cap_photo_caption`, `landscape-page-inside-portrait-document`,
`marksheet-university-consolidated`, `table-inside-two-column-page`, `table-with-no-header-row`,
`two-tables-stacked-with-no-gap`.

And the accept set's composition is 23 documents that **already pass** `18_displacement` against 8
that could become clean — a 23:8 ratio of pure blast radius to possible upside.

**So `18_displacement` is not one construct.** Twelve of the twenty documents that fail only this
check are untouched by a rewrite of table cell boxes; a clinical protocol synopsis, a shipping
manifest, a two-table stack and a landscape page are not the same defect as a balance-sheet column
of figures. This class has been worked as one thing for three runs and it is at least two.

One of the twelve is structurally out of reach of any table construct: `70_magazine_drop_cap_photo_caption`
has `docx_table_rows = 0` in `benchmarks/DISP-TABLE.csv` — there is no table in the document for a
cell-box rewrite to touch. Its 18_displacement (Google med_dy +2.9, worst +3.3) is a paragraph, not a cell.

Note also that `benchmarks/DISP-TABLE.csv` and `benchmarks/gverify/*.json` disagree on whether several
of these documents currently fail 18 (`320_balance_sheet_statutory`, `341_shipping_manifest`,
`403_crossword_puzzle` and `price-list-2col-dense-right-aligned` read `google_fail_18=False` in the
CSV but are solo-18 in the stored check result). The counts above use `gverify/*.json`, the stored
per-check result; the CSV is not reconciled with it and the next run should not treat the CSV's
boolean as authoritative.

## What this means for the next run

1. **Stop looking for a sub-predicate.** The 66-document accept set is homogeneous in the one
   dimension that matters — every member has its baseline raised by the rewrite. No geometric
   selector inside `DocxWriter.table()` can split a population that all moves the same way.
   Both `med_dy` (sub-agent, inert: keeps 3.35 of 3.96 cost, cannot touch `purchase-order`, which
   does not even fail `18_displacement`) and `!cellPlaced` (this run, refuted) are dead.
2. **The blocker is the gate, not the patch.** Non-negotiable 3 is written against
   `regress.py --check`, which is LibreOffice. A construct that is Google-positive and
   LibreOffice-negative is structurally unlandable today. The work is to give the gate a Google
   leg with its own tolerance — not to keep spending slots on the predicate.
3. **If a Google leg is built, the first four documents to render are** `71_invoice`,
   `purchase-order`, `salary-slip-corporate`, `600_reviewed_invoice` — the four with the largest
   LibreOffice cost. `74` is already proven and needs no further render.

## Reproduce

    bash tools/p2w-bench/pod-prep.sh                      # HEAD, compiles
    git apply tools/p2w-bench/patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch
    bash tools/p2w-bench/pod-prep.sh                      # recompiles the variant
    python3 /scratch/work/variant_convert.py /scratch/work/scoped/all
    # hash word/document.xml of both, diff against /scratch/work/head_hashes_now.json

`variant_convert.py` exists because `corpus-convert.py` hardcodes its cache to
`/scratch/work/p2w/out` and keys it on the source fingerprint alone, so it cannot produce a second
engine's corpus in the same pod. Both are in `/scratch/work/` this slot; the hashes are committed
here as the record.
