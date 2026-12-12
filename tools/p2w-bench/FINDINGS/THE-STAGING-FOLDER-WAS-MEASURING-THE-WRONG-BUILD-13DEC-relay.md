# THE LINE-BOX ARMS ARE MEASURED, AND THE STAGING FOLDER WAS LYING ABOUT THEM

**13 Dec 2026, relay slot, engine `30b5fab92ee3657c`. Three arms measured through Drive over the 20
documents Google refuses on page count. One arm clears four and costs two; two arms change nothing
for the better. Nothing landed on the engine. One measurement TOOL was wrong and is now fixed.**

---

## 0. FIRST: A MEASUREMENT THAT COULD NOT TELL TWO BUILDS APART

`refresh-google.py` resolves a document with

    GOOGLEDRIVE_FIND_FILE(query="name = '<stem>.docx' and '<folder>' in parents")  ->  fs[0]

The staging folder is never emptied, so a second upload of a stem does not replace the first. It
sits beside it, and `fs[0]` returns ONE of them.

Measured: three different engine builds were uploaded under the same 20 names and rendered, and all
three reported the SAME page counts — 19, 21, 4, 3, 3 — because all three round trips exported the
FIRST upload. Two constructs were nearly recorded as refuted that had never been rendered at all.

**`tools/p2w-bench/gpage.py` is the fix.** It uploads as `<stem>__<suffix>`, finds exactly that
name, exports it, counts the pages, deletes only the copies it made, and writes `{stem: pages}` to a
JSON file. Every number below comes from it. Any earlier number from a second upload of the same
stem in one day is suspect for the same reason.

---

## 1. ARM A — cells follow the page rewrite. REFUTED.

The per-page rewrite (`ctx.autoPage`) writes a rewritten page's flow with `lineRule="auto"` and left
its table cells on the hairline. Change: `autoCellBoxes() || ctx.autoPage` at both cell emitters,
plus not charging `ctx.cellGrowTw` on a rewritten page.

    debugFlow 320: exact=15640 google=16911 extra=1271 budget=16836 auto=16008 cellGrow=0
    docx 320: 86 auto-in-cell, 2 exact, 2 tables

The page's own sum then fitted with 828 twips to spare. Google still answered 2 pages.

    cleared 0 | worse 5 | unchanged 15
    041122 14->19   Fillable 14->21   59 3->4   newsletter 2->3   newspaper 2->3

**Why:** a cell's paragraph box does not place the line. The row is written
`w:trHeight w:hRule="atLeast"` at the page's own pitch, and a shorter cell line cannot shrink it.
Taking `cellGrow` 3308 -> 0 changed Google's page count by nothing, which is the proof.

## 2. ARM B — `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`. NOT MEASURED. Do not cite it either way.

Uploaded, then overwritten in the folder by arm C before any render read it. Section 0.

## 3. ARM C — shave the gap that PLACES the foot band. 4 CLEARED, 2 WORSE. NOT LANDED.

Branch `fixer/page-count-band-gap-13dec`.

**The defect, measured on `320_balance_sheet_statutory`, one document, whole mechanism:**

    source:  last body line 560.3 pt, signature band 746.2 pt, gap 186 pt
    engine:  w:before="6847" = 342 pt   (its flow sum puts the last body line at 404 pt)
    LibreOffice: clamps the overflow, band at 751.1, ONE page
    Google:      does not clamp, moves the paragraph to sheet 2  ->  the refusal
    page 2 of the Google render: 3 blocks of signature text; page 1 has 282 pt of empty paper

The 156 pt the model is short is `cellGrowTw` (3507 twips = 175 pt): the table's rows grow in the
renderer and the writer does not know it. `shaveLastGap` was handed that debt and gave back 199
twips, because the LAST `w:before` on the page is the gap BETWEEN the two signature lines.

    cleared 4 : 320_balance_sheet_statutory, 341_shipping_manifest, 360_restaurant_menu,
                390_wide_data_appendix - all 2 pages -> 1
    worse   2 : 25_signature_block_underscores_txtpos 1 -> 2, 301_lab_report_panel 1 -> 2
    unchanged : the other 217 documents are byte-identical at word/document.xml
                (proved by converting the corpus with HEAD and with the arm and hashing the body;
                 27 of 244 differ, and those 27 are the ones measured)

**Why it is not landed:** the shave takes the page's own sum under budget, which skips the squeeze
ladder on a page that was written scaled to fit, and the unscaled page spills. The guard added here
(`autoTw <= pageBudgetTw`) does not catch those two.

**What the next run should do with it:** scope the shave to the FIRST paragraph after the page's
last `</w:tbl>` — the one whose position is measured from the table bottom the model under-counts —
and re-measure those two documents before anything else. The four wins are real and are on the
branch with their numbers.

---

## 4. What this overturns in the brief

The 12 Dec block claims the construct "cleared 10 of 23" and names `320`, `363`, `390`, `59`,
`bus-timetable`, `price-list-2col`, `price-list-right`, `script-devanagari` among the wins. On this
engine every one of those is still refused (2 pages, or 3 for `59`). That block was measured on
`fd52b32025558764`, and its "base" column (12/12/13) does not match the store either, which already
read 14/14/19 on the previous engine. Nothing in it is a target on today's tree.
