# The page-fit model WAS the bug. Corrected, it still cannot clear 041122 — and here is the exact row that refuses

19 Dec 2026, fixer run that claimed at 09:56 IST. Row: `00_page_count` (STAGE A — Google refused 3,
LibreOffice refused 0, 235 of 235 Google rows current on the engine in the tree `76ea28c21e01ef34`).

Every Google number below is Google's own export of these bytes, measured through the documented
route (`probe-docx.sh` -> `probe-docx` branch -> `GOOGLEDRIVE_UPLOAD_FROM_URL` -> export PDF ->
PyMuPDF). Six renders this run, one Drive document each, nothing deleted, nothing written to the
Drive root. Every LibreOffice number is this pod's `soffice` on the same bytes.

**Result: 11 -> 10 pages on 041122 in Google, LibreOffice unchanged at 9, checks unchanged at 24/47.
The refusal does not clear, and §4 names what stops it.** Not landed as an engine change; §6 says
why. Ten Google renders this run, all recorded in §4 and §4b.

---

## 1. The previous run's own next step, executed

`19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md` §5 left one order:

> 1. Fix the segment height model first ... a paragraph costs `before + line` **only when it is not
>    inside a table** and only down to the page's own last baseline.

The model in `PATCHES/19DEC-page-fit-WIP-does-not-reach-the-goal.patch` was rebuilt from the bytes
and its over-count found exactly. It is not the "inside a table" clause.

## 2. The defect: `w:line` is read as twips whatever `w:lineRule` says

These documents set, on nearly every paragraph:

    <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
    <w:rPr><w:sz w:val="2"/> ...        <!-- 2 half-points = 1 pt -->

`w:line="240"` with `w:lineRule="auto"` is **a multiplier in 240ths of a line**, not 240 twips. The
WIP reads it as 240 twips = 12 pt per paragraph. The real charge for a 1 pt run at single spacing is
about 1.2 pt — a factor of ten.

Corrected, on the tree's own bytes for `041122-Account_Opening_Form`:

    segment   WIP model   corrected model
    1           840.5 pt     243.2 pt
    2           839.7 pt     342.8 pt
    3           330.8 pt     330.8 pt
    4           838.9 pt     309.4 pt
    5           939.5 pt     106.4 pt
    6           926.0 pt     105.2 pt
    7           868.5 pt     868.5 pt
    8           868.5 pt     836.0 pt
    9           615.5 pt     615.5 pt
    predicted pages          11   <- Google's measured count on the same bytes is 11

Only segments 7 and 8 remain over the 820 pt sheet, and they are exactly the two that spill in the
render (§3). The WIP flagged five segments, four of them text pages Google lays in one page each —
which is why it "asked for 2,392 tw that do not exist and gave up on the segments that matter".

The corrected model is saved as `tools/p2w-bench/19DEC-segfit.py` (`--model` reports without
changing a byte) so no run has to rebuild it.

## 3. What the 11 pages actually are, from the export

    page  what it carries                              last ink y
    1-6   the six text segments                        660.5 / 662.3 / 400.5 / 654.0 / 275.0 / 227.2
    7     Annexure-1 / FORM NO.60 (33 rows)            667.3
    8     the SAME segment, spilled: "Verification I,…"  489.6
    9     Instruction:                                 795.7 (834.3 unsliced)
    10    Details of Related Person                    834.8

