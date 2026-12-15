# The spilled line is (a): an ordinary flow paragraph. `footPart()` declines it at the gap floor — and moving it into a real footer part does NOT give the page back

**15 Dec 2026 · read-only analysis · engine `514ec5c664d0e998` (tree HEAD `a74b7d34116c2a75`) ·
nothing edited, nothing reverted, nothing uploaded, no engine source touched**

## The question

On `78_mixed_english_devanagari_line` the engine writes a document that LibreOffice renders as **2
pages from a 1-page source**, and the line that spills is the footer text

    कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९

Is that line written **(a)** as an ordinary flow paragraph at an absolute gap from the bottom of the
sheet, or **(b)** into the section's footer part via `footPart()`?

## The answer

**(a). It is an ordinary body paragraph, the last top-level `w:p` before `<w:sectPr>`, placed by its
own `w:before`. There is no `word/footer*.xml` in the package and no `w:footerReference` anywhere in
`word/document.xml`. `footPart()` never fires on this document.**

The paragraph is emitted by the page-flow writer `DocxWriter.flowFromBox(...)` — declared at
`DocxWriter.java:6283` — at **lines 6557 (`sb.append("<w:p><w:pPr>")`) and 6587 (the
`spacing(beforeTw, lineTw, b.size, autoFlowLines() || ctx.autoPage, ctx.newPage)` call)**, with the
run text written by the `runXml` loop that follows at 6593-6597. The spacing element itself comes from
`spacing()` (`DocxWriter.java:285`), auto branch, return at **354-355**. The section properties are
appended after it by `documentXml()` (`:1982`) at **lines 2778-2779**.

The function that *would* have moved it — `footPart()`, declared at **`DocxWriter.java:2830`** — is
called once, at **2784-2786**, gated by `-Dp2w.nofootpart` (`:2784`) and by a single-page-source test
(`:2782`). It is the function that *does* write a real footer part on other documents: it builds the
part at **2909-2910** (`ctx.footXml` = `w:ftr`), removes the paragraph from the body and inserts
`<w:footerReference w:type="default" r:id="rIdFtr1"/>` into `w:sectPr` at **2911-2915**, and rewrites
the section's `w:footer` distance at **2916-2920**; the part is then written to disk as
`word/footer1.xml` in `write()` at **1569** (rels and content types at 1561-1562). So `footPart()`
does not "rewrite the paragraph's position" — it moves the paragraph **out of the flow into a real
`word/footer1.xml`** and gives the section a footer distance. It simply did not run here.

## 1. What was run, in order

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/jdk-fetch.sh          -> java at /scratch/work/.p2w-jdk/jdk/bin/java
bash tools/p2w-bench/build-engine.sh       -> "engine built - ConvertAll ready (7s)"
bash tools/p2w-bench/corpus-fetch.sh       -> "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing"
python3 tools/p2w-bench/corpus-slice.py --only 78_mixed_english_devanagari_line
  -> 1 converted, 0 failed in 1 s
     /scratch/work/p2w/out/78_mixed_english_devanagari_line.docx
python3 -c "corpus_convert.engine_now()"   -> 514ec5c664d0e998
```

Render (LibreOffice, one call, PyMuPDF page count):

```
soffice --headless --convert-to pdf --outdir /scratch/work/lo78 <the .docx>
  -> 2 pages.  page 1: 25 text blocks, ink y=55.2 .. 815.3 of 841.9
               page 2: 1 block, "कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९", y=55.2 .. 66.2
