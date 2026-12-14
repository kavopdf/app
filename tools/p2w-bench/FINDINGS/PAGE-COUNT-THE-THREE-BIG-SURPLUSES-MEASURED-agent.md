# PAGE COUNT — the three big surpluses measured on the bytes: the source has no surplus pages, the rows are declared `atLeast` and laid taller, and `hRule="exact"` is the one lever that moves a page

**14 Dec 2026, agent investigation.** Engine in the tree `ee5a5b45773ee07f`
(`regress.engine_fingerprint("docx")`), which is the engine `benchmarks/gverify/*.json` and
`benchmarks/GOOGLE-PAGES.json` are stamped with, so every store number quoted below is a number
about the bytes measured here. Clone `7bbbf9a`, `git log -1` at 14 Dec.

Nothing was pushed, committed or written outside `/scratch`. No Drive upload was made; where a
Google number appears it is the store's, not a fresh round trip (see §7).

---

## 0. Corpus paths, and the commands that produced every number here

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS && bash tools/p2w-bench/build-engine.sh          # JDK from Adoptium + PDFBox-Android, 8 s compile
bash tools/p2w-bench/corpus-fetch.sh                                 # 244 PDFs -> /scratch/work/p2w/corpus, 0 missing

# the three documents (two travel in the repo, one in the release corpus)
benchmarks/realworld/041122-Account_Opening_Form.pdf                 (9 pages)
benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf        (9 pages)
benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf        (10 pages)

# convert one PDF exactly as the corpus bench does
cd tools/engine-verify && java -cp out:libs/aar/classes.jar ConvertOne <pdf> /scratch/work/conv
#   -> 041122-Account_Opening_Form  pages=9  paragraphs=480
#   -> Account_Opening_Form_Fillable_filled  pages=9  paragraphs=473
#   -> Prakashan_Print_Fidelity_Handbook  pages=10  paragraphs=335

