# SEVEN ARMS ON 041122, THREE REFUTATIONS, AND THE TOOL DEFECT THAT MADE TWO CLEAN DOCUMENTS LOOK BROKEN

19 Dec 2026, `:50` fixer run that claimed at 06:58 IST. Row `00_page_count` — STAGE A (Google
refused 3, LibreOffice refused 0, 244 of 244 current on engine `4c4ab5349244b4f2`).

Every **Google** number below is Google's own export of these bytes: the arm `.docx` was built in
this sandbox, uploaded with the platform `upload` tool, converted to a Google Doc, exported to PDF
and counted with PyMuPDF by `tools/p2w-bench/gpage-local.py`. One Drive document per arm, each
deleted by that tool's own `finally`, nothing written to the Drive root. Every **LibreOffice**
number is this pod's `soffice` on the same bytes.

The arm at the top of the table is the control and it reproduces the store's own number, so the
instrument is agreed with the store before anything is concluded from it.

## 1. The dose table

| # | arm | Google | LibreOffice | fires on (documents, by counter) |
|:--|:--|--:|--:|--:|
| A | **HEAD — control** | **12** | 9 | — |
| B | margin-drop + page-fit, reserve 440 | 11 | 9 | 4 |
| C | margin-drop + row-diffusion + page-fit, reserve 440 | 10 | 9 | 138 |
| D | margin-drop + page-fit, reserve 280 | 11 | 9 | 4 |
| E | margin-drop + row-diffusion + page-fit, reserve 280 | 10 | 9 | 138 |
| F | break-run rPr only (224 runs) | 11 | 9 | 234 |
| G | F + margin-drop + row-diffusion + page-fit | 10 | 9 | 234 |
| H | G + `pageBreakBefore` fold (paragraph case) | 10 | 9 | 234 |
| I | F + `pageBreakBefore` fold | 11 | 9 | 234 |
| J | margin-drop + row-diffusion + page-fit at budget 16278 (−6 pt safety) | 10 | 9 | 138 |
| K | J + `pageBreakBefore` fold | 10 | 9 | 234 |
| L | J + fold including the table case | 10 | 9 | 234 |

Source is **9**. LibreOffice is 9 on all twelve. **No arm reaches 9.** The best is 10, reached by
five different arms — which is what says the last sheet is not the construct any of them touches.

## 2. What the surplus sheet is, page by page

`gpage-local.py`'s export of the best arm (L), page by page:

    p1 645.5  p2 639.8  p3 390.3  p4 619.4  p5 266.0  p6 218.1
    p7 836.4  chars=3503   the Annexure-1 / FORM NO.60 table (24 rows)
    p8  11.2  chars=0      BLANK - the page number and nothing else
    p9 796.0  chars=3498   the Instruction table (33 rows)
    p10 838.4 chars=505    Details of Related Person

So the document is one sheet behind because of **one blank sheet between the Annexure and the
Instruction table**, not because a section is too tall. The Annexure reaches 836.4 pt of an 842 pt
sheet and one row, or one hairline, lands on p8.

## 3. The three refutations

**(1) The blank sheet is not the break paragraph.** The 19 Dec 05:55 finding said the surplus is
"a page break landing on a sheet with no room for it". Arm H folds every pure-break paragraph into
`pageBreakBefore` on the paragraph that starts the next page, so no break paragraph exists at all
(`pageBreakBefore` 8, `w:br type="page"` 0). p8 is **still blank, still 11.2 pt**, the Instruction
table moves to p9, and the count is 10 — unchanged. Arm I isolates it: fold alone, 11 pages, the
same 11 the rPr charge gives. A fold that removes the break paragraph entirely cannot remove the
blank sheet, so the blank sheet is not made by the break paragraph.

