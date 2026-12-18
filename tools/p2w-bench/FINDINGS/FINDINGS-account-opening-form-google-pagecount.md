# Findings — why Google Docs makes 12 pages of `041122-Account_Opening_Form` / `Account_Opening_Form_Fillable_filled` when the source PDF has 9

**Run type:** read-only diagnosis. No file in `kavopdf/app` was modified, committed or pushed; no check or detector was touched; no rule was written for this one document.
**Repository:** cloned `--depth 1` to `/scratch/work/CS`. Engine in the tree: `4c4ab5349244b4f2` (the engine the refusal was measured on — `benchmarks/gverify/041122-Account_Opening_Form.json`).
**Date of the refusal record:** `2026-12-18T11:52:07`.

Everything below is either printed from a tool in this run, or read in the repository and named. Where a claim is a model or an inference it is labelled **[modelled]** or **[inferred]**. Where I could not verify something it says **not verified**.

---

## 0. What was measured, and what the measurement is made of

The refusal record (`benchmarks/gverify/041122-Account_Opening_Form.json`) holds:

```
status  page_count_refused     pages 12     want 9
engine  4c4ab5349244b4f2       docxml eb49bacc387c0f0bb25ad8e98183e01d630ab35b3f3c4e97fd9ba00e97b45d95
extra_pages: page 10 words 143 chars 624 drawings 5   images 0
             page 11 words 125 chars 259 drawings 142 images 665
             page 12 words   0 chars   0 drawings 1   images 15
```

`Account_Opening_Form_Fillable_filled.json` carries the **identical** three-row census and the same engine; only `docxml` differs (`69cbd546…`). The two documents are the same form filled and unfilled, so this report treats them as one defect.

The census fields are produced by `gverify.py::_page_census` (lines 428–456), which is the only thing that defines them:

* `words` = `len(txt.split())`, `chars` = `len("".join(txt.split()))` on the page text of **Google's own PDF export**;
* `drawings` = `len(pg.get_drawings())`, `images` = `len(pg.get_images(full=True))` (PyMuPDF).

So `images` is a count of distinct image XObjects in the page's resources — **not** a count of `pic:pic` elements. This matters below.

### The artifact

`benchmarks/gv-auto/041122-Account_Opening_Form.docx` does **not** match the measured render (its `word/document.xml` sha256 is `6e1e4e72…`). `probe-docx/041122-HEAD-268e6cef.docx` **does**:

```
probe-docx/041122-HEAD-268e6cef.docx  word/document.xml sha256 = eb49bacc387c0f0bb25ad8e98183e01d630ab35b3f3c4e97fd9ba00e97b45d95
```

That is character-for-character the `docxml` in the refusal record. **Every XML statement in this report is about that file** — the exact artifact Google rendered. `docProps/app.xml` reads `<Application>KavoPDF</Application>` and states no page count, so nothing in the file declares 12 or 9.

---

## (a) The evidence

### a.1 Structure of `word/document.xml` (printed from the file)

| construct | count | note |
|---|---:|---|
| body children | 430 | 403 `w:p`, 26 `w:tbl`, 1 `w:sectPr` |
| `w:p//w:br[@w:type="page"]` | **8** | ⇒ 9 declared pages |
| `w:pageBreakBefore` | **0** | |
| `w:sectPr` | **1** | no section breaks; pagination is not a section boundary |
| `w:keepNext` / `w:keepLines` / `w:widowControl` | **0 / 0 / 0** | none present anywhere |
| `w:tbl` | 26 | |
| `w:trHeight` | **88** | **all 88 are `w:hRule="atLeast"`** (`{'atLeast': 88}`) |
| `w:cantSplit` | **88** | one per row — every row of every table is indivisible |
| `wp:anchor` | **2,653** | all `behindDoc="1"`, `simplePos="0"`, `wrapNone`, `positionH` **and** `positionV` `relativeFrom="page"` |
| `wp:inline` | **0** | |
| `w:txbxContent` | **189** | text boxes, all inside anchored shapes |
| `pic:pic` | **1** | `word/media/image1.png`, extent 7559993 × 10692003 EMU = 595.3 × 841.9 pt (full page), inside one anchor |
| paragraphs | 1,273 | only **234** state a size on their own paragraph mark (`w:pPr/w:rPr/w:sz`) |

