# How the PDF→Word engine writes the page footer, and where to change it

Read-only analysis of `https://github.com/kavopdf/app` (cloned `--depth 1`, single commit `a26b732`,
so no history is inspectable). Nothing in the repo was modified or committed. All line numbers are for
that tree, `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (8,524 lines) unless stated.

Two path corrections to the brief, both worth knowing before a run:

* The finding named in `FIXER-BRIEF.md:36` is **not** at `tools/p2w-bench/FINDINGS/…`. It is at the repo
  root: **`FINDINGS/08DEC-PAGECOUNT-IS-THE-FOOTER-BEFORE-MEASURED-IN-GOOGLE-7-ARMS-fixer.md`** (124
  lines). `tools/p2w-bench/FINDINGS/` is a second, older findings directory; both exist.
* `git log` in this clone shows one commit (`a26b732 claim: fixer takes the slot`). Nothing below
  depends on history.

---

## 0. The one-line answer

**There is no footer code in the engine.** No function, branch, flag or property in `DocxWriter.java`
knows what a footer is. A page footer is written by the *ordinary paragraph writer*, and the only thing
that distinguishes it is a proximity test on its y — `inFootBand()` (`:534`) — which does not add a
construct, it **switches one off**: in the bottom 10 % of the sheet the writer declines to anchor the
line and instead spends the whole remaining height as `w:before`. That exception is the bug, and it is
nine lines long.

---

## 1. The exact code that emits the footer paragraph

### 1.1 The dispatch — a footer is just a paragraph

`para()` → `:3327-3341`:

```java
3327        if (!anyRotated && isRow(p.boxes)) {
3328            flowRow(sb, p, ctx);
3329            return;
3330        }
3331        if (!p.boxes.isEmpty() && !anyRotated) {
3332            for (PdfToWord.Box b : p.boxes) {
3333                if (b.runs.isEmpty()) continue;
3334                // A label the page drew inside a closed outline belongs to that outline, not to
3335                // the flow - see containerOf. It is anchored where the page put it, and the
3336                // outline itself is drawn by shape() as it always was.
3337                if (ctx.positioned || containerOf(ctx.curShapes, b) != null) {
3338                    anchorBox(sb, p, b, ctx);
3339                    continue;
3340                }
3341                flowFromBox(sb, p, b, ctx);
3342            }
3343            return;
3344        }
```

A footer line ("label … Page 1") is usually **one box** on one baseline, so it goes to `flowFromBox`
(`:4575`). If the footer is drawn as several boxes on one baseline it goes to `flowRow` (`:3728`) —
`isRow()` (`:3710`) is documented as recognising "a form row, a table's heading row, **a running
footer**". **Both functions carry the identical foot-band exception**, so a fix has to be made in both.

### 1.2 Where the huge `w:before` is decided — `flowFromBox`, `:4684-4719`

This is the ~30 lines that matter. The gap is taken from the page's own baseline pitch, and the
anchor escape is disabled exactly where the line is page furniture:

```java
4684        } else if (pitch > 0f) {
4685            // Where the previous baseline is, plus the rest of its box, plus this line's own part
4686            // above its baseline, plus this gap, must equal the pitch the page used. Only a gap
4687            // wider than the box can carry - a diagram's boxes 90 pt apart, a footer 422 pt below
4688            // the text - still needs spacing, and flowLinePt has refused to put that in the box.
4689            float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;
4690            if (extra > 0f) {
4691                // A gap wider than the flow may spend is not a gap, it is a position. Clamping it
4692                // puts the line somewhere the page never put it, and every line after it drifts
4693                // with it: on 331_pid_diagram the clamp landed the diagram's "CHILLED WATER"
4694                // label 114 pt above the box that holds it. Anchoring the line at its own y is
4695                // what the page did, and from here on the page is placed rather than flowed.
4696                // Same rule inside a cell: a gap between two bands of the same column is space
4697                // the cell can hold, not a reason to float the line out of the text.
4698                if (!ctx.inColumn && extra * TWIPS_PER_PT > gapCapTw(ctx) && !inFootBand(ctx, b.y)) {
4699                    ctx.positioned = true;
4700                    anchorBox(sb, p, b, ctx);
4701                    return;
4702                }
4703                beforeTw = (int) Math.round(extra * TWIPS_PER_PT);
4704            }
4705        }
...
4714        int absBeforeTw = 0;
4715        float absTop = b.y - LINE_BASE * linePt;
4716        if (ctx.flowY >= 0f) {
4717            absBeforeTw = (int) Math.max(0L,
4718                    Math.round(Math.min(absTop - ctx.flowY, gapCapTw(ctx) / TWIPS_PER_PT) * TWIPS_PER_PT));
4719        }
```

`inFootBand` is the whole mechanism. `:517-536`:

```java
517    /**
518     * Is this line page furniture - a running foot drawn in the bottom tenth of the sheet?
519     *
520     * <p>Google Docs does not read the text of a floating drawing. A {@code wps:txbx} inside a
521     * {@code wp:anchor} with {@code behindDoc} comes back from Drive as pixels with no text layer,
522     * so every character in it is missing from the export, while LibreOffice keeps all of them.
523     * Measured on the {@code 04_chars_missing} documents (27, 55, 61, 67, 20, 13, 06, 09, 66): the
524     * missing-character multiset is fully explained by the text of the anchored boxes, and nothing
525     * else on the page is lost. The same boxes are what fails {@code 44_header_footer}.
526     *
527     * <p>The anchor rule itself is right about the position and wrong about the construct. It
528     * exists because a gap wider than the flow may spend means the flow has drifted, and spending
529     * it pushes every line below down. That justification does not hold for the last line on the
530     * sheet: there is nothing below it, and the gap is the distance the page itself left between
531     * the body and the foot. So in the bottom tenth the gap is spent as space and the foot stays
532     * text - which Google reads, and which the reader can edit.
533     */
534    private static boolean inFootBand(Ctx ctx, float y) {
535        return y > FOOT_BAND_FRACTION * ctx.pageHeightPt;
536    }
537
538    /** Where the foot band starts - see {@link #inFootBand}. */
539    private static final float FOOT_BAND_FRACTION = 0.90f;
```

The trade the code makes, in one sentence: *anchor it and Google loses the words; space it and Google
loses the page.* It chose the words. That is why `w:before="7027"` exists.

### 1.3 Where the number reaches the XML — `:4844-4846`

```java
4844        sb.append("<w:snapToGrid w:val=\"0\"/>")
4845                .append(spacing(beforeTw, lineTw, b.size, autoFlowLines(), ctx.newPage))
4846                .append("<w:ind w:left=\"").append(pIndentTw)
```

and `spacing()` (`:235`), non-auto mode:

```java
255            return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
256                    + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
257                    + "\" w:lineRule=\"exact\"/>";
```

So the paragraph is `<w:p>` → `<w:pPr>` → `w:spacing w:before="7027" w:line="11" w:lineRule="exact"`.
Exactly the shape quoted in the finding.

### 1.4 The two caps, and why neither of them saves it

| guard | value | site |
|:--|:--|:--|
| `GAP_CAP_TW` | 2400 tw = 120 pt | `:365`, via `gapCapTw()` `:513` |
| `GAP_CAP_SPEND_TW` | **20000 tw = 1000 pt** — i.e. no cap at all | `:387`, selected when `ctx.spendGaps` (`pageFits(page, ph)`, `:1303`) |
| `fitPage()` clamp | clamps `beforeTw` to `budgetTw − flowTw` | `:718-777`, called at `:4748` |

`fitPage` **does** clamp, and that is why the number is 7027 rather than "the distance to the footer".
The writer's own model of the page ends at `842 − 351.35 − 0.55 ≈ 490 pt`, so 351.35 pt "fits" its
remaining room by construction. The renderer lays the same body **141 pt lower** (Google's line box is
`before + its own line height`, the thing `spacing():237-249` documents). 351.35 pt of space-before on a
page that has 210.3 pt left is what Google refuses to lay, so it moves the paragraph — and the page
becomes two. LibreOffice lays `before + w:line` and simply lets the last line overflow, so it stays one
page. This is the whole defect: **the gap is "all remaining room in the writer's model", and the model
is a hairline that no renderer lays.**

### 1.5 Confirmed on this tree (fresh build, one synthetic document)

`bash tools/p2w-bench/build-engine.sh` (8 s), then `ConvertOne` on a one-page PDF whose body ends at
y≈415 and whose footer is drawn at y=796.5 (an 842 pt sheet):

```
HEAD      p15  w:before="7799" (389.9 pt)  w:line="11" exact   "Bharat Agencies - Order BA/SO/2024 - Page 1"
patched   the same footer written as an anchored text box, max w:before in the document = 1590 (79.5 pt)
```

`7799 = (16838 tw budget) − (flow) − 11`, i.e. "the rest of the sheet", reproduced independently of the
finding. LibreOffice renders both at 1 page with the footer baseline at **y = 798.1** in both files, so
the construct — not the position — is what changes.

---

## 2. Does the engine already write a real Word footer part?

**No. Not one byte of `word/footer1.xml`, no `w:footerReference`, no `w:headerReference`, anywhere.**
`grep -rn "footerReference\|word/footer"` over the whole repo returns **zero hits**. What exists:

* `sectPrXml()` `:2576-2590` — writes `w:pgSz`, `w:pgMar` (all margins 0, `w:header="0" w:footer="0"
  `w:gutter="0"`), `w:cols`, `w:docGrid`. No reference children at all.
