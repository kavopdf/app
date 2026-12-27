# 10_font_sizes on the 10 failing documents — measured answer

Date: 27 Dec 2026. Read-only probe; repo not edited, nothing committed.

## Provenance of the numbers below

* Cloned `kavopdf/app` (main) to `/scratch/work/CS`, built the engine with
  `tools/p2w-bench/build-engine.sh` (tree fingerprint `a2bf1e37da63c69e` = the `engine` field of all
  10 stored records in `benchmarks/gverify/*.json`), converted the 10 source PDFs with `ConvertOne`,
  ran `tools/p2w-bench/postpass.py` on each (the two merges `corpus-convert.py` applies).
  **All 10 `word/document.xml` sha256 hashes match the `docxml` of the stored records exactly**, so
  these are the bytes the stored verdicts were measured on. (The `.docx` committed in
  `tools/engine-verify/--help/` are NOT those bytes for 8 of the 10 — they are an older build.)
* Published them to a brand-new release `p2w-font10probe-27dec` and ran `tools/p2w-bench/gcheck.py`
  with the new suffix `font10p27` (upload → Drive convert → PDF export → `gverify.collect`), records
  written outside the repo.
  **The 10 new records reproduce the stored verdicts exactly** (same `failed` list, same passed/total).
* Size sets re-computed with the check's own code: `verify_google.runs()` on the source PDF and on
  the Google export, quantised with `expressible()` (`verify_google.py:5563-5565`).

## The check, as written

`tools/p2w-bench/verify_google.py:5563-5572`

```python
def expressible(pt):                       # 5563
    """The size a page can be written at: DocxWriter.halfPointsDown, line 5051."""
    return max(2, min(3276, int(math.floor(pt * 2)))) / 2.0
s_sizes = collections.Counter(expressible(r["size"]) for r in s_runs)   # 5568
g_sizes = collections.Counter(r["size"] for r in g_runs)                # 5569
common  = sum(1 for k in s_sizes if k in g_sizes)                       # 5570
checks["10_font_sizes"] = (len(s_sizes), common,                        # 5571
                           len(s_sizes) == 0 or
                           common >= max(1, int(len(s_sizes) * 0.8)))   # 5573
```

So: source side = the **set** of sizes after `floor(2*size)/2` (the writer's own rule,
`DocxWriter.halfPointsDown`, `DocxWriter.java:11276-11279`); render side = the exact set of sizes in
the Google export; **pass when `common >= max(1, int(len(s_sizes)*0.8))`**.

## Per-document result (source set vs render set, threshold, missing sizes)

`need` = `max(1, int(len(s)*0.8))`; `common` = sizes present on both sides.

| # | document | source set (quantised, pt) | Google render set (pt) | common / need | missing sizes | whose |
|---|---|---|---|---|---|---|
| 1 | Account_Opening_Form_Fillable_filled | s=10: 3.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 10.0 | g=4: 2.2, 7.0, 10.0, 11.0 | 2 / 8 | **3.5, 5.0, 5.5, 6.0, 6.5, 7.5, 8.0, 9.0** | engine |
| 2 | 69_two_col_legal_numbered_clauses | s=4: 7.5, 8.0, 8.5, 12.0 | g=2: 8.5, 12.0 | 2 / 3 | **7.5, 8.0** | renderer |
| 3 | 400_comic_page_speech_bubbles | s=4: 6.0, 7.0, 7.5, 10.0 | g=1: 7.0 | 1 / 3 | **6.0, 7.5, 10.0** | renderer |
| 4 | 041122-Account_Opening_Form | s=10: 3.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 10.0 | g=3: 2.2, 10.0, 11.0 | 1 / 8 | **3.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0** | engine |
| 5 | Prakashan_Print_Fidelity_Handbook | s=15: 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 9.5, 10.0, 11.0, 12.0, 16.0, 19.0, 29.0, 33.0 | g=15: 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 10.0, 10.5, 11.0, 12.0, 15.5, 18.5, 28.5, 33.0 | 10 / 12 | **9.0, 9.5, 16.0, 19.0, 29.0** | mixed: 9.0 & 9.5 renderer; 16.0, 19.0, 29.0 engine |
| 6 | policy-2col-spanning-section-heading | s=9: 6.5, 7.0, 7.5, 8.0, 9.0, 9.5, 11.0, 12.5, 24.0 | g=6: 7.0, 7.5, 8.0, 9.0, 9.5, 24.0 | 6 / 7 | **6.5, 11.0, 12.5** | renderer |
| 7 | 15_stamp_on_scanned_page | s=1: 15.0 | g=0: (no text runs at all) | 0 / 1 | **15.0** | renderer |
| 8 | 331_pid_diagram | s=4: 5.0, 5.5, 6.0, 8.0 | g=1: 8.0 | 1 / 3 | **5.0, 5.5, 6.0** | renderer |
| 9 | script-devanagari-heavy-08 | s=5: 9.0, 10.5, 11.0, 11.5, 19.0 | g=3: 9.0, 11.0, 11.5 | 3 / 4 | **10.5, 19.0** | engine |
| 10 | magazine-2col-pullquote-spanning | s=7: 7.0, 8.0, 9.0, 11.0, 15.0, 20.0, 30.0 | g=4: 7.0, 11.0, 20.0, 30.0 | 4 / 5 | **8.0, 9.0, 15.0** | renderer |

