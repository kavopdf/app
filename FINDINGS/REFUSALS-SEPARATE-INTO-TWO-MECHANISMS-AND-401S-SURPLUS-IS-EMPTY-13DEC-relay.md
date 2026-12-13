# THE 16 GOOGLE REFUSALS SEPARATE INTO TWO MECHANISMS, AND 401's SURPLUS PAGE IS EMPTY

13 Dec 08:15-09:35 relay. Engine in the tree `a8562a56bb5e7cb3`, corpus converted on it
(244 of 244, stamp `2026-12-13T02:45:00`). Nothing in the engine was changed this run. What is
new is a measurement the pipeline did not have: **why** each refused document refuses, taken
from the two renders rather than from a store field.

## The instrument

`tools/p2w-bench/refusal-map.py`. It measures the lowest **text** ink on every page of Google's
export of the .docx and of LibreOffice's conversion of the same .docx, and names the mechanism:

    G-expands    Google lays the same content materially taller (Gtot/LOtot >= 1.15)
    tail-spill   LibreOffice's page 1 already reaches the paper and the surplus is a short tail
    equal        both lay the same height; they disagree only on the break

Drawings are excluded on purpose: a full-page background rule sits at the paper's edge on every
page of every document, so a measurement that includes drawings reports 842.2 of 841.9 for every
page and separates nothing. That is the mistake this run made first, and the tool's docstring now
records it.