**(2) A safety margin buys nothing, because the declaration is not what lays the row.** Arm J fits
every segment to 16278 tw instead of 16398 — 6 pt of reserve above the measured 2.7–5.5 pt
residual. It shaves 3311 tw where arm E shaves 2641 (33.5 pt more) and page 7 moves from 837.4 to
**833.7 pt — 3.7 pt for 33.5 pt of shave**. Under `hRule="atLeast"` a row is laid at
`max(declaration, content)`, and on the Annexure's rows the content is what holds them. The lever
on this table is the cell's own `w:before`+`w:line`, not `w:trHeight`. Every shave arm in this repo
that has been aimed at the declaration has been aiming at the half of the row that is not laying
it.

**(3) The break-run rPr charge is real, and it is the construct `7b38fcc0f` was reverted for.**
Arm F gives the run of every paragraph whose mark declares `sz<=4` and `line<=2 exact` the mark's
own rPr. It takes 12 → 11 in Google with LibreOffice unchanged at 9 — so it is **not inert**, which
is what attempt 199 recorded for the break-run-only charge. The difference is scope: this arm
touches **224 runs**, not the 8 break runs, because every anchor-carrier paragraph has the same
shape (a 1 pt mark, a 1 twip exact box, a run with no rPr holding an anchored drawing). Its blast
radius is **234 of 244 documents**, and `7b38fcc0f` was reverted because "the sz=2 drawing run
costs 8 documents a check and buys no clean page". One page on a still-refused document does not
pay for 8 documents' checks.

## 4. The tool defect this run found and fixed: a document with no page break is not one page

The 05:55 finding's recommended next step was "apply arms B, C, E in that order — they are already
implemented at docx level in `19DEC-margindrop.py`, `19DEC-rowdiffuse.py` and `19DEC-pagefit.py`".
Arms B and D are the narrow part of that recipe and they were this run's candidate to land: 4
documents, not 234.

Two of those four are not refusals, and the reason is a defect in the tool, not in the documents.
`page_fit` splits the body into segments at explicit `w:br type="page"` breaks and fits each segment
to one sheet. On a document that has **no page break at all** the whole flow is one segment, and the
fit then shaves a document that is two pages tall against one page's budget:

    59_landscape_mixed_portrait              1 segment, model height 27624 tw of a 16398 tw sheet
                                             -> 840 tw shaved off a clean, non-refused document
    landscape-page-inside-portrait-document  1 segment, model height 43178 tw
                                             -> 3757 tw shaved off a clean, non-refused document

The page budget was also read once for the whole document, so a landscape section was measured
against a portrait height. Both are fixed in `19DEC-pagefit.py` this run: the budget is now per
section from that section's own `w:pgSz`, a segment takes the tightest sheet it touches, and the fit
**refuses outright when the document has no explicit page break**, because then the pages are
implicit and the model has no boundaries to measure.

Measured after the fix, over all 244 documents:

    page_fit fires on   2 documents   041122-Account_Opening_Form (2641 tw), Account_Opening_Form_Fillable_filled (2651 tw)
    margin_drop fires on 2 documents   the same two (37 paragraphs each)
    59_landscape_mixed_portrait        0 tw   (was 840)
    landscape-page-inside-portrait-document  0 tw   (was 3757)
    Prakashan_Print_Fidelity_Handbook  0 tw   (unchanged)

So the narrow recipe is now **2 documents, both of them already refused**, and it is landable. What
it buys, measured in Google this run:

    arm                                 041122    Fillable_filled
    HEAD (control)                        12            12
    margin-drop + page-fit                11            11
    margin-drop + row-diffusion + page-fit 10           10
    LibreOffice, every arm                 9             9

One page each, from 12. Not 9. The remaining sheet on both forms is the blank sheet between the
Annexure and the Instruction table described in §2 and §3.

## 5. What this run leaves the next one

The order, with the numbers already measured:

1. **The per-section budget and the implicit-page refusal are fixed** (§4). The narrow recipe now
   fires on exactly the 2 refused documents and on nothing else, so a Java implementation of arms B
   and D has a 2-document blast radius and is worth writing.
2. **The lever on the Annexure is the cell, not the row.** Any further attempt on this row that
   moves `w:trHeight` will move the page by about a tenth of what it moves the declaration. The
   cell's `w:before` + `w:line` is what lays those rows; that is where the 8 pt has to come from.
