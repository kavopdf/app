# SPEC — the same-baseline fragment merge (KavoPDF DOCX writer)

**Arm:** `page-count`, `eq-matrix-05` + the one-sheet Google refusals. **Type:** writer change, not an attribute. **Status:** unmeasured. Specification only — no engine file was modified.

**Read in `OWNERSHIP.md`'s order:** `tools/p2w-bench/OWNERSHIP.md`; `tools/p2w-bench/FINDINGS/16DEC-THE-FLOORED-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-NEGATIVE-BEFORE-IS-REFUTED-16DEC-fixer.md` (§1, §2, §7 item 2); `tools/p2w-bench/FINDINGS/DO-NOT-REBUILD-REGISTER-16DEC-agent.md`; then `app/src/main/java/com/kavopdf/app/engine/{DocxWriter,PdfToWord,TxtWriter}.java`.

**The floor, restated not re-derived** (16DEC §1): `eq-matrix-05` source last baseline 494.2 pt, LibreOffice on HEAD 494.2 pt, Google 752.8 pt / two sheets; the charge is 38 paragraphs written `<w:spacing w:before="0" w:after="0" w:line="13" w:lineRule="exact"/>`. Refuted, not to be retried: negative `w:before` (§2), `auto` with a small line, paragraph-mark `w:sz`, an empty 1 pt run, stripping anchored drawings, `w:trHeight hRule="exact"`. The merge is the only unmeasured arm left (§7 item 2).

---

## 1. Where a flow line's `<w:p>` is opened; where the previous sibling is reachable

`pageBody` — `DocxWriter.java:3399` — walks the page's blocks at `DocxWriter.java:3459` and hands each to `emitBlock` at `DocxWriter.java:3483`; `emitBlock` (`DocxWriter.java:4484`) sends a `PdfToWord.Para` to `para()` at `DocxWriter.java:4486`. `para()` turns a flow line into one `<w:p>` by one of two paths: a Para whose boxes share one baseline goes to `flowRow` (`isRow` test `DocxWriter.java:5291`, call `DocxWriter.java:5292`), which opens its `<w:p>` at **`DocxWriter.java:5928`**; otherwise each box goes through `flowFromBox` in the loop at `DocxWriter.java:5295`–`5305`, which opens its `<w:p>` at **`DocxWriter.java:6867`** and closes at `DocxWriter.java:6907` (`flowRow`'s closes at `DocxWriter.java:5954`). Those are the brief's two `spacing(` call sites — `DocxWriter.java:5934` (flowRow) and `DocxWriter.java:6893` (flowFromBox). The other two, `DocxWriter.java:10100` and `DocxWriter.java:10405`, are table cells: a cell's height is measured from what it writes, so a merge there is a different question and is out of scope.

**The previous sibling is not reachable as a structure.** `sb` is a `StringBuilder` holding the whole page body and both emitters append straight into it. The page loop already solves exactly this for shape runs — it records the offset of the last paragraph's closing tag and later inserts into it: `DocxWriter.java:3458` (`int shapeInsertPt = -1;`), `DocxWriter.java:3486` (`shapeInsertPt = sb.length() - 6;`, `"</w:p>"` being 6 chars), `DocxWriter.java:3491` (`sb.insert(shapeInsertPt, orphanShapeRuns)`) and `DocxWriter.java:3501` (`sb.insert(shapeInsertPt, ctx.shapeCarrier)`). **That offset is the previous sibling's runs, and it is the insertion point the merge must reuse** — no buffering type, no re-architecture, a third consumer of `DocxWriter.java:3486`.

**Why the fragment is a separate block at all.** `PdfToWord.sameParagraph` (`PdfToWord.java:5781`) refuses to join two lines on one baseline — `if (gap <= 0 || gap > size * 1.75f) return false;` (`PdfToWord.java:5788`), `gap` being `next.y - prev.y` (`PdfToWord.java:5786`) — so a zero-pitch line always opens a new `Para`, and `isRow` (`DocxWriter.java:5674`) only ever sees boxes *inside* one Para. Same-baseline boxes that already share a Para are merged today by `flowRow`; the ones that do not are this arm's population, and `recordBaseline` already names them: "A continuation is a paragraph on the SAME baseline as the line already open - the page's own row, emitted in halves" (`DocxWriter.java:6566`–`6571`), measured on `bank-statement-horizontal-rules-only` (`DocxWriter.java:6553`) and `table-of-contents-dot-leaders` (`DocxWriter.java:6578`).