(Run counts in the source are in `expressible()` buckets; e.g. Fillable's 6.0 bucket is 847 runs,
Prakashan's 9.0 bucket 40 runs, magazine's 9.0 bucket 32 runs.)

## Whose fault: the engine's or the renderer's

### A. The engine's — 3 of the 10 (plus 3 sizes of Prakashan)

The `w:sz` values the engine actually wrote into `word/document.xml`:

| document | w:sz in the .docx (pt : runs) |
|---|---|
| Account_Opening_Form_Fillable_filled | 1.0 : 1167, 7.0 : 17, 10.0 : 5, none (style 16 pt) : 215 |
| 041122-Account_Opening_Form | 1.0 : 1174, none : 212 |
| Prakashan_Print_Fidelity_Handbook | 5.5:30, 6.0:43, 6.5:234, 7.0:391, 7.5:191, 8.0:39, 9.0:40, 9.5:13, 10.0:26, 10.5:24, 12.0:2, **15.5:4, 18.5:9, 28.5:2**, 33.0:2 |
| script-devanagari-heavy-08 | 9.0 : 5, 11.0 : 35, 11.5 : 2 |

**A1. The two Account forms: the text is written at 1.0 pt because the engine takes the `Tf`
operand, not the drawn size.** The page draws its body with `/TT0 1 Tf` and a
`6 0 0 6 x y Tm` text matrix (measured in the content stream of
`Account_Opening_Form_Fillable_filled.pdf` page 1: 28 `Tf` occurrences, all size `1`), so the glyphs
are 6.0 pt while the `Tf` operand is 1.0. In
`PdfToWord.GlyphCollector.processTextPosition` (`PdfToWord.java:2250`, the assignment at
`:2302-2308`):

```java
g.sizePt = tp.getFontSizeInPt() > 0 ? tp.getFontSizeInPt() : tp.getFontSize();   // 2302
g.size   = tp.getFontSize()   > 0 ? tp.getFontSize()   : tp.getFontSizeInPt();   // 2303
...
if (Math.abs(ctmScale - 1.0) > 1e-4) { g.sizePt *= ctmScale; g.size *= ctmScale; }  // 2306-2309
```

`g.size` is the `Tf` operand (1.0), and that is what becomes the run size; `DocxWriter.runXml`
(`DocxWriter.java:7884`, the write at `:7916`) then writes
`halfPointsDown(run.sizePt)` → `max(2, floor(1.0*2))` = 2 half-points = **1.0 pt**. Every one of the
8/9 missing sizes is a size the engine never wrote; 1167 (resp. 1174) runs carry `w:sz="2"`.

Side note: the renderer then does change what the engine wrote — those 1.0 pt runs come back from
Google at **2.2 pt** (1188 runs) — but that is a size the source never drew, and it is not why any
size is missing.