Section geometry, the only `sectPr`:

```xml
<w:pgSz w:w="11906" w:h="16838"/>
<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
<w:cols w:space="0"/><w:docGrid w:linePitch="360"/>
```

A4 portrait, 595.3 × 841.9 pt, **all four margins 0** ⇒ usable height = page height = 841.9 pt. There is no margin for anything to hide in.

### a.2 The nine declared pages, and their text

Page *n* = the run of body children between two `w:br type="page"`. "flow" text excludes everything inside `w:txbxContent` (a text box is placed at a y, not flowed — the engine's own rule, `spacingTw()` at `DocxWriter.java:694`, skips `w:txbxContent` for the same reason).

| page | body children | flow words | flow chars | all words | all chars |
|---:|---|---:|---:|---:|---:|
| 1 | 0–89 (90) | 508 | 2960 | 508 | 2960 |
| 2 | 90–149 (60) | 527 | 3067 | 527 | 3067 |
| 3 | 150–164 (15) | 83 | 430 | 687 | 4281 |
| 4 | 165–230 (66) | 511 | 4101 | 540 | 4289 |
| 5 | 231–322 (92) | 1808 | 9528 | 1808 | 9528 |
| 6 | 323–399 (77) | 1635 | 8439 | 1635 | 8439 |
| 7 | 400–403 (4) | 925 | 5353 | 925 | 5353 |
| 8 | 404–409 (6) | 411 | 2657 | 411 | 2657 |
| **9** | **410–428 (19)** | **32** | **259** | 206 | 1722 |

### a.3 What is on Google's surplus pages — identified

**Google page 11 = declared page 9.** Its `chars` is **259**, and declared page 9's *in-flow* text is **exactly 259 characters** (`a.2`, last row). The word counts differ (125 vs 32) because PyMuPDF tokenises Google's justified export differently; the whitespace-stripped character count is the invariant and it matches to the character. Page 11's 142 `drawings` + 665 `images` are the anchored shape layer of that page.

**Google page 10 = row 33 of the 33-row table at `w:body` child 407.** Its `chars` is **624**. I scanned every body child and every table row for a unit of 580–680 characters; there are exactly three candidates:

| unit | words | chars | distance from 624 |
|---|---:|---:|---:|
| `w:body` child 400, table row 20 | 89 | 584 | −40 |
| **`w:body` child 407, table row 33** | **135** | **623** | **−1** |
| `w:body` child 160 (a paragraph on page 3) | 101 | 650 | +26 |

Row 33 is the closest on both counts (Δ1 char, Δ8 words), and it is the only one of the three that can *precede* page 9 in document order while being the last unit of its page. Its raw XML:

```xml
<w:tr><w:trPr><w:trHeight w:val="2220" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc><w:tcPr><w:tcW w:w="11000" w:type="dxa"/><w:gridSpan w:val="6"/><w:vAlign w:val="top"/></w:tcPr>
    <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
      <w:spacing w:before="188" w:after="0" w:line="24" w:lineRule="exact"/><w:ind w:left="109"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Effra" …/><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>
        <w:t>(2) In case of a transaction in the name of a Minor, …</w:t></w:r></w:p>
    … 8 paragraphs in the cell …
```

One cell spanning all six columns, **8 paragraphs**, each 1 pt (`w:sz=2`) with a **1.2 pt exact line** (`w:line="24" w:lineRule="exact"`) and a `w:before` of 188–224 tw. Declared height **2220 tw = 111.0 pt**; the cell's own `w:before`+`w:line` sum is 2020 tw = 101.0 pt, so in the writer's model the declaration binds. It is the **tallest row on the page** and it is `cantSplit` — it leaves the page as a 111 pt atom, never as a line.

**Google page 12 = the last carrier paragraph's shapes, alone.** Its census is 0 chars, 1 drawing, **15 images**. `w:body` child 428 — the last body element before `sectPr` — is a carrier paragraph holding **exactly 15 anchors**, and its own flow text is **0 characters** (all of its text is inside its text boxes). And the arithmetic closes exactly:

```
anchors on declared page 9 = 618 (child 410) + 4+8+13+8+14+15 (children 411…428) = 680
Google page 11 images + page 12 images = 665 + 15 = 680
Google page 12 images = 15 = the anchors on child 428, the last carrier
```

So Google did not *add* content: it **split declared page 9's 680-shape layer across two sheets**, and the split falls exactly at the last carrier paragraph.

### a.4 How much room the two big tables leave

| page | table | rows | declared Σ `trHeight` | other flow | page total | headroom on 841.9 pt | per row |
|---:|---|---:|---:|---:|---:|---:|---:|
| 7 | child 400 | 24 | 832.45 pt | 4.10 pt | 836.55 pt | **5.35 pt** | **0.223 pt** |
| 8 | child 407 | 33 | 740.50 pt | 59.35 pt | 799.85 pt | **42.05 pt** | **1.274 pt** |

Both tables are packed to **99.36 %** and **95.01 %** of the sheet, and every row of both is `hRule="atLeast"` + `cantSplit`. In the writer's own content model — row height = `max(declared trHeight, tallest cell's Σ(w:before + w:line))` — **0 of the 57 rows** have cell content taller than the declaration, so the declaration binds every row. That is why LibreOffice, which honours the declaration, gets exactly 9 pages (`benchmarks/gverify-lo/041122-Account_Opening_Form.json`: `01_page_count source 9 render 9 ok`).

### a.5 The shape layer is a per-page transcription of the source PDF

PyMuPDF on the source (`benchmarks/realworld/041122-Account_Opening_Form.pdf`, 9 pages):

| source page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| drawings | 646 | 559 | 305 | 229 | 55 | 26 | 47 | 46 | **621** |
| images | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| words | 602 | 545 | 818 | 570 | 1809 | 1635 | 540 | 579 | 350 |

| our declared page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `wp:anchor` | 647 | 559 | 419 | 232 | 55 | 26 | 26 | 9 | **680** |

The anchors track the source's vector drawing count page for page (+1 on page 1 for the `pic:pic`). The shape layer *is* the page; the flow is a small fraction of it (flow text is 259 chars on page 9 while the page carries 680 shapes).

---

## (b) The candidate constructs, ranked, with what was ruled out and how

**1. `w:trHeight w:hRule="atLeast"` on 100 % of rows (88/88), combined with `w:cantSplit` on 100 % of rows, on tables packed to 99.4 % / 95.0 % of the sheet.** — *not ruled out; the best hypothesis (§c).*
It is the only construct in the file that (i) has page-scale magnitude, (ii) LibreOffice and Google are **measured** to treat differently, and (iii) explains the surplus content *atom* — a whole row, not a line. The measured law is in the repository: `tools/p2w-bench/FINDINGS/08DEC-RUNG-OFF-38-BETTER-11-WORSE-GOOGLE-IGNORES-ATLEAST-DECLARATION-fixer.md` — three arms of one document with every row declared 290, 300 and 390 tw gave **identical** exported baselines (38 baselines, first 19.96 pt, last 711.47 pt, a 20.52 pt pitch against a 14.5 pt declaration). Its stated rule: **Google lays an `atLeast` row at `max(its own content height, the declaration)` and ignores the declaration when the content is taller; LibreOffice honours the declaration.**

**2. The shape-carrier run with no `w:rPr` (Google bills the run's 11 pt line box at 13.44 pt instead of the declared 1.2 pt).** — *not ruled out; already measured and already worth exactly one of the three pages.*
`FINDINGS/18DEC-EQ-MATRIX-SECOND-SHEET-agent.md` measures Google laying carriers at 13.44 pt (16 consecutive gaps, page 1), and `FINDINGS/18DEC-THE-DRAWING-RUN-CARRIES-ITS-OWN-SIZE-041122-12-TO-11-18DEC-relay.md` records the fix (a `w:sz=2`/`w:szCs=2` `w:rPr` on the shape run, `DocxWriter.shapeRun()`) moving **this document 12 → 11** on Google with LibreOffice unchanged at 9. So of the +3, **one page is already accounted for by this construct**; the artifact analysed here is the pre-fix build. This construct is why page 12 is a page of *shapes and nothing else*, but it cannot be the whole +3 and it is not the construct that moved row 33.

**3. The paragraph mark inheriting 11 pt inside 1 pt cells.** — *not separable from #1 by the data I have; same family as #2.*
Only 234 of 1,273 paragraphs state a size on their own paragraph mark, and in the two big tables the sampled rows (1, 12, 20, 32, 33) have **0** sized marks: the runs are 1 pt, the mark inherits the `docDefaults` 11 pt. **[modelled]** If Google bills each cell paragraph's box at the mark's 13.44 pt instead of the declared 1.2 pt, table 400 goes 832.45 → 1,207.75 pt (1.435 sheets) and table 407 goes 740.50 → 1,167.15 pt (1.386 sheets) — i.e. both pages become two pages each. That **over-predicts** (it would give 13, not 12), so I do **not** offer it as the mechanism; I record it as a compounding term that a corrected page model must include.

**4. Explicit page breaks / `sectPr` / page height / margins.** — *ruled out, printed.* 8 `w:br type="page"`, 0 `pageBreakBefore`, **1** `sectPr`, `pgSz` 11906 × 16838, all margins 0. The file declares exactly 9 pages and LibreOffice renders 9. Nothing here can produce 12.

**5. `keepNext` / `keepLines` / `widowControl`.** — *ruled out, printed.* 0 occurrences of each in the whole document.

**6. Empty trailing paragraphs.** — *ruled out, printed.* The last body child before `sectPr` is child 428, a carrier paragraph with 15 anchors and 0 flow characters; there is no empty paragraph after it and no `sectPr`-only tail. (An empty paragraph before `sectPr` could not add a page here anyway: page 9 has 225 pt of slack.)

**7. Floating (anchored) images and text boxes at absolute vertical positions.** — *ruled out as the **cause** of the count; confirmed as the **carrier** of the surplus.* All 2,653 anchors are `behindDoc="1"`, `wrapNone`, `positionH/V relativeFrom="page"`, so by construction they take no room in the flow in any renderer that honours `wrapNone` — and LibreOffice's 9 pages proves they are not flowing there. Their measured ink envelope is 0.0 → 841.89 pt on every page (prior census), i.e. they span exactly one sheet. They cannot *add* a page; what they do is make a page whose content the flow model cannot see, so that when the flow slips the page becomes **blank but not empty** — which is exactly Google's page 12 (0 chars, 15 images).

**8. Images with large extents.** — *ruled out, printed.* There is exactly **one** `pic:pic` (`pic:pic` count = 1) and it is the full-page background at 595.3 × 841.9 pt, inside an anchor. One object cannot produce three pages.

**9. `w:line="1" w:lineRule="exact"` micro-lines (598 paragraphs) being clamped by Google.** — *cannot be the primary cause.* They are used on all nine pages; a uniform clamp would grow every page roughly in proportion and would not land the surplus entirely on pages 10–12. It is the same family as #2/#3 and is not excluded as a compounding term.

---

## (c) The single best hypothesis

> **The engine declares every table row's height with `w:trHeight w:hRule="atLeast"`, and Google Docs does not honour an `atLeast` declaration — it re-derives the row as `max(its own content height, the declaration)`. LibreOffice honours the declaration exactly. On this document the two `atLeast` tables are packed to 99.36 % and 95.01 % of the sheet and every row is `cantSplit`, so a per-row difference of a fraction of a point cannot be absorbed by splitting a row: the table's tail leaves the page as one indivisible row. That row is Google's page 10 — `w:body` child 407, row 33, 623 characters of 1 pt text in a single 6-column cell, declared 111.0 pt, the tallest row on the page. The page break that moves it also moves the page, because a page's visible content is a layer of shapes pinned to its carrier paragraphs by `positionV relativeFrom="page"`; declared page 9 then lands on Google page 11 (its 259 in-flow characters, to the character) and its last carrier paragraph — 15 anchors, 0 characters — falls onto Google page 12 (15 images, 0 characters).**

Why this and not the shape layer: the shape layer is *not* charged against any sheet by either renderer (all 2,653 anchors are `wrapNone` + `behindDoc`, and LibreOffice's 9 pages proves it), so it cannot be the thing that *adds* a page. It is the thing that makes the added page look empty. The construct that adds the page has to be one whose declared height is what pagination is computed from — and in this file that is exclusively `w:trHeight`, 88 of 88 rows declared `atLeast`.

Why `atLeast` and not `cantSplit` alone: `cantSplit` only decides *whether* an overflow leaves as a row or as a line. Something has to overflow first. `atLeast` is the only declaration in the file whose laid height is measured to differ between the two renderers.

**The engine already contains this argument, and the defect is that it applies it in one table path and not the other.** `DocxWriter.java:4610-4612` writes **`w:hRule="exact"`** for the column/band table path, with the measured reason in its own comment:

> `"atLeast" is the obvious choice and it is wrong here. LibreOffice then decides the row from its own model of the cell content, and on a page that already carries a band above the columns it sizes the row to the rest of the sheet: annual-review-2col-uneven-columns declared a 364 pt row and got one that ended at the foot of the paper, so the running footer - and the anchored shapes after it - were pushed onto a second, empty page. Measured: hRule="atLeast" -> 2 pages, hRule="exact" -> 1 page, all 41 lines present.`

`DocxWriter.java:9778-9780` — the **content-table** path, which is what wrote tables 400 and 407 — writes **`w:hRule="atLeast"`** for the same kind of row. Same file, same reason, opposite decision. That is a construct-class defect, not a property of this document.

**Confidence.** The identification of *what* is on each surplus page is measured and exact (259 = 259 characters; 665 + 15 = 680 = the page-9 anchor count; 15 = child 428's anchor count; 623 vs 624 characters for row 33). The *mechanism* — that Google's `atLeast` handling is what moved row 33 — is **[inferred]**: it rests on the repository's own three-arm measurement of `atLeast` on Google, and on the engine's own measured comment for the same construct, **not** on my reading of Google's export, which is not in the repository (`export: 041122-Account_Opening_Form.refused.pdf` is referenced by the record but the file is not committed — **not verified**).

---

## (d) The smallest general engine change that would test it

**Change:** write the content-table row height with `w:hRule="exact"` instead of `w:hRule="atLeast"`, gated on the writer's own content floor.

* **File:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
* **Site:** the content-table row emitter, **lines 9778–9780**, inside the row loop of the table writer:

```java
inner.append("<w:tr>");
if (rowTwHere > 0) {
    inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw)
         .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");   // <- one token
}
```

  becomes `w:hRule=\"exact\"` (or `rowHeightTw` raised to `paraContentTw + ruleTwHere`, which the code already computes at **9729–9740**, and then declared `exact`).