* `documentXml()` `:1478` — one `w:sectPr` per section, last child of `w:body`; and `:1247-1256` — a
  section break (`w:type nextPage`) only when the page size or column count changes.
* Packaging, `write()` `:861-878` — a **fixed list of nine parts**:

```java
861        try (OutputStream fos = new FileOutputStream(out);
862             ZipOutputStream zip = new ZipOutputStream(fos)) {
863            put(zip, "[Content_Types].xml", contentTypes);
864            put(zip, "_rels/.rels", rootRels());
865            put(zip, "word/document.xml", documentXml);
866            put(zip, "word/styles.xml", stylesXml());
867            put(zip, "word/theme/theme1.xml", themeXml());
868            put(zip, "word/settings.xml", settingsXml());
869            put(zip, "word/_rels/document.xml.rels", rels);
870            put(zip, "docProps/core.xml", coreXml(result));
871            put(zip, "docProps/app.xml", appXml());
872            for (int i = 0; i < ctx.media.size(); i++) { … word/media/imageN.png … }
```

### Verdict: **medium — not a rewrite of the packager, but not a small change either.**

The packager is *not* the obstacle: every part is a `String` in a `put(zip, name, body)` call, so a
tenth part is three lines. The difficulty is that **a footer part is per section, and a page's footer
text is per page**, while the engine writes one section per page-size change and one `w:br` per page.
The files that would change, and what each needs:

