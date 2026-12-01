# The 8 unscorable documents are FOUR mechanisms, and two of them are constructs Google rewrites

**Measured 01 Dec 2026 by a sub-agent deployed by the 18:59 fixer run, engine `2d7332b40254490c`.
Nothing under `app/` was changed; no engine build was made, so every "after" below is a prediction
with its basis stated, not a measurement.** Every Google page count below is a real Drive import
(upload as a Google Doc → export to PDF), and it reproduces the store's recorded `pages` for all eight
exactly, which is what says the route is sound.

## 1. The eight, measured three ways

| document | source | LibreOffice | Google | extra page carries (Google) |
|:--|--:|--:|--:|:--|
| 041122-Account_Opening_Form | 9 | **10** | **11** | p10 579 w / 45 dr / 9 im; p11 125 w / 142 dr / 680 im |
| Account_Opening_Form_Fillable_filled | 9 | **11** | **11** | p10 579 w; p11 125 w / 144 dr / 679 im |
| Prakashan_Print_Fidelity_Handbook | 10 | **11** | **11** | p11 170 w / 27 dr / 41 im |
| 05_round_company_seal_curved_text | 1 | 1 | **2** | 0 words, 1 dr, 29 im |
| 60_page_border | 1 | 1 | **2** | 0 words, 1 dr, 16 im |
| 401_trifold_brochure | 1 | 1 | **2** | 0 words, 21 im (page 1: 342 chars, 0 images) |
| 350_question_paper | 1 | 1 | **2** | 1 word, 1 im |
| itr-computation-with-slab-table | 1 | 1 | **2** | 6 words, 6 dr, 2 im |

`00_page_count` is worth 8.0 clean documents and these eight are the whole of it: a document that
cannot be scored can never be called clean.

## 2. Four mechanisms, not two

**M1 — LOCAL, the flow runs a page long** (041122 +1, Fillable +2, Prakashan +1). The writer emits no
page break at all: zero `w:br w:type="page"` and zero `nextPage` sections in `DocxWriter.java`; the
only `sectPr` is the trailing one at line 1360. Page boundaries are left to the renderer and the fit
clamp under-counts. Aligning LibreOffice pages to source pages by word overlap shows exactly one split
per source page whose ink reaches the page bottom: 041122 LO p7 and p8 both land on src p7; Fillable
LO p1+p2 on src p1 and p8+p9 on src p7; Prakashan LO p9 holds 8 words — the running footer
"27 November 2026 11:42 IST" of source page 8 — pushed onto a page of its own. The headroom is the
number: Prakashan's lowest text bottom is 828.2 pt on an 841.89 pt page (13.7 pt of room), 041122's is
843.4 pt — 1.5 pt *below* the page box — against a measured drift of +2.0 to +8.45 pt.

**M2 — GOOGLE-ONLY, Google does not implement `w:lineRule="exact"`** (05_round_company_seal,
60_page_border). Both are decorative furniture where every letter and every border rectangle is its own
paragraph carrying one anchored shape, written `w:before="0" w:line="1" w:lineRule="exact"` with
`w:sz=2` (`DocxWriter.java` 698 / 1133 / 1153 / 2971). 05 has **63** such paragraphs, 60_page_border
**47**. Word and LibreOffice honour a 0.05 pt exact box; **Google's own re-export of the same Doc
rewrites every one of them to `w:line="14.4" w:lineRule="auto"`.** 63 × 14.4 pt ≈ 907 pt of flow that
LibreOffice charges ~3 pt for, on an 842 pt page, and the engine's declared flow sums to only 809.1 pt
(05) and 804.2 pt (60) — which is why LibreOffice is one page and Google is two. Lowest text on Google
page 1 is 841.5 pt (05) and 840.1 pt (60) on an 842 pt page: flush.

**M3 — GOOGLE-ONLY, Google rewrites `w:trHeight w:hRule="exact"` to `atLeast`** (401_trifold_brochure,
itr-computation-with-slab-table). The engine writes fixed row heights with `hRule="exact"`; Google's
re-export shows every one converted to `atLeast` with the height preserved (401: `4932 exact` →
`4932 atLeast`). A row declared 246.6 pt that Google treats as a minimum grows wherever a cell needs
more, and the flow after it is pushed down. 401's body is a one-row table (`trHeight 4932 exact`)
followed by one paragraph holding 21 anchored shapes; every one of the 26 anchors was checked against
the page box and **none overflows** (max bottom 595.3 on a 595.3 pt landscape page), yet Google puts
page 1 = 342 chars / 0 images and page 2 = 0 chars / 21 images.

