# There is no state leak. The six-document difference is `corpus-convert.py`'s carrier merge, not the long-lived JVM

Written by the agent, 14 Dec 2026. Clone `kavopdf/app` at HEAD, JDK 17, the 244-document corpus.
Nothing in `app/src` was touched; no commit, no push. One new file: this one.

**The task asked me to name the static or per-instance field that carries from one document to the
next. There is none, and I can show it: with the two harnesses made to do the same work, one JVM
converting all 244 documents and one JVM per document produce byte-identical `word/document.xml` on
244 of 244.** The bytes that differ on the six named documents are produced by a **Python
post-processor that only the corpus path runs**, and by a second, unrelated harness asymmetry that
touches two other documents. Details, with line numbers, below.

---

## 1. The one-sentence answer to "can it move a measurement"

On those six documents the extra paragraph is a text-free, ink-free carrier, LibreOffice (the
renderer the published ranking uses) gives 1 page both ways and the `.txt` is byte-identical, so it
cannot move `share@5`, the page count or the 42 checks there — but the construct is not byte noise in
general, because the repository's own measurement of exactly this fold is a **Google page-count**
change (`60_page_border`, 47 carriers x 0.83 pt = 1.4 pt over the sheet, one blank page), and the
corpus `.docx` is the *merged* one, so the two harnesses are not measuring the same document.

## 2. What the difference actually is

`DocxWriter.anchorShape()` writes **one `<w:p>` per anchored text box**
(`DocxWriter.java:7764`, prefix `SHAPE_PARA_PPR` at `DocxWriter.java:4653`). Each such paragraph is
`<w:p><w:pPr>` + PPR + `</w:pPr>` + one `<w:r><w:drawing>...</w:drawing></w:r>` + `</w:p>` — the
invisible `snapToGrid=0`, `before=0`, `line="1" exact`, `sz=2` paragraph in the brief.

The paragraph is 216 bytes of wrapper: PPR 190 + `<w:p><w:pPr>`/`</w:pPr></w:p>` 26. That is exactly
the `word/document.xml` delta on the smallest of the six and on the two stamp documents
(4635 - 4419 = 216). On `352_certificate_ornate_border` the delta is 6264 bytes = **29 such
paragraphs**.

## 3. The mechanism, file and line

**Primary cause — a post-pass in the harness, in Python, not the engine.**

- `tools/p2w-bench/corpus-convert.py:712` — inside `convert_shard()`, after `ConvertAll` returns,
  every `.docx` it wrote is handed to `_merge_carriers(docx)`.
- `tools/p2w-bench/corpus-convert.py:423` — `_merge_carriers()` loads
  `tools/p2w-bench/merge-anchor-carriers.py` and calls `merge_page()` on `word/document.xml`.
- `tools/p2w-bench/merge-anchor-carriers.py:54` (`PREFIX`, the `SHAPE_PARA_PPR` string kept
  verbatim), `:108` (`merge_page`) — it finds runs of **consecutive** `<w:p>` elements whose body is
  only `<w:r><w:drawing>...</w:drawing></w:r>` runs, moves every run of the 2nd..Nth into the first,
  and deletes the emptied paragraphs. Its own docstring says why: Google bills each carrier the line
  box of its `sz=2` run, ~0.83 pt.
- `tools/engine-verify/ConvertOne.java:33-37` — `convert`, `classifyHeadings`, `DocxWriter.write`,
  `writeTxt`. **No merge step.** That is the whole difference: the six documents' ConvertOne bytes
  carry N carrier paragraphs where the corpus path carries 1.

So the difference is not carried by the JVM at all — it is applied to the finished file by a script
that `ConvertOne` does not run.

**Secondary cause — a second harness asymmetry, two other documents.**

- `tools/engine-verify/ConvertAll.java:152` — `ReadingOrder.apply(r)`.
- `tools/engine-verify/ConvertOne.java:34` — `classifyHeadings` only; `ReadingOrder` is never called.
- `app/src/main/java/com/kavopdf/app/engine/ReadingOrder.java:60-61` —
  `DocxWriter.stampFrames(outlines)` then `DocxWriter.orderStamps(page, outlines)`
  (`DocxWriter.java:7159`), which **moves stamp `Para` blocks inside `page.blocks`** to where their
  own y falls (`DocxWriter.java:7188-7199`).
- `DocxWriter.java:3074-3122` — `pageBody`'s carrier logic then sees a different block order: with
  the stamp `Para` earlier, the stamp box's run is already in `ctx.shapeCarrier` when the image
  paragraph is written and is spliced into it at `:3116-3119`; without the relocation the carrier is
  filled after that paragraph and `flushShapes` (`:3126`, `:4680`) emits it as its own paragraph.
  One carrier paragraph appears or disappears, and its position moves.

Note the shipped app is on the **ConvertOne** side of this one: `ToolsActivity.kt:591` calls
`classifyHeadings` and `:600` calls `DocxWriter.write` with no `ReadingOrder.apply`, and
`DocxWriter.write` itself no longer orders stamps (`DocxWriter.java:2078-2086`). So the corpus
harness writes a stamp order the app does not.

## 4. The field hunt — everything the brief named, and why it is not the carrier

Measured answer first: `DocxWriter.write()` builds `Ctx ctx = new Ctx()` per document
(`DocxWriter.java:1505`). Every field the brief names is a fresh instance field on that object:

| Field | Where | Reset by |
|---|---|---|
| `Ctx.shapeSeq = 1` | `DocxWriter.java:1570` | `new Ctx()` at `:1505`, every document |
| `Ctx.anchorCount` | `:1571` | same |
| `Ctx.flowCount` | `:1572` | same |
| `Ctx.shapeCarrier` (`StringBuilder`) | `:1751` | `new Ctx()`; cleared per page at `:3051`; emptied on write at `:4684` and `:3119` |
| `Ctx` itself | `:1553` | `new Ctx()` at `:1505` |
| `flushShapes` | `:4680` | writes only from `ctx.shapeCarrier`, returns immediately when empty |

The `shapeSeq`/`anchorCount`/`flowCount` save-and-restore at `:2110`, `:2221` and `:2582` is the
budget guard's second pass **within one page of one document** — `shapeMark`/`anchorMark`/`flowMark`
are locals in `documentXml`, not statics.

Static mutable state in the engine is four fields, and none of them reaches the XML:

- `DocxWriter.java:263` `private static int autoFloorHits` — `++` at `:315`, read only by
  `autoFloorHits()` at `:322`. It is a count, never a branch.
- `DocxWriter.java:325` `private static int anchorClamped` — `++` at `:7749`, read only by
  `anchorClampedHits()` at `:327`. Same.
- `DocxWriter.java:6033-6035` `CENSUS_OUT`, `TRACE_OUT`, `CENSUS_OPEN` — diagnostics opened by
  `censusOut()` at `:6059` from `-Dp2w.census` / `-Dp2w.traceLines`; `cenEmit()` at `:6096` returns
  immediately when the stream is null. Nothing in these touches the `.docx`.
- `DocxWriter.java:10019` `private static final Map<String,String> BASE14` — populated once in the
  static initializer (`:10021-10036`), read-only afterwards.

`ConvertAll.java` holds no static state at all; its loop re-creates `PdfToWord.Result r` per file
(`ConvertAll.java:144`). `ReadingOrder` is a stateless static method.

## 5. What I measured

All at HEAD, `tools/p2w-bench/build-engine.sh`, corpus from `corpus-fetch.sh` (244 PDFs).

| # | Experiment | Result |
|---|---|---|
| 1 | `ConvertOne`, one JVM per document, all 244 | baseline |
| 2 | `ConvertAll`, **one JVM for all 244**, default (`ReadingOrder` on) | **2 of 244 differ**: `08_two_overlapping_stamps`, `15_stamp_on_scanned_page`. The six named documents are **identical** |
| 3 | `ConvertAll`, one JVM for all 244, `-Dp2w.readingOrder=false` | **0 of 244 differ** |
| 4 | `ConvertAll` on a directory holding *only* `15_stamp_on_scanned_page`, 3 runs | differs from ConvertOne every time, identical to itself every time (deterministic, not JVM order) |
| 5 | `corpus-convert.py --force -j 4` (the real corpus path) vs ConvertOne | **39 of 244 differ**, including **all six** named |
| 6 | `merge-anchor-carriers.py` applied to the ConvertOne output, then compared to the corpus cache | **243 of 244 identical**; only `08_two_overlapping_stamps` left, and that is the `ReadingOrder` asymmetry |
| 7 | Carriers folded by the merge, per named document | 352: 29, 371: 28, 65: 24, policy-2col: 61, property-tax: 2, 80: 2 — 146 paragraphs across the six |
| 8 | LibreOffice render of the six, merged vs unmerged | 1 page vs 1 page on all six; extracted text identical; `.txt` byte-identical on all six |

Experiment 3 is the one that settles the brief's hypothesis: with the harness asymmetry removed, the
lifetime of the JVM changes nothing. Experiment 6 is the one that names the real cause.

So the brief's premise — "differs on exactly those 6 through corpus-convert.py ... the difference is
the long-lived JVM and not any engine change" — is wrong twice: `ConvertAll` itself agrees with
`ConvertOne` on all six, and the difference is a Python post-pass applied after conversion.

## 6. What I measured versus what I read

**Measured here:** the eight experiments above; byte-level diffs of `word/document.xml`; the fold
counts; LibreOffice page counts and text of the six both ways; `.txt` equality; the per-page
`-Dp2w.census` lines for `15_stamp_on_scanned_page` (identical on both paths — the difference is
paragraph *grouping*, not any count).

**Read, not executed:** that Google Docs bills each carrier ~0.83 pt and that the fold takes
`60_page_border` from two pages to one (merge-anchor-carriers.py docstring, and
`FINDINGS/00-page-count-ONE-CARRIER-PER-PAGE-PROVEN-ON-TWO-GOOGLE-RENDERS-03DEC-fixer.md`); the
`RANKING.csv` `share5` values (LibreOffice-rendered, `renderer=lo-7.4.7.2-...`, all eight relevant
documents at 1 page). I did not re-run any Google render.

**Inferred, not instrumented:** the exact splice point inside `pageBody` for
`15_stamp_on_scanned_page`. I did not add a probe (the brief allows one new file), so the block order
that produces the one-paragraph vs two-paragraph difference is reasoned from
`DocxWriter.java:3074-3122` plus the observed output, where the two drawings are byte-identical and
in the same order in both variants and only the paragraph boundary between them differs.

## 7. What I could not verify

- **Any Google-side effect.** No Google render is available here, so whether 29 (352), 28 (371) or 61
  (policy-2col) carrier paragraphs on one page cost a page in Google for *these* documents is not
  measured — only that the repo has measured that effect on `60_page_border`.
- **Where the brief's six-document figure came from.** `corpus-convert.py` caches per document, keyed
  on the engine fingerprint (`doc_fresh`), so a comparison against an older cache or an older
  `share5` baseline can produce diffs that a fresh `--force` run does not. My `--force` run gives 39
  differing documents, not 6, and the six are a subset of those 39.
- **The 42 checks themselves.** I did not run them; I only showed the `.txt` both harnesses write for
  the six is byte-identical, which is the input those checks read.
