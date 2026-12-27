# DOCUMENT-LEVEL FLOOR SCOPE — implementation reading of `DocxWriter.java`

Read-only study of `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` at HEAD (clone
`--depth 1` of `kavopdf/app`, 27 Dec 2026). Nothing modified, committed or pushed; nothing
uploaded. Governing doc: `tools/p2w-bench/OWNERSHIP.md`. Arm implemented:
`tools/p2w-bench/FINDINGS/27DEC-GATE-ATTEMPT-9-...-27DEC-fixer.md`.
**Not compiled or executed:** the sandbox has no JDK (`binary:java`/`javac` absent) and the repo
ships no PDFBox jars; every claim below is source reading. Line numbers are HEAD line numbers in
`DocxWriter.java` unless another file is named.

## 1. The exact write path

```
DocxWriter.write(Result, File)                        :1978
  Ctx ctx = new Ctx(); ctx.docName = ...              :1979-1980
  docSourcePages = result.report.pages                :1982   (static; read by autoScopeOk())
  censusOut()                                         :1983
  String documentXml = documentXml(result, ctx)       :1984   <-- the single call site
  links = linkPlan(result); applyLinks(...)           :1999-2000
  documentRels(ctx.media, ctx.footXml != null, links) :2001
  put(zip, "word/document.xml", documentXml)          :2010
```

`documentXml(Result, Ctx)` 2453 → page loop 2481 → `model.copyForWrite()` **2482** →
`pageBody(sb, page, ctx, pw, ph, secGap)` (declared 3894) called at **2644** (measuring), **2789**
(autoPage rewrite), **3337** (squeeze ladder ×3) → `columnPage` 3931 / `emitBlock` 4979 → `para`
5753 → `flowRow` 5787 / `flowFromBox` 5800 → `spacing` **347**.

The only four calls to `spacing(int beforeTw, int lineTw, float size, boolean auto, boolean
pageFirst)`: **6430** (`flowRow`, 6187) and **7471** (`flowFromBox`, 7114), both passing
`autoFlowLines() || ctx.autoPage`; 10871 and 11233 (table cells), passing `autoCellBoxes()`.

```
371  int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);
372  if ("advance".equals(System.getProperty("p2w.autoBox")) && autoScopeOk()) boxTw = 240;
383  long b = (long) beforeTw + lineTw - boxTw;    // the pageFirst term (~396) is added to b here
410  int lineOut = 240;                             // and can itself push b < 0
411  if (b < 0) { lineOut = (int) Math.max(1L, (long) beforeTw + lineTw); b = 0;
414              autoFloorHits++; }
417  ... w:before=b w:line=lineOut w:lineRule="auto"
```

`w:lineRule="auto"` is written from **one place in the file** (417); every other `lineRule` emitter
is `exact` (365, 369, 1941, 4830, 5241, 5562, 6491). Two facts make the design small:

* **In mode 1 the auto branch is reachable only through `autoFlowLines()`.** `ctx.autoPage` is set
  at exactly two places, 2767 and 3317, both inside blocks gated on `!autoFlowLines()` (2704, 2753;
  `keepAuto` 3316 needs `autoRewrote`, set only at 2767). So under `-Dp2w.lineRule=autoflow`,
  `autoFloorHits` counts only floors the autoflow construct caused. (In mode 2 cells also floor,
  10871/11233 — hence the scope below is gated on `LINE_MODE == 1`.)
* **`autoCellBoxes()` (344) is false in mode 1**, so cells and text boxes stay `exact`.

## 2. Can `documentXml()` be called twice on one `Result`, byte-identically?

**Yes — with a fresh `Ctx` and the two counters restored. The layout model is not mutated.**

