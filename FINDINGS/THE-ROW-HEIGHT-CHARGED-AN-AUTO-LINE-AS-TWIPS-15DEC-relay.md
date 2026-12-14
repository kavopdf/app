# THE ROW HEIGHT CHARGED AN `auto` LINE AS TWIPS — A REAL UNIT DEFECT, AND IT CLOSES NOTHING. AND THE GOOGLE LEG WAS SCORING STALE FILES

**15 Dec 2026 · relay fixer slot · STAGE A · Google refused 15, LibreOffice refused 6 at the start**

Two things came out of this run. The first is an engine arm that is correct on its own terms and
closes zero refusals, reverted. The second is an instrument defect that produced **74 false page-count
refusals out of 98 renders**, and that one is fixed and landed.

---

## 1. The arm: `w:line` under `lineRule="auto"` is a line multiple, and the row height summed it as twips

`DocxWriter.columnPage()` sets a column row's `w:trHeight` to `flowTwOf(cellXml)`, and `flowTwOf`
adds every `w:before` and every `w:line` it finds, both as twips. Under `lineRule="exact"` that is
right — `w:line` is a twip count there. Under `lineRule="auto"` it is not: `240` means **one line**,
and one line is the reader's own box for the face. `spacing()` already knows this — it solves
`b = beforeTw + lineTw - boxTw` with `boxTw = AUTO_LINE_EM * size * 20`, so that `b + boxTw` is the
pitch the page drew. `flowTwOf` then charged `b + 240` instead of `b + boxTw`.

Measured on `newspaper-2col-fullwidth-headline` (source 1 page, refused by both renderers at 2):

    source lines       : 9.0 pt face, tops 364.23, 376.63, 389.03 ... pitch 13.40 pt
    cell paragraphs    : 27, each w:before="41" w:line="240" w:lineRule="auto"
    engine pitch       : 41 + 240 = 281 tw = 14.05 pt   (0.65 pt a line over)
    cell flow sum      : 11667 tw = 583.35 pt for a band the page drew 353.60 pt
    with the fix       : 10776 tw = 538.80 pt  (27 x 33 tw removed, exactly predicted)

`autoLineUnitTw()` charges `round(n * boxTw / 240) - n` per auto paragraph, which is exact for both
the floored case (`lineOut` = the pitch in twips under `auto`) and the normal one.

**What it measured, on all 244, both renderers:**

| | HEAD | arm |
|---|---:|---:|
| LibreOffice refused | 6 | **6** |
| Google refused (`gpage.py`, unique names) | 15 | **15** |
| `newspaper-2col-fullwidth-headline` Google pages | 2 | 2 (source 1) |
| `363_warranty_card` Google pages | 2 | 2 (source 1) |
| `Prakashan_Print_Fidelity_Handbook` Google pages | 19 | **13** (source 10, still refused) |

Blast radius, measured by diffing every `w:trHeight` between a HEAD build and the arm build on the 18
documents that are refused on at least one renderer: only three of them change at all
(`363` rows 6 and 7, `Prakashan` row 53, `newspaper` row 0). The other fifteen are byte-identical in
their row heights, so no arm of this shape can close them.

**Verdict: reverted.** It removes real phantom height — `Prakashan` comes down 19 → 13 — but it clears
no refusal on either renderer, and a row that is 6 pt shorter than the content Google lays pushes the
overflow to a new sheet rather than clipping it. Zero clears is not worth the pixel leg.

The lesson that generalises: **a column row's height is a sum of twips, and only one of the two
`w:line` units is twips.** Anyone re-arming this must also decide what Google's box is, not just
LibreOffice's — `AUTO_LINE_EM` is LibreOffice's 1.15 em.

---

## 2. The instrument: the Google leg was scoring a file nobody had just built

`gh-to-drive.py` uploads a converted Google Doc named `<stem>` (no extension).
`refresh-google.py` resolved each stem with `name = '<stem>.docx'` and took `fs[0]`. **That name is
one this tool has never written**, so the reader scored whatever an earlier run had left under the
`.docx` name — a different build — and stamped the verdict with the engine hash of the tree.

Measured this run, on the arm build:

    244 uploaded by gh-to-drive, 98 exported by refresh-google before the call hit its 290 s limit
    74 of those 98  ->  "page_count_refused", 2 pages for a 1-page source
    313_power_of_attorney / 36_embedded_subset_font / 373_leave_application_form
        were BYTE-IDENTICAL to HEAD (document.xml sha equal) and still "refused"
    the same three through gpage.py, unique name per arm  ->  1 page, 1 page, 1 page

That is the failure mode this pipeline keeps paying for: a number that does not describe the thing it
is printed against. It is also dangerous in both directions — 74 false refusals would make a run
revert a good patch, and a stale file that happens to be clean would make it land a bad one.

**Fixed, and proved:**

* `gh-to-drive.py` now records the id of every file it creates in
  `/scratch/work/p2w/drive-manifest.json` (tag, folder, time, `{stem: id}`).
* `refresh-google.py` resolves through that id first (`resolve()`), falls back to the **newest**
  name match — never `fs[0]` — and asks Drive for `createdTime desc`.
* Proof, end to end, on the HEAD build: `resolve()` returns `via=manifest` for all three stems with
  the id just created (`createdTime` 21:58:04-05Z), and the export through that id renders
  **1 page for each**, which is what `gpage.py` measured. Under the old reader the same three were
  scored at 2 pages.

`refresh-all.sh` needs no change: it calls both tools in order, so the manifest is written before the
reader asks.

---

## Numbers this run leaves behind

    Google refused 15 of 244, clean 13 of 244   (unchanged - nothing landed on the engine)
    LibreOffice refused 6 of 244                (unchanged)
    engine in the tree: ee5a5b45773ee07f       (the arm was reverted, corpus re-converted on it)
    rows closed: 0    attempts: 1 (page-count)    documents moved: 0

The slot was recovered from a dead claim: the previous holder claimed at 20:27Z, beat once at 20:35:55Z
and never again — 45 minutes of silence with no commit. The relay waited for the beacon window rather
than stealing a live slot, then claimed.

---

## Cross-reference: why the newspaper still does not fit after the correction

`tools/p2w-bench/FINDINGS/SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md`
§4 names the mechanism on this document independently and reaches the same conclusion from the other
side: the row is `w:cantSplit` with a fixed `w:trHeight`, the page has 22.09 pt of slack below the
lowest ink, and the surplus sheet carries the running footer. The arm removes 59.55 pt from that row
(583.35 -> 538.80 pt) and it is still taller than the space left above the footer, which is why the
Google page count does not move. **A row-height correction cannot close this document; the row has to
stop being taller than the band it describes, and the band is 353.60 pt against a 538.80 pt row.**
