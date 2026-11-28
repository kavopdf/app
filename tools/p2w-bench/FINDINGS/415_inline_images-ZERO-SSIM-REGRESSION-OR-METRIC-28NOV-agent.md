# `415_inline_images` and `411_nested_xobject_transforms`: is "SSIM 89.04 → 0.00" a real regression?

**Verdict, one sentence:** Metric artefact, twice over — those two numbers are not SSIM at all (they are
`share5`, the share of ink landing more than 5 px from where it belongs, where **0.00 is the best possible
value**), and the report names both documents under "Regressions" only because `report.py` prints the
*improvement* list as its examples; measured SSIM for the two documents is **99.84 %** and **98.8 %**, and
`415_inline_images` passes **42 of 42** Google checks.

Measured 28 Nov 2026 on a fresh clone at `761faf8`, engine source fingerprint `b030e6edde531cbf`.

---

## 1. What was already settled before I measured

Read first, so no refuted line is repeated:

- `tools/p2w-bench/SETTLED.md` (lines 8-15) — **this exact pair is a known trap.** It records that the
  11:56 fix *made* `415_inline_images` go 89.04 → 0.00, and warns: "a commit made before that fix produces
  89.04 for 415 and will look like a regression when it is only older. This cost a wrong verdict on 18 Nov
  before it was caught." The question walks into that same trap, in the opposite direction.
- `FINDINGS/411-nested-xobject-matrix-1940.md` — the writer is not at fault on 411: pymupdf and PDFBox
  compute the same nested CTM to the last digit; PDFBox returns all 32 glyphs of the rotated line, pymupdf
  returns 2. The two glyphs `t01` charges the `.txt` for (`S`, `O`) are not drawn by the page — they are
  MuPDF's mediabox-clipped text declaration. The fix is **one flag, one line, in the instrument**
  (`verify_txt.py:571`, `glyph_truth()`), measured on a copy over all 213 documents: **211 rows
  byte-identical, 2 improve, 0 worse**; 411 goes `4,3,1` → `4,4,0`. No engine code involved.
- `FINDINGS/PIXEL-SSIM-IS-INFLATED-BY-WHITE-SPACE-25NOV.md` and `benchmarks/GOOGLE-VS-LIBREOFFICE.md` —
  SSIM on a text page is inflated by the white background; it is a supporting number, not the headline.
- `benchmarks/RANKING.csv` marks both documents `clean / none`. Nothing in the tree claims they are broken.

No existing finding claims a visual regression on either document.

## 2. Where the number is actually computed

`tools/p2w-bench/pixel-score.py` is the only SSIM in the tree.

- **What it compares:** the source PDF against the **Google-exported PDF** of the produced `.docx`
  (`grender.py` obtains the export; `pixel-score.py` never fetches a render itself).
- **DPI:** default `--dpi 150`; both sides rasterised at one DPI so they share a pixel grid. If page
  sizes differ, the larger becomes the canvas, both are placed top-left, and the delta is recorded as a
  `defect`.
- **Pages:** only pages that exist on both sides are scored. A page-count mismatch is a `defect`, and
  `--strict` refuses to score at all. Nothing is padded with blanks.
- **SSIM itself:** `structural_similarity(a[::2, ::2], b[::2, ::2], data_range=255) * 100` — grayscale,
  half-resolution by striding, mean over scored pages (`ssim_mean`, plus `ssim_worst`).
- **Batch/reader:** `pixbatch.py` appends per slice with `ssim_method = half-res-stride2`;
  `report.py:1472` reads the headline from `benchmarks/PIXEL-SCORES-112-DOCS.csv`.

**Crucially, `pixel-score.py` cannot emit 0.00 for a document that failed to render.** Missing skimage
gives `ssim = None` and a `no_ssim` defect; a page-count mismatch is a defect; a document with no render
is reported as having none. A literal `0.00` in that file would mean zero structural similarity, i.e. no
ink in common at all.

