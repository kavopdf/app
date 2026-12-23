# The content-floor rung for `18_displacement` is refuted by the LibreOffice leg — 16 documents, 0 gained

**23 Dec 2026 · fixer slot 14:16 IST · engine HEAD `64b0ff96fafdab9b`, arm `e5bfc6a4e8eff9a6` ·
frozen row `defect-group-big:text-position` · attempt 1 of 10**

## Why this row, and what was taken

`18_displacement` is the largest prize on the board and the row was one of the frozen rows carrying
**no attempt record at all**. Read off the store, not from a note:

    44 documents fail EXACTLY one check, and 44 of those 44 fail `18_displacement`
    (benchmarks/DOCS-RANKING-GOOGLE.md, generated from benchmarks/gverify/, engine 64b0ff96fafdab9b)

So one construct that clears `18_displacement` on a table page is worth up to 44 documents. The
research file `FINDINGS/ONE-CHECK-CLUSTER-18_displacement-04DEC-research.md` states the law and the
one arm it says has never been built: **the engine writes the page's row pitch straight into
`w:trHeight`, and Google lays a declaration on a 0.75 pt staircase one bucket above it**
(`laid_pt = (round(declared_pt/0.75)+1)*0.75`, `DocxWriter.laidTw`). A pitch that is not a staircase
member — 280 tw = 14.0 pt, 260 tw = 13.0 pt, 290 tw = 14.5 pt — is therefore laid too tall on every
row and the error accumulates to the foot of the table. Measured on the shipped `.docx` of HEAD:

    320_balance_sheet_statutory   16 rows declared 280, 5 declared 260
    341_shipping_manifest         25 rows declared 260
    303_discharge_summary          5 rows declared 290

## The construct, exactly as built

`DocxWriter.table()`, in the row loop after the existing pitch rung. It fires only where the row's
declaration IS the page's pitch (not content-floored, not paper-capped, not squeezed, not already
moved by the rung) and where the declaration is not a staircase member:

```java
int floorTwHere = rowLineTw + ruleTwHere;          // what the renderer must lay at minimum
if (pitchBinds && rowCapTw <= 0 && ctx.squeeze == 1f
        && rowHeightTw == rowTwHere && rowHeightTw > 0
        && floorTwHere >= rowHeightTw
        && laidTw(rowHeightTw) > rowHeightTw) {
    int qLo   = (int) Math.floor(rowHeightTw / 15.0);
    int declLo = 15 * (qLo - 1);                   // lays 15*qLo
    int declHi = 15 * qLo;                         // lays 15*(qLo+1)
    int laidLo = Math.max(15 * qLo, floorTwHere);
    int laidHi = Math.max(15 * (qLo + 1), floorTwHere);
    ... pick by the running residual, rowResidualTw carried across the table ...
}
```

`floorTwHere >= rowHeightTw` is the version that was measured. A wider form — mixing both rungs
wherever the pitch binds, `footRoom` not required — was built first and measured worse (103 documents
moved, LO clean 70 -> 50); this narrower form moves 100.

## Measured, before and after, both renderers

    built        build-engine.sh -> "engine built - ConvertAll ready (8s)"
    converted    corpus-convert.py --ensure -> 244 converted in 4.0 min
    moved        100 of 244 word/document.xml differ from HEAD
    LO           gverify.py --lo-stale, 244 of 244 re-measured on the arm's engine
    Google       gcheck.py --tag mix23dec --suffix mix23dec on 25 of the 100 moved documents

| | HEAD | arm |
|:--|--:|--:|
| **LibreOffice clean (42 checks, every check)** | **70 of 244** | **54 of 244** |
| LibreOffice documents that lost every-check | — | **16** |
| LibreOffice documents that gained every-check | — | **0** |
| LibreOffice scored worse / better | — | 22 / 5 |
| Google, 25 moved documents, documents gaining a check | — | **0** |
| Google, documents losing a check | — | **1** |
| Google page-count refusals | 0 | 0 |

The 16 documents that lose their LibreOffice clean verdict:

    302_radiology_report 42->41, 306_clinical_protocol_synopsis 47->45, 311_fir_police_form 47->46,
    324_loan_amortisation_schedule 47->46, 335_msds_safety_data_sheet 47->46,
    362_price_list_dense 42->41, 36_embedded_subset_font 42->41, 372_timesheet_grid 47->45,
    393_spectrum_peak_table 47->45, 42_table_coloured_header_alternating_rows 42->39,
    52_one_cm_margin_wide_body 42->41, 73_marksheet_subject_marks_grade 42->41,
    74_balance_sheet_indented_subitems 42->41, 79_inr_indian_digit_grouping_table 42->41,
    table-with-merged-cells 47->46, table-with-rotated-header 47->46

The one Google loss is `42_table_coloured_header_alternating_rows`, 40/42 -> 39/42, `23_line_pitch`
newly failing — the same document that loses three checks in LibreOffice.

## Why it cannot work, in one line

**Google lays `max(staircase(declaration), content)`; LibreOffice lays `max(declaration, content)`.**
A page pitch that is not a 0.75 pt staircase member has **no declaration that both renderers lay at
the pitch**: the pitch itself is right in LibreOffice and one bucket tall in Google, and the short
rung is right in Google and one bucket short in LibreOffice. The law in the 04DEC research file is
correct and this measurement does not touch it — what it refutes is the assumption that the row
declaration is the place to use it. Mixing the two rungs makes Google a bounded sawtooth and
LibreOffice a sawtooth too, which is why the wider form cost 20 documents there.

**What that leaves for this row.** The only declaration that is right on both renderers is a row whose
CONTENT fills the pitch, and even there Google did not move (0 of 25 documents gained a check on
320/341/342/316/325, all of which are exactly that case). So the row-pitch arm is closed from both
ends: it cannot be tuned into a fix, and it does not move `18_displacement` where it does fire.

## Reverted, and the store restored

    git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java benchmarks/gverify benchmarks/gverify-lo
    build-engine.sh   -> engine built (HEAD 64b0ff96fafdab9b)
    corpus-convert.py --ensure -> 244 converted, cached for engine 64b0ff96fafdab9b
    regress.py --check -> PASS, nothing got worse in both formats

The release `mix23dec` (25 assets) is left in place — nothing is deleted. The store files are back to
their committed HEAD rows, which are the rows the tables were measured on, so the arm's 25 Google
records and 244 LibreOffice records are not carried into the clean counts.

## What the next attempt on this row should NOT be

* not this construct again, in either width — both are measured;
* not the single-rung snap (`18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`) — refuted 04 Dec, 341 194 -> 302;
* not the per-row ramp — refuted four ways, `18ra-01-18-ROW-RAMP-REFUTED-THREE-WAYS...`.

The arm the measurement above leaves open is the one the 04DEC file puts second: the excess that is
**not in the rows** (`FINDINGS/18ra-01` §4 measures the residual above the table). That is a
different construct and it has no patch.

## Recorded

`skip.py --attempt defect-group-big:text-position` -> attempt 1 of 10, outcome `reverted`, with every
number above in `ATTEMPTS.json`. This was one of the 14 frozen rows carrying no attempt record; it now
carries one, and the snapshot's undecided list drops from 14 to 12.
