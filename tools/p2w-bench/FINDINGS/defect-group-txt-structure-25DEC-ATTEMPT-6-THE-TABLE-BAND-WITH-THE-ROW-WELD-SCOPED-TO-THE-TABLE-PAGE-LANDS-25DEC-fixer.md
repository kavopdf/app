# 25 DEC — `defect-group:txt-structure` attempt 6 of 6: the y-band table emission with the row weld
# SCOPED TO THE TABLE PAGE lands — t16_columns 5 -> 4, gate PASS, .txt clean 240 of 244

Fixer slot 19:0x IST (25 Dec). Stage B. Frozen row `defect-group:txt-structure`, **attempt 6 of 6**.
Outcome: **kept (landed)**. The row is at its limit and is now SKIPPED by the ledger; snapshot open
15 -> 14.

## Where attempt 5 left it

Attempt 5 (25 Dec, 17:2x) built the y-band emission (the `if (b instanceof PdfToWord.Table) return
natural;` guard at `TxtWriter.pageOrderByColumn` replaced by a table list, tables emitted in their own
y-band). It cleared `report-2col-table-spanning-both-columns` `t16_columns` and tore 4 of that
document's rows; its arm B — weld every straddling paragraph whose two halves share a baseline — kept
the rows and broke `t08_line_order` on nine documents. It named the next angle as "a straddle
exemption scoped to the page's own row band ... a straddler that is a running head or a folio".

## The discriminator is the TABLE, not the shape — measured

First built the folio exclusion attempt 5 suggested (`folioRight`: every right-side line is a bare
page number). Built, converted 244/244, measured:

* `txt-structure.py --corpus`: 26 -> 25, `report-2col` t16 cleared
* txt gate: **FAILED** — 6 documents at `t08_line_order` and 2 at rows

Instrumented `wholePara` with `-Dp2w.sdbg` and converted four documents. The straddlers of the nine
are NOT folios — they are ordinary two-column body lines the model welded across the gutter:

    27_two_column_left_short_txtpos  L="to the taluk panchayat executive officer. The scheme was"
                                     R="borewell, drilled in 2018, yields water for less than three hours a"
    55_sidebar_box_beside_body       L="eight crore forty two lakh rupees, was completed on 31 August 2025."
                                     R="PROJECT AT A GLANCE"
    report-2col-table-spanning...    L="expect to persist into the third quarter."
                                     R="Chennai hub, where the second shift has not yet been staffed."

Same shape as the rows attempt 5 tore on report-2col, so no shape test separates them. What does
separate the pages is that the nine carry no table and are reordered at HEAD already, while
report-2col is a page HEAD never reorders (the guard removed here). **So the weld is scoped to a page
that carries a table** — the only page this change reorders for the first time.

## The change that landed

`app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, `pageOrderByColumn`:

1. `if (b instanceof PdfToWord.Table) return natural;` -> a `tables` list. A table whose `rowTopPt`
   is NaN, tables not in increasing `rowTopPt`, or a paragraph with no `paraTop` still returns the
   page untouched — exactly HEAD.
2. A page carrying a table is emitted in y-bands: for each band between two table tops, left pieces
   then right pieces of the paragraphs whose `paraTop` falls in the band, then the table itself.
3. On that page only, a paragraph whose lines on both sides of the gutter share one baseline
   (`straddlesOneRow`, |dy| <= ROW_TOL * max size) is emitted whole — the row weld.
4. A page with no table emits exactly as HEAD (the relaxed branch's own straddle/furniture rule is
   unchanged).

## Measured (244 documents, both instruments)

| | HEAD | this arm |
|:--|--:|--:|
| `txt-structure.py --corpus`, documents failing >= 1 of t15-t18 | 26 | **25** |
| `t16_columns` documents | 5 | **4** |
| `report-2col-table-spanning-both-columns` t16_columns | FAIL | **PASS** |
| txt gate (`regress-txt-gate.sh --jobs 4`, 244 docs) | - | **GATE PASSED**, 1 improved (`400_comic_page_speech_bubbles` rows 14 -> 15), 0 worse on rows, t02, t13, t08 |
| .txt clean (RANKING-TXT, 12 checks, restamped on the txt engine) | 240 of 244 | **240 of 244** |
| `regress.py --check` | - | **PASS** — scope.py proves the change is `txt`, docx engine unchanged at `1d44b3a95c7de533` |

The .docx is untouched: `TxtWriter.java` is in `corpus-convert.DOCX_EXCLUDES`, the docx engine hash
stays `1d44b3a95c7de533`, and `scope.py` reports the change as `txt`. The Google store is unchanged
and the docx table is not restamped.

txt engine before `c52bbfc6bc21f98f` -> after `d710ea5933aba49e` (regress stamp);
`restamp_txt.py --run --force --apply` rescored 244 and `regress.py --stamp --only txt` stamped it.

## What this leaves

* `t16_columns` still fails on `65_two_col_full_width_figure_caption`,
  `68_journal_wide_table_spanning`, `Prakashan_Print_Fidelity_Handbook`, `eq-mixed-06` — none of
  these cleared, so the group is not closed by this change.
* The row reached 6 of 6 and the ledger auto-skipped it; it is revisited only in the last stage of
  the last cycle.
* The next angle if it is ever reset: those four documents carry their table at the head of the
  page, where the y-band emission still cannot place the paragraphs that straddle the table's own
  band.