* `documentXml` only *reads* `result.pages` (2481, 2752, 3590) and `result.report`; all per-page work is on `model.copyForWrite()` (2482). The rule is stated at 2476–2481: "EVERY EDIT THIS WRITER MAKES IS MADE HERE, ON A COPY … so a second consumer - the .txt writer, a second .docx write, a verifier - reads the page and not the tail of this writer's pass." `Page.copyForWrite` (PdfToWord.java:798–818) copies blocks, every `Para` (:214–231) and every `Shape` (5369); only `Run`/`Box` lists and `Table` objects are shared and no writer writes them (:797, 807–811). In-tree test: `tools/engine-verify/TestWriterIndependence.java`.
* **The page guard already re-runs `pageBody` on the same model** (2644, 2789, 3337) and undoes every side effect between runs — `ctx.media` truncated to `mediaMark`, `shapeSeq`/`anchorCount`/`flowCount`/`fitted`/`brokePage` restored, each outline's `consumed` restored (2638–2641, 2760–2767, 3330–3336). That is the proven precedent.
* **`Ctx` (2061–2345) holds all per-write mutable state**: `media`, `footXml`, `ticks`, `shapeSeq`, `anchorCount`, `flowCount`, `lastBaseline`, `flowY`, `flowBoxPt`, `newPage`, `flowTw`, `googleExtraTw`, `cellGrowTw`, `autoPage`, `squeeze`, `measuring`, `pageNo`, all `cen*`. It must be a **new** `Ctx`, not a field reset.
* **Mutable statics in the whole `engine` package: six, all in `DocxWriter`** (grep for non-final statics over `engine/*.java`): `autoFloorHits` 325 (written 414 — **no** output effect, "a count, never a branch", `FINDINGS/CONVERTALL-STATE-LEAK-6-DOCUMENTS-14DEC-agent.md:96`); `docSourcePages` 338 (written 1982 once per `write`, read only by `autoScopeOk()` 339–342 — same value for both passes); `anchorClamped` 424 (written 8958, read only by `anchorClampedHits()` 426); `CENSUS_OUT`/`TRACE_OUT`/`CENSUS_OPEN` 6969–6971 (diagnostic, opened **append** once per JVM, 6995–7016). Neither counter is ever reset in source, and `ConvertAll` converts all 244 PDFs in one JVM (`tools/engine-verify/ConvertAll.java:147–166`, single-threaded — no `Thread`/`Executor` there), so both are **JVM-lifetime running totals**. Any scope test must be a **delta**, never `autoFloorHits() > 0`.

**Reset between the two passes:** a new `Ctx` with `docName` re-set (1980 set it on the old one);
`autoFloorHits` and `anchorClamped` restored to a pre-pass-1 snapshot; `docSourcePages` left alone;
and, if census/trace properties are in use, pass 1's rows must be regarded as duplicated.

## 3. The patch

Pass 1 is the autoflow pass; if the XML it produced carries a floored paragraph, discard it and
re-run the whole document with the construct withheld. The withheld pass is byte-for-byte the
default pass, because `autoFlowLines()` and `autoCellBoxes()` are the only behaviour gates reading
`LINE_MODE` (every other use — 4867, 4871, 6885, 6919 — is inside a `System.err.println`). No third
construct is introduced. The switch goes on `Ctx`, not in a new static: every caller of
`autoFlowLines()` already has `ctx` in scope.

**A — field on `Ctx`, next to `boolean autoPage;` (2176):**

```java
        /** True while the DOCUMENT-LEVEL FLOOR SCOPE withholds the autoflow construct from this
         *  write (27 Dec): pass 2 of write(), when pass 1 carried a floored paragraph. */
        boolean autoFlowOff;
```

**B — replace line 343**, and add `ctx` at the six call sites **2704, 2753, 3143, 3207, 6430, 7471**:

```java
    private static boolean autoFlowLines(Ctx ctx) {
        return LINE_MODE != 0 && autoScopeOk() && !ctx.autoFlowOff;
    }
```

**C — the floored-fragment scanner, beside `autoScopeOk()` (after 342)**; the walk is
`loAutoDeficitTw`'s (962–990), `TBL_OPEN`/`TBL_CLOSE` 748–749, `LINE` 746, `indexOf` 1055, `digits` 1258:

```java
    /** FLOORED FRAGMENTS IN A WRITTEN DOCUMENT: top-level paragraphs the auto construct could not
     *  place without the floor, i.e. w:lineRule="auto" with w:line != 240 - the rule the 27 Dec
     *  measurement read off the arm's bytes (146 of 244 documents carry none). */
    private static int flooredFragments(CharSequence xml) {
        int n = 0, depth = 0, i = 0, len = xml.length();
        while (i < len) {
            if (startsWith(xml, TBL_OPEN, i)) { depth++; i += 7; }
            else if (startsWith(xml, TBL_CLOSE, i)) { if (depth > 0) depth--; i += 8; }
            else if (startsWith(xml, "<w:txbxContent>", i)) { depth++; i += 15; }
            else if (startsWith(xml, "</w:txbxContent>", i)) { if (depth > 0) depth--; i += 16; }
            else if (depth == 0 && startsWith(xml, "<w:p>", i)) {
                int end = indexOf(xml, "</w:p>", i + 5);
                if (end < 0) end = len;
                if (isFlooredPara(xml, i, end)) n++;
                i = end + 6;
            } else i++;
        }
        return n;
    }
    private static boolean isFlooredPara(CharSequence xml, int from, int to) {
        boolean auto = false; int line = -1, i = from;
        while (i < to) {
            if (startsWith(xml, "w:lineRule=\"auto\"", i)) { auto = true; i += 17; }
            else if (startsWith(xml, LINE, i)) { line = digits(xml, i + LINE.length()); i += LINE.length(); }
            else i++;
        }
        return auto && line >= 0 && line != 240;
    }
```

