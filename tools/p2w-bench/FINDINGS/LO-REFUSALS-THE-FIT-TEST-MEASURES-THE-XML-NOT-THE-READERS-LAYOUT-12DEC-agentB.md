# Why seven documents LibreOffice renders at the wrong page count

Engine in the tree: `regress.engine_fingerprint("docx")` = `73963ce9cfcf57b9` (HEAD `4c4eab38`).
That is the engine every row read below is stamped with, so the store does describe this tree.
Nothing in the repository was edited, committed or pushed; `regress.py --check` was not run.

## 1. The seven, and one correction to the premise

Read from `benchmarks/gverify-lo/*.json` (`"status": "page_count_refused"`), 7 rows:

| document | source pages | LibreOffice | Google (`benchmarks/gverify/*.json`) |
|---|---|---|---|
| `041122-Account_Opening_Form` | 9 | 10 | **12 — also a page-count refusal** |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | **12 — also a page-count refusal** |
| `legal-indian-court-03` | 2 | 3 | 2, clean |
| `newsletter-3col-header-footer` | 1 | 2 | **2 — also a page-count refusal** |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **2 — also a page-count refusal** |
| `78_mixed_english_devanagari_line` | 1 | 2 | 1, clean |
| `script-tamil-01` | 1 | 2 | 1, clean |

