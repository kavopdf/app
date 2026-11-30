# A row height cannot be right in both renderers. Measured: Google adds the border pair, LibreOffice does not, and no w:trHeight value satisfies both.

**30 Nov 2026, fixer slot 22:00 IST. Baseline engine `f4ce54f257d15f1c` (HEAD `d63ee882`), corpus from
`corpus-fetch.sh` (214 PDFs), baseline `.docx` set converted on the baseline engine.**

Three runs have priced `ROW-BORDER-PAIR-GUARDED-30NOV.patch` and each refused it for a different reason: 214
renders too expensive (30 Nov 18:56), 15 of 31 LibreOffice regressions (30 Nov 13:01), 30 new failing Google
check-instances (30 Nov 20:02). Nobody had asked the prior question — **is there any declared row height that is
correct in both renderers?** This run asked it, with probes, in Google, LibreOffice and the source PDF.

## 1. The measurement, five probes, two documents, three renderers

`303_discharge_summary`: five table rows declared `w:trHeight w:val="300" w:hRule="atLeast"`, `w:tblBorders`
`w:sz="3"` on top, bottom and insideH (pair = 6/8 pt = 0.75 pt = 15 twips). The source PDF's own row pitch is
**15.00 pt** (277.8, 292.8, 307.8, 322.8, 337.8 — identical to the LibreOffice render, to 0.1 pt).

