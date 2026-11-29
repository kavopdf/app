# 00_page_count — the 8 refused documents: three causes, one of them cheap

**29 Nov 2026, agent-B slot. Engine HEAD `f600b5ab18457553`, engine fingerprint
`f4ce54f257d15f1c`. Corpus fetched fresh (214 PDFs, 0 missing), engine built from the tree
(`build-engine.sh`, 49 s), all 8 refused documents converted on it, every `.docx` rendered
through LibreOffice in this pod.**

Nothing in `app/src/main/java` was modified. Nothing was deleted. Nothing was committed.

## What is measured here and what is not

| | |
|:--|:--|
| **measured this run** | the 8 documents on HEAD: LibreOffice page count, per-page word split against the source, the writer's own per-page ledger (`-Dp2w.debugFlow=1`), anchor counts and anchor geometry off `word/document.xml` |
| **from the committed store** | Google page counts — `benchmarks/gverify/*.json`, measured 26–27 Nov on engine `a05b20eb05fe0fc8` (and `a4d8fca469bba636` for one record), i.e. **one engine behind HEAD** |
| **inference** | the writer line numbers behind each mechanism where the code path is shared; the yield estimate in §6 |

The Google side could **not** be re-measured on HEAD from this sandbox: `GOOGLEDRIVE_CREATE_FILE`
refuses a sandbox path (`s3key '/scratch/output/...' belongs to another project or session`), and the
platform `upload` tool that stages a file for it is not in this session's tool list. So the Google
column below is the store's, and every Google statement is labelled as such.

## 1. The refused documents