Reproduce:

    gh release upload <tag> /scratch/work/p2w/out/*.docx
    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix map1 --stems-from refused.txt
    soffice --headless --convert-to pdf -outdir /scratch/work/lo /scratch/work/p2w/out/*.docx
    python3 tools/p2w-bench/refusal-map.py --google-suffix map1 --stems-from refused.txt

## The map, measured 13 Dec

| document | src | G | LO | Gtot | LOtot | ratio | LOedge | surplus | mechanism |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|:--|
| 041122-Account_Opening_Form | 9 | 12 | 10 | 9262.0 | 8416.2 | 1.10 | 581.6 | 0.0 | equal |
| 300_prescription_rx | 1 | 2 | 1 | 873.9 | 838.2 | 1.04 | 3.7 | 31.9 | **tail-spill** |
| 330_cad_drawing_sheet | 1 | 2 | 1 | 728.2 | 582.4 | 1.25 | 12.9 | 132.2 | **G-expands** |
| 363_warranty_card | 1 | 2 | 1 | 1284.2 | 785.3 | 1.64 | 56.6 | 442.2 | **G-expands** |
| 401_trifold_brochure | 1 | 2 | 1 | 596.0 | 545.0 | 1.09 | 50.3 | **0.0** | equal |
| 59_landscape_mixed_portrait | 2 | 3 | 2 | 1697.4 | 1399.3 | 1.21 | 35.0 | 13.4 | **G-expands** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 10 | 9262.0 | 8416.2 | 1.10 | 433.5 | 0.0 | equal |
| Prakashan_Print_Fidelity_Handbook | 10 | 13 | 10 | 10149.2 | 8404.5 | 1.21 | 82.9 | 45.2 | **G-expands** |
| bus-timetable-station-left-times-right | 1 | 2 | 1 | 956.4 | 686.8 | 1.39 | 155.1 | 114.4 | **G-expands** |
| eq-matrix-05 | 1 | 2 | 1 | 1035.8 | 496.6 | 2.09 | 345.3 | 193.8 | **G-expands** |
| itr-computation-with-slab-table | 1 | 2 | 1 | 949.6 | 806.1 | 1.18 | 35.8 | 107.6 | **G-expands** |
| newsletter-3col-header-footer | 1 | 2 | 2 | 899.9 | 888.4 | 1.01 | 1.5 | 57.9 | **tail-spill** |
| newspaper-2col-fullwidth-headline | 1 | 2 | 2 | 1661.7 | 1661.7 | 1.00 | 22.1 | 819.7 | equal |
| price-list-2col-dense-right-aligned | 1 | 2 | 1 | 977.9 | 755.6 | 1.29 | 86.3 | 135.9 | **G-expands** |
| price-list-right-aligned-amounts | 1 | 2 | 1 | 1041.0 | 804.7 | 1.29 | 37.2 | 199.0 | **G-expands** |
| script-devanagari-heavy-08 | 1 | 2 | 1 | 925.6 | 642.4 | 1.44 | 199.5 | 83.6 | **G-expands** |

**G-expands 10, tail-spill 2, equal 4.** (78_mixed_english_devanagari_line and
legal-indian-court-03 are LO-refused only and now render 1 and 2 pages in Google, i.e. they are
not Google refusals at all; script-tamil-01 could not be uploaded and is unmeasured.)

## What this answers, and what it does not

The open question in `BANDS-OTHER-TWO-CANNOT-PAY-...-13DEC-fixer.md:46-47` was "nothing found
this run separates them". The renders do separate them, and the separation is not a property of
the document - it is a property of the page:

* **G-expands, 10 of 16.** LibreOffice's page 1 has room left (35 to 345 pt) and Google still
  answers with a second sheet. On `eq-matrix-05` Google lays 1035.8 pt of text where LibreOffice
  lays 496.6 - 2.09x, and the surplus page holds 193.8 pt of the equation matrix. No gap on the
  page can pay that; only a rewrite that re-lays the line boxes can, which is what `autoPage`
  does. **The arm that should fire on these does not fire**, because its trigger is
  `writtenTw + googleExtraTw > pageBudgetTw` and on `eq-matrix-05` that reads 6233 + 2074 = 8307
  against a 11904 budget - the writer's own sum is 40 percent of the height Google actually
  lays. That trigger, not the remedy, is the next thing to look at.
* **tail-spill, 2 of 16.** `300_prescription_rx` is 3.7 pt short of the paper in LibreOffice and
  Google puts its 2-line disclaimer (31.9 pt) on sheet 2. This is the one document a gap shave
  can pay, and it needs ~32 pt, not the 2400 twips `GOOGLE_UNDERCOUNT_TW` reaches for.
* **equal, 4 of 16 - and one of them is the cleanest lead in the table.** On
  `401_trifold_brochure` the surplus page holds **0.0 pt of text**. Google emits an EMPTY second
  sheet: Gtot 596.0 against LOtot 545.0 on a 595.3 pt page. That is not a height problem at all,
  and no shave, rewrite or squeeze can be the answer - a page with nothing on it comes from a
  trailing element that crosses the break on its own. The sub-agent probe of the same document
  found its last body element is a 0.05 pt "sink" paragraph carrying one anchor. An empty
  surplus page is the one refusal shape in this table that can be diagnosed to a single
  construct without a render.

## The store disagrees with the renders on three documents

A fresh upload-and-render (unique name per upload, `gpage.py`) against the stored verdict:

| document | store `pages` | measured 13 Dec | source |
|:--|--:|--:|--:|
| Prakashan_Print_Fidelity_Handbook | 19 | **13** | 10 |
| 041122-Account_Opening_Form | 14 | **12** | 9 |
| Account_Opening_Form_Fillable_filled | 14 | **12** | 9 |

The refusal *count* is unchanged (all three are still refused), but every statement about how
much surplus those documents carry is wrong in the store by 2 to 6 pages. `refresh-google.py`
resolves an upload by name and takes `fs[0]`, which is the bug `gpage.py`'s docstring records:
the staging folder is not emptied, so a re-render can measure an older upload. **Any number in
the pending list or a finding that quotes a surplus page count for these three documents should
be read from a fresh render, not from the store.**

## Falsification

* This map is wrong if a second render of the same .docx disagrees with the first. The four
  documents rendered twice this run (300, eq-matrix-05, 363, price-list-right) gave 2, 2, 2, 2
  both times.
* `G-expands` is wrong for a document if LibreOffice's render was made with a different font set
  than the one Google substitutes. Fonts are not measured here; the mechanism name says "Google
  lays this taller", not why.
* The empty surplus page on 401 is wrong if the 0.0 pt is a measurement artefact of the text
  extraction. The exported page carries 0 words and 0 blocks; it is empty by extraction.