**A2. Prakashan's 16.0 / 19.0 / 29.0** are drawn at 15.999756 / 18.999756 / 28.999512 pt (PyMuPDF
span sizes) with `Tf` ≈ 0.985× that, so the engine's `g.size` (= `Tf`) floors to 15.5 / 18.5 / 28.5
and writes `w:sz` 31 / 37 / 57 (4, 9 and 2 runs). The check rounds the source to 0.1 pt
(`verify_google.py:324`, `"size": round(sp["size"], 1)`) → 16.0 → `expressible(16.0)` = 16.0.
Note this is the **same** `Tf`-vs-drawn-size field as A1, not a quantisation artefact of the export:
Google renders the sizes the .docx names (the export shows 15.5 / 18.5 / 28.5).

**A3. script-devanagari-heavy-08's 10.5 and 19.0** are never written at all. The source draws
10.5 pt on the six `"+ "` separators of the conjunct table (cells such as `ष् + ण`) and 19.0 pt on
one bold `", "` in the heading line. The cell is written as **one run at the cell's single size**
(`ष् + ण` at `w:sz 22` = 11.0 pt) — the cell model carries one size per line
(`PdfToWord.Table.CellPara`, `PdfToWord.java:386-396`, field `size` at `:389`) and
`DocxWriter.cellParaXml` (`DocxWriter.java:11191`, write at `:11213`) emits one `w:sz` for the whole
line; the same for the heading line, written as one run at 11.5 pt. Nothing to do with Google.

### B. The renderer's — 7 of the 10 (plus 2 sizes of Prakashan)

For every size in that group the `w:sz` **is already in the .docx**, and every run carrying it sits
inside `w:txbxContent` (an anchored text box), and its text is **absent from the Google export**:

| document | missing size : runs in .docx | of those, in `w:txbxContent` | sample text |
|---|---|---|---|
| 69_two_col | 7.5 : 2, 8.0 : 2 | 4 / 4 | "Agreement • Numbered clauses…", "Page 1", "R. Sundaram, Partner" |
| 400_comic | 6.0 : 6, 7.5 : 17, 10.0 : 1 | 24 / 24 | "RAVI", "MEENA", "Check batch 7", "I will fix it" |
| Prakashan | 9.0 : 40, 9.5 : 13 | 53 / 53 | "Typography and character coverage", "A proof is not finished…" |
| policy-2col | 6.5 : 1, 11.0 : 1, 12.5 : 1 | 3 / 3 | "Nirvaan Packaging Industries…", "4.5", "Leave without pay…" |
| 15_stamp | 15.0 : 2 | 2 / 2 | "14 JUL 2025", "TRUE COPY" (export has no text at all) |
| 331_pid | 5.0 : 14, 5.5 : 8, 6.0 : 3 | 25 / 25 | "TT1", "T-101", "CHILLED WATER" |
| magazine-2col | 8.0 : 1, 9.0 : 32, 15.0 : 1 | 34 / 34 | "38", the body paragraphs, the pull quote |

