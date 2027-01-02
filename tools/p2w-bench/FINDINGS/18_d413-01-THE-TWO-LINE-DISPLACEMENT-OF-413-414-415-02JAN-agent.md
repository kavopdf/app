# 18_displacement on 413 / 414 / 415 — ONE MECHANISM, MEASURED ON REAL GOOGLE RENDERS

**Sub-agent `18_d413-01`, 02 Jan 2027.** Read-only on the engine; nothing committed, nothing pushed.
Everything marked **measured** was read off a PDF this run; everything marked **derived** is
arithmetic on a measured constant.

---

## 0. The headline, and one correction to the brief

**The mechanism.** Both text lines of all three documents sit on a flow paragraph whose
`w:spacing` declares the writer's *hairline* line box — `w:line="13" w:lineRule="exact"` =
0.65 pt — while the text is 11 pt Arial, whose own single line box Google lays at
**12.6489 pt = 1.1499 em**. Google does not implement `lineRule="exact"`: it lays the face's
own box. The writer had already spent the difference: it wrote `w:before = pitch − 0.6485`
and `w:pgMar/@w:top = firstBaseline − 0.5`. So Google's extra 12.0004 pt per line box shows up
as **+9.82 pt on the first line** (the top margin was re-based for a 0.65 pt box) and
**+21.82 pt on the second** (the pitch is 31.999 pt where the page drew 20.00 / 40.00).
Median of the two = **15.82 → the stored 15.8**; worst = **21.82 → the stored 21.8**; spread
**12.0** (the `dy_spread` column of `18DEC-18dis-one-check-47.csv` reads exactly 12.0).

**The correction.** Those numbers are the **18–28 Dec state of the docx**, not today's. The
committed Google store at HEAD records these three as **PASS 42/42, `med_dy −2.2`,
`worst_dy 2.2`, `n_out 0`** (`benchmarks/gverify/{413,414,415}.json`, `at` 29–30 Dec), and the
`word/document.xml` this tree emits for them hashes to the `docxml` in those records
(sha256 `1aeb4c2f…`, `77d5622a…`, `fe168f29…` — checked this run). The fix is already in the
tree; what follows proves it *is* the fix, and states what it would cost elsewhere.

---

## 1. The two source runs and the docx that carries them

### 1.1 Source PDFs (measured, PyMuPDF `page.get_text("dict")`, all three 1 page, 595 × 842)

| doc | # | text | origin y | size | face |
|---|---|---:|---:|---:|---|
| 413_tagged_pdf_actualtext | 1 | `Replacement text supplied by the ActualText key.` | 102.00 | 11.0 | Helvetica |
| 413 | 2 | `This second line has no ActualText and appears as written.` | 142.00 | 11.0 | Helvetica |
| 414_transparency_softmask | 1 | `The blue bar above is drawn with a luminosity soft mask.` | 282.00 | 11.0 | Helvetica |
| 414 | 2 | `The text beside it is ordinary opaque text.` | 302.00 | 11.0 | Helvetica |
| 415_inline_images | 1 | `The checkerboard above is an inline image - BI ... ID ... EI.` | 262.00 | 11.0 | Helvetica |
| 415 | 2 | `It has no object number and lives inside the content stream.` | 282.00 | 11.0 | Helvetica |

Pitches: **413 = 40.00 pt**, **414 = 20.00 pt**, **415 = 20.00 pt**. Every run is upright
(`dir = (1,0)`), so `len(s_runs) = len(flat_src) = len(ds) = 2` on each — the population the
check judges is the whole page's text. 415 also carries one image block, bbox
`(56, 102) → (176, 222)` = 120 × 120 pt; no other text. (Source runs match the 28 Dec finding
`28DEC-AGENT-18_DISPLACEMENT-413-414-415-VERDICT-THE-CHECK-IS-RIGHT-28DEC-agent.md` exactly.)

### 1.2 The docx this tree emits today (`/scratch/work/p2w/out/*.docx`, engine `8eaed717a7692fbb`)