---

## 2. The guard

A paragraph is a same-baseline fragment when the pitch it is about to be charged, `beforeTw + lineTw`, is under one natural line of its own type. Every term is already computed:

| quantity | expression | where |
|:--|:--|:--|
| `beforeTw` | gap from the pitch solver, resolved by `fitPage` | `DocxWriter.java:6650`, `:6795`–`:6814` |
| `lineTw` | `round(hairlinePt(size) * 20)` — the hairline box, 13 tw at 9.4 pt | `DocxWriter.java:6790`, `:6649` |
| `AUTO_LINE_EM` | `1.15` default (`-Dp2w.autoEm`) | `DocxWriter.java:260`–`261` |
| `TWIPS_PER_PT` | `20.0` | `DocxWriter.java:52` |
| natural line | `AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT` | **`DocxWriter.java:309`** (`boxTw`) |

`fragment ⟺ beforeTw + lineTw < AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT`.

**That is the floored branch's own predicate.** `spacing()` computes `long b = (long) beforeTw + lineTw - boxTw;` at `DocxWriter.java:321` and floors at `DocxWriter.java:348`–`352` (`if (b < 0) { lineOut = beforeTw + lineTw; b = 0; autoFloorHits++; }`). `b < 0` **is** `beforeTw + lineTw < boxTw` with `boxTw` from `DocxWriter.java:309` — one inequality written twice. Caveat `DocxWriter.java:320`: `-Dp2w.autoBox=advance` overrides `boxTw` to 240, so the guard must use the `DocxWriter.java:309` expression, never the override. `b` is local to `spacing()`, which returns a `String` (`DocxWriter.java:285`) and exposes no decision, so the guard is evaluated at the call sites from the same three arguments handed to `spacing()` at `DocxWriter.java:5934` and `DocxWriter.java:6893`; `autoFloorHits` (`DocxWriter.java:262`, incremented only at `DocxWriter.java:352`) counts only the auto branch and cannot serve as this arm's counter.

**Which branch writes the measured bytes.** HEAD defaults to `-Dp2w.lineRule=exact` (`DocxWriter.java:253`–`258`), so `auto` is false and `spacing()` returns from the exact branch at `DocxWriter.java:305`–`307` (`DocxWriter.java:300`–`303` under `-Dp2w.pitchinline=1`) — the `w:before="0" w:line="13" w:lineRule="exact"` bytes the 16DEC finding measured. The floored branch at `DocxWriter.java:349` is the same predicate in auto mode, reached when the budget guard rewrites a page and sets `ctx.autoPage = true` at `DocxWriter.java:2486`. Both must be gated by the same construct-independent guard, which `DocxWriter.java:309` is.

**Two conjuncts the pitch test needs, both already in the code.** The pitch test alone admits a genuinely separate line: a 9.4 pt line on an 8 pt pitch gives `beforeTw + lineTw ≈ 160 < 216` and would be merged onto the line above, moving its ink 8 pt. So: (1) **exactness** — `Math.abs(b.y - ref) <= 0.2f`, `ref = ctx.contY >= 0f ? ctx.contY : ctx.lastBaseline`, the continuation test already written at `DocxWriter.java:6572`–`6573`; for `eq-matrix-05`'s row pairs the drawn pitch is 0, so `beforeTw` is 0 and `lineTw` is the 13-tw hairline, and both tests fire. (2) **emitted by the plain pitch branch** — `!ctx.newPage && ctx.afterTablePt < 0f`, which selects `DocxWriter.java:6731`; a page-first line (`DocxWriter.java:6717`–`6730`) or an after-table line (`DocxWriter.java:6661`–`6681`) is placed against an edge, not a baseline, and must not be merged.