Google Docs' import does not carry the text of a floating drawing: `DocxWriter.java:684-690` records
the same mechanism ("a `wps:txbx` inside a `wp:anchor` with `behindDoc` comes back from Drive as
pixels with no text layer, so every character in it is missing from the export, while LibreOffice
keeps all of them"), and `FINDINGS/22DEC-PRAKASHAN-THE-MISSING-TEXT-IS-THE-349-TEXTBOXES-22DEC-relay.md`
measures it on Prakashan (349 `w:txbxContent`, 12,042 of 356,054 chars inside them, 10,160 missing).

So: **not font substitution and not export quantisation.** The export's fonts are substituted
(ArialMT / Verdana / Webdings / Type3 where the source drew Effra), but the size survives the
substitution — the docx's 7.0 and 10.0 come back as 7.0 and 10.0. The size is missing because the
runs' *text* never reaches the export.

### Tally

* 3 documents engine-side (Account_Opening_Form_Fillable_filled, 041122-Account_Opening_Form,
  script-devanagari-heavy-08) + 3 sizes of Prakashan.
* 7 documents renderer-side (69_two_col, 400_comic, policy-2col, 15_stamp, 331_pid, magazine-2col)
  + 2 sizes of Prakashan.

## Decision question: is there ONE untried engine lever?

**No — there is no untried lever in `DocxWriter.java` / `PdfToWord.java` that can be claimed to
clear `10_font_sizes` on at least one of the 10 without making another document worse.** Every
candidate is either already tried, or not a size lever, or moves many documents.

**1. The size lever on the three engine-fault documents is the `Tf`-vs-drawn-size field, and both
halves of it are already tried and reverted.** `tools/p2w-bench/ATTEMPTS.json`
(`defect-group-big:font`, 3 attempts, state `open`):

* attempt 2 (25 Dec, "the emission half alone" — `drawnPt()` and its three emission sites, 44 added
  lines) — reverted: both Account forms become **page-count refusals in LibreOffice** (041122 renders
  11 pages against the source's 9, Fillable 12 against 9; "Stage A forbids LO refusals outright"),
  and script-tamil-01 **lost `25_invisible_text`** (40/47 → 39/47). 7 of 244 `word/document.xml`
  moved.
* attempt 3 (26 Dec, hunk 1 alone — `if (g.size > 0f && g.sizePt >= 2f * g.size) g.size = g.sizePt;`)
  — reverted: exactly 2 of 244 moved and **both are refused by Google too** (12 pages against 9).

So the concrete change named by function and line — `PdfToWord.GlyphCollector.processTextPosition`,
`PdfToWord.java:2302-2308`, or its emission at `DocxWriter.runXml`, `DocxWriter.java:7884-7916` —
is not untried: it is the patch that has been built, measured and reverted twice.

**2. Rounding instead of flooring (`DocxWriter.halfPointsDown`, `DocxWriter.java:11276-11279`) does
not reach Prakashan either, and would move the corpus.** The drawn sizes there are 15.999756 /
18.999756 / 28.999512, so even a perfect drawn-size computation floors to 15.5 / 18.5 / 28.5; only
rounding up produces 16.0 / 19.0 / 29.0. But the check's source side is the **floor** rule, and its
own comment records that 31 of the corpus's 64 distinct source sizes are off the half-point grid
(`verify_google.py:5536`); rounding would emit sizes the source set does not contain and can
only lose sizes on documents that pass today.

**3. The one genuinely untried size lever is per-span sizes inside a line, and it is not a
one-document change.** script-devanagari-heavy-08 needs exactly one more size (3 of 5 → 4 = the
80 % floor), and its two missing sizes are lost by flattening a line to one run at one size
(`PdfToWord.Table.CellPara.size`, `PdfToWord.java:389`; `DocxWriter.cellParaXml`,
`DocxWriter.java:11191-11213`; `DocxWriter.runXml`, `DocxWriter.java:7916`). Writing per-span
sizes there is untried — but a baseline-row census of the 242 corpus PDFs I unpacked finds **111 of
242 documents have at least one baseline row carrying two sizes**, so such a change rewrites `w:sz`
(and therefore text width, line breaks and page fit) in a large minority of the corpus. The "no
other document worse" half can only be established by re-measuring all 244 Google exports, which
this probe cannot do.

**4. The only lever that could clear the seven renderer-fault documents is not a size lever at
all.** Their sizes are already correct in the .docx; what is missing is the text. The lever is to
stop writing an anchored `wps:txbx` and emit the same text as flow — the existing narrow instance is
`DocxWriter.inFootBand` (`DocxWriter.java:698-700`, comment at `:684-697`), which converts only the last line of a box in the
bottom tenth of the sheet. Extending it would touch every document with text boxes (Prakashan alone
has 349 `w:txbxContent`; the `DocxWriter.java:687-688` comment names 9 more documents whose missing
characters are exactly these boxes), i.e. it rewrites text placement across the corpus and is a
page-count risk in the renderer the corpus is most fragile in. It also cannot be certified without
the same 244-document re-measurement.

**Why there is no clean lever at all:** of the 10, seven fail on sizes the engine already writes
correctly and the Google import never receives — no change to size arithmetic in `DocxWriter` or
`PdfToWord` can add a size to a render that carries no text for those runs. The three that are the
engine's all trace to one expression (`PdfToWord.java:2302-2308`) whose two halves have already been
built, measured and reverted for page-count refusals, plus one flattening (one size per line) that
is not document-scoped. On this evidence `10_font_sizes` is not the defect to spend the remaining
attempts of `defect-group-big:font` on: its two sides have different owners, and the engine-owned
side is the page-count trade the group has already lost twice.
