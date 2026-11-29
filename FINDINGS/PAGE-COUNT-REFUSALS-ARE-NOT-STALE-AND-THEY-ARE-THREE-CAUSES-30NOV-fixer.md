# The 8 `page_count_refused` documents are not stale — 7 of them still refuse on HEAD, and the refusals are three different causes

**30 Nov 2026, fixer slot 00:53 IST. Engine `f4ce54f257d15f1c` (docx) / `94a1bbbf417eb7d0` (txt).**

Every number below was produced in this slot. Where a number comes from another run it says so.

## 1. Why these 8 documents were the right thing to look at

`pending.py` carried a `measure` item: *"8 document(s) still carry a verdict from an older engine."*
`report.py` carries the same eight under a different name: *"Not scored — page count did not match:
8 of the 214 gverify saw — a document that drew the wrong number of pages cannot be compared line by
line, and it is a defect, not a pass."*

Those eight are invisible to every other number the pipeline prints. They are not in the 206 scored,
they are not in the 48 clean, and no check in the leverage table prices them. Seven of them were last
measured on `a05b20eb05fe0fc8` (27 Nov) or `a4d8fca469bba636` (26 Nov). The obvious hope was that
they were stale — that HEAD draws the right page count and the row simply needed refreshing.

**It does not.** Seven of the eight were re-rendered in real Google Docs at HEAD and six of them
refused again, at HEAD, with the page-2 content listed. The row needed no refreshing; the defect is
live.

## 2. The measurement

`probe-docx.sh <name> -q` for each — publish the built .docx to the `probe-docx` branch, Drive
`UPLOAD_FROM_URL`, export PDF, score. 18–21 s each for the one-page documents. Then the export was fed
back through `gverify.py --collect <name> <local pdf>`, which is the store's own writer, so each row
now carries `engine: f4ce54f257d15f1c` and a fresh `at`.

| document | source pages | Google render at HEAD | page 2 carries | store before | store after |
|---|---:|---:|---|---|---|
| `60_page_border` | 1 | **2** | 0 words, 1 drawing, 16 images | refused @ `a05b20eb` | refused @ HEAD |
| `05_round_company_seal_curved_text` | 1 | **2** | 0 words, 1 drawing, 29 images | refused @ `a05b20eb` | refused @ HEAD |
| `350_question_paper` | 1 | **2** | 1 word, 1 drawing, 1 image | refused @ `a05b20eb` | refused @ HEAD |
| `401_trifold_brochure` | 1 | **2** | 0 words, 1 drawing, 21 images | refused @ `a05b20eb` | refused @ HEAD |
| `itr-computation-with-slab-table` | 1 | **2** | 6 words, 6 drawings, 2 images | refused @ `a05b20eb` | refused @ HEAD |
| `041122-Account_Opening_Form` | 9 | **11** | — | refused @ `a05b20eb` | refused @ HEAD |
| `Prakashan_Print_Fidelity_Handbook` | 10 | **11** | — | refused @ `a05b20eb` | refused @ HEAD |
| `Account_Opening_Form_Fillable_filled` | — | not measured this slot | — | refused @ `a4d8fca4` | **still refused @ `a4d8fca4`** |

Seven of eight now sit on the engine in the tree. The eighth was not probed.

## 3. What the extra page actually is

The page count is not a rounding disagreement about page size. `verify_google.py` scored every one of
them when handed the export directly — `60_page_border` 36/42, `350_question_paper` 36/42,
`itr-computation-with-slab-table` 40/47 — so the line-by-line comparison *can* run; the store refuses
it because the page counts differ, and the refusal is correct.

Page 2 is **not blank**. It carries a drawing and, on `60_page_border`, 16 images. The document's own
text says what those are:

> *"This page carries a decorative border drawn as four separate rectangles."*

So on the page-border family the extra page is where the decorative furniture lands.

## 4. It is not one cause. It is at least two, and they need different fixes.

Measured with `pymupdf` on the Google exports — the lowest text bottom on page 1 against the page height:

| document | page height | lowest text on page 1 | gap to the bottom |
|---|---:|---:|---:|
| `60_page_border` | 842.0 | 841.7 | **0.3 pt** |
| `05_round_company_seal_curved_text` | 842.0 | 841.5 | **0.5 pt** |
| `350_question_paper` | 842.0 | 837.9 | 4.1 pt |
| `itr-computation-with-slab-table` | 842.0 | 829.1 | 12.9 pt |
| `401_trifold_brochure` | 596.0 (landscape) | 254.6 | **341.4 pt** |

- **Cause A — a bottom-edge collision.** On `60_page_border` and `05_round_company_seal_curved_text`
  the last line ends within half a point of the page bottom, and page 2 carries **zero words**. The
  .docx declares `w:lineRule="exact"` with `w:line="1"` (0.05 pt) on its trailing spacer paragraphs.
  Word and LibreOffice honour an exact line height that small; the Google render's line box is taller,
  the block grows by a fraction of a point, and it spills. This is the shape the carried
  *P-A fit-reserve* patch targets, and it is the only one of the two that a fit reserve can fix.