soffice --headless --convert-to pdf --outdir lo <docx>               # the LibreOffice leg
python3 tools/p2w-bench/pagecount.py                                  # the store's table (read-only)
```

My LibreOffice renders reproduce the store's LibreOffice column exactly: **10 / 10 / 10 pages**
against the store's 10 / 10 / 10 (`benchmarks/gverify-lo/*.json`), so the `.docx` under analysis is
the `.docx` that was measured. Google's column in the store is **12 / 12 / 13**.

Two helpers I wrote for this run, both in `/scratch/work` (not in the repo):
`pagegroups.py` (per-source-page-group declared height vs the 16,838-twip sheet, from
`word/document.xml`) and `mutate.py` (structural mutations of a `.docx` + re-render, so a cause is
established by experiment rather than by reading code).

---

## 1. What sits on the surplus pages in the SOURCE — nothing. The source is 9/9/10 pages of content and the writer lays it 3 pages taller

**The source PDFs have exactly the pages the store calls `source`.** No 10th page exists in either
9-page form, and no 11th in the handbook:

```
python3 -c "import pymupdf; d=pymupdf.open('<pdf>'); print(len(d))"   ->  9 / 9 / 10
```

Every source page carries real, dense content — this is not a case of trailing blank sheets:

| doc | source page | words | drawings | images |
|:--|--:|--:|--:|--:|
| 041122-Account_Opening_Form | p1..p9 | 602, 545, 818, 570, 1809, 1635, 540, 579, 350 | 646 … 26 | 1 on p1, 0 after |
| Account_Opening_Form_Fillable_filled | p1..p9 | 616, 545, 818, 570, 1809, 1635, 540, 579, 350 | same shape | 1 on p1 |
| Prakashan_Print_Fidelity_Handbook | p1..p10 | 333, 656, 606, 215, 366, 396, 257, 429, 378, 369 | 35 … 414 | 30 every page |

And the pages are full to the edge — the last substantive ink on the tightest page of the form
(`041122` p7) is at **y = 802.7 pt on an 841.9 pt sheet (95.3 %)**, with the printed page number
"7" at y 824.3–843.4. On the handbook the running foot sits at **y = 828.2 pt (98.4 %)** on nine of
ten pages.

**Where the extra page actually comes from, per page.** Matching each rendered page to the source
page it carries by word-set overlap (not by order):

```
LO p1..p6  <- source p1..p6   overlap 0.94-0.98
LO p7      <- source p7       overlap 0.93   178 unique words
LO p8      <- source p7       overlap 0.90   156 unique words     <-- SOURCE PAGE 7 IS SPLIT
LO p9      <- source p8       overlap 0.97
LO p10     <- source p9       overlap 0.98                        <-- the surplus sheet
```

So on the LibreOffice leg the one surplus sheet is **source page 7, laid as two pages**. The
handbook is clean in LibreOffice (10 = 10) and its surplus is Google-only.

That also matches the store's own description of the surplus sheets: `gverify` records
`p10 143w/5draw/0img`, `p11 125w/142draw/665img`, `p12 0w/1draw/15img` for `041122` — the tail of a
page's text, then the page's anchored shapes, then a trailing sheet carrying one drawing. Those are
the *remnants* of a page that overflowed, not source content that was lost.

---

## 2. Which structural features drive the extra height — measured in twips

### 2a. What the three documents are, structurally (read from the bytes)

| feature | 041122 | Fillable_filled | Prakashan |
|:--|--:|--:|--:|
| `w:sectPr` in the body | **1** | 1 | 1 |
| `headerReference` / `footerReference` | **0 / 0** | 0 / 0 | 0 / 0 |
| header/footer parts in the zip | **none** | none | none |
| `w:br w:type="page"` | 8 | 8 | 9 |
| source-page groups (= breaks + 1) | 9 ✓ | 9 ✓ | 10 ✓ |
| `w:pgSz` | 11906 × 16838 | 11906 × 16838 | 11906 × 16838 |
| `w:pgMar` top/right/bottom/left | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| `<wp:anchor>` / `<wp:inline>` | **2653 / 0** | 2656 / 0 | **502 / 0** |
| `<w:tbl>` (top-level / nested) | 26 / 0 | 28 / 0 | 13 / 1 |
| `<w:trHeight>` rows | 88 | 88 | 79 |
| text runs with **no** `w:sz` | **212 / 1423 (14.9 %)** | 215 / 1441 (14.9 %) | **349 / 1399 (24.9 %)** |
| `docDefaults` `w:sz` | 22 (11 pt) | 22 | 22 |

**Three candidate causes are dead on the bytes, not on reasoning:**

* **Section breaks — no.** One `sectPr`, at the end of the body. There is no section break anywhere.
* **Header/footer gap — no.** There is no header or footer part in any of the three zips and no
  `headerReference`/`footerReference`: the document has no footer to leave a gap. (This is the
  footer-gap arm the prior art already refuted; here it is refuted structurally.)
* **Page-break placement — no.** The breaks are exactly at the source page boundaries: 8 breaks
  for 9 source pages, 9 for 10. The groups line up 1:1 with the source pages.
* **Images at wrong scale — no.** Every drawing is anchored (`relativeFrom="page"`, `behindDoc="1"`,
  0 inline), so no image consumes flow height at all; and the extents match the source placements to
  0.1 pt — e.g. the handbook's plate on p1 measures 515.9 × 225.7 pt in the source and the `.docx`
  carries an extent of exactly 515.905 × 225.709 pt. Images are not the driver.

### 2b. The one page that overflows is declared at 99.4 % of the sheet

`python3 /scratch/work/pagegroups.py <docx>` — declared height per source-page group, from
`before + after + line` for paragraphs and `trHeight` (or the taller cell content) for rows:

| doc | worst group | declared | fill of 16,838-tw sheet | slack | table rows in it | twips of `trHeight` |
|:--|:--|--:|--:|--:|--:|--:|
| 041122-Account_Opening_Form | **g7** | **16,731 tw = 836.5 pt** | **99.4 %** | **107 tw = 5.3 pt** | 24 | 16,649 |
| Account_Opening_Form_Fillable_filled | **g7** | 16,731 tw = 836.5 pt | 99.4 % | 107 tw = 5.3 pt | 24 | 16,649 |
| Prakashan_Print_Fidelity_Handbook | g7 | 16,036 tw = 801.8 pt | 95.2 % | 802 tw = 40.1 pt | 3 | 570 |

The form's page 7 is **one 24-row table covering 98.9 % of the sheet on its own** (16,649 tw), plus
three spacer paragraphs (80 + 1 + 1 tw). Five and a third points of slack. Any reader that lays a
single row or line a hair taller than declared pushes this page over.

### 2c. The rows are declared `atLeast`, and LibreOffice lays two of them far taller

Every one of the 88 rows is `w:hRule="atLeast"`. Declared vs **laid**, measured from the horizontal
rules in the LibreOffice render of pages 7–8 (row pitch = distance between consecutive full-width
rules):

```
declared trHeight   : 463  1682  344-348 x15  819  346  345  583  820  820  816  4630  827  tw
                     23.1  84.1  17.2-17.4 x15 41.0 17.3 17.3 29.1 41.0 41.0 40.8 231.5 41.4  pt
laid by LibreOffice : 23.2 280.2  17.2-17.7 x15 40.9 17.3 17.3 29.1 41.0 41.0 40.8 290.3 41.6  pt
                            ^^^^^ +196.1 pt                              ^^^^^ +58.8 pt
```

(sum of declared trHeight = 16,649 tw = 832.5 pt; laid on page 7 = 759.1 pt of it, the rest on page 8)

Two rows grow, by **+254.9 pt in total**, and the group needs **1,087 pt on an 842 pt sheet**. That
is the surplus page, and it is a row-height defect, not a pitch defect: the 15 rows of ~17.3 pt are
laid at 17.2–17.7 pt against a declared 17.2–17.4 pt and a drawn pitch of **17.5 pt** measured on the
source page (20 full-width rules at y 108.5 … 524.8, gaps 17.3–17.6). **The declared pitch is right;
the growth is in two rows whose cell content is taller than the declaration.**

**Why those two rows grow — the mechanism, from the bytes.** The row declared 1,682 tw (84.1 pt)
holds a single cell whose one paragraph is:

```xml
<w:tcW w:w="10636"/>                                    <!-- 531.8 pt wide -->
<w:pPr><w:pStyle w:val="TableText"/><w:spacing ... w:line="200" w:lineRule="exact"/>
       <w:ind w:left="9452"/></w:pPr>                    <!-- 472.6 pt of indent -->
<w:r><w:rPr><w:rFonts w:ascii="Effra"/><w:b/><w:color w:val="2A2076"/></w:rPr>
    <w:t>Annexure-1 Income-tax Rules, 1962 FORM NO.60 … rule 114B</w:t></w:r>
```

* the run carries **no `w:sz`**, so it inherits `docDefaults` **`w:sz="22"` = 11 pt** — the rest of
  the 1 pt text layer is written `w:sz="2"` (1,211 of 1,423 runs);
* the indent leaves **10,636 − 9,452 = 1,184 tw = 59.2 pt** of usable width for a **271-character**
  run;
* the line is declared `w:line="200" w:lineRule="exact"` = 10 pt, i.e. **smaller than the 11 pt font
  it has to set**.

The reader wraps the 271 characters to ~21 lines in 59 pt and cannot lay them in 10 pt, so the row
grows from 84.1 pt to 280.2 pt.

### 2d. Causal proof by mutation (LibreOffice, same pod, same renderer)

`python3 mutate.py <docx> mut <mutation>` then `soffice --headless --convert-to pdf`, page count
with PyMuPDF:

| arm | change | 041122 pages | words |
|:--|:--|--:|--:|
| HEAD | — | **10** | 7,900 |
| A | every `w:sz` restored on the 212 un-sized runs (`addsz 2`) | **10** | 7,900 |
| B | every `w:ind` inside a table cell removed (490 edits) | **10** | — |
| C | every `trHeight` `hRule="atLeast"` → **`"exact"`** (88 edits) | **9** | 7,770 |

Arm A is the informative one: restoring `w:sz` lays that row at exactly its declared **84.1 pt** —
it removes **196.1 of the 254.9 pt** of growth (77 %) — and the page still spills, because row 22
keeps **+20 pt** (laid 251.5 pt against 231.5 declared) and the page had only 5.3 pt of slack. So
the missing `w:sz` is a real writer defect and the largest single contributor, but on its own it is
**not sufficient**: 832.5 + 20 = 852.5 pt still exceeds 842.

Arm C is the one that clears the page: with the rows declared `exact` the reader cannot lay more
than the declaration, the group lays 832.5 pt, and the document is 9 pages. It costs **130 of 7,900
words (1.6 % of the document, 13 % of that page)** — the overflow of the 271-character run and of
row 22's disclaimer text is clipped instead of spilling.

---

## 3. Same kind, clean — and the general rule that separates them

`GOOGLE-PAGES.json` (engine `ee5a5b45773ee07f`, measured 14 Dec 10:12–10:27Z) holds `google` and
`source` for all 244 documents. **The three documents in this brief are the only multi-page
documents in the corpus that gain pages in Google**: 12 documents have ≥ 3 source pages, 3 of them
are refused, and those 3 are exactly these.

The 8 clean multi-page documents, converted here and measured the same way:

| document | src | Google | LO | worst-group fill | slack |
|:--|--:|--:|--:|--:|--:|
| table-across-page-break-repeated-header | 3 | 3 | 3 | **95.6 %** | 37.4 pt |
| gst-invoice-multipage-item-table | 4 | 4 | 4 | **93.5 %** | 55.0 pt |
| very-long-single-column-table | 3 | 3 | 3 | 89.6 % | 87.2 pt |
| bank-statement-5-pages | 5 | 5 | 5 | 74.4 % | 215.5 pt |
| 324_loan_amortisation_schedule | 7 | 7 | 7 | 71.9 % | 236.8 pt |
| 602_bookmarked_annual_report | 3 | 3 | 3 | 31.3 % | 578.8 pt |
| 412_page_labels_roman | 5 | 5 | 5 | 13.3 % | 729.9 pt |
| **041122-Account_Opening_Form** | 9 | **12** | 10 | **99.4 %** | **5.3 pt** |
| **Account_Opening_Form_Fillable_filled** | 9 | **12** | 10 | **99.4 %** | **5.3 pt** |
| **Prakashan_Print_Fidelity_Handbook** | 10 | **13** | 10 | **95.2 %** | **40.1 pt** |

**The rule, stated as a scope and not as a document list:**

> A page group is at risk when its **declared** height leaves less slack than the height the reader
> adds on top of it. That slack is what separates these three from the eight: the clean documents
> that sit as full as the handbook (95.6 % and 93.5 %) have 37–55 pt of slack, and the two forms
> have **5.3 pt** — a page laid at 99.4 % of the sheet has no room for a single row to be laid a
> point taller.

Two caveats I measured rather than assumed:

* **The sheet is not always 16,838 tw.** `landscape-page-inside-portrait-document` (clean, 3/3) has
  three `sectPr` with `pgSz` 11906×16838, **16838×11906 (landscape)**, 11906×16838 — so the same
  arithmetic applied with one hard-coded sheet size calls that page 261 % over when it is not. Any
  predicate of this shape must be evaluated per section, against that section's own sheet.
* **"Reader growth" is not a predictor and must not be sold as one.** `pagegroups.py` charges
  1.18 em per `exact` line as an upper bound; that model says the handbook has 6 groups over the
  sheet when Google only adds 3 pages, and it says 041122's g7 is over by 695 tw when LibreOffice
  actually adds 2,549 tw. It is an ordering device, not a page-count model — which is the same
  conclusion `PAGE-COUNT-THE-13-RE-MEASURED-THE-PREDICTOR-REFUTED-…-13DEC-fixer.md` reached for
  `googleLineExcessTw`.

---

## 4. What the prior art already settles (not re-derived here)

* **Table growth is real and the page rewrite cannot pay it** — `PAGE-COUNT-TABLE-GROWTH-IS-REAL-AND-THE-REWRITE-CANNOT-PAY-IT-11DEC-fixer.md`: `cellGrowTw` is charged but is not in the overrun test at `:1725`; the only paragraph that pays is the last one on the page, placed by an absolute gap. My measurement is consistent and sharper: on 041122's page 7 the last block is a **table**, there is no paragraph gap to shave, and the slack is 5.3 pt — the payment has to come out of the **rows**.
* **The 1.18-em per-line predictor is refuted** — `PAGE-COUNT-THE-13-RE-MEASURED-THE-PREDICTOR-REFUTED-AND-THE-GAP-THAT-GOOGLE-REPEATS-13DEC-fixer.md` (13 one-page refusals re-measured; 6 of them reproduce the source to within 1.4 pt and Google still makes two sheets; `googleLineExcessTw` rewritten to Google's documented charge and measured: 0 cleared, 2 worse). This is why I do not present the growth model in §3 as a page-count predictor.
* **The footer gap is not the surplus sheet.** The brief names `PAGE-COUNT-THE-SURPLUS-SHEET-IS-NOT-THE-FOOTER-GAP-10DEC-relay.md` — **that file does not exist in this clone** (`ls FINDINGS | grep -i surplus` returns `28dAtxt-01-T12-…`, `401-SURPLUS-SHEET-IS-A-DRAWING-PINNED-ROW-INNOCENT-13DEC-relay.md`, `401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md`). The 10 Dec footer work that is present says the same thing twice: `10DEC-THE-FOOTER-GAP-PAYS-THE-TABLE-GROWTH-2-OF-2-REFUSALS-CLEARED-fixer.md` (the footer's gap pays 1,701 tw of table growth on two stamp documents; `07_stamp_over_table` shaved 14 tw of 1,701 — "the footer is not what carries its overflow") and `10DEC-CARRIER-TOP-MOVES-18-IMAGES-FOOTER-GAP-REFUTED-fixer.md`. My §2a finding — **no header/footer part exists in any of these three `.docx`** — is the structural version of the same result.
* **The `atLeast` + reader-face arm is refuted document-wide** — `THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md`: 81 worse, 24 better, 138 unchanged on a clean-HEAD control; and its structural obstacle — the `atLeast` branch is unreachable on an `autoPage` page. My arm C is a *different* construct (row `hRule`, not line `lineRule`) and my measurement of the blast radius is §5.
* **Google ignores `hRule="atLeast"` and lays the row at `max(content, declaration)`** — `08DEC-RUNG-OFF-38-BETTER-11-WORSE-GOOGLE-IGNORES-ATLEAST-DECLARATION-fixer.md`, three Drive arms at 290/300/390 tw all identical to the hundredth at a 20.52 pt pitch against a 14.5 pt declaration. **The declared-height law `(round(declared_pt / 0.75) + 1) * 0.75` was measured on `hRule="exact"` rows.** That is the prior art that makes the lever in §5 the right one and not a guess.

---

## 5. Verdict — the lever, and what it costs

**The one lever with measured evidence of removing a surplus page here is the row declaration:
`w:trHeight` with `w:hRule="exact"` at the drawn pitch, where the writer today writes
`hRule="atLeast"` (88 rows on 041122, 88 on the fillable twin, 79 on the handbook).**

It is a general construct, not a rule about a document: it is one attribute on every table row the
writer already emits, it names no document, and it is the only row declaration Google binds
(§4, 08DEC: `atLeast` is ignored, the declared-height law was measured on `exact`).

Measured, on this pod, on the engine in the tree:

| | 041122 | the 8 clean multi-page docs |
|:--|:--|:--|
| pages, HEAD → rows-exact | **10 → 9** | 7/5/3/5/4/3/3/3 → **identical, all 8** |
| words, HEAD → rows-exact | 7,900 → 7,770 (**−130, 1.6 %**) | **0 lost on every one** |

and the defect that feeds it, which should be fixed alongside because it is not a trade at all:

* **212 of 1,423 text runs in 041122 (14.9 %) and 349 of 1,399 in the handbook (24.9 %) carry no
  `w:sz`** and therefore inherit `docDefaults w:sz="22"` (11 pt) instead of the 1 pt the rest of the
  text layer is written at. On 041122's page 7 that alone accounts for **196.1 of the 254.9 pt** of
  row growth (arm A, §2d). Restoring `w:sz` does not by itself clear the page; it removes 77 % of
  the growth the page has no room for.

**What this lever does NOT do, stated plainly:**

1. **It does not touch the handbook's surplus.** Prakashan is clean in LibreOffice (10 = 10) and
   gains 3 pages only in Google. Nothing in its local bytes distinguishes it from the clean
   comparators except its 95.2 % worst-group fill / 40.1 pt slack and its 24.9 % un-sized runs, and
   `exact` rows change nothing on it in LibreOffice (10 → 10, measured). **Its 3 surplus pages are
   not attributed by this investigation** — that needs the Google leg (§7).
2. **5.3 pt of slack is thinner than Google's own staircase.** 08DEC measured that Google lays an
   `exact` row at `(round(pt / 0.75) + 1) * 0.75` — i.e. it rounds **up** to a 0.75 pt step. Over 24
   rows that is up to **18 pt** of growth on a page with 5.3 pt of slack. The engine already owns
   the counter-measure — `ROW_RUNG_UNDER_TW` (10 tw = 0.5 pt) at `DocxWriter:7175`, which 08DEC
   disabled for `atLeast` rows precisely because Google ignored them. On `exact` rows the rung is
   the measured law, so the two go together: **`exact` + the rung**, not `exact` alone.
3. **It clips.** 130 words on 041122's page 7 are cut rather than spilled. They are text-layer words
   (the 1 pt searchable layer — the visible ink is the 2,653 anchored shapes), so this is
   `text_recall`, not `share5`; but `RANKING.csv` already reads `text_recall 99.68` for this
   document and the gate's rule is that no document gets worse. It must be measured on the corpus
   before it is landed, not asserted.

The other two candidates I tested are dead on measurement, and I record them so the next run does
not pay for them again: restoring `w:sz` alone (10 pages, arm A), removing the cell indents (10
pages, arm B).

---

## 6. The cheap next measurement

**Two Drive renders of one document, no corpus rebuild: `gpage.py` (or `gmeasure.py`) on `041122`
HEAD versus `041122` with the 88 rows set to `hRule="exact"`, reading the exported PDF's row pitch
on page 7.**

It answers both open questions in one round trip, and both are already instrumented in the repo:

1. **Does Google grow that row the way LibreOffice does?** LibreOffice lays row 1 at 280.2 pt against
   a declared 84.1 pt. If Google's export shows the same growth, §2c's mechanism is confirmed in the
   renderer that matters; if it does not, 041122's Google surplus is a different defect from its
   LibreOffice surplus and the lever must be aimed elsewhere.
2. **Does `exact` hold, and does the 0.75 pt staircase eat the 5.3 pt of slack?** Read the laid row
   pitches off the export and compare with the 344–348 tw declaration. That is a measurement of 24
   numbers, not a judgement, and it decides whether the rung has to come with the lever.

Cost: two uploads, two exports, one `gmeasure.py --analyze` — minutes, on a document whose two
builds already exist as `mut/*.docx` (rebuild with `mutate.py` from a fresh `ConvertOne`).

**Second, free, and worth doing in the same run:** a census of `w:trHeight` `hRule` values over the
244 converted `.docx` (one `corpus-convert.py --ensure`, then `grep -c 'hRule="atLeast"'` per
`document.xml`). That is the blast radius of the lever — 88 rows in one document is not the number
the gate needs; the number of documents whose rows would change is.

---

## 7. What I could not measure, and what is not stated in the sources

* **No Google leg was measured in this run.** Every Google number above is the store's
  (`benchmarks/gverify/*.json`, `benchmarks/GOOGLE-PAGES.json`, engine `ee5a5b45773ee07f`), not a
  fresh upload. I did not put anything in the user's Drive; §6 is the measurement that would, and
  it is cheap.
* **The handbook's 3 surplus pages are not attributed.** LibreOffice is clean on it, so whatever
  Google lays differently there is invisible to the local renderer. Its image scale is correct
  (extents match the source to 0.1 pt) and it has no header/footer and one section, so the three
  causes I could refute locally are refuted; the rest is unmeasured.
* **Whether Google honours `hRule="exact"` on a row in these three documents** rests on the 08DEC
  measurement quoted in §4, not on a measurement of these documents.
* **The word loss of 130 under arm C is a LibreOffice word count of the exported PDF**, not the
  corpus's `text_recall` check. It says words stopped being rendered; it does not say what the gate
  will score.
* The brief's fourth prior-art file, `PAGE-COUNT-THE-SURPLUS-SHEET-IS-NOT-THE-FOOTER-GAP-10DEC-relay.md`,
  **is not in this clone**; §4 quotes the two 10 Dec footer findings that are.