* **Why the gate is free on this document:** `paraContentTw` is already a *floor* on `rowHeightTw` two lines above, and I measured the same quantity independently — **0 of 57 rows** in tables 400 and 407 have cell content taller than their declaration. So on this document `exact` at the declared height clips nothing that the writer believes is there.
* **Why it is the smallest test:** it is one attribute in one string, it changes no geometry, no text and no ink (the declared number is unchanged), and it is exactly the change the engine's *other* table path already made on a measured basis at line 4612. If Google's `atLeast` handling is the mechanism, page 10 disappears and the count goes 12 → 11 (and 11 → 10 once the carrier-run fix in §b.2 is also in the build).
* **How to measure it:** build, `soffice --headless --convert-to pdf` for the LibreOffice leg (must stay **9**), and `tools/p2w-bench/gpage.py --tag <tag> --suffix atleastexact --stems 041122-Account_Opening_Form,Account_Opening_Form_Fillable_filled` for the Google leg, then `gverify.py --report`, `pagecount.py`, and `regress.py --check` on the **full corpus** before anything is committed. `Account_Opening_Form_Fillable_filled` is the control: it is the same form with the same census, so a change that moves one and not the other has not found the construct.

**The diagnostic that tests the same hypothesis without touching geometry** (if the `exact` arm is judged too risky to build first): make the page-fit test charge what Google lays rather than what the file declares. The page test is `spacingTw(CharSequence)` at `DocxWriter.java:694` — its own comment: *"The height a written page occupies, read off its own XML … the flow's own before and line, summed down the page, must not exceed the paper — so it is measured on the page and not on the model that produced it."* Its `TRHEIGHT` branch (lines 721–723) sums the **declared** digits:

```java
} else if (startsWith(xml, TRHEIGHT, i)) {
    sum += digits(xml, i + TRHEIGHT.length());
```

For an `atLeast` row it should charge `max(declared, Σ cell w:before + w:line)` — the row's own content — which is Google's measured rule for `atLeast`. Note that `laidTw()` (`:109`, the 0.75 pt staircase) must **not** be used here: the repository measured that staircase on `hRule="exact"` rows only, and explicitly found it does **not** hold on `atLeast` rows (`08DEC-…`). Using it here would encode a law the same repository refuted.

---

## (e) What would prove the hypothesis wrong

1. **A build with `hRule="exact"` on these rows still renders 12 (or ≥ 10) pages on Google** while LibreOffice stays 9. Then the row-height declaration is not the mechanism and the surplus must be looked for in the carrier/mark family (§b.2, §b.3).
2. **The refused export shows page 10 is not row 33.** The record's `export` file is not in the repository, so I could not compare page 10's text to row 33's text; I matched on character count only (623 vs 624, Δ1; 135 vs 143 words, Δ8). If page 10's text is in fact row 20 of table 400 or body child 160, the surplus is on page 7 or page 3, not page 8, and the ranking in §b is wrong.
3. **A build in which every cell paragraph's mark states `w:sz="2"` also renders 12.** Then the mark's line box, not the `atLeast` declaration, is what Google re-derives, and the fix belongs at the paragraph-mark emitter, not at the `hRule`.
4. **LibreOffice's page count changes when `exact` is written** (9 → more, or content visibly clipped). Then the writer's content floor is wrong on some row — i.e. some cell's content really is taller than its declaration — and the change is clipping, not testing.
5. **`gpage.py` on the `exact` arm reports 12 while `pagecount.py` reports 0 refused** — i.e. the store and the render disagree. That would mean the measurement, not the construct, moved, and nothing may be concluded.

---

## Appendix — commands that produced this report

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS          # read-only clone
unzip -o /scratch/work/CS/probe-docx/041122-HEAD-268e6cef.docx -d /scratch/work/X
# sha256(word/document.xml) == eb49bacc… == gverify docxml     -> the measured artifact
# lxml census: body children, page breaks, sectPr, anchors, txbx, trHeight/hRule, cantSplit
# per-declared-page flow/all word and char counts (txbxContent excluded for "flow")
# per-row declared trHeight vs per-cell max(w:before + w:line) for tables 400 and 407
# 580-680 char scan over every body child and every table row   -> row 33 of table 407
# PyMuPDF on benchmarks/realworld/*.pdf                          -> source per-page census
# grep/sed on DocxWriter.java: laidTw call sites, spacingTw(), 4610-4612, 9778-9780
```

**Nothing in the repository was modified.** `git status` in `/scratch/work/CS` is clean; no branch, file, check, detector or corpus row was touched.