**D — in `write()`, immediately after line 1984:**

```java
        String documentXml = documentXml(result, ctx);
        // ---- DOCUMENT-LEVEL FLOOR SCOPE (27 Dec, -Dp2w.docScope=1) ----
        // The auto construct is a decision about ONE DOCUMENT: written only when no paragraph of
        // that document needed the floor (spacing(), 411-415). Measured 27 Dec: 146 of 244 carry
        // none; scoping to them turned 8 Google-clean, 18 gained a check, 1 lost one. The scope
        // was applied to the arm's bytes post-hoc - this is the same scope in the engine.
        if (LINE_MODE == 1 && "1".equals(System.getProperty("p2w.docScope"))
                && flooredFragments(documentXml) > 0) {
            int floorMark = autoFloorHits, anchorMark = anchorClamped;
            ctx = new Ctx();                   // every per-write field starts clean
            ctx.docName = out.getName().replaceFirst("\\.docx$", "");
            ctx.autoFlowOff = true;            // this pass is the default construct
            documentXml = documentXml(result, ctx);
            autoFloorHits = floorMark;         // the discarded pass is not this write's count
            anchorClamped = anchorMark;
        }
```

`ctx` is a plain local (1979, not `final`), so the reassignment carries to `Stats` (2004–2009),
`documentRels(ctx.media, …)` (2001) and the media loop (2019–2022): rels, `[Content_Types].xml` and
`word/media/imageN.png` all come from the pass whose XML is kept. Nothing reaches the
`ZipOutputStream` before 2005, so the discarded pass never touches the output file.

### Risks