Only **three** of the seven are clean on Google; four are refusals on both renderers. The
"clean on Google, refused in LibreOffice" set is `78_mixed_english_devanagari_line`,
`legal-indian-court-03`, `script-tamil-01`. LibreOffice is never worse than Google on this list
(10 against Google's 12 on the two forms, equal on the rest).

All seven LO counts reproduce locally with `ConvertOne` + `soffice --headless --convert-to pdf`.

## 2. Cause per document class

### Class A — the page's flow is laid taller than the page it copies (5 documents)

`78_mixed_english_devanagari_line`, `script-tamil-01`, `newsletter-3col-header-footer`,
`legal-indian-court-03`, `newspaper-2col-fullwidth-headline`.

Every line of the source is written as a paragraph whose vertical advance is
`w:before` (the gap the page drew) **plus `w:line="240" w:lineRule="auto"`** — "one line". The
engine computes the gap by subtracting a fixed 1.15 em from the drawn pitch, so it believes
`before + 1.15 em = pitch`. LibreOffice charges `before + the substituted face's own line height`
instead, which is larger, and the error is the same sign on every line and accumulates to the
foot of the page.

Artefacts (measured on the rendered PDFs):

* `78_mixed_english_devanagari_line` — drawn pitch **26.5 pt**, LibreOffice lays **28.2 pt**
  (+1.7 pt/line, +6.4 %). Page 1 ink ends at y=815.3 of 841.9; the 27th line needs 843.5 and
  becomes page 2, which holds one block, 44 chars, y 55.2–66.2.
* `legal-indian-court-03` — drawn pitch **18.5 pt**, LibreOffice **19.8 pt**. Page 1 ink reaches
  y=841.7 of 841.9; **three** lines spill to page 2, and the document's single
  `<w:br w:type="page"/>` (paragraph 54, the source's page-1/page-2 boundary) then starts page 3.
  The explicit break is what converts a 3-line overrun into a whole extra sheet.
* `newsletter-3col-header-footer` — page 1 ink to y=840.4; page 2 holds one block, 109 chars,
  the footer line "Circulation: 4,120 employees…".
* `newspaper-2col-fullwidth-headline` — same drift, different carrier: the whole body is one
  `w:tr` with `<w:cantSplit/>` and `w:trHeight 11667 w:hRule="exact"` (583 pt). The headline ends
  at ~272 pt, so 272 + 583 = 855 > 841.9: the row cannot split, so it moves whole to page 2.
  Page 1 keeps only the headline (490 chars), page 2 carries all 3,133.

Controlled experiments (copies in `/scratch/work/exp`, rendered with the same `soffice`):

| variant | result |
|---|---|
| pitch moved entirely into `w:line` with `lineRule="exact"` (`before="0"`) — 78_mixed | **1 page** (source) |
| same — script-tamil-01 | **1 page** |
| same — newsletter | **1 page** |
| same — legal-indian-court-03 | **2 pages** |
| same — newspaper | **1 page** |
| newspaper, `cantSplit` removed | 2 pages (no effect) |
| newspaper, `trHeight` 11667 → 7000 | 1 page |
| 78_mixed, page bottom margin 0 → 60 pt | 2 pages (no effect) |

The construct, not a trailing empty paragraph and not the explicit break, is the cause: all 31
paragraphs of `78_mixed` carry text (two carry a single space, no paragraph is an empty spacer),
and the same one-attribute change fixes four different documents.

### Class B — a row declared `hRule="atLeast"` grows to its content, and the budget charges only the declaration (2 documents)

`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`.

Both carry 88 table rows, **every one** `<w:trHeight w:val="N" w:hRule="atLeast"/><w:cantSplit/>`.
`atLeast` is a floor: when the cell content is taller than the declared height the renderer grows
the row, while the page's own height sum charges only the declared number and skips the cells.

Artefacts:

* Per-page declared sums of the emitted XML: page 7 = **16649 tw (832.45 pt)** against a 16838 tw
  (841.9 pt) sheet — 9.45 pt of slack, while the source page's own ink reaches **y=843.4**, i.e.
  1.5 pt *below* the MediaBox (the page number block on all nine source pages sits outside the
  sheet).
* LibreOffice page 7 stops at y=747.1 with ~95 pt of sheet unused and page 8 carries the tail
  (3,225 chars): a block grew, no line overflowed.
* `hRule="atLeast"` → `"exact"` on all 88 rows: **exactly 9 pages, both documents.** Removing
  `cantSplit` leaves 10; removing the tallest row (4630 tw) leaves 10; the pitch-in-line construct
  makes it **worse** (12 pages — this document's auto lines are already shorter than the drawn
  pitch, which is why the line-box rule alone does not reach it).

### Why Google is clean where LibreOffice is not

The budget charges the *Google* reader-resolved term and not LibreOffice's. `GOOGLE_LINE_EM = 1.18`
is charged to the page (`googleExtraTw`), while the LibreOffice/Word leg's box is a constant
`AUTO_LINE_EM = 1.15`. The faces LibreOffice actually lays are larger: Noto Sans Devanagari
**1.305 em** (11 pt → 14.35 pt, measured), the Times → Liberation Serif substitution **1.25 em**
(13 pt, measured). So the page budget was calibrated on the smaller of the two readers' boxes, and
the LibreOffice overrun is invisible to it.

### The general engine behaviour responsible

**The page's fit test is self-referential: it measures the XML the writer emitted, not the layout
the reader will produce — so every construct whose value the reader resolves is invisible to the
budget.** Two such constructs exist in the emitted flow:

1. `w:line` under `lineRule="auto"` is not a length. It is 240ths of *the reader's* line height.
   The writer writes `240` (one line) and its measuring pass reads `240` twips (12 pt).
2. `w:trHeight … hRule="atLeast"` is a floor the reader may exceed. The writer's measuring pass
   reads it as the whole height and charges no cell content at all.

And the page has `w:pgMar … w:bottom="0"`, so the text area ends at the paper edge: there is no
slack for the unmeasured height to occupy, and it becomes a sheet. Where the overrun sits inside a
`cantSplit` row it cannot even spill one line — the whole block moves instead, which is why the
page deltas are 1 page on five documents and a whole body on one.

## 3. The Java that emits it

All paths under `app/src/main/java/com/kavopdf/app/engine/`.

* `DocxWriter.java:260` — `private static final float AUTO_LINE_EM = Float.parseFloat(System.getProperty("p2w.autoEm", "1.15"));`
  The one constant standing in for "the reader's own single line height, in em".
* `DocxWriter.java:268` — `spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst)`
  writes the construct. `:292` `int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);`
  `:293` `long b = (long) beforeTw + lineTw - boxTw;` `:317-319` emits `w:before="b" … w:line="240" w:lineRule="auto"`.
* `DocxWriter.java:633` — `spacingTw(CharSequence xml)`, the page's own height sum, and the defect:
  `:659` `if (depth == 0) sum += digits(xml, j);` charges `w:before` **and** `w:line` as raw twips
  with no `lineRule` test; `:660-662` charges `w:trHeight` and, by the `depth` guard at `:659`,
  charges no cell content at all.
* `DocxWriter.java:1917` `int pageBudgetTw = ctx.budgetTw;` `:1929` `int writtenTw = spacingTw(pg);`
  `:2239` `if (writtenTw > pageBudgetTw) {` — the squeeze ladder that would repair the page if the
  number it reads were the number LibreOffice lays.
* `DocxWriter.java:3815` — `sectPrXml` writes `w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0"`:
  the text area is the whole sheet, so no overrun is absorbed.
* `DocxWriter.java:751` — `autoBoxDeficitOfParagraph`, the function that already knows the answer,
  scoped away from these documents: `:774` `if (!auto || !mixed || line < 0 || maxSz <= 0) return 0;`
  (only a mixed-size paragraph is charged) and `:775` charges `GOOGLE_LINE_EM`, never the
  LibreOffice ratio.
* `DocxWriter.java:2024` `int cellUnpaidTw = Math.max(0, cellPinnedTw - cellPaidTw);` and `:2028`
  `if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0` — the only path that spends the
  uncharged row growth is gated on a *Google* excess, which is zero on a page that overruns only
  in LibreOffice. That is exactly the Class B page.
* `DocxWriter.java:8727-8729` — the `atLeast` row: `.append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>")`.
  `DocxWriter.java:3641-3643` — the `cantSplit` + `hRule="exact"` row that carries the newspaper body.

## 4. Proposed minimal general fix

Two rules, both about the measuring pass only. Neither changes a construct, so every existing
repair (squeeze, shave, rewrite) keeps working — the budget simply stops under-reading.

**R1 — charge an auto line the box the reader will lay.**
In `spacingTw` (`:633`), when the paragraph carries `w:lineRule="auto"`, charge
`round(w:line / 240 × readerLineEm × size × 20)` instead of `w:line`, where `readerLineEm` is the
single-line height of the face the run names, `(ascent − descent + lineGap) / 1000` from the font
descriptor the reader itself uses, taken as the maximum over the faces in the document and floored
at `AUTO_LINE_EM`. This is `autoBoxDeficitOfParagraph` (`:751`) with the `mixed` gate at `:774`
removed (a uniform-size page is mis-measured by the same per-line amount; the "sizes cancel"
argument is an average, not a page) and `GOOGLE_LINE_EM` at `:775` replaced by that ratio.

**R2 — charge a row the height it may grow to.**
In `spacingTw` (`:660`), a `w:trHeight` with `hRule="atLeast"` is charged
`max(declared, the cell content's own before + line sum)` — the number the row writer already
computes as `rowTw` (`:1191-1240`, `flowTwOf` over each cell) — and the resulting `cellUnpaidTw`
(`:2024`) is spent on any page that overruns, not only on a page that also carries a Google excess
(drop the `googleExtraTwSeen > 0` conjunct at `:2028`).

**Which of the seven this makes clean.** R1 clears the five Class A documents, each proved at
construct level by the pitch-in-`w:line` experiment returning the source count. R2 clears the two
Class B forms, proved at construct level by `atLeast`→`exact` returning exactly 9 pages on both.
All seven would be clean on the LibreOffice leg; the two forms remain Google page-count refusals
(12 pages, whose extra pages carry 665 and 15 images — a shape/anchor mechanism neither rule
touches).

## 5. Risk

* **R1 raises `writtenTw` on every page written in the auto construct.** The ladder at `:2239`
  will then fire on pages that are clean today, and a squeezed page is a compressed page: it can
  cost `18_displacement` and `23_line_pitch` on documents that currently pass. It must be measured
  with `regress.py --check` on the full corpus (deliberately not run here).
* **The ratio is the reader's substitution, not the PDF's.** Taking the maximum over the faces
  makes the model conservative for Google as well, so Google's flow shortens by the same per-line
  amount: page counts can only improve, but Google's displacement moves too. That is precisely why
  the file keeps two separate constants (`:192`, `:260`) and why this must be measured on both legs.
* **Do not apply R1 to the floored path** at `:311-316`: a floored auto line is already written at
  the drawn pitch, and re-scaling it by a ratio would shorten it below the pitch.
* **The one-line version of R2 is wrong.** `atLeast` → `exact` is proven to give 9 pages but an
  exact row cannot grow, so any cell taller than its declaration is clipped — the writer uses
  `atLeast` for that reason (`:3630-3636`). Charge the growth; do not forbid it.
* **Precedent in this file says a construct-shaped change of this class moves documents in both
  directions** (`:54-70`, `:96-140`: `ROW_RUNG_UNDER_TW` fixed three and broke three). Hence: land
  on a full-corpus measurement, and record it in `ATTEMPTS.json` in the same run.

## 6. What I could not verify

* **The Google leg is read, never measured.** There is no Google renderer in this run. Every
  Google number above comes from `benchmarks/gverify/*.json`; every statement about Google's
  layout comes from the code's own comments. The fix's effect on Google is predicted, not measured.
* **`regress.py --check` was not run** (forbidden by the brief), so nothing here says how many of
  the other 237 documents either rule would move.
* **Face ratios are measured for two substitutions only** (Noto Sans Devanagari 1.305 em at 11 pt;
  Times → Liberation Serif 1.25 em at 13 pt). There is no table for the other faces in the corpus,
  and `script-tamil-01` and `newsletter-3col-header-footer` were proved only at construct level,
  not by a face ratio.
* **Class B was proved at document level, not row level**: `atLeast` → `exact` gives 9 pages, but I
  did not isolate which of the 88 rows grow.
* **Why Google gives the two forms 12 pages** is not established beyond the store's `extra_pages`
  (page 11 carries 665 images, page 12 15 images and no words).
* **Word was not rendered.** Only LibreOffice and the store's Google rows exist in this run.
* The `benchmarks/gverify/041122-Account_Opening_Form.json` row has a legacy shape (its `checks`
  value is a string), so its Google status was taken from the top-level `status`/`pages`/`want`.
* Running the prescribed `tools/p2w-bench/pod-prep.sh` appended 23 heartbeat lines to
  `tools/p2w-bench/TIMELINE.jsonl` (the corpus-convert step's own log). No source file was touched;
  the appended log lines were left in place rather than removed.
