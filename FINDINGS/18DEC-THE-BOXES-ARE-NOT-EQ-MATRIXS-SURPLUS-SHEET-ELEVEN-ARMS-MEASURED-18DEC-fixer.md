# 18 Dec — the anchored boxes are NOT eq-matrix's surplus sheet: eleven arms, measured in Google, every one still 2 pages

**Fixer run, slot 02:53 IST.** Stage A. This is the isolation probe that
`18DEC-THE-TEXT-BOX-FLOW-RULE-IS-REFUTED-ON-A-DOCUMENT-THAT-PASSES-18DEC-fixer.md` asked for, and it
answers it the other way: the boxes are not the defect.

## The experiment

A sub-agent built eleven variants of `eq-matrix-05.docx` (engine output, `ConvertOne`), each differing
by exactly one operation - deleting the `<w:r>` holding a target anchored text box, leaving the
paragraph in place. This run put all eleven through Drive on the documented route (platform `upload` →
`GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` as a Google Doc → export PDF → page count), each with
its own unique tag, plus the LibreOffice count of the same file.

| variant | what was removed | Google pages | LO pages |
|:--|:--|--:|--:|
| `eqb18_base` | nothing (control) | **2** | 1 |
| `eqb18_v00` | nothing, XML re-serialised (control) | **2** | 1 |
| `eqb18_v01` | 1 text box, the topmost | **2** | 1 |
| `eqb18_v02` | 1 text box, the lowest | **2** | 1 |
| `eqb18_v03` | 1 text box, the widest | **2** | 1 |
| `eqb18_v04` | the 5 lowest text boxes | **2** | 1 |
| `eqb18_v05` | **all 35 text-bearing boxes** | **2** | 1 |
| `eqb18_v06` | all 35 text boxes **and** their paragraphs | **2** | 1 |
| `eqb18_v07` | the one non-text rule shape | **2** | 1 |
| `eqb18_v08` | **all 36 anchored shapes** | **2** | 1 |
| `eqb18_v09` | nothing - 35 text boxes **duplicated** (70 total) | **2** | 1 |

Every arm is 2 pages in Google and 1 page in LibreOffice. **Removing every anchored shape from the
document does not return it to one page**, and doubling the boxes does not add a third. The anchored
`wps:txbx` construct is therefore neither necessary nor sufficient for this document's surplus sheet.

## What the surplus sheet does carry

Google's export, per page, in characters of real text:

    base            page 1: 323   page 2: 249      <- matrix and determinant lines, equation (4)
    v05 (35 boxes gone)  page 1: 428   page 2: 140
    v08 (36 shapes gone) page 1: 428   page 2: 140

The second page is not an empty carrier: it holds matrix rows, the determinant bars and equation (4) -
the flowed content the model believes is on page 1.

## Why the model cannot see it

    BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
    AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
    AUTOPAGE ABANDONED - the rewrite paid nothing

The model charges **8425 tw (421 pt)** to a page that the renderer fills past 842 pt - a 2.5×
under-count. And the two structures that could carry the difference are both excluded by measurement:

* **tables**: 2 tables, 7 and 4 rows, row heights summing to 781 + 524 tw = **65 pt**;
* **anchored shapes**: removed entirely, still 2 pages (the table above).

What is left is the line model itself. The document's flowed paragraphs are 60 outside tables, with
`w:sz` 21 half-points (10.5 pt) on 101 runs, `lineRule="exact"` on all 60, and `w:line` values of 251
tw (29 paragraphs), 183 (5), 13 (14), 11 (6) and 1 (3). Twenty-nine lines at 12.55 pt is 364 pt, which
is what `flow=8425` says - and Google lays the same paragraphs out at more than twice that. **That is
the arm to build next**: the exact-line-height paragraphs whose declared `w:line` is far below the line
the renderer actually draws, most obviously the ones declared at 1, 11 and 13 twips.

## What this refutes, so the next run does not rebuild it

* "Charge the anchored boxes / merge the carriers / shave their gap" - every arm in that family since
  15 Dec. The boxes are not what makes the second page, on this document, measured.
* "flow + the boxes' own heights" as the page model - already refuted on `05_round_company_seal_
  curved_text` (1320 pt under that rule, one page), and now refuted from the other side too.
* Any reserve or shave dose on this page: the model says it is 420 pt under, so no dose is justified.

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    # arms: FINDINGS/18DEC-BOX-ISOLATION-PROBE-ELEVEN-ARMS-MEASURED-IN-GOOGLE-agent.md, /scratch/output/arms18dec/
    python3 tools/p2w-bench/gpage-local.py --keys <{tag: s3key}>     # after one platform upload per arm
    soffice --headless --convert-to pdf --outdir /tmp <arm>.docx     # the LO column