A page-to-segment map (word overlap, `19DEC-segfit.py`'s sibling probe) confirms pages 7 **and 8**
both belong to segment 7, and segment 8 and 9 own one page each.

## 4. The row that refuses, and why no shave above it can absorb it

Segment 7's table ends with:

    <w:tr>
      <w:trPr><w:trHeight w:val="4630" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
      ... the Verification block, in a 10636-tw cell ...

4,630 twips = **231.5 pt**, `atLeast`, and **`cantSplit`** — so Google will not break it. The table
above it ends at y=667.3, leaving 152.7 pt of the sheet's 820 pt body. 231.5 > 152.7, so the whole row
moves to page 8 and the segment costs two sheets.

Shaving the rows above it cannot help, and that is measured, not argued:

    arm                                              Google pages
    HEAD bytes                                            11
    proportional shave, 48.5 pt off segment 7             11
    proportional shave, +60 pt margin                     10   (saved the Instruction's blank sheet)
    proportional shave, +120 pt margin                    10   (23/47 - a check lost)
    greedy shave, largest slack first                     11   (4630 -> 3660, still 183 pt)
    greedy shave, +30 pt margin                           11   (4630 -> 3834, floored by cell content)
    the row retargeted to its own measured content        11   (§4b)
    that + 25 tw off each row above it                    10   (§4b)
    HEAD + 6% off every exact line box in the segment     11   (§4b)

The greedy arm stops at 3,834 twips because that row's **own content** — the cell's paragraphs at
`w:line="200" w:lineRule="exact"`, ten of them — is 3,855 twips of laid height. The rule correctly
refuses to shave a row below its content, and at its content height the row still does not fit in
the 152.7 pt the page has left.

### 4b. Three more arms, all refuted — and they refute the row declaration AND the cell line box

     arm                                                          Google pages
     the 4630 row retargeted to 3100 tw (its own measured content)      11
     that, plus 25 tw off each of the 32 rows above it                  10
     HEAD, plus 6% off every exact line box in segment 7                11

Two things fall out of these and they matter more than the page counts:

* **The rows render at their CONTENT height, not their declaration.** With the 32 rows above shaved
  a further 40 pt, page 7's last ink moved from 667.3 to **673.0** — it went *up*, not down. These
  rows are `w:trHeight … w:hRule="atLeast"`, so the declaration is a floor the content already sits
  on; taking twips out of it changes nothing that Google lays.
* **The segment needs about 250 pt more than any declaration-derived model says.** Measured off the
  export: page 7 carries 616 pt of body and page 8 carries 432.6 pt, so segment 7 is **1,048.6 pt**
  against a sheet of 820 pt. The model says 792.0. The difference is not text — page 8 is 155 pt of
  Verification text and ~275 pt of empty paragraphs and 18 anchored shapes.

**So the next arm is not a shave of any declaration.** It is a construct question about what
segment 7 puts on its second sheet: the 18 `wp:anchor` shapes in that segment (their absolute y
places them past the sheet), and the empty paragraphs around the Verification block. Measure with
`probe-docx.sh` and the page-to-segment map, and read page 8's ink against page 7's free space
before choosing — the two numbers that decide it are 673.0 (page 7's last ink) and 152.7 (its free
body).

## 5. Prakashan: the same lever, no movement

    HEAD bytes                                    11   (source 10)
    corrected model, all 10 segments <= 842.0 pt   predicts 10
    fitted bytes                                  11   (measured)

The page map shows segment 8 spanning pages 8 and 9 while the model says it fits at 773.3 pt on an
820 pt sheet — the model under-counts that segment by at least 47 pt. **The corrected model is exact
on 041122 and short on Prakashan**, so it is a better model, not a reliable one, and nothing may be
landed corpus-wide on it. `Account_Opening_Form_Fillable_filled` has 041122's segment shape exactly
(same nine segments, same table heights) and was not given a fifth render for that reason.

## 6. Why nothing is landed

* It does not clear a refusal. Google is 3 refused before and after; 10 pages against a source of 9
  is still a refusal, and a refusal is a defect, not an improvement.
* The transform fires on a model that is proven short on Prakashan, so an engine rule keyed on it
  would shave tables in documents that do not need it. The hard rule (OWNERSHIP §4d) is that no
  document gets worse on any check, and a model that misses by 47 pt is not a basis for a
  corpus-wide byte change.
* The one arm that did reduce pages without losing a check (`+60 pt margin`, 11 -> 10, 24/47, LO 9)
  is a docx-level transform on a model that is not trustworthy; it is the tool, not the fix.

`regress.py --check` is unaffected: the engine tree is byte-identical to HEAD this run.

## 7. Two numbers in yesterday's headline finding are wrong and are corrected here

`WHY-GOOGLE-REFUSAL-IS-NOT-ZERO-THE-ANCHOR-COUNT-19DEC-agent.md` (committed 09:52 today) says the
refusal "is the anchor count, not the line height", on a table reading `5306` anchors.

1. **5306 double-counts.** `wp:anchor` matches the opening `<wp:anchor …>` and the closing
   `</wp:anchor>`. The element count is **2,653** `<w:drawing>` on 041122, **2,656** on the Fillable
   form, **502** on Prakashan. Every other finding in this repo uses 2,653 / 2,656 / 502.
2. **The anchor count is not the lever, and this repo already measured that twice.**
   `THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md` stripped every `<w:drawing>`:
   12 -> 11, not 9. `17DEC-MERGE-ARM-REFUTED` halved them (2653 -> 1393): 12 -> 12. The finding's
   own headline is contradicted by the archive it sits in, and its proposal (route the rules into
   `w:tbl` borders) has a measured objection on record: `w:pgBorders` is dropped by Google outright
   and the floating-table carrier regressed 54 of 213 documents.

The corrected sentences are in that file, marked, rather than deleted.