**Three structural exclusions**, because the previous paragraph may not have come from `flowFromBox`: it must be a `Para` emitted as one paragraph by `flowFromBox` — not `isRow` (`DocxWriter.java:5291`), not `p.pinned` (`DocxWriter.java:5273`), not `ctx.positioned` (`DocxWriter.java:5283`), not `ctx.inColumn`, whose tab-stop frame is the cell rather than the page (`DocxWriter.java:5882`). Those are all of `para()`'s dispatch, enumerable at `DocxWriter.java:5266`–`5306`.

---

## 3. The XML the merge must emit

The merged paragraph is the **previous** one: nothing is opened, and the fragment's runs are spliced before the previous `</w:p>`.

**(a) The previous `<w:pPr>` gains one tab stop**, in `CT_PPr` sequence before `w:snapToGrid` — the ordering rule is already recorded at `DocxWriter.java:5929`–`5932`, and the element is written at `DocxWriter.java:5932`:

```xml
<w:tabs><w:tab w:val="left" w:pos="<fragment w:ind w:left>"/></w:tabs>
```

The position equals the fragment's own indent, and not by coincidence: a tab stop is measured from the left text margin, `w:ind w:left` is too, and the section carries zero margins, so the page margin *is* x=0 — "a stop is the page's own x" (`DocxWriter.java:5864`–`5870`). The fragment's indent is `pIndentTw = Math.max(0, leftTw - bandLeftTw(ctx, p.column))` at `DocxWriter.java:6871` with `leftTw = round(b.x * 20)` at `DocxWriter.java:6594`; outside a column `bandLeftTw` is 0, so `w:pos` equals the fragment's `w:ind w:left` exactly. Inside a column the frames differ (`frameX = ctx.cellLeftPt`, `DocxWriter.java:5882`) — hence the exclusion in §2.

**(b) The fragment's runs, after one tab run.** The writer already emits this exact run twice — `flowRow`'s joins at `DocxWriter.java:5947`, the tick marker at `DocxWriter.java:7146`:

```xml
<w:r><w:t xml:space="preserve"> </w:t><w:tab/></w:r>
```