3. **Do not spend another arm on the break paragraph.** Arms H, I and K measure it out: with and
   without the paragraph, 10 and 11, and the blank sheet survives both.
4. The single sheet still needed on 041122 is 8 pt on a 24-row table, on a document whose row
   declaration is already 3.7 pt away from where the shave intends. It is reachable, and it is
   reachable without diffusion (136 documents) or the rPr charge (234 documents) — arms B and D
   already buy the first page for 4 documents. What it needs is the cell-side shave and a
   per-section budget.

## 6. Reproduce

    python3 tools/p2w-bench/19DEC-variant.py --in <head>.docx --out <arm>.docx \
        --arms marg,fit[,diffuse] [--budget-tw N] [--reserve-tw N]
    python3 tools/p2w-bench/19DEC-breakrpr.py  --in <head>.docx --out <arm>.docx
    python3 tools/p2w-bench/19DEC-brkbefore.py --in <head>.docx --out <arm>.docx
    # copy the arm to /scratch/output, upload it, write {tag: s3key}, then
    python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys.json
    soffice --headless --convert-to pdf --outdir /tmp <arm>.docx   # the LibreOffice leg

## 7. ADDENDUM — the blank sheet is a DISPLACED ANCHOR CARRIER, and moving it is not the fix

Two sub-agents were deployed on this run's own measurements, one given only the Google export PDF and
one given only the corpus `.docx`, and they agree on the mechanism:

* Google's page 7 carries the Annexure table's 20 row rules, re-laid 8–12 pt higher than the source's.
* Google's page 8 carries **no text and no page number at all** — my own "blank page carrying only the
  page number" reading in §2 was wrong, and the 11.2 pt of "ink" it reported is a 2.25 pt space span,
  not a numeral. What page 8 carries is **26 rasterised images at their original page-7
  coordinates**: the table's frame rectangles, the 14 one-pixel column verticals and the 9 header
  marks.
* All 26 anchors live in **one** body-level paragraph, `seg7[2]` — the second paragraph *after* the
  Annexure table. Segment 7 is `tbl(24 rows) + p[1](spacer, line=80 exact) + p[2](the 26 anchors) +
  p[3](the page break)`, and its flow is 17010 + 80 + 1 = **17091 tw against an A4 box of 16838 tw**,
  so the carrier's line box starts 252 tw (12.6 pt) below the foot of the sheet. A 1-twip exact box
  with no text cannot be compressed, so Google starts a new sheet for it, and because the anchors are
  `positionV relativeFrom="page"` they are drawn on that new sheet.
* Segment 7 is the **only** segment in the document where the page-relative carrier is not first. Segs
  5 and 6 are also overfull (18511 and 18241 tw) and do not displace, because a carrier at flow offset
  0 is on the sheet before the overflow.

**The obvious repair was measured and is refuted.** `19DEC-carrierfront.py` moves every body-level
page-relative carrier to the front of its own segment — no coordinate, no z-order and no text changes,
only which paragraph's line box can spill. Measured in Google:

| arm | 041122 | Fillable twin | Prakashan | LibreOffice |
|:--|--:|--:|--:|--:|
| HEAD (control) | 12 | 12 | 11 | 9 / 9 / 10 |
| carrier to the front of its page | 12 | 12 | **12** | 9 / 9 / 10 |

It buys nothing on the two forms and **costs Prakashan a page**. So the displaced carrier is the thing
that *shows* the overflow, not the thing that causes it: the table in front of it is 17010 tw (850.5 pt)
against an 841.9 pt box, i.e. 8.6 pt too tall on its own, and Google absorbs that by compressing the
row rules upward. Move the carrier and the table's last rows take the new sheet instead.

That is the same 8.6 pt §3(2) says the declaration shave cannot reach, for the same reason: the rows
are laid at `max(declaration, content)` and the content is what holds them. **The remaining work on
this row is 8.6 pt of cell-side height on a 24-row table, and it has to come out of the cell's
`w:before`+`w:line`, not out of `w:trHeight`, not out of the carrier, and not out of the break
paragraph.**