**And the report's before/after columns do not read that file.** `report.py:700-712` builds its diff with

```python
d[row["document"]] = (float(row["failed"]) if is_txt else float(row["share5"]))
```

so "Before / After" in *Best results this round*, and the 82 in *Regressions*, are **`share5`**, not SSIM.

## 3. What the two documents actually measure

### 3a. The two quoted numbers are `share5`, and 0.00 is the floor (best), not a collapse

```
benchmarks/RANKING-BASELINE.csv:3   415_inline_images  content-loss  share1..share5 89.04  median_pt 92.64 max_pt 153.12
benchmarks/RANKING.csv:212          415_inline_images  clean         share1..share5  0.00  median_pt  0.00 max_pt   0.00
benchmarks/RANKING-BASELINE.csv:11  411_nested_xobject_transforms  mixed  share5 31.05  median_pt 4.8 max_pt 97.92
benchmarks/RANKING.csv:199          411_nested_xobject_transforms  clean  share5  0.00  median_pt 0.96 max_pt  1.44
```

`share5` is the fraction of ink that landed more than 5 px from where it belongs (`report.py:733`:
"a FALL is an improvement"; `FIXED_BAR = 1.0`). 89.04 → 0.00 is the single largest *improvement* in the
round; `report.py:1922` prints it under the heading **"Best results this round"** in the same file.

### 3b. The "82 regressions" count reproduces — but neither document is in it

Recomputed from the two committed CSVs with the same rule as `report.py:729` (`c[k] > b[k] + 0.05`):

```
compared 212 | regressed 82 | improved 43
mean share5 6.15 -> 7.25
415 in regressed? False | 411 in regressed? False
415 in improved?  True  | 411 in improved?  True
415 share5 89.04 -> 0.0 | 411 share5 31.05 -> 0.0
```

The 82, the 43 and the 6.15 → 7.25 mean all match `REPORT.md` exactly. Both documents are on the
**improved** side.

### 3c. The bug that puts them on the Regressions line

`report.py:1526-1528`:

```python
L.append("| Regressions | %s |"
         % ("**none**" if not co["regressed"] else "**%d** — %s"
            % (co["regressed"], ", ".join(x["doc"] for x in best[:3]) or "see RANKING.csv")))
```

`co["regressed"]` is the correct count (82). The names come from `best[:3]` — `run_docs()` sorts
`diff` by `x["after"] - x["before"]` **ascending** (`report.py:715`), so `best` is the biggest
*improvements*. The row therefore prints a true count next to three documents that went the other way.
`415_inline_images` and `411_nested_xobject_transforms` are exactly the top two entries of `best`.

### 3d. The real visual numbers, stored

`benchmarks/PIXEL-SCORES-112-DOCS.csv` (213 rows, Google render vs source, 150 dpi, half-res SSIM):

| document | pages | ink_iou_d1 | **ssim_pct** | agree | ssim_worst | defects |
|:--|--:|--:|--:|--:|--:|:--|
| `415_inline_images` | 1 / 1 | 95.93 | **99.84** | 99.93 | 99.84 | none |
| `411_nested_xobject_transforms` | 1 / 1 | 44.25 | **98.80** | 99.71 | 98.80 | none |

For scale, the report headline (`REPORT.md:15`) is "**4** at 99%+ SSIM, **10** at 95%+, median 84.1% over
213 scored" — so these are two of the best-matching documents in the corpus, not two of the worst.
`ink_iou_d1` 44.25 on 411 is inside the range `pixel-score.py` documents for a good render at 150 dpi
(17-88 %; a stroke is 1-2 px wide, so registration is harsh by design) — SSIM and ink overlap disagree on
that page, and neither is near zero.

### 3e. Google Docs, the ground truth

`benchmarks/gverify/*.json`, both stamped engine `a05b20eb05fe0fc8`:

| document | passed | failed | displacement |
|:--|:--|:--|:--|
| `415_inline_images` | **42 / 42** | — | med_dy 0.2, worst_dy 0.2, bad_pages [] |
| `411_nested_xobject_transforms` | 40 / 42 | `04_chars_missing`, `17_matched_runs` | med_dy 0.5, worst_dy 0.5, bad_pages [] |

`415_inline_images` is **CLEAN in Google** — the renderer the user opens. `411` is two checks short, and
per the finding above the `04_chars_missing` charge on it is instrument-side (2 box chars seen vs 23),
not a writer defect. LibreOffice proxy: 415 is 42/42 there too; 411 is 38/42.

**Could a 0.00 be consistent with a blank or broken render?** No. A blank render would show
`ink_iou_d1 ≈ 0`, `text_recall 0`, `chars_missing = 1667-odd`, and a page-count or `no_ssim` defect —
measured instead: `ink_iou_d1` 95.93 / 44.25, `text_recall 100.0`, `chars_missing 0`, `defects` empty.
Nothing in the pipeline produces a bare `0.00`; it produces `None` or a defect.

## 4. What I could not measure

- I did **not** re-render either document. A render requires the Google Drive export (`grender.py`), and
  no render or `.docx` for these two is committed (`benchmarks/` holds only
  `realworld/041122-Account_Opening_Form.pdf`). The corpus fetch gives source PDFs only.
- `benchmarks/PIXEL-SCORES-112-DOCS.csv` carries **no engine stamp** (columns are
  `document, pages_src, pages_render, ink_iou_d1_pct, ssim_pct, agree_pct, ssim_method, defects`), so I
  cannot prove which engine produced those renders. `pixbatch.py` stamps renders with `.engine`, but that
  stamp is not in the repo.
- The gverify rows are stamped `a05b20eb05fe0fc8`; the tree's 11 `app/.../engine/*.java` hash to
  `b030e6edde531cbf`. **Both documents are one engine behind** and need a re-measure on the current engine
  before either status is quoted as today's.

## For the fixer

**Single next action:** in `tools/p2w-bench/report.py:1526-1528`, stop naming `best[:3]` on the Regressions
line — have `corpus()` return its `regressed` document list and print *that* (falling back to "see
RANKING.csv"), then re-run `report.py`; the count 82 is already right and only the three names are wrong.

## Commands run

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS/tools/p2w-bench && ls FINDINGS | grep -iE '415|411'
grep -rilE '415_inline_images|411_nested_xobject' FINDINGS
sed -n 1,40p SETTLED.md
grep -rn 'ssim' tools/p2w-bench/*.py            # -> pixel-score.py, pixbatch.py, report.py
sed -n 120,175p tools/p2w-bench/pixel-score.py  # compare_arrays(): ssim(a[::2,::2], b[::2,::2])
sed -n 700,760p tools/p2w-bench/report.py       # _m(): float(row["share5"]); FIXED_BAR = 1.0
sed -n 1518,1532p tools/p2w-bench/report.py     # Regressions row reuses best[:3]
grep -n 'Best results this round' -A 8 tools/p2w-bench/report.py
grep -n '415_inline_images\|411_nested' benchmarks/RANKING.csv benchmarks/RANKING-BASELINE.csv \
     benchmarks/PIXEL-SCORES-112-DOCS.csv
python3 - <<'EOF'   # reproduce regressed/improved from the two committed CSVs on share5
...  # compared 212 | regressed 82 | improved 43 | mean 6.15 -> 7.25
EOF
python3 -c "import json;d=json.load(open('benchmarks/gverify/415_inline_images.json'));print(d['passed'],d['total'],d['failed'],d['engine'],d['displacement'])"
python3 -c "import json;d=json.load(open('benchmarks/gverify/411_nested_xobject_transforms.json'));print(d['passed'],d['total'],d['failed'],d['engine'],d['displacement'])"
python3 - <<'EOF'   # engine fingerprint of the tree
import hashlib,glob,os   # -> 11 files, b030e6edde531cbf
EOF
```