| probe | change to the baseline `.docx` | LibreOffice | Google Docs | source |
|:--|:--|--:|--:|--:|
| baseline | none | 15.00 | **15.75** | 15.00 |
| A | `hRule="exact"`, `val=300` | 15.00 | **15.75** | 15.00 |
| B | `val=285`, `atLeast` (the guarded patch's form) | **14.25** | **15.00** ✓ | 15.00 |
| C | all `w:tblBorders` `w:val="nil"`, `val=300` unchanged | 15.00 | **15.00** ✓ | 15.00 |

`342_packing_list`: declared 310 twips, same `sz=3` pair, source pitch 16.00 pt.

| probe | change | LibreOffice | Google Docs | source |
|:--|:--|--:|--:|--:|
| baseline | none | 15.50 | **16.50** | 16.00 |
| D | `val=295`, `atLeast` | **14.75** | **15.75** | 16.00 |

Every Google figure is from a real Google Doc: `upload` → `GOOGLEDRIVE_COPY_FILE_ADVANCED` to
`application/vnd.google-apps.document` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF → row text baselines
read with PyMuPDF. The LibreOffice figures are `soffice --headless --convert-to pdf` on the same bytes. The
source figures are the corpus PDF itself.

## 2. The law, and it has two terms

$$
\text{Google lays } 15 \times \operatorname{round}\left(\frac{\text{declared}}{15}\right) + \text{pair twips},
\qquad \text{LibreOffice lays } \text{declared twips}
$$

* 300 → `15*20 + 15 = 315` twips = 15.75 pt. Measured 15.75.
* 285 → `15*19 + 15 = 300` twips = 15.00 pt. Measured 15.00.
* 310 → `15*21 + 15 = 330` twips = 16.50 pt. Measured 16.50.
* 295 → `15*20 + 15 = 315` twips = 15.75 pt. Measured 15.75.

The rounding term is new; the pair term is what the guarded patch already knew. **`hRule="exact"` does not
suppress the pair in Google** — probe A laid 15.75, byte-for-byte the same pitch as the baseline — so the one
obvious escape from `atLeast` is closed.

## 3. What follows, and it is the thing that has cost four runs

**The two renderers disagree about what a declared row height means, by exactly the border pair, and neither can
be taught the other's reading from inside a `.docx` row.** Therefore:

* The guarded patch (`val = pitch − pair`) is **Google-correct and LibreOffice-wrong by 0.75 pt a row** — measured: 14.25 in LibreOffice against 15.00 in Google and 15.00 in the source. Its 15
  LibreOffice regressions in `ROW-PITCH-GUARDED-COSTS-15-OF-31` are not a defect in the patch's arithmetic;
  they are the proxy reporting a document that is now wrong *in the proxy* because it was made right in Google.
  The two findings are the same fact seen from two sides.
* `regress.py --check` leg 2 refuses any document whose LibreOffice `share@5px` rises, so **the gate as written
  cannot accept any fix for this construct that works by changing the declaration.** That is not a bug in the
  gate's arithmetic either — after the patch the LibreOffice document genuinely is 0.75 pt a row short. It is a
  structural consequence of measuring the class in the renderer that does not show the defect.
* **The only form that is right in both renderers is probe C: the pair must be 0.** With `w:tblBorders` nil,
  Google lays exactly the declared pitch (15.00 measured) and LibreOffice lays the same declared pitch. Nothing
  in the declaration has to move. This is the engine's own existing mechanism — the comment at
  `DocxWriter.java:5773` already writes `nil` for a side the page did not draw and leaves that side's rule to the
  shape pass.

## 4. The population, from the corpus itself

Read from the 214 baseline `.docx` with the law above (`15*round(h/15) + pair` against the declared `h`):

| | |
|:--|--:|
| documents carrying a ruled table (`w:tblBorders` single with a non-zero horizontal pair) | **77** |
| ruled rows in those documents | **1652** |
| rows whose Google pitch differs from the declared | **1652 (100 %)** |
| rows whose declared height is already on Google's 15-twip rung | **178 (10.8 %)** |
| documents where every ruled row is on the rung (pair removal reproduces the pitch exactly) | **8** |

So removing the pair is exact for 8 documents, and for the other 69 the residual is the rung rounding, whose
**total** across a document's ruled rows is small: median 2.25 pt, 33 documents under 2 pt, 55 under 5 pt, worst
`324_loan_amortisation_schedule` at 61.5 pt over 246 rows. That residual is the part of this class that **Google
cannot do** — a 0.75 pt row quantum — and it is a finding to write down, not a patch to attempt.

The 77 is the same population the guarded patch engages ("5 of the 78 documents" it blocks, plus the ones it
moves), derived here from the bytes rather than from a conversion.

## 5. What this changes for the next run

The next attempt is **not** a declaration change. It is: emit the drawn horizontal sides of a ruled table as
`nil` in `w:tblBorders` and let the shape pass draw those rules, so the pair Google adds is zero and the declared
pitch — which is already the source pitch, 300 for 303 — is what both renderers lay. The `drawn` flag at
`DocxWriter.java:5773` and the "rule dropped from the shape pass at the same time" at line 5785 are the two
places; the rule must stop being dropped when its side stops being a border.

**What would prove this wrong:** a document whose rules are drawn as shapes and which Google then renders with
the rules missing, or with the rules displaced from the text.

**And the store already answers that, on the document the patch's own comment names.**
`314_tender_rfp_boq` is the case the guarded patch was written around, and its comment says its two lower
tables have `w:tblBorders` nil — "their rules exist only as page-anchored shapes". Its committed Google verdict on
this engine (`benchmarks/gverify/314_tender_rfp_boq.json`, engine `f4ce54f257d15f1c`) is **44 of 47, and it does
not fail `32_stroke_lines`**; its three failures are `42_justification_edges`, `60_text_column_right_edge` and
`63_table_rows`. So on that document Google drew the shape rules and drew them where the page had them. Only
**4 of 158** documents with failures fail `32_stroke_lines` at all, so shape-drawn rules are not being dropped in
general. The risk is real but it is not the common case, and the next run must still prove it on 303 before
building for the class.

## 6. Disclosures

* Nothing was committed to the engine. The tree is on HEAD `d63ee882`, `f4ce54f257d15f1c`; no patch was applied.
* Six probe files were uploaded to `kavopdf-verify-213`. **They were trashed by exact id**, listed below, never
  by a name query. Nothing else in Drive was touched; nothing was created in the user's Drive root.
* No corpus document, branch, release asset or row was deleted.
* The `upload` platform tool **does** return an `s3key` for a local file
  (`upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_UPLOAD_FILE", path=...)`), which closes pending item 2:
  a fixer run *can* render a locally built `.docx` in Google in the same slot it builds it. The chain that works
  is `upload` → `GOOGLEDRIVE_UPLOAD_FILE` → `GOOGLEDRIVE_COPY_FILE_ADVANCED(mimeType=application/vnd.google-apps.document)`
  → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`. Uploading with the Google Doc mime directly is refused
  (`HTTP 400: Invalid MIME type`); the copy is what converts.

Probe file ids, all trashed:
`1-u_NGZ3zc-YPaSSYfU7MHTHB8pbdavmV`, `1yqRBoHl43Wq5zQz8kzrbXaqKa0rdrNpeHIWjYuCnP98`,
`1lDvfzpkrieo1ZrSHp0burCig3xlHCIEN`, `15PYXQFFM_kmPi-AFvchGpNA8RvxqO42tQRJqSF9_KM0`,
`1lGWy4KsHF5OjUr-f0CLgSgRKPeGV_Afm`, `15A_znQWzKfpnZfTn6XD_3AWby84XOalbeQkndyeX6R0`,
`12fwtzYu2ERaOKADYxPollBXcOX293mGq`, `1hVdpUUhTtIjmfOhU_Sks9dAfcXliik-BTjCdJ6rVMgs`,
`1fX36TQAH3yOAb5gqrwLxdG6a4NxHdKeA`, `1Ey2GDzGeMNz9aGJ_ySPa4d24dxBtd1O1A_rOUXJNaI8`,
`1XRDmv7WPUse32cke7l9S9wDkvD1aD7VB`, `1ibeJqaJzmgCFME7skNSdHBTg_7Fo8ZhcCdAxpFH7QgQ`.

## 5a. And it is already in production: `314_tender_rfp_boq`, measured in Google

`314_tender_rfp_boq` carries three tables. Its first has real `w:tblBorders` (`sz=3`, declared 320); its second
and third have **all six sides `nil`** with declared 300, and their rules exist only as page-anchored shapes. The
last table's rows, read off the source PDF, a LibreOffice render of the same `.docx`, and a Google Doc made from
it this run:

| renderer | last-table row tops (pt) | pitch | document's last line |
|:--|:--|--:|--:|
| source PDF | 368.00, 383.00, 398.00, 413.00 | **15.00** | 776.57 |
| LibreOffice | 368.10, 383.10, 398.10, 413.10 | **15.00** | 776.80 |
| Google Docs | 366.56, 381.72, 396.72, 411.72 | **15.00** | 774.61 |

Declared 300, laid 15.00 in Google — not 15.75. **The pair is zero where the borders are nil, and both renderers
then lay the declared pitch.** The document's own store verdict is 44 of 47 with no `32_stroke_lines` failure, so
the shape-drawn rules survived the Google import too. The fix form is not a proposal; it is what two tables of a
scored document already do, and it is 2 pt from the source at the foot of the page where a bordered table pays
0.75 pt a row.

Probe ids from this measurement, both trashed by exact id: `133EEFTEPy0yDyurnDixKggf-CzipZk_W`,
`1yqG6BSw_oiGzxdCmXtouRLtunS_SnDM2c0R7ae4FhfY`.