1. **`ctx` must be replaced, not reused.** Reuse would append pass 2's images to the same `media` list (`picture()` appends; 2020 then writes every entry), keep pass 1's `footXml`, continue `shapeSeq`/`anchorCount`/`flowCount`, double `fitted`/`brokePage`. The page guard's mark/restore block (2638–2641) exists for the same reason; `new Ctx()` is the whole reset.
2. **The counters are JVM totals** (325, 424, never reset). Restoring them after the discarded pass keeps `autoFloorHits()` (421) honest; otherwise it reports pass 1's floors for a document emitted without the construct.
3. **Census/trace duplication.** The streams are append-mode, opened once per JVM (6999–7016), so with `-Dp2w.census`/`-Dp2w.traceLines` set a scoped document writes two sets of rows under the same `docName`. Nothing in the document changes; a census read must de-duplicate, or skip the second pass when those properties are set.
4. **A static flag would be 3 lines instead of 7 but adds global state.** Safe today (`ConvertAll.java:147` is single-threaded; the bench's parallelism is 8 separate JVMs, `variant-convert.py:32`, `N = 8`), a latent hazard tomorrow. Prefer the `Ctx` field.
5. **The withheld pass is HEAD's whole pipeline, not "autoflow minus a construct".** With `autoFlowLines()` false the four arms gated on `!autoFlowLines()` (2704, 2753, 3143, 3207) turn back **on** — the Google-overrun page rewrite, the bodygap shave, the RTL even-shave. That is what the measured scope did (it took the *product* bytes for `n_floor > 0`), so it is correct, but the scoped document is not merely the autoflow layout with a different line rule.
6. **Blind band in the byte rule.** A floored paragraph writes `lineOut = beforeTw + lineTw`, and the floor fires when that is `< boxTw = round(1.15*size*20)`; at 11 pt `boxTw = 253`, so a floored paragraph can emit `w:line` 240, 241 … 252 — indistinguishable from the non-floored 240. The 27 Dec measurement's rule (`w:line != 240`) misses those, and so does `isFlooredPara`; the counter has no such gap. **Choose deliberately:** the byte rule reproduces the measured 8/18/1 population, while a counter delta (`autoFloorHits > floorMark`) is the literal statement "no paragraph needed the floor" but is a *superset* — a floor can also fire in a discarded measuring/squeeze pass (2644/3337) and be counted there. The row is 9 of 10 and the arm was reverted: land the byte rule.
7. **Cost.** 98 of 244 documents would be laid out twice; `documentXml` is the expensive half of a conversion, and the bench shards the corpus 8 ways, so it is a per-document doubling on 40 %.
8. **Links unaffected.** `linkPlan(result)` (1999) reads the source's `/Link` annotations and `applyLinks` rewrites the string — both run after the substitution, so the kept XML gets the links either way. Keep block D before 1999.
9. **`docSourcePages` (1982) is unchanged** and visible to pass 2, so the existing `-Dp2w.autoScope=single` gate (339–342) behaves identically in both passes. `copyForWrite` runs again, so `pinShortParas(page)` (3935) and `stampFrames(outlines)` (2606) re-derive the same flags from the untouched model — the same re-entry the page guard already relies on.

## 4. Byte-identity for documents that do not need the floor

**Yes, under both readings — the answer differs only in which build is the reference.**

* **Default build (`-Dp2w.lineRule` unset, `LINE_MODE == 0`): the change is inert.** `autoFlowLines` is false for every document (343 needs `LINE_MODE != 0`), block D needs `LINE_MODE == 1`, and with `-Dp2w.docScope` unset the property test is false anyway. No new statement executes on any of the 244 documents: **byte-identical to HEAD on all 244**, including `[Content_Types].xml`, rels and media.
* **Arm build (`-Dp2w.lineRule=autoflow -Dp2w.docScope=1`):** a document with `flooredFragments == 0` is not touched by block D at all — pass 1 is the only pass, and pass 1 is the same code path as the arm today (the only difference is `autoFlowLines(ctx)` reading a `Ctx` whose `autoFlowOff` is `false`). So the 146 documents with no floored paragraph are **byte-identical to the arm build at HEAD source**, and the 98 that carry one are byte-identical to the default build — exactly the scope the 27 Dec measurement applied to the bytes.

Wording note: "byte-identical to HEAD" cannot hold for the autoflow arm in general — 172 of 244
`word/document.xml` differ between arm and product by construction (FINDINGS 27DEC…:31–32). What
this change guarantees is that **it moves no document the scope does not select**: the set whose
bytes change relative to the arm build is exactly the set with `flooredFragments > 0`.

## 5. Must it be behind a `-Dp2w.<name>` property?

**Yes.** The pipeline's arms *are* properties, and a source-only change cannot be measured against
its own baseline with one compiled build:

* `tools/p2w-bench/variant-convert.py:28–32`: "THE FLAG IS PART OF THE ARM. An arm that cannot carry its own -D flags is not an arm: the engine reads every construct off System.getProperty, so the props ARE the change and the compiled classes are identical between HEAD and the arm."
* `corpus-convert.py:82–94` turns `P2W_PROPS` into the conversion JVM's `-D` flags; `gverify.py:866–876` refuses to score when the verifying process's `P2W_PROPS` is empty or differs from the conversion's — the property set is part of the evidence.
* House style: `"1".equals(System.getProperty("p2w.X"))` for default-off (362, 393, 2706), `"0".equals(System.getProperty("p2w.X", "1"))` for default-on (2706 `owedPay`, 3315 `keepauto`). `LINE_MODE` is a `static final` read once per JVM (314–321), fine because each arm is a fresh JVM.

Recommend **`-Dp2w.docScope=1`, default off**, read inline in `write()` rather than into a
`static final`: (a) the change is unmeasured in the engine and the row was reverted at 9 of 10, so
HEAD must stay bit-exact without the flag; (b) an inline read lets one JVM convert a document both
ways in a differential test, which a `static final` cannot. Flipping the default later is one token
(`"1".equals(getProperty("p2w.docScope", "1"))`).

## Open questions

1. **Which floored-detector is authoritative** — the byte rule (`w:line != 240`, reproduces the measured 146/244) or the counter delta (literally "no paragraph needed the floor", but a superset: floors in discarded passes count too, and the counter also catches the 240…`boxTw`-1 blind band). Only a run can say whether the two populations differ on any of the 244; I could not run it (no JDK).
2. Whether the scope should also apply to `-Dp2w.lineRule=auto` (`LINE_MODE == 2`), where cells take the auto construct too (344, 10871, 11233) and therefore also floor. The measured arm was `autoflow` only, so I gated on `LINE_MODE == 1`.
3. Whether the census/trace duplication (risk 3) matters to any committed instrument — I found no consumer of `-Dp2w.census` output in the bench scripts I read; and `autoFloorHits()` / `anchorClampedHits()` have no in-repo caller (grep over `*.java` finds only 421 and 426), so I cannot tell whether an out-of-tree probe reads them.