- **Cause B — genuine overflow of content.** On `350_question_paper` (1 word) and
  `itr-computation-with-slab-table` (6 words, 6 drawings) real content lands on page 2. A fit reserve
  will not move it; something is being laid out too tall.
- **Cause C — the drawings leave the page the text is on.** `401_trifold_brochure` is landscape
  (842 × 596) with its lowest text at 254.6 — 341 pt of empty page below it — and it still draws a
  second page. Chased down this slot: page 1 carries all 342 characters and **zero placed images**;
  page 2 carries **zero characters and 21 placed images**. The source PDF carries zero placed images
  on its one page — it is a vector brochure. So the engine emitted vector strokes as *raster* images,
  and Google put them on a page of their own while the text stayed behind. The bboxes say what they
  are: `(280, 20, 281, 575)` and `(560, 20, 562, 575)` are 1 pt wide and 555 pt tall — the two trifold
  fold lines, emitted as 1-pixel-wide bitmaps. That is the `32_stroke_lines` family (which fails on
  five of the seven measured here), not a margin problem, and a fit reserve cannot touch it.

  The whole body of that .docx is **one** paragraph holding **26** anchored shapes, so this is not
  26 paragraphs each costing a line box — that hypothesis was formed and refuted in the same slot by
  reading the XML.

**A single "fit reserve" patch would fix Cause A (2 documents) and not Causes B or C.** Recording that
now stops the next run spending its slot on the patch and then finding 5 of 7 unmoved.

## 5. `55_orientation_mix` is not a second defect — it is the same one

On six of the seven, `55_orientation_mix` fails with `source [0,1]` against `render [0,2]`. The check
is reading the page list; once there is a page 2 the list differs. Fixing `01_page_count` clears
`55_orientation_mix` with it. This is the brief's "checks that always travel together are ONE
construct", and `falsify.py:579` already pairs the two.

## 6. What was NOT done, and why — the arithmetic, not a feeling

No engine change was attempted. The tax is unchanged and was re-measured this slot:

```
corpus-slice.py            214 converted, stamp written for f4ce54f257d15f1c   (warm: 12 s)
score-slice.py --status    scored 0/213, 213 to go
a full score pass          ~43 min   (score-slice.py's own header; the carried blocker agrees)
```

An engine edit makes all 214 score rows stale, so any engine change costs ~43 min of scoring before
`rank.py` can publish, and `regress.py --check` will not pass until it has. A 90-minute slot that has
already spent 20 minutes unblocking the gate cannot also spend 43 minutes scoring and still write the
report that carries the finding. The next run should start the score pass first, not last.

## 7. The gate is whole, and it says so

The carried blocker *"google-safe : SKIPPED - no .docx output directory"* is closed for this clone by
converting the corpus. All three legs now run:

```
$ python3 tools/p2w-bench/regress.py --check
  engine fingerprint : 94a1bbbf417eb7d0
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

## 8. What the next run should do, in order

1. Probe `Account_Opening_Form_Fillable_filled` — it is the one row still on `a4d8fca4`, ~20 s.
2. Look at `401_trifold_brochure` first, not the page-border family. Its cause is now known and is
   *not* the fit reserve's: vector strokes emitted as 1 pt-wide raster images, which Google parks on
   a page of their own (page 1: 342 chars, 0 images; page 2: 0 chars, 21 images; source: 0 images).
   That is `32_stroke_lines`, it fails on five of these seven, and it is the one item here whose fix
   would move more than two documents.
3. Only then the fit reserve — and expect it to move 2 documents, not 7.

## 4b. The fit reserve was tested against Cause A this slot, in Google, and it does not fix it

Before recommending the carried *P-A fit-reserve* patch, the cheapest form of it was tried by hand on
one document, in the renderer that matters. `60_page_border.docx` was copied with one edit — `w:pgMar`
`w:bottom` from `0` to `40` twips (2 pt of bottom reserve) — and re-probed in real Google Docs
(`probe-docx.sh 60_page_border --docx ...reserve.docx`, 17 s).

```
before   01_page_count {source: 1, render: 2}   36/42 FAIL
after    01_page_count {source: 1, render: 2}   36/42 FAIL   render pages = 2
```

**No change.** The reason is visible in what page 2 carries: a drawing and 16 images, not text. The
overflowing content is *anchored* shapes with `wp:positionV relativeFrom="page"`, and a page margin
does not constrain an absolutely-positioned anchor. So a bottom reserve is the wrong instrument for
this family — it reserves space in the text flow, and the text flow is not what is overflowing.

That refutation is worth more than the test cost: the carried P-A fit-reserve patch is priced at 8.0
clean documents and this slot's evidence says it will not move these seven. The next run should not
spend 43 minutes of scoring to find that out.