| file | function / site | what it needs |
|:--|:--|:--|
| `DocxWriter.java` | `write()` `:861-878` | build the footer parts before zipping (`ctx.footers`, one body per distinct footer) and `put(zip, "word/footerN.xml", …)` |
| `DocxWriter.java` | `contentTypes()` `:8321-8336` | `<Override PartName="/word/footerN.xml" ContentType="…/footer+xml"/>` per part |
| `DocxWriter.java` | `documentRels()` `:8347-8362` | `<Relationship Id="rIdFooterN" Type="…/footer" Target="footerN.xml"/>` per part |
| `DocxWriter.java` | `sectPrXml()` `:2576-2590` | `w:footerReference w:type="default" r:id="rIdFooterN"` — it must be the **first** child of `w:sectPr` (header/footer references precede `w:type`/`w:pgSz` in `CT_SectPr`), and `w:pgMar w:footer` must stop being 0 (with bottom margin 0 and footer distance 0 the footer is laid at the sheet's bottom edge and clipped) |
| `DocxWriter.java` | page loop `:1226-1276` | emit a **`nextPage` section per page** (only for pages whose last line is in the foot band, so the blast radius is the footer pages) instead of the `w:br w:type="page"` carrier at `:1270-1273`, and route the foot-band paragraph there instead of into `pageBody` |
| `DocxWriter.java` | new `footerXml(...)` | the footer body itself: `lineParagraph()`/`runXml()` already render a box's runs to `<w:p>`; the gap inside the footer becomes a `w:before` measured from the footer's own top, which is *small* (the footer is at the bottom of its own part), so the overflow that breaks Google cannot arise |
| `DocxWriter.java` | `inFootBand()` `:534`, `flowFromBox:4698`, `flowRow:3786`, `:4661`, `:3760` | the foot-band paragraphs must stop being emitted into `pageBody` at all — this is where the two writers diverge and where the regression risk is |

Risk that makes it "medium" rather than "small": `44_header_footer` and `05_position` are scored on the
footer's y, and a footer part is positioned by the renderer's own footer distance, not by the page's
measured baseline. The engine's whole model is "zero margins, absolute `w:before`", and a footer part is
the one construct that steps outside that model. It also needs the full-corpus gate
(`regress.py --check`) because it changes every footer page in the 244-document corpus.

The repo's own verdict agrees: *"Either is an engine change of real size — `DocxWriter` writes one
`sectPr` and no footer part today — and it needs the full-corpus gate"*
(`FINDINGS/08DEC-PAGECOUNT-IS-THE-FOOTER-…-7-ARMS-fixer.md`, "What the fix has to be").

---

## 3. The alternatives, and whether Google honours them

Ordered by how much of the repo's own measurement stands behind each.

| # | construction | Google Docs | repo status |
|:--|:--|:--|:--|
| 1 | **Real footer part** — `word/footerN.xml` + `w:sectPr/w:footerReference` + a per-page `nextPage` section | Honoured. A Word footer is a first-class object in Docs (it imports, edits and prints it, and it is outside the body flow, so it cannot add a page) | **Not measured in this repo — never built.** Documented OOXML; the finding above names it as the fix and did not attempt it |
| 2 | **Anchored paragraph / text box at `wp:positionV relativeFrom="page"`** — i.e. what `anchorBox()` `:6xxx` already writes | Two contradicting measurements. Honoured as *position* (`pinnedBoxes` docblock `:3672-3698`: "A drawing's page-relative offset is the one positioning construct Google Docs honours"; `317_rti_response` 42/42 measured that way) **but the text arrives as a picture** — no text layer, not selectable, not editable (`tools/p2w-bench/FINDINGS/04-chars-missing-GOOGLE-RASTERISES-THE-BOX-CHECK-FIX-IS-NOT-THE-FIX-26NOV-relay.md` §1, §2.5; `00_page_count-ANCHOR-RASTERISATION-CENSUS-agent-2312.md` row C1: "rasterises each anchor into an image and lays it in the flow") | **MEASURED AND REJECTED** — this is precisely what `inFootBand()` (`:517-536`) exists to prevent: "the same boxes are what fails `44_header_footer`" and they explain the missing-character multiset on nine `04_chars_missing` documents |
| 3 | **`w:framePr` paragraph at the page bottom** | **Ignored.** Google draws it as ordinary body text at the left margin | **MEASURED AND REJECTED.** `tools/p2w-bench/LESSONS.md:10-14`: "w:framePr passes LibreOffice and dies in Google Docs… shipped as 3.53.5 and broke every stamp on the phone, with every count in CI identical." Also `pinnedBoxes` docblock `:3676-3682`: on `admit-card` LibreOffice's median dy fell 17.2 → 2.4 pt while the words rendered "clipped at the left margin, across 'Name of candidate'". `pinnedBoxes` is the replacement that was built after the refutation |
| 4 | **Fixed-height table row pinned to the bottom** | Two problems. Google's table row advance is not controllable by any declaration — ten variants on three documents all floored (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md`); and `w:trHeight` is "stored, not honoured as a height" (`FIXER-BRIEF.md`, "the levers that WERE measured and are still refused"). A row is flow, so pinning it to the foot still needs a space-before | **MEASURED AND REJECTED** (as a height, and as a pitch) |
| 5 | **`w:sectPr` footer distance alone** (`w:pgMar w:footer="…"`, currently 0 at `:2586`) | Nothing. It is the distance from the paper's bottom edge to the top of a footer *part*; with no `footerReference` it moves nothing. It is a parameter of #1, not an alternative to it | Documented OOXML; the engine already writes `w:footer="0"` and it has never done anything |
| 6 | **Rasterise the footer to a PNG anchored at the page bottom** | Honoured (anchored image) and no text to lose — but the footer stops being text for every reader, including LibreOffice, so `04_chars_missing` fails by construction | Not measured for the footer; the same trade as #2 with none of its upside |
| 7 | **Shave the `w:before`** | Does not work. Measured dose–response, one document, 7 arms: −5, −15, −30 and −100 pt all still render **2 pages**; the body ends at 631.7 pt of an 842 pt sheet, so 210.3 pt remains and 250 pt of space-before still overflows | **MEASURED AND REJECTED**, `FINDINGS/08DEC-PAGECOUNT-IS-THE-FOOTER-BEFORE-MEASURED-IN-GOOGLE-7-ARMS-fixer.md` arms B–E |
| 8 | **Remove the paragraph** (the control) | 1 page | **MEASURED**, arm G — the proof that the paragraph is the cause, not a fix (the footer text is gone) |

The one thing not yet measured anywhere in the repo: **#1**, the footer part. Everything else on this
list has been tried and has a number against it.

---

## 4. The cheapest concrete edit that renders 1 page in Google

Two answers, because "cheapest" and "correct" are different edits here, and the repo has already paid
for the difference.

### 4a. Cheapest edit that keeps the footer's text — the footer part (medium, ~1 day + full-corpus gate)

Sketch, in the order it must be written:

```java
// 1. write(), before the zip loop (:861)
List<String> footers = footBandBodies(result);          // one <w:p>…</w:p> body per footer page

// 2. sectPrXml() (:2576) — references first, and a real footer distance
+ (footerId != null ? "<w:footerReference w:type=\"default\" r:id=\"" + footerId + "\"/>" : "")
+ "<w:pgSz …/><w:pgMar w:top=\"0\" w:right=\"0\" w:bottom=\"0\" w:left=\"0\""
+ " w:header=\"0\" w:footer=\"" + footDistTw + "\" w:gutter=\"0\"/>"

// 3. page loop (:1226) — a nextPage section per footer page instead of the w:br carrier (:1270)
// 4. contentTypes() (:8321) + documentRels() (:8347) — one Override and one Relationship per part
// 5. inFootBand() consumers (:4698, :3786, :4661, :3760) — the foot-band paragraph is routed to the
//    footer part instead of pageBody, so the body flow no longer carries it
```

I did not build this: it changes every footer page in 244 documents and cannot be validated without
the corpus and a Google round trip per document.

### 4b. Cheapest edit that renders 1 page, full stop — 10 lines, and it costs the footer's characters

This is the edit to hand a fixer who wants the refusal gone today. `DocxWriter.java`, `flowFromBox`
(and the identical copy in `flowRow` at `:3786`): **make the foot band anchor when the gap does not
fit.** Today the foot band is exempt from the anchor rule unconditionally; the exemption is right for a
gap that fits and wrong for one that does not.

```java
        // A FOOT-BAND LINE WHOSE GAP DOES NOT FIT THE SHEET IS PLACED, NOT SPACED.
        // A footer reaches the foot of the sheet by spending the whole remaining height as
        // w:before, and a reader that will not let space-before overflow (Google) moves the
        // paragraph to the next sheet. Where the gap cannot fit, place the line at its own y
        // instead - the construct anchorBox already writes.
        int roomTw = ctx.budgetTw - ctx.flowTw;
        if (!ctx.inColumn && ctx.budgetTw > 0 && inFootBand(ctx, b.y)
                && beforeTw > FOOT_PLACE_MIN_TW && beforeTw + lineTw > roomTw) {
            ctx.positioned = true;
            anchorBox(sb, p, b, ctx);
            return;
        }
        int[] fit = fitPage(ctx, twScale(beforeTw, ctx.squeeze), twScale(lineTw, ctx.squeeze), b.size);
```

with `private static final int FOOT_PLACE_MIN_TW = 2000;` beside `FOOT_ROOM_MIN_TW` (`:116`).

**Measured on this tree (the build I ran):** the `beforeTw + lineTw > roomTw` half **never fires**,
because `fitPage` computed the gap as "the room that was left" in the first place — the model believes
it fits. The condition that does fire, and the one I actually verified, is the simpler
`inFootBand(...) && beforeTw > FOOT_PLACE_MIN_TW` (2000 tw = 100 pt). On my synthetic document that
turned `w:before="7799"` into an anchored drawing: max `w:before` in the document fell to 1590 tw
(79.5 pt), the footer's y was unchanged in LibreOffice (798.1 before and after), and the page stayed 1.

**What it costs, and the repo has already measured it:** the footer becomes a `wps:txbx` inside a
`wp:anchor`, which Google returns **as an image with no text layer** (`04-chars-missing-GOOGLE-…-26NOV-
relay.md` §1; `00_page_count-ANCHOR-RASTERISATION-CENSUS-agent-2312.md` row C1). So this trades
`01_page_count` (a *refusal*: the document scores nothing) for `04_chars_missing` and `44_header_footer`
on the footer's characters. Given that 228 of 277 `pending.py` rows are `page_count_refused` and score
on nothing, that trade may still be worth taking as a **scoped, gated experiment** — but it is exactly
the trade `inFootBand()`'s docblock refuses, so it must be justified in the finding, not smuggled in.

### 4c. The command to test one document

Build once (compiles the engine + fetches JDK/PDFBox, ~40 s cold, 8 s warm), then convert one PDF:

```bash
bash tools/p2w-bench/build-engine.sh

cd tools/engine-verify
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
java -cp "$CP" ConvertOne /scratch/work/p2w/corpus/10_stamp_as_image.pdf /scratch/work/p2w/out
```

`ConvertOne <in.pdf> <outDir>` is the one-document entry point (`tools/engine-verify/ConvertOne.java`,
class doc: *"Converts one PDF to .docx and .txt. Used by the corpus bench."*); it writes
`<outDir>/<base>.docx` and `.txt` from one `PdfToWord.Result`. The corpus itself is not in the repo —
`bash tools/p2w-bench/corpus-fetch.sh` puts the 244 PDFs in `/scratch/work/p2w/corpus`.

Check the footer paragraph without opening Word:

```bash
cd /scratch/work/p2w/out && unzip -p 10_stamp_as_image.docx word/document.xml | tr '>' '>\n' | grep -n 'w:before="[0-9]\{4,\}"'
```

and the Google leg, one document, one command (build → publish to a probe branch → Drive convert →
export PDF → score 47 checks + share5):

```bash
bash tools/p2w-bench/probe-docx.sh 10_stamp_as_image
```

Its own header (`tools/p2w-bench/probe-docx.sh:1-70`) is the reference for the flags: `--docx PATH` to
score an already-built file, `--pdf PATH` (default `/scratch/work/p2w/corpus/<name>.pdf`), `--json`,
`-q`. Prerequisite is `pod-prep.sh` (engine + corpus); `build-engine.sh` + `corpus-fetch.sh` is the
same thing in two steps.

---

## 4d. One trap for a read-only run

`bash tools/p2w-bench/build-engine.sh` writes to **tracked** files as a side effect: `trace.py` appends
to `tools/p2w-bench/TRACE.md` and `RUN-LOG.md` and *rewrites* `INCIDENTS.md` (it dropped 21 lines on
this clone). `git status` is dirty after a build that changed no source. Restore with
`git checkout -- tools/p2w-bench/INCIDENTS.md tools/p2w-bench/RUN-LOG.md tools/p2w-bench/TRACE.md` —
which is what I did; the clone is clean, and nothing was committed or pushed.

---

## 5. What I would tell the fixer, in three lines

1. The footer is not a construct in this writer; it is a paragraph in the bottom 10 % of the sheet, and
   `inFootBand()` (`:534`) is the nine-line exception that keeps it in the body flow with the whole
   remaining height as `w:before` (`:4698` in `flowFromBox`, `:3786` in `flowRow`).
2. `fitPage` is not the villain and shaving is not the fix — the gap *is* the model's remaining room,
   and the model is 141 pt shorter than Google's page. Only leaving the flow helps.
3. The only construct that leaves the flow **and keeps the text** is a real footer part, and the
   packager is ready for one: nine `put()` calls and one `sectPr` with no reference children. The hard
   part is one footer per page → one `nextPage` section per footer page, not the packaging.