The space comes *before* the tab so a text-joining reader still sees two words (the writer's own reason, `DocxWriter.java:5943`–`5946`). Then the fragment's runs unchanged through `runXml` (`DocxWriter.java:7264`), which writes each run's own `w:rFonts`/`w:color`/`w:sz` (`DocxWriter.java:7270`–`7296`) — the loop to copy is `DocxWriter.java:6900`–`6902`, and the splice goes after the previous paragraph's own `tickRuns` (`DocxWriter.java:6906`) and before its `</w:p>` (`DocxWriter.java:6907`).

**(c) The three cases.**

* **Fragment's left indent ≤ the end of the preceding text → the guard must skip.** A left stop behind the text before it is *skipped by the reader for the next stop*, and the ink lands right of where the page drew it. The writer has paid for this twice and written it down: the four column headings that "marched right across the page" (`DocxWriter.java:5867`–`5869`), and the `clear` term that exists only to push a stop clear of the field before it (`DocxWriter.java:5909`–`5912`, applied at `DocxWriter.java:5922`). Test: `fragmentIndentTw <= round(prevBox.right * 20)`, computable from `prevPara.boxes.get(last).right` as `flowRow` uses it at `DocxWriter.java:5912`. Skip — do not push the stop, because pushing it is what moved the ink on `brochure-3col-with-sidebar-box` (`DocxWriter.java:5903`–`5912`).
* **Different fonts/sizes.** Safe by construction: `runXml` writes each run's own `w:rFonts`/`w:sz`, and a merge copies them verbatim. Two things do not survive, and both are guard conditions rather than XML problems. (i) `styleBold` is `p.heading > 0` (`DocxWriter.java:6902`): a body fragment merged into a `Heading1..3` paragraph inherits the style's bold — the fault recorded at `DocxWriter.java:7249`–`7263`. (ii) `spacingTw = stretchTw(b)` (`DocxWriter.java:6899`) is one value per run: a justified previous line merged with an unjustified fragment must pass each box its own `stretchTw`, or the fragment is widened. Guard: skip when `p.heading` differs; pass `stretchTw` per box.
* **The preceding paragraph already has tab stops.** Two `<w:tabs>` children in one `<w:pPr>` is invalid `CT_PPr` (`maxOccurs=1`), and a validating reader drops what it cannot place — the same class of fault the writer fixed for element order at `DocxWriter.java:5929`–`5932`. Both predecessors are reachable: `flowRow`'s stops (`DocxWriter.java:5932`) and `flowFromBox`'s tick stop (`DocxWriter.java:6887`–`6889`). The merge must **append into the existing `<w:tabs>`**, keeping the ascending-`w:pos` order the loop builds (`DocxWriter.java:5870`–`5926`); if absent, insert at the `w:snapToGrid` boundary; on an exact `w:pos` collision, keep one.

**(d) What it must not write.** No `<w:spacing>` of its own — the merged line keeps the previous `<w:pPr>`, which is the whole point (one line box, so one line in every reader). No `googleExtraTw` for the fragment (§4). No new `<w:p>`, no `w:br`, no `w:framePr`, no `w:trHeight`: each is either refuted in the 16DEC finding or on `google_safe.py`'s `IGNORED` list (`google_safe.py:62`–`106`). `<w:tabs>`/`<w:tab/>` are on neither, and `flowRow` ships them today (`DocxWriter.java:5932`, `DocxWriter.java:5947`).

---

## 4. What could break, and the check that catches each

**`04_chars_missing`** — character multiset, zero tolerance: `checks["04_chars_missing"] = (0, sum(chars_missing.values()), not chars_missing)` at `verify_google.py:5287`, from `s_chars - g_char_count` at `verify_google.py:5285`. **It is order-free**, so the merge's reordering is invisible to it; it fires only on a *lost* character — the tab run displacing a glyph that was inside the previous run, or a fragment dropped because the splice offset was stale (recomputed only after `emitBlock`, `DocxWriter.java:3484`–`3486`). Catch: `verify_google.py` on the Google export.

**`45_char_accuracy`** — also order-free: a multiset intersection ratio, `ratio >= 97` at `verify_google.py:4454`–`4460`. Same exposure, 3 % tolerance. Catch: same tool.

**Both are safe from the tab itself, and that is quotable, not hopeful.** `norm_text` (`verify_google.py:362`–`378`) strips `[\s\u00a0\x00-\x1f\u200b\ufeff]+`, and its docstring records that "Google's PDF export writes one U+200B for every `<w:tab/>` in the .docx", measured on all 192 scored documents (`verify_google.py:365`–`374`). The tab and the space before it are zero characters on both sides. **A space not followed by a tab would not be zero** — so the space belongs inside the tab run, exactly as `DocxWriter.java:5947` writes it.

**`18_displacement`** — per-run dy against the source baseline, tolerance `min(max(0.35*size, 1.5), 4.5)` (`verify_google.py:6366`), budget `max(2, ceil(0.05n))` (`verify_google.py:6405`), plus a **tail clause** failing the whole page when any single run is more than `TAIL_FACTOR = 2.0` tolerances out (`verify_google.py:6372`, `verify_google.py:6408`). At 9.4 pt that is 3.29 pt of tolerance and **6.58 pt of tail**, so a tab stop that lands the ink 7 pt off fails the document outright, budget or no budget. This is the check the arm lives or dies on, and it is why §2's exactness conjunct exists. Catch: `verify_google.py` (Google export) **and** `pixab.py` (LibreOffice dy per document).

**A failure no check will catch: text order.** The brief attributes order to `04`/`45`; they are multiset tests and cannot see it. The check that owned order is **retired**: "`22_reading_order` RETIRED 15 Nov - it could not fail on ANY input" (`verify_google.py:6486`–`6505`). So the merge's one irreversible textual consequence — the fragment's words now read *after* the previous line's, inside one paragraph — is unjudged. That is acceptable only because the page drew them on one baseline, i.e. they *are* one line, so the extracted order (left to right along that baseline) becomes **more** correct. Say so in the finding; do not leave it to a check that does not exist.

**The `.txt` reading order.** `TxtWriter` reads `page.blocks` from the model, never the `.docx` (`TxtWriter.java:139`, `:785`, `:1141`, `:1249`), so a writer-local merge cannot move it — **unless it mutates the model.** `Para.copyForWrite` shares runs and boxes rather than copying them (`PdfToWord.java:180`–`186`), so a merge written as `prevPara.boxes.addAll(frag.boxes)` changes both outputs. **The merge must touch `sb` only.** Catch: `verify_txt.py`'s `t08_line_order`, "lines arrive in the order the page drew them" (`verify_txt.py:246`, `:260`); a byte-identical `.txt` across the arm is the cheaper proof and the one to demand first.

**A first-order risk the brief does not name: the Google ledger.** `googleExtraTw` (`DocxWriter.java:1863`–`1869`) accumulates one `googleLineExcessTw(size)` per flow paragraph (`DocxWriter.java:5927`, `:6891`), and the page-break test reads it at `DocxWriter.java:2397`–`2432`. A merge removes a paragraph, so the fragment's excess must not be added — otherwise the guard still believes the page overruns by 38 line boxes and breaks it, producing a second sheet for the opposite reason. If the fragment is the taller run, the merged line's box is the taller one in Google's model, so `googleLineExcessTw(fragSize) - googleLineExcessTw(prevSize)` must be added instead of dropped.

**And a gate, not a check:** `google_safe.py` counts `<w:spacing … w:before="` as `w:before-any` (`google_safe.py:96`–`98`), a ratchet that may only fall. A merge removes one match per fragment, so the mark falls and no commit is refused.

---

## 5. The measurement plan

**Build flag.** A new property, default off, so the tree's default build stays byte-identical: `-Dp2w.merge=1`, read beside the other flags (pattern: `DocxWriter.java:252`–`258`). Build with `tools/p2w-bench/build-engine.sh`. Convert with the props plumbed through the tool that owns them: `P2W_PROPS="-Dp2w.merge=1" python3 tools/p2w-bench/corpus-convert.py --force` — `_jvm_props()` (`corpus-convert.py:80`–`99`) accepts only `-D` tokens, and `_props_key()` (`corpus-convert.py:99`) puts the props string in the cache key, so the arm gets its own corpus and cannot be confused with HEAD. Convert through `corpus-convert.py`, never `ConvertOne`: `ConvertOne` does not call `_merge_carriers` and the bytes differ (16DEC §4). Do not trust a surviving `out/` — 9 of 244 differed from a clean build in that finding.

**Documents, in this order.** `eq-matrix-05` alone first: it is the localisation, the cheapest refutation, and the 16DEC finding gives its exact target (last baseline 494.2 pt, one sheet). Then the other five one-sheet Google refusals, counts from `benchmarks/GOOGLE-PAGES.json` (`rows`, each `{source, google, refused}`): `eq-matrix-05`, `300_prescription_rx`, `330_cad_drawing_sheet`, `itr-computation-with-slab-table`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08` — **source 1, Google 2** for all six. That table is the 14 Dec measurement (engine `ee5a5b45773ee07f`, 15 refusals); the 16 Dec finding reports **9** refusals on `19282927258e6ed6`. Quote whichever store is current, and quote both renderers — never carry the 14 Dec count forward as if it were today's.

**Then the full corpus.** The merge is not local to those six: `recordBaseline` names `bank-statement-horizontal-rules-only` (`DocxWriter.java:6553`), `table-of-contents-dot-leaders` (`DocxWriter.java:6578`), `69_two_col_legal_numbered_clauses` and `27_two_column_left_short_txtpos` as documents that emit one baseline as two paragraphs — every one is in the arm's population. So: 244 converted, `gate.py`, `regress.py --check` on the **full** corpus (`OWNERSHIP.md` §5), and the pixel leg over all 244 with `pixab.py --a <HEAD dir> --b <arm dir>`, which keys the render on the docx's own sha256 (`pixab.py:17`, `:65`) and reports a pair with equal bytes as unchanged without re-rendering (`pixab.py:32`–`34`). Do **not** use a `measure_doc(pdf, default)` / `measure_doc(pdf, arm)` loop: the render cache is keyed on the document's *name*, and 36-better/14-worse became 0/0 on a rerun (16DEC §5).

**Google, one upload per document.** `gpage-local.py` with a **unique stem per arm per run** — the tool's own rule: "a re-used stem measures the FIRST upload and a number from a re-used stem is not a number" (`gpage-local.py:41`–`43`). Never reuse `h16beqmx05`.

**The two numbers that decide it.** (1) **Google page count, per document** — `eq-matrix-05` must read **1**, and so must the other five; the arm lands only if Google refusals fall and none rises (`OWNERSHIP.md` §4: Google is primary). (2) **LibreOffice last-ink y against the source's** — `eq-matrix-05` must still read **494.2 pt**, the same 0.0 pt reproduction HEAD achieves today; if it moves, the merge spent a line box it did not mean to and the document is worse in the renderer that was already correct. Both required, neither quotable alone (`OWNERSHIP.md` §5). If Google falls 2 → 1 and LibreOffice still reads 494.2, it is a keep; if either leg moves the wrong way, revert and record it in `ATTEMPTS.json` in the same run (`OWNERSHIP.md` §4b).

---

## Verdict

**Buildable in one run, with caveats, and its blast radius is larger than the six documents.** The mechanism is small and reuses three things that already ship: the splice offset at `DocxWriter.java:3486`, the tab element and space-then-tab run at `DocxWriter.java:5932`/`5947`, and the per-run `rPr` at `DocxWriter.java:7264`. The guard is not new arithmetic either — it is the inequality `spacing()` already evaluates at `DocxWriter.java:321`/`349`, plus the 0.2 pt continuation test already written at `DocxWriter.java:6573` — and nothing in it depends on a construct Google ignores: `<w:tabs>`/`<w:tab/>` are absent from `google_safe.py`'s `IGNORED` list (`google_safe.py:62`–`106`) and are already in the corpus's `flowRow` output. The two things that make it a multi-hour rather than a one-hour change are both accounting, not layout: splicing into an *existing* `<w:tabs>` in ascending `w:pos` order, and correcting `googleExtraTw` (`DocxWriter.java:6891`) so the page-break test stops charging a line the page no longer holds. The blast radius is the population `recordBaseline` already describes — every document that emits one drawn baseline as two paragraphs — at minimum the four documents named at `DocxWriter.java:6553` and `DocxWriter.java:6578` plus the six refusals, and it is not knowable without a 244-document diff. So build it behind `-Dp2w.merge=1`, convert once for the six, and widen only after `pixab.py` over all 244 says how many documents it touches. What it cannot be given is a check for its textual consequence: `22_reading_order` is retired (`verify_google.py:6486`) and `04`/`45` are multiset tests blind to order, so the reordering has to be argued in the finding and verified by eye on the one document whose baseline is shared.

---

## Open questions

* **The exact population.** How many documents hold two consecutive `Para` blocks on one baseline is not stated in anything I read. It needs one instrumented conversion printing `b.y - ctx.lastBaseline` per paragraph; I did not run it, per the brief.
* **Whether `eq-matrix-05`'s four glyphs are two baseline pairs or one 4-box `Para`.** The 16DEC finding gives rows at y 132.2, 140.8, 154.4, 154.4 and four separate Google lines — consistent with two pairs split by `PdfToWord.java:5788` — but the block structure was not dumped. If they were one Para, `isRow` (`DocxWriter.java:5291`) would already route them to `flowRow` and the 38 paragraphs would not exist, so they are not; a dump would settle it.
* **`AUTO_LINE_EM`'s measured value.** `DocxWriter.java:261` reads `1.15`; the 16DEC §3 formula names `AUTO_LINE_EM` without stating the value it was measured at, and §1/§2 discuss `1.18`. The guard must read the constant, never a literal, so it cannot matter — but the two numbers in circulation should be reconciled in the finding that lands.
* **`left` or `right` tab for a fragment ending at the paper edge.** `flowRow` already chooses (`DocxWriter.java:5914`–`5920`); whether the merge inherits that choice is a judgement to measure, not assume.