```

The engine's own charge for that page, from `-Dp2w.debugFlow=1`:

```
AUTOPAGE exact=14659 google=22316 extra=7657 budget=16836 auto=14386
FLOW page=1 flowTw=14659 budgetTw=16836 overTw=-2177 needTw=14659 writtenTw=14386
AUTOPAGE-FINAL spacing=13304
FLOWDOC 78_mixed_english_devanagari_line.docx fitted=0 broke=0
```

The engine believes the page **fits by 2177 tw (108.9 pt)** and writes no shave and no break. This
reproduces the `-Dp2w.debugFlow` line the 15 Dec LO audit recorded for the same document
(`tools/p2w-bench/FINDINGS/15DEC-LO-REFUSALS-AND-THE-NARROWED-FLOORED-LINE-Onyx-Node.md` §2), digit
for digit, on a different engine tree.

## 2. The XML evidence, as it is on disk

`unzip` of the converted `.docx`:

```
[Content_Types].xml      _rels/.rels            docProps/app.xml   docProps/core.xml
word/document.xml        word/settings.xml      word/styles.xml    word/theme/theme1.xml
word/_rels/document.xml.rels
```

**No `word/footer*.xml`. `grep -c 'w:footerReference' word/document.xml` = 0.**

The last three top-level paragraphs of the body, quoted verbatim (whitespace kept), then the section:

```xml
...<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
w:before="277" w:after="0" w:line="240" w:lineRule="auto"/><w:ind w:left="1250" w:right="0"
w:firstLine="0"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="NotoSansDevanagari" .../><w:sz w:val="22"/>
<w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">मुख्य अनुवादक</w:t></w:r></w:p>
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
w:before="277" w:after="0" w:line="240" w:lineRule="auto"/><w:ind w:left="1250" w:right="0"
w:firstLine="0"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="NotoSansDevanagari" .../><w:sz w:val="22"/>
<w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९</w:t></w:r></w:p>
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1082" w:right="0" w:bottom="0" w:left="0"
w:header="0" w:footer="0" w:gutter="0"/><w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr>
</w:body></w:document>
```

(The paragraph above it is `मुख्य अनुवादक`, and its own `w:before` is the same 277 — that is the
paragraph whose ink ends at y=815.3 on the render.)

Read off that: the footer string is a `<w:p>` in the body flow, its own gap is `w:before="277"`
(13.85 pt), the section has **no** `w:footerReference`, `w:footer="0"`, and `w:bottom="0"`. The sheet
is 16838 tw tall (841.9 pt).

## 3. Which guard in `footPart()` declines it, and the arithmetic

`footPart()` is reached on this document (one source page: `:2782` passes; `-Dp2w.nofootpart` unset).
It returns the document unchanged at **line 2854**:

```java
// DocxWriter.java:2852-2854
// the foot band: the same 0.90 of the sheet inFootBand() uses, and the same floor the
// 10 Dec arms used so that a body line 41 pt down the sheet is never taken for a foot line
if (before < (int) (0.04 * pageHeightTw)) return xml;
```

`before` = 277 tw; `(int)(0.04 * 16838)` = **673 tw** (33.7 pt). 277 < 673, so the transform returns
the document exactly as it was written. Every other guard is satisfied and none of them can be the
one that fired:

| guard | line | this document | fires? |
|---|---|---|---|
| page break present (`<w:br w:type="page"/>`) | 2831 | absent (grep = 0) | no |
| no `w:sectPr` / no top-level paragraph | 2833-2843 | 31 top-level paragraphs | no |
| nothing after the foot line may carry text | 2846-2848 | the foot line is the last `w:p` | no |
| **gap floor `before < 0.04*pageHeightTw`** | **2854** | **277 < 673** | **YES — returns here** |
| body must not be emptied | 2858-2862 | 30 text-bearing paragraphs above | passes |
| body box must end above the footer top | 2895 | not evaluated | — |
| line must not be the only user of a face | 2900 | not evaluated | — |
| must land in the foot band (0.90) | 2906 | not evaluated | — |

Two independent checks that line 2854 is the exit, not an earlier one:

1. **The `-Dp2w.tracefoot` print at 2881-2883 never appeared.** That `System.err.println("FOOTPART
   ...")` sits *downstream* of every guard up to 2862, so its silence places the return at or above
   2862, and the table above leaves only 2854.
2. **`-Dp2w.nofootpart=1` produces a byte-identical package.** All nine parts, hashed, are the same
   (`document.xml`, rels, content types, styles, settings, theme, both `docProps`): running the
   transform and not running it gives the same file, so on this document `footPart()` is a no-op.

The 277 is itself a product of the auto rewrite, which is why the proxy test is misleading here. The
construct is `before' = before + line - AUTO_LINE_EM*size*20` (`spacing()`, `:285-355`), so 277 tw
under-states the page's own pitch. Measured by re-running the conversion with `-Dp2w.autoEm=2.15`:
the same paragraph is then written `w:before="57"` — exactly 220 tw less, 1.0 em of an 11 pt run. So
the pitch the page drew above the foot line is 277 + 253 = **530 tw = 26.5 pt**, and the exact-model
`before` was **517 tw = 25.85 pt** — still under the 673 tw floor, so the guard's answer would not
have changed without the rewrite either.

## 4. Why the guard is the wrong question — the line's absolute position is inside the band the code itself defines

The engine already has the right test, and it is the one `footPart()` applies *after* the gap floor:

```java
// DocxWriter.java:617-621
private static boolean inFootBand(Ctx ctx, float y) { return y > FOOT_BAND_FRACTION * ctx.pageHeightPt; }
private static final float FOOT_BAND_FRACTION = 0.90f;
```

| measurement | twips | fraction of the 16838 tw sheet |
|---|---|---|
| the foot band's own start (0.90) | 15154 | 0.900 |
| this line's ink, top (804.3 pt) | 16086 | 0.955 |
| this line's ink, bottom (815.3 pt) | 16306 | 0.968 |

The line is 5.5 % of the sheet **inside** the foot band by the code's own definition, and it is the
last text-bearing top-level paragraph, and nothing after it carries text — i.e. it satisfies every
*semantic* test `footPart()` asks. It fails only the **proxy**: `w:before >= 4 % of the sheet`, which
conflates "there is a big gap above this line" with "this line is near the bottom of the sheet". Those
are the same thing on a page that ends early (which is the case the floor was written for: a body line
41 pt down the sheet), and they are different things on a page whose body already reaches y=815. A
foot line's identity is its **y**, not the size of the gap that reaches it.

## 5. Would (b) have fixed the page? No — measured, and it is the failure mode `footPart()`'s own comment describes

Three surgical edits to a **copy** of the emitted `.docx` (the engine and the tree are untouched),
each re-rendered with the same `soffice`:

| surgery on a copy of the emitted `.docx` | LO pages | what the render shows |
|---|---|---|
| none (the file as the engine wrote it) | **2** | p1 ink 55.2–815.3; p2 holds only the footer line at 55.2 |
| **(b) the line moved into a real footer part** — `<w:p>` removed from the body, `word/footer1.xml` + rels + content type added, `w:footerReference` first child of `w:sectPr`, `w:footer` distance 277 tw, `w:before` zeroed | **2** | p1 footer lands correctly at 814.8–825.8 … **and the body's own last line `मुख्य अनुवादक` is pushed to p2** at 55.2 |
| (b) again at `w:footer` distance 400 tw | **2** | same: footer at 819.6, body line still on p2 |
| the line's own gap zeroed, `w:before="277"` → `"0"`, everything else as written | **1** | p1 ends 815.3, footer line fits under it |
| the 10 floored paragraphs `w:line="13" w:lineRule="auto"` → `"exact"` | **1** | the 15 Dec LO audit's §3c surgery, reproduced here |

So the footer-part transform — the exact thing `footPart()` does on 56 other documents — does **not**
give this page back. It places the footer where the page drew it and then takes the body's last line
instead, which is the hazard written into the code at `:2872-2895` (`302_radiology_report`: "a footer
costs the body its own height, measured from the page's bottom … the line is pushed to a second page,
the whole defect this transform exists to remove, reintroduced"). The body here ends at 815.3 of
841.9, i.e. 26.6 pt from the paper's edge, and a footer needs more than that.

The page is over by **less than 277 tw (13.85 pt)**: zeroing that one gap alone returns it to one
page, and the floored-line unit correction returns it to one page as well. Both are sufficient; the
document is sitting on the edge, and the spilled line is the last line, not the reason the page is
over. That is why the LO-only refusal on this document is already attributed and cleared by
`15DEC-LO-REFUSALS-AND-THE-NARROWED-FLOORED-LINE-Onyx-Node.md` §3c/§4 (10 floored paragraphs at
`w:line="13" w:lineRule="auto"`, LO clamps a proportional spacing to half a line = 7.50 pt), and it is
consistent with the arm table in `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`
row 52 ("13 of 15 never reach the guard"), which this document now has a named reason for.

## 6. The general rule, and whether the code already has it

**Proposed rule.** *A foot line belongs inside the bottom margin, never in the flow; and whether a
line is a foot line is decided by its absolute y on the sheet (`inFootBand`, 0.90 of the sheet), never
by the size of the gap above it.*

- The **placement** half of the rule the code already has: `footPart()` (`:2830-2921`) moves the
  paragraph into `word/footer1.xml` and gives the section a `w:footer` distance, and it applies the
  absolute-position test at `:2906`. On this document that half is correct in principle but cannot
  pay: measured above, it trades the footer spill for a body spill.
- The **identification** half is where the code is wrong: `:2854` tests `w:before`, a proxy, instead
  of `inFootBand()`/`ctx.footBottomPt`, which is the same function the rest of the writer uses
  (`:5418`, `:5445`, `:6402`, `:6439`) to decide whether a large gap is page furniture or a real gap.
  On a page whose body reaches the paper's bottom edge the two tests disagree, and the proxy wins by
  declining. A general correction is to replace `before < 0.04*pageHeightTw` with the band test the
  function already computes at 2869-2876 (`ctx.footBottomPt` / `spacingTw` fallback) — but it must be
  measured on the 56 documents the transform touches before it is written, because every document it
  newly reaches pays the footer-steals-the-body cost measured in §5.
- And the rule that actually closes **this** refusal is not about footers at all: a `w:line` under
  `lineRule="auto"` is 240ths of a line, not twips, so a floored paragraph declaring `w:line="13"`
  makes LibreOffice lay 7.50 pt where the page drew 0.65 pt. That is already measured and already
  attributed (15 Dec LO audit §3c/§4); this file adds nothing to it except a second, independent
  reproduction on a later engine tree.

## 7. What I could not verify

- **Whether the corrected guard alone would clear the document.** It would move the line (the band
  test passes: 16086-16306 tw against a 15154 tw band start), but §5 measures that the footer-part
  placement returns 2 pages on this body, so firing `footPart()` here would not close the refusal. I
  did not build the corrected guard — that is an engine change and this run was read-only.
- **`ctx.footBottomPt` on this document.** The `-Dp2w.tracefoot` line at `:2881` never printed, so
  the value the writer had for the flow's box bottom is not observable from outside; I used the
  render's own ink (804.3-815.3 pt) and the `spacingTw` fallback path at `:2869-2876` in reasoning,
  not a printed number.
- **Google's page count for this document.** Not measured here: no Drive upload, no `gpage.py` run.
  The store's rows are not mine. This document is recorded as an LO-only refusal
  (`tools/p2w-bench/ATTEMPTS.json:357`).
- **The exact LibreOffice line model** that decides the break. I read the ink boxes and the page
  count, not LO's internal layout: the last body line's ink ends at 815.3 and the footer's box needs
  ~13.85 pt + one line, which lands at or past 841.9, and LO breaks. That is an arithmetic account of
  the observed break, not a measured LO decision.
- **The other 55 documents `footPart()` touches** were not re-measured; §5 is about this document
  only.

## Files and hashes

```
engine tree            a74b7d34116c2a75667ee617b7c920d1a4896174
engine fingerprint     514ec5c664d0e998
converted .docx        /scratch/work/p2w/out/78_mixed_english_devanagari_line.docx
                       document.xml 16101 bytes, 31 top-level paragraphs, 0 w:footerReference
render                 /scratch/work/lo78/78_mixed_english_devanagari_line.pdf  (2 pages)
surgery copies         /scratch/work/surg/{a_before0,b_exactfloor,c_both,d_footerpart_277,d_footerpart_400}.docx
```