All three have the same shape: **two top-level `w:p`, no `w:tbl`, no `w:tr`, no `w:trHeight`,
no drawing on 413/414**. Each paragraph:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
             w:before="<B>" w:after="0" w:line="240" w:lineRule="auto"/>
  <w:ind w:left="1120" w:right="0" w:firstLine="0"/></w:pPr>
  <w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>
       <w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
  <w:t xml:space="preserve">…</w:t></w:r></w:p>
```

| doc | para 1 `w:before` | para 2 `w:before` | `w:line` / rule | `w:sz` | `w:pgMar/@w:top` | `w:docGrid` | other |
|---|---:|---:|---|---:|---:|---|---|
| 413 | 0 | 547 (27.35 pt) | 240 / auto | 22 (11 pt) | 1790 = **89.5 pt** | linePitch 360, `snapToGrid 0` | — |
| 414 | 0 | 147 (7.35 pt) | 240 / auto | 22 | 5390 = **269.5 pt** | linePitch 360 | — |
| 415 | 0 | 147 (7.35 pt) | 240 / auto | 22 | 4990 = **249.5 pt** | linePitch 360 | 3rd `w:p`: `w:before=0 w:line="1" w:lineRule="exact"`, `w:rPr sz=2`, holding one `wp:anchor` (`behindDoc=1`, `posOffset` H 711200 EMU = 56 pt, V 1295400 EMU = 102 pt, `wp:extent` 1524000 EMU = 120 pt) — the inline image, placed page-absolute at exactly its source box, in a zero-text spacer paragraph |

`w:pgMar/@w:top` is the page's first baseline minus **12.5 pt** (102 − 12.5 = 89.5;
282 − 12.5 = 269.5; 262 − 12.5 = 249.5), and `w:before` of the second paragraph is the pitch
minus **12.6489 pt** (40 − 12.6489 = 27.35 = 547 tw; 20 − 12.6489 = 7.35 = 147 tw).

### 1.3 What the same documents declared on 18–28 Dec (the state the 15.8/21.8 belongs to)

Documented in `FINDINGS/23DEC-EXACT-RULE-HAIRLINE-CHARGED-AS-A-FULL-LINE-BOX-413-414-415-fixer.md`
and `FINDINGS/28DEC-AGENT-…-VERDICT-THE-CHECK-IS-RIGHT-28DEC-agent.md`, and reconstructed here by
reverting exactly three attributes of today's docx (nothing else changed):

| doc | 18 Dec `w:spacing` | 18 Dec `w:pgMar/@w:top` |
|---|---|---|
| 413 | p1 `before=0 line=13 exact`, p2 `before=787 (39.35) line=13 exact` | 2030 = **101.5 pt** |
| 414 | p1 `before=0 line=13 exact`, p2 `before=387 (19.35) line=13 exact` | 5630 = **281.5 pt** |
| 415 | p1 `before=0 line=13 exact`, p2 `before=387 (19.35) line=13 exact` | 5230 = **261.5 pt** |

`w:line="13"` twips = `hairlinePt(11) = 0.6485 pt` (`DocxWriter.java:7640`); the writer's contract
is `before + hairline = pitch` (39.35 + 0.65 = 40.00; 19.35 + 0.65 = 20.00) and
`w:pgMar/@w:top = firstBaseline − 0.8 × hairline` (102 − 0.52 = 101.5). Correct for Word and
LibreOffice, both of which honour `exact`.

---

## 2. The arithmetic of 15.8 pt median and 21.8 pt worst — **measured**, not derived

A real Google render of both the current docx and the hairline reconstruction was taken this run
by the method of `18_dd365-render-01`: the six `.docx` staged as assets of the GitHub release
`kavopdf/app` tag `p2w-18disp-413-415-hairline-02jan-1798876339`, uploaded with
`GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type="application/vnd.google-apps.document",
parent_folder_id="1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA")`, exported with
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType="application/pdf")`, and measured with
PyMuPDF `span["origin"][1]`. Drive file ids (left in place, not deleted):

