# The drawing run's own size: 041122 and its twin 12 -> 11 Google pages for a 9-page source

**18 Dec 2026, relay run, slot 12:22 IST. Attempt 166 on `00_page_count`, `kept`, 2 of 244 moved.
Landed as `7b38fcc0f`.**

## What was measured before any change

`gverify.py --report` on engine `4c4ab5349244b4f2`, corpus built on this pod:

    244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
    refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

STAGE A, so the only legal row is `[page-count]`.

## The construct

`DocxWriter.shapeRun()` writes each page-anchored shape as a bare run:

    <w:r><w:drawing><wp:anchor ... relativeFrom="page" ...>

with **no `<w:rPr>` at all**, inside a paragraph whose own properties declare `w:line="1"
w:lineRule="exact"` and a `sz=2` paragraph mark. The writer therefore charges **1.2 pt** for the
carrier, and the comment above the method said a renderer bills "about 0.83 pt".

The run inherits `docDefaults` = **Calibri 11 pt**. A renderer that bills the **run's** line box
rather than the paragraph mark's — which is what Google Docs does — lays each carrier at
**13.44 pt**. Measured independently by this run's first agent on eq-matrix-05: 16 consecutive
carrier gaps on page 1 at 457.8, 471.2, 484.6, … 672.6 pt, exactly 13.44 apart, 36 carriers =
**483.8 pt of Google flow for 43.2 pt declared** (`FINDINGS/18DEC-EQ-MATRIX-SECOND-SHEET-agent.md`).

041122-Account_Opening_Form carries **2,653** such runs, 680 of them on its ninth sheet.

## The change

One line: the run gets the size the paragraph already declares.

    sb.append("<w:r><w:rPr><w:sz w:val=\"2\"/><w:szCs w:val=\"2\"/></w:rPr><w:drawing>")

It changes no geometry, no text and no ink: it states the size of a run that draws a
`wrapNone` anchored shape, which takes no room in the flow at all.

## Measured, both legs, full corpus

Google page count of this build's own .docx, `gpage.py --tag p2w-shaperun-18dec-relay --suffix
shaperun`, four documents, 20 Drive calls:

| document | source | HEAD | this build |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | **12** | **11** |
| Account_Opening_Form_Fillable_filled | 9 | **12** | **11** |
| Prakashan_Print_Fidelity_Handbook | 10 | 11 | 11 |
| eq-matrix-05 | 1 | 2 | 2 |

Full corpus, re-measured on this engine, both legs:

    gverify.py --report      243 verified | 13 pass every check offered | 4 refused (page count)
                             google 243 of 243 current, libreoffice 244 of 244 current
    gverify.py --matrix      LibreOffice 67 of 240, Google Docs 13 of 240, both on 1961659919132442
    pagecount.py             Google refused 4, LibreOffice refused 0

    word/document.xml text tokens, all 244 .docx   0 documents differ
    LibreOffice pages, the two changed documents   9 -> 9, both
    regress.py --check                             PASS
    txt-gate/regress-txt-gate.sh                   GATE PASSED (244 compared against 244)
    score-slice.py                                 243/243 scored, rank.py republished, --stamp earned

## What it costs, stated rather than hidden

The clean set is **identical**: 13 documents clean in Google before and after, none crossed the
line in either direction. What moved is one check on documents that were already failing:

    59_shape_anchor   lost by 312_affidavit_stamp_paper, 333_datasheet_spec_tables,
                      342_packing_list, 373_leave_application_form, 390_wide_data_appendix
                      gained by 334_patent_document, 380_runbook_terminal_output,
                      382_architecture_diagram, 403_crossword_puzzle, 60_page_border
    46_text_crossing_rule  lost by 44_coloured_underlined_hyperlinks, gained by 405_sheet_music_lyrics
    44_header_footer  lost by 59_landscape_mixed_portrait
    25_invisible_text lost by script-devanagari-heavy-08
    18_displacement + 59_shape_anchor  gained by 60_page_border
    23_line_pitch     gained by 74_balance_sheet_indented_subitems

Eight documents lose one check, seven gain one or two, and no document becomes unusable. In
LibreOffice, 32 documents gain a check and 2 lose one (`302_radiology_report` 18_displacement,
`59_landscape_mixed_portrait` 44_header_footer). The debt ratchet judged the change and passed it;
the losses are named here so the next run can weigh them rather than discover them.

## What is left on this row

    041122-Account_Opening_Form          source 9, Google 11   p10 is now EMPTY (0 words), p11 holds the panel
    Account_Opening_Form_Fillable_filled source 9, Google 11   identical census
    Prakashan_Print_Fidelity_Handbook    source 10, Google 11
    eq-matrix-05                         source 1, Google 2

The arm took one sheet off each form and the tenth sheet it left behind is **blank** — one
full-page fill drawing and nothing else — with the "Details of Related Person" panel on sheet 11.
A blank surplus sheet is a different construct from the uncharged carrier and is the next arm on
this pair, not a repeat of this one.