**M4 — GOOGLE-ONLY, per-line accumulation on a page with 4.9 pt left** (350_question_paper). 96 lines,
no furniture, no tables; drift is monotone, −2.0 pt at line 1 to +6.9 pt at line 96, about
**+0.07 pt per line**. The engine's own flow total is 837.0 pt against 841.89, and Google's floor model
predicts 837.2 — it should fit by 4.7 pt and the accumulation eats exactly that. **The +0.07 pt/line
could not be derived from the model; it is measured, not explained.**

## 3. The finding that outranks the eight documents

**Google does not implement `w:lineRule="exact"` and does not implement `w:trHeight w:hRule="exact"`:
it rewrites both — to `auto` and to `atLeast` — in its own export of the file it was given.** The
engine therefore cannot express a 0.05 pt line box or a fixed row height to Google at all, at any
margin or any reserve. Any document whose page count depends on either construct must stop depending
on it. That is a limit of the renderer, not a bug in the writer, and it is why a fit-reserve patch
priced at 8.0 documents delivered 0.

This also corrects the 30 Nov reading of the trifold as "vector strokes emitted as 1 pt raster images,
which Google parks on a page of their own". The images are real and LibreOffice keeps them on the
correct page; the split is the row-height rule, not the rasterisation.

## 4. Smallest change per document — all predictions, none measured

| doc | mechanism | smallest change | predicted | confidence |
|:--|:--|:--|:--|:--|
| 041122 | M1 | emit a page break at each source page boundary instead of letting the flow find them | +1 → 0 | high for the count; it hides the drift rather than fixing it |
| Fillable | M1 | same | +2 → 0 | high |
| Prakashan | M1 | same | +1 → 0 | high |
| 05_round_company_seal | M2 | write all furniture anchors into **one** paragraph, as 401 already does: 63 line boxes → 1, removing ≈ 62 × 14.4 ≈ 890 pt | 2 → 1 | high — the arithmetic is the page |
| 60_page_border | M2 | same, 47 → 1, ≈ 660 pt | 2 → 1 | high |
| 401_trifold | M3 | stop declaring the layout table `hRule="exact"`, or move the 21 furniture anchors inside the cell so the row's growth cannot displace them | 2 → 1 | medium |
| itr-computation | M3 | declare the slab rows `atLeast` at the content's own height | 2 → 1 | medium |
| 350_question_paper | M4 | raise the page-fit reserve by ~7 pt on the last line of a page | 2 → 1 | medium |

**The M2 change is the one to build first**: it is one construct, it is the strongest arithmetic in
this file, and it is worth two documents that are currently worth zero.

## 5. What was not established

* The exact arithmetic of Google's per-line charge (M4). Fitted, not derived.
* Whether any proposed change works. No engine build was made — there is no before/after for M2, M3
  or M4.
* Why Google relocates a block of page-anchored shapes whose geometry is inside the page box. That is
  M3's weakest link.
* The 5 MB upload ceiling: never tested; the route used was `GOOGLEDRIVE_UPLOAD_FROM_URL` against the
  repo's `probe-docx` branch, because the platform `upload` tool returned TOOL_NOT_FOUND in the
  sub-agent's session. The artefacts are from an earlier run of the same engine; "same engine" rests
  on identical page counts and content, not on a hash.

**Nine Google Docs were created and all were left in place, by id:** 1i82J1Oeu_EdLpU-dlxQmhq-MuB-fEk202QT1MXl22Z0,
1uNCjickDTnM2R2hQmdnVacWl2z-m7PYf3bmWsMeLaIg, 1gDQh-cb-4Nz9I1HiCzLgqYilFPi4F9-Pz4CJx7WE2xE,
1Uj9MY1PHFuYR2y2VAXR_Au8TzKuspUkp22Q7pPfbrbc, 1KV-vC3hx58ggwnPfu6M_jgCU-6uoWBsCATq8WpsyTvg,
1TmuTuDDyACov9ZtkKUt6DMiu4JfCWm7FRkF9SfT0Gwg, 1qEOCEi-FGYMjf1cCAfveIkJWCyDWXvTJaNV21O3wuDY,
146Y4S_4LPJJ6Eiuz-mIGBNVWN-CXOOjvGodBToSzHl0, 1_JhXtdE2WkLwa0hCOFzhxTpg-nIdWnQ416rQYdZ_aQ8,
1ISUVMdKO8aauKDtKOzUN1VCECPhFhpKiy6JHc36QD6I.