| file | Drive id |
|---|---|
| 413 CURRENT | `1h11eu8fyzYQtxBYQmzC3Ju9U_7pYcX29drKbHh2XkjQ` |
| 413 HAIRLINE | `17RpHCmq8L5WX5Ouqz6tiOvQ9X3IkvBQ4kpbO3Z6TuFk` |
| 414 CURRENT | `19snssb8-36XPaxYSF7bKDQPACXWa-b-2EhiWGgfcwyE` |
| 414 HAIRLINE | `1UjjnSXGRSrMS04BpmLJE5CBe-KK8aTnIUq_me1pRO_0` |
| 415 CURRENT | `1OQ2tp-81u4qncOHtK-zThqX4fah9wZO0H_FBkB_LwIk` |
| 415 HAIRLINE | `1PKV_3rQEYpk11JpOhI7fa-gWlbkW2e7kEVUu1uxA_AI` |

Every render: 1 page, 2 spans, both `ArialMT` 11.0 pt, at x = 56.25.

| doc | variant | render y (line 1, line 2) | **dy (line 1, line 2)** | tol = clamp(0.35·11,1.5,4.5) | out? |
|---|---|---:|---|---:|---|
| 413 | CURRENT | 99.82, 139.82 | **−2.18, −2.18** | 3.85 | no, no |
| 413 | HAIRLINE | 111.82, 163.82 | **+9.82, +21.82** | 3.85 | **yes, yes** |
| 414 | CURRENT | 279.82, 299.82 | **−2.18, −2.18** | 3.85 | no, no |
| 414 | HAIRLINE | 291.82, 323.82 | **+9.82, +21.82** | 3.85 | **yes, yes** |
| 415 | CURRENT | 259.82, 279.82 | **−2.18, −2.18** | 3.85 | no, no |
| 415 | HAIRLINE | 271.82, 303.82 | **+9.82, +21.82** | 3.85 | **yes, yes** |

The stored 18 Dec record is reproduced exactly: median of {9.82, 21.82} = **15.82 → 15.8**,
worst **21.82 → 21.8**, `n_out 2`, `runs_matched 2`, `every_run_out true`, `worst/tol = 5.67`
(the `5.67` in `21DEC-18DIS-RANKED-47-BY-OVERSHOOT.csv`), `dy_spread 12.0`.

### 2.1 The two constants this pins down (measured 6 renders, 6/6)

1. **Google's single line box for 11 pt Arial = 12.6489 pt = 1.1499 em** — the pitch laid
   between the two lines minus `w:before`:
   `139.82 − 99.82 = 40.00 = 27.35 (before) + 12.65`; `163.82 − 111.82 = 52.00 = 39.35 + 12.65`;
   `299.82 − 279.82 = 20.00 = 7.35 + 12.65`; `323.82 − 291.82 = 32.00 = 19.35 + 12.65`.
   `w:before` is honoured 1:1 in both directions (probe A of
   `18_ddbefore-trheight-01-WBEFORE-IS-1TO1-TRHEIGHT-IS-NEAREST-BUCKET-02JAN-agent.md`).
   This is the same 1.1499 em the engine already carries for Arial/TNR (`DocxWriter.java:785-800`,
   measured 31 Dec).
2. **Google's first baseline sits 10.32 pt below `w:pgMar/@w:top`** for an 11 pt Arial paragraph:
   89.5 → 99.82, 101.5 → 111.82, 269.5 → 279.82, 281.5 → 291.82, 249.5 → 259.82, 261.5 → 271.82.

### 2.2 The decomposition (derived from those two measured constants)