Store count: **8 of 214**. `report.py` agrees ("Not scored - page count did not match: **8** of the
214 gverify saw"); `progress.py --json` gives `google: 206` scored against `google_total` 214.

| # | document | source pages | **LibreOffice, HEAD** | **Google (store)** | direction | size |
|--:|:--|--:|--:|--:|:--|:--|
| 1 | `041122-Account_Opening_Form` | 9 | 10 | 11 | over | **+2** (Google) / +1 (LO) |
| 2 | `Account_Opening_Form_Fillable_filled` | 9 | 11 | 11 | over | **+2** (both) |
| 3 | `Prakashan_Print_Fidelity_Handbook` | 10 | 11 | 11 | over | **+1** (both) |
| 4 | `itr-computation-with-slab-table` | 1 | 1 | 2 | over | **+1** (Google) |
| 5 | `350_question_paper` | 1 | 1 | 2 | over | **+1** (Google) |
| 6 | `60_page_border` | 1 | 1 | 2 | over | **+1** (Google) |
| 7 | `05_round_company_seal_curved_text` | 1 | 1 | 2 | over | **+1** (Google) |
| 8 | `401_trifold_brochure` | 1 | 1 | 2 | over | **+1** (Google) |

**Direction: every one of the 8 renders MORE pages than its source. Not one renders fewer.** Six are
+1, the two bank forms are +2. That matters: an overrun is a page that did not fit, never a page that
was lost.

**Three of the eight are now wrong in LibreOffice too** (rows 1, 2, 3). On 24 Nov the note was "21 of
23 are correct in LO and wrong only in Google"; on HEAD that is down to 5 of 8. The LO proxy now sees
three of these defects, which is new and is the cheapest kind of evidence there is.

**What the extra sheet holds** (store census, `extra_pages`):

| document | extra page | words | drawings | images |
|:--|--:|--:|--:|--:|
| `60_page_border` | 2 | 0 | 1 | 16 |
| `05_round_company_seal_curved_text` | 2 | 0 | 1 | 29 |
| `401_trifold_brochure` | 2 | 0 | 1 | 21 |
| `350_question_paper` | 2 | 1 (`schemas.`) | 1 | 1 |
| `itr-computation-with-slab-table` | 2 | 6 | 6 | 2 |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 170 | 27 | 41 |
| `041122-Account_Opening_Form` | 10, 11 | 579 / 125 | 45 / 146 | 9 / 678 |
| `Account_Opening_Form_Fillable_filled` | 10, 11 | 579 / 125 | 45 / 142 | 9 / 680 |

Three documents (rows 6–8) push a sheet that holds **zero words and 16–29 images**: that is a
rasterisation artefact, not a line of text. The other five push real text.

## 2. The mechanism in the writer, document by document

All line numbers are `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` at HEAD.

### The page guard, in one paragraph

`documentXml()` writes each source page through `pageBody()` **twice**: once with
`ctx.measuring = true` to get `needTw = ctx.flowTw` (:1241-1244), then — only if the page's *written*
height exceeds the paper — up to three times with a squeeze factor `f` (:1252-1318), then a last-resort
`shaveToFit()` that takes twips out of the page's largest gaps (:1336-1348). Two independent height
ledgers exist: `ctx.flowTw`, the fitter's running model, and `spacingTw(pg)`, a sum over the emitted
XML of `w:before` + `w:line` + `w:trHeight` only (:479-514). **The guard branches on the second and
ignores the first.**

### Row 4 — `itr-computation-with-slab-table`: the two ledgers disagree by 35 pt, and the guard takes the smaller

    FLOW page=1 flowTw=17298 budgetTw=16836 overTw=462 needTw=17298 writtenTw=16589 overheadTw=0 f=1.0

The model says the page is **462 twips (23.1 pt) over the paper**; `spacingTw()` measures it 247 twips
*under*. The squeeze at :1252 fires on `writtenTw > pageBudgetTw` — 16589 < 16836 — so **no squeeze
runs and the model's overrun is never acted on**. Google then puts 6 words + 6 drawings + 2 images on
page 2. This is exactly the shape the code itself documents at :357-369 (one of the four pages that
"come out taller than their paper after squeezing").

### Row 5 — `350_question_paper`: 4.8 pt of reserve against a ~12 pt line

    SHAVE over=15 left=0 writtenTw=16740
    FLOW page=1 flowTw=16755 budgetTw=16836 overTw=-81 writtenTw=16740

The shave works and leaves the page at exactly `budget − 96` twips = **4.8 pt** of slack. Google's
page 2 carries `schemas.` — the document's last line. The reserve that is supposed to keep a renderer
from answering with a page break is 96 twips (:1335), while the code's own comment at :1332-1334 says
**300 twips was the first value that held** on `bank-statement-5-pages`. A line on this document is
~240 twips.

### Row 3 — `Prakashan_Print_Fidelity_Handbook`: a page declared full at exactly 100 %

    FLOW page=8 flowTw=16836 budgetTw=16836 overTw=0 needTw=16836 writtenTw=16386
    FLOW page=9 flowTw=13330 budgetTw=16836 needTw=16522 writtenTw=16681 overheadTw=3506 f=0.88077426

Page 8 ends at **exactly** the budget. LibreOffice renders page 8 to ink 818.5 pt and puts the page's
running foot (`8 / 10  27 November 2026`, 8 words, ink 2.6 pt at the top of the next sheet) onto a
new sheet — a page whose content is **one line** too tall. Page 9 was squeezed to `f = 0.88` against
a 3506-twip `overheadTw` and still needed 16681 > budget. `fitted=0 broke=0` for the whole document:
the guard's only two counters recorded nothing.

### Rows 1 and 2 — the two bank forms: a table cell carries the same header line twice

Both forms are the same source form (one filled). Their ledgers are **identical**:

    SHAVE over=41 left=0 writtenTw=16740          page 1
    SHAVE over=38 left=0 writtenTw=16740          page 2
    SHAVE over=67 left=0 writtenTw=16740          page 4
    FLOW page=7 flowTw=17041 budgetTw=16841 overTw=200 writtenTw=16682
    FLOW page=3 flowTw=6308  budgetTw=16836 overTw=-10528

The extra sheet in LibreOffice is at source page 7, and the reason is not fitting. Page 7's content
in the render is **duplicated**:

| | source page 7 | `.docx` / LO |
|:--|--:|--:|
| words on the page | 540 | 925 in the page's chunk; **475 + 518 = 993** rendered across LO pages 7–8 |
| `Annexure` | 1 | **2** (LO page 7) |
| `Verification` | 2 | **4** (LO page 8) |

Rendered, source page 7 occupies 744.3 + 325.6 = **1069 pt on an 842 pt sheet** — 227 pt over, i.e.
the page spills a quarter of a sheet. The duplicate is inside **one `<w:tc>`** (`w:body > w:tbl > w:tr
> w:tc`): the header line `Annexure-1 Income-tax Rules, 1962 FORM NO.60 …` is written once as a single
11 pt run with no `w:sz` (so it inherits `docDefaults` at 11 pt, `stylesXml()` :7780-7784) and again as
a `TableText` paragraph at `sz=2`. `emitTable()` writes **every** entry of the cell's paragraph list
(`t.parasAt(r,c)`, `DocxWriter.java:7034-7073`, one `cellParaXml` per entry at :7065), so both render.
The `.txt` has the line **once** (`grep -c Annexure-1` → 1): `TxtWriter` reads the table's welded
`rows` string, not its `paras` list. So this is a **model-side duplication in the per-cell paragraph
list** (`PdfToWord.Table.paras`, filled at `PdfToWord.java:8031` from `parasOfGlyphs()`, :8397), which
only the `.docx` writer consumes.

`Account_Opening_Form_Fillable_filled` has a **second**, independent extra sheet: its page 1 renders
447 words to ink 841.2 pt (the paper's edge) and spills 164 words onto a second sheet, because the
filled-in field text makes the page taller than the source's. That one is a fit defect (Cause A), not
duplication — and it is why the filled form is +2 in LibreOffice while the unfilled form is +1.

### Rows 6, 7, 8 — `60_page_border`, `05_round_company_seal_curved_text`, `401_trifold_brochure`: the page fits, and Google adds one anyway

| document | flowTw | budgetTw | slack | writtenTw | anchors | LO bottom-ink slack | Google extra sheet |
|:--|--:|--:|--:|--:|--:|--:|:--|
| `60_page_border` | 16038 | 16836 | **−798 tw (39.9 pt)** | 16085 | 62 | 38.6 pt | 0 words, 16 images |
| `05_round_company_seal_curved_text` | 16119 | 16836 | **−717 tw (35.9 pt)** | 16182 | 70 | 33.9 pt | 0 words, 29 images |
| `401_trifold_brochure` | 4932 | 11904 | **−6972 tw (348.6 pt)** | 6233 | 26 | 50.3 pt | 0 words, 21 images |

There is nothing to fit: `401_trifold_brochure` uses **41 %** of its sheet and still costs Google a
second page. Every one of the three is 100 % `wp:anchor` / `wrapNone` / `positionV relativeFrom="page"`
(after the landed carrier merge of 23 Nov), zero `<wp:inline>`, and the extra sheet holds **no text at
all** — only rasterised images. Anchor geometry is *not* the answer: I checked every anchor's
`posOffset + cy` against the paper and **none of the 2 653 / 70 / 26 anchors extends past the page
bottom** on any of the 8 documents (`bottom>page: 0` in all eight). So the boxes are inside the sheet
and Google still spills them.

This is the family the 23 Nov run already measured (`FINDINGS/00_page_count-REFUSALS-ARE-GOOGLE-
RASTERISATION-1640-relay.md`): Google turns each page-anchored drawing into an image and lays those
images out in the flow, and the last few land on a second sheet. The 07:30 and 11:20 carrier merges
landed and did not fix these three.

## 3. Grouped causes

| cause | documents | n | where |
|:--|:--|--:|:--|
| **A. The fitter's page height is not the renderer's** — two ledgers (`flowTw` vs `spacingTw()`), the guard acts on the smaller; no counter and no break for an overrun (`BREAK_WHEN_UNFITTABLE = false`, :371); the reserve is 96 twips (:1335) against a ~240-twip line and can only shave gaps | `itr-computation-with-slab-table`, `350_question_paper`, `Prakashan_Print_Fidelity_Handbook`, + the **page-1 spill of** `Account_Opening_Form_Fillable_filled` | 3 (+1) | `DocxWriter.java:479-514`, `:675-680`, `:1178`, `:1252`, `:1270`, `:1335-1348` |
| **B. A table cell carries its header line twice** — 11 pt welded run + 2 pt `TableText` paragraph in one `<w:tc>`; `emitTable` writes both | `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` | 2 | `DocxWriter.java:7034-7073`; produced in `PdfToWord.java:8031` / `:8397` |
| **C. Google rasterises page-anchored drawings and lays the images in the flow** — the page fits with 36–349 pt to spare and the extra sheet holds images and no words | `60_page_border`, `05_round_company_seal_curved_text`, `401_trifold_brochure` | 3 | not in the page budget; `wp:anchor` emission, `shapeRun()` / `pageBody()` |

**No cause covers all 8. There is no single shared cause.** Cause A is the largest and the only one
that is a fitting defect proper. Cause B is one document family counted twice. Cause C is three
documents with one renderer behaviour behind them, and it is the one with no known engine fix.

`05_round_company_seal_curved_text` and `401_trifold_brochure` are **not** one-offs and **not**
A: a reader who tried "trim a few points off the bottom" would reach `itr` and `350` and nothing else.

## 4. Proposed patches

### P-A — the cheap one. Reserve one line, and let the reserve reach the squeeze. (`DocxWriter.java`, ~12 lines)

Today the reserve is spent only by `shaveToFit()` on the page's gaps, and it is 96 twips:

1. **:1335** — default `"96"` → `"260"` (13 pt ≈ one 11 pt line box at 1.15 leading). This is the
   value the code's own comment (:1332-1334) already argues for at 300 twips; 260 is one line on the
   documents measured here.
2. **:1270 and :1304** — squeeze to `pageBudgetTw - fitReserveTw`, not to `pageBudgetTw`:
   `float f = Math.min(1f, Math.max(SQUEEZE_FLOOR, (float) (pageBudgetTw - fitReserveTw) / (float) needTw));`
   and the same target in the correction `next`. This is what makes the reserve bite on a page with
   no gap left to shave (`SHAVE … left=0` on all three bank-form pages, and `350`'s shave that ends at
   exactly `budget − 96`). **Measured today: the property alone is inert** —
   `-Dp2w.fitreserve=300` changed no LibreOffice page count on `041122`, `Fillable`, `Prakashan`,
   `itr`, `350` (10 / 11 / 11 / 1 / 1, identical to the default). The reserve has to reach the
   squeeze factor; setting the property does not.
3. **:1252** — act on the model's overrun too:
   `if (writtenTw > pageBudgetTw || needTw > pageBudgetTw) {`. Without this, `itr`'s `overTw=462` is
   never squeezed, because `spacingTw()` measures the same page 247 twips *under*.
4. **:675-680 + :746-747** — count it. Add `int overfullPages` to `Ctx` (:1009-1011), increment it in
   `fitPage()` step 3 where the line is written past the budget, and print it with `fitted`/`broke`.
   Today the overrun is computed **only** under `-Dp2w.debugFlow` (:1349-1356) and reaches no report,
   no gate and no store — that is the prior audit's claim, and it is correct.

### P-B — dedupe the cell's paragraph list. (`DocxWriter.java:7034-7046`, or `PdfToWord.java:8397`)

In the `cps.size() >= 2` branch, skip any `CellPara` whose text is a duplicate of the join of the
remaining entries (same baseline, one string containing the other). Cleanest at the producer:
`parasOfGlyphs()` (`PdfToWord.java:8397-8430`) already groups glyphs into bands — drop a band whose
text is already the whole of the cell's welded `rows` string at a different size. Effect to expect:
page 7 of both forms loses ~385 words / ~227 pt, which is 27 % of a sheet and enough to put it back
under 842 pt with the duplication gone.

### P-C — no page-budget patch. One Google probe first.

Nothing in the fitting code can fix a sheet Google adds to a page that is 41 % empty. The two
constructs worth one probe each, in this order: (a) emit the page's floating shapes as legacy
`<w:pict>` VML instead of DrawingML `wp:anchor` (Google's importer treats the two differently), and
(b) put them in a single-row single-cell table with `w:cantSplit` and an exact `w:trHeight` equal to
the page height, so the rasterised images cannot leave the row. **Neither is verified, and the
carrier merge that was supposed to fix this family is already in HEAD and did not.** I could not run
the probe: no staging path for a `.docx` in this session (see §7).

## 5. What would each patch reach

| patch | documents it can move | of which `.txt` is already clean |
|:--|--:|--:|
| P-A | `itr`, `350`, `Prakashan` (+ the `Fillable` page-1 spill) | `itr` 10/10, `350` 7/7 — **2** |
| P-B | `041122`, `Fillable` | none (both 7/10, failing `t06_encoding`, `t09_page_furniture`, `t12_word_invention`) |
| P-C | `60_page_border`, `05_round_…`, `401_trifold_brochure` | 9/9, 9/9, 7/7 — **3** |

## 6. Honest yield

- **Verdicts: at most 8.** Every one of these documents is currently invisible to all 47 checks; a
  page-count fix converts a refusal into a measurement, and that is the whole prize.
- **Cheapest path, P-A alone: 3 new verdicts** (`itr`, `350`, `Prakashan`) for one file and ~12 lines.
  **Of those, 2 could go clean** (`itr`, `350` — both `.txt`-clean and both one line over, which is
  the smallest possible defect). `Prakashan` fails 4 `.txt` checks (`t01_word_accuracy`, `t03_symbols`,
  `t07_symbol_counts`, `t12_word_invention`) and will get a verdict, not a clean.
- **P-A + P-B: 5 new verdicts, still 2 clean** — the two bank forms fail 3 `.txt` checks each and carry
  2 653 anchors; nothing about a page-count fix touches that.
- **P-A + P-B + P-C: 8 verdicts, and 5 could plausibly be clean** — the five whose `.txt` is clean.
  But P-C is the least certain patch in this file: its mechanism is outside the writer's page budget,
  the 23 Nov carrier merge already tried to address it and did not, and the 23 Nov note records that
  `60_page_border` scores **41/42 in LibreOffice with only `17_matched_runs` failing** — so even at
  one page it may not be clean in Google.
- **Realistic single-run expectation: 3 verdicts, 2 clean, from P-A.** That is the number I would
  hold a fixer run to. The "8 documents become clean" framing in the charter is not supported: at most
  5 of the 8 have a clean `.txt` to begin with, and 3 of those 5 depend on a patch nobody has shown
  works.

## 7. Limits of this measurement

- **Google page counts are one engine old.** The store's refusals were written on
  `a05b20eb05fe0fc8` (26–27 Nov); HEAD is `f4ce54f257d15f1c`. Where HEAD's LibreOffice count and the
  store's Google count disagree (`041122`: LO 10, Google 11) I report both and do not resolve it.
- **No Google probe was possible from this sandbox.** `GOOGLEDRIVE_CREATE_FILE` with a sandbox path
  fails with `The file key does not belong to this project or session` (the documented 403 in
  `gverify.py:20-30`), and the platform `upload` tool that stages the file is absent from this
  session's tool list. So P-C is unverified, and the Google column cannot be refreshed on HEAD.
- **Cause B is traced to where it is consumed, not to the line that creates the duplicate.** The
  duplicated line is inside one `<w:tc>` and only the `.docx` carries it; the producing code is in
  `PdfToWord`'s per-cell paragraph collection (`paras:8031` / `parasOfGlyphs:8397`), and the exact
  branch that adds the welded copy was not identified in this run.
- The `.docx` word counts in this file are taken from the **render**, not from a naive XML text strip —
  a strip counts `w:txbxContent` text that a renderer places instead of flowing, which inflates
  `60_page_border` from 112 rendered words to 272 in the XML.