```
hairline declared         0.6485 pt   (w:line="13", lineRule="exact")
box Google lays          12.6489 pt   (measured above)
unpaid box per line      12.0004 pt   ← the 12.0 pt spread of the two dy values

line 1:  engine margin = baseline − 0.8 × 0.6485 = baseline − 0.52   → top = 101.5
         Google baseline = top + 10.32 = 111.82 = source 102.00 + 9.82     dy₁ = +9.82
line 2:  Google pitch = before 19.35 + box 12.6489 = 31.999 pt  (page drew 20.00)
         dy₂ = dy₁ + (31.999 − 20.00) = 9.82 + 12.00 = 21.82
median {9.82, 21.82} = 15.82   worst 21.82   spread 12.00
```

413 is numerically identical because `40.00 − 0.6485 = 39.35` puts the laid pitch at
`39.35 + 12.6489 = 51.999` against the page's 40.00 — again **+12.00 pt** on the second line, and
the same `−0.52` margin offset gives the same `+9.82` on the first. That is why the three
documents — with two different pitches (40 and 20) and three different margins — carry **identical**
`med_dy`, `worst_dy` and `dy_spread`: the charge is `1.1499·size − hairlinePt(size)` **per line
box**, which is a property of the 11 pt face, not of the page geometry.

Cross-check on the second renderer (measured, `soffice --headless --convert-to pdf`, same two
docx): **HAIRLINE lays dy = 0.00 / 0.00 on all three** (LibreOffice honours `lineRule="exact"`
and advances `before + line/20`), **CURRENT lays −2.18 / −2.18**. So the hairline construct was
*correct* for LibreOffice and 12–24 pt wrong for Google, and today's construct is 2.2 pt high on
both. The committed LibreOffice store agrees (`benchmarks/gverify-lo/{413,414,415}.json`: 42/42).

---

## 3. The single docx-visible change, and how many of the 244 it would touch

### 3.1 The change

On each **text-bearing top-level flow paragraph** whose `w:spacing` declares
`w:lineRule="exact"` with `w:line` below the run's own single line box:

> **replace the hairline exact box with the reader's own single box — `w:line="13"
> w:lineRule="exact"` → `w:line="240" w:lineRule="auto"` — and move the 12 pt difference out of
> the declaration into the two places it was spent: `w:before := pitch − 1.15·size` (so the
> advance stays the page's own pitch) and `w:pgMar/@w:top := top − (box − hairline)` for the page's
> first line.**

**Verified as the engine's own construct, not a proposal:** applying exactly this rule to the
18 Dec hairline docx reproduces the current engine's `word/document.xml` **byte for byte on all
three documents** (script `/scratch/work/hairline_change.py`; 3/3 identical). And applying it is
what moves the measured Google baselines from `+9.82 / +21.82` to `−2.18 / −2.18` (§2).

Residual after the change: `1.15 − 1.1499 = 0.0011 em` per line = 0.012 pt at 11 pt — 1000×
smaller than the charge it removes.

### 3.2 How many of the 244 documents the predicate touches

Census over the 244 corpus `.docx` this tree emits (`/scratch/work/p2w/out`, script
`/scratch/work/losim.py` + `/scratch/work/losim2.py`):

| predicate | documents of 244 |
|---|---:|
| **broad** — a text-bearing top-level flow `w:p` with `w:lineRule="exact"` and `w:line` < the text run's own 1.1499 em box | **68** |
| **narrow** — the same, and `w:line ≈ hairlinePt(size)` (0.069 em capped at 0.6485 pt) at a real type size (≥ 6 pt) | **31** |
| of the 68, currently failing `18_displacement` in the committed Google store | **61** (vs 187 of 244 overall) |

**413, 414 and 415 are in neither set today** — they were already converted to the auto box by
the Arial arm (`arialAutoFace`, `DocxWriter.java:767`), which is why the store says 42/42.

---

## 4. Safety — the honest answer is **no, not by the predicate alone**

**On these three documents: safe, measured on both renderers.** Google `+9.82/+21.82` →
`−2.18/−2.18` (tolerance 3.85, both runs in); LibreOffice `0.00/0.00` → `−2.18/−2.18` (also in);
the committed store's 42/42 on both legs is the after-state. Nothing else in the document moves —
no table, no `w:trHeight`, no anchor on 413/414, and 415's anchored image is page-positioned
(`positionH/V relativeFrom="page"`, `posOffset` = its source box) so flow changes cannot touch it.

**Across the corpus by the predicate alone: NOT safe — measured.** For every document in each set
the rewritten `.docx` was rendered by LibreOffice and scored against the source PDF with the
18_displacement rule (`tol = clamp(0.35·size, 1.5, 4.5)`, per-page budget
`max(2, ceil(0.05·n))`, `n_out == n`, tail factor 2.0):

| set | measured | `n_out` up | worst up | bad pages up |
|---|---:|---:|---:|---:|
| broad (68) | 67 (1 unmeasurable: `15_stamp_on_scanned_page`, no text layer) | **28** | 25 | 11 |
| narrow (31) | 31 | **21** | 19 | 9 |

Worst regressions in LibreOffice, current docx → rewritten docx:
`416_many_tiny_pages` n_out 0 → **900**, worst 0.03 → 4.54; `412_page_labels_roman` 0 → **15**,
0.00 → 3.46; `602_bookmarked_annual_report` 0 → **25**, 0.00 → 4.73; `417_rotate180_and_mirrored`
0 → 8; `76_devanagari_table` 2 → **61**; `script-gujarati-04` 1 → 64; `script-devanagari-heavy-08`
5 → 44; `script-bengali-02` 2 → 15; `policy-2col-spanning-section-heading` 0 → 3, worst 0.03 → 8.13.

**Why.** The auto box is the *reader's* line height for the face it substitutes, and the pitch was
solved against 1.15 em. For Arial/Liberation Sans that is 1.1499/1.15 em and the advance is
preserved to 0.01 pt (§2.1). For a substituted script face — Devanagari, Bengali, Gujarati,
Kannada, Malayalam, Telugu — LibreOffice's own line height is far taller, so every converted line
advances more than the pitch the page drew, and the error compounds down the block. The hairline
exact box was the only construct that pinned those lines.

**Conclusion on safety.** The change is safe **only inside the scope the engine already applies
it in**: a face whose box is measured on both renderers (Arial / Times New Roman, 1.1499 em
Google, 1.15 em LibreOffice) on a one-sheet source. That is exactly `arialAutoFace`
(`DocxWriter.java:767-782`) — and that is why 413/414/415 are already clean at HEAD and why the
other 68 must not be rewritten by a docx-visible predicate alone. **No document gets worse under
the engine's scoped construct as it stands**; a corpus-wide application of the same predicate
would make at least 21 of the 31 narrow-set documents worse in LibreOffice.

---

## 5. Evidence produced this run

* 6 Google renders (Drive ids in §2), 6 LibreOffice renders (`/scratch/work/lo/`), the source-run
  dump and the docx XML dumps — all from `/scratch/work/p2w/out` and `/scratch/work/p2w/corpus`.
* `/scratch/work/hairline_change.py` — the rewrite, with the byte-identical round trip on 413/414/415.
* `/scratch/work/losim.py`, `/scratch/work/losim2.py`, `/scratch/work/losim/res_*.json`,
  `/scratch/work/losim/res_narrow.json` — the LibreOffice before/after census.
* Staging release (assets only, no code): `kavopdf/app` tag
  `p2w-18disp-413-415-hairline-02jan-1798876339`.

## 6. What is NOT claimed

* The Google leg was measured on **413/414/415 only** (six renders). The class-wide safety result
  is the **LibreOffice** leg; Google was not re-measured on the other 68 documents this run.
* The 68/31 counts are the census of *this* engine's output (`8eaed717a7692fbb`); they will move
  with any change to the spacing writer.
* The claim "no document gets worse" is evidenced for the scoped construct by the committed store
  (42/42 on both legs, `docxml` hash-matched) and by the two renders in §2; it is **not** evidenced
  for the unscoped predicate, which is measured to make documents worse.
