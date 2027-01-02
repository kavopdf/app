# 18_displacement on 365_recipe_card — measured from the REAL Google render

**Date:** 02 Jan 2027 · **Case:** `365_recipe_card` · **Check:** `18_displacement`
**Verdict reproduced:** FAIL — `n_out = 17`, allowed `max(2, ceil(0.05*45)) = 3`

---

## 1. What was actually done (real render, not simulated)

| step | detail |
|---|---|
| source docx | `/scratch/input/365_recipe_card.docx` (the `/scratch/work/p2w/out/…` path named in the brief does not exist in this sandbox; the identical file is at the contract path) |
| source PDF | `/scratch/input/365_recipe_card.pdf` (same: `/scratch/work/p2w/corpus/…` absent) |
| staging | `gh release create p2w-365-render-02jan-1798846661 365_recipe_card.docx --repo kavopdf/app` → asset `https://github.com/kavopdf/app/releases/download/p2w-365-render-02jan-1798846661/365_recipe_card.docx` |
| Drive upload | `GOOGLEDRIVE_UPLOAD_FROM_URL(source_url=<asset>, mime_type="application/vnd.google-apps.document", parent_folder_id="1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA")` → file id `1LCAGpIr5hobz23PIaiy1e5iimmlc4TXfKY6O5__0qMA`, name `365_recipe_card_p2w_render_probe_02jan` (left in place, **not deleted**) |
| export | `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=…, mimeType="application/pdf")` → 107 790 bytes, 1 page, MediaBox 596 × 842 (source is 595.28 × 841.89) |
| measurement | PyMuPDF `page.get_text("dict")` → per-span `origin[1]` baseline, `size`, `font`, `line["dir"][0]` |

Both PDFs are 1 page. **All 45 source spans matched 45 render spans, 1:1, no leftovers on either side** (matched by exact normalised text, in reading order).
The render contains **50** spans: the 45 real ones plus **5 zero-width-space helper spans (U+200B, size 11.0, ArialMT)** that Google injects into the METHOD steps — those 5 are the whole story (see §5).

---

## 2. Full span alignment (source baseline vs render baseline)

`tol` = `clamp(0.35*size, 1.5, 4.5)`; `out?` = `|dy| > tol`. This is the 18_displacement rule applied verbatim.

| src# | text | src y | render y | dy | size | tol | out? |
|---:|---|---:|---:|---:|---:|---:|:--|
| 0 | MALAI KOFTA | 50.00 | 46.35 | -3.65 | 20.0 | 4.50 |  |
| 1 | Serves 4 \| Prep 25 min \| Cook 30 min \| North Indian | 68.00 | 67.99 | -0.01 | 8.0 | 2.80 |  |
| 2 | INGREDIENTS | 100.00 | 100.52 | +0.52 | 8.0 | 2.80 |  |
| 3 | Paneer, grated | 116.00 | 120.09 | +4.09 | 8.5 | 2.97 | YES |
| 4 | 250 g | 116.00 | 120.09 | +4.09 | 8.5 | 2.97 | YES |
| 5 | Boiled potato, mashed | 131.00 | 134.37 | +3.37 | 8.5 | 2.97 | YES |
| 6 | 2 medium | 131.00 | 134.37 | +3.37 | 8.5 | 2.97 | YES |
| 7 | Cornflour | 146.00 | 148.65 | +2.65 | 8.5 | 2.97 |  |
| 8 | 2 tbsp | 146.00 | 148.65 | +2.65 | 8.5 | 2.97 |  |
| 9 | Green chilli, chopped | 161.00 | 162.93 | +1.93 | 8.5 | 2.97 |  |
| 10 | 2 | 161.00 | 162.93 | +1.93 | 8.5 | 2.97 |  |
| 11 | Ginger-garlic paste | 176.00 | 177.21 | +1.21 | 8.5 | 2.97 |  |
| 12 | 1 tsp | 176.00 | 177.21 | +1.21 | 8.5 | 2.97 |  |
| 13 | Salt | 191.00 | 191.49 | +0.49 | 8.5 | 2.97 |  |
| 14 | to taste | 191.00 | 191.49 | +0.49 | 8.5 | 2.97 |  |
| 15 | Oil for frying | 206.00 | 205.77 | -0.23 | 8.5 | 2.97 |  |
| 16 | as needed | 206.00 | 205.77 | -0.23 | 8.5 | 2.97 |  |
| 17 | FOR THE GRAVY | 233.00 | 231.00 | -2.00 | 8.0 | 2.80 |  |
| 18 | Tomato puree | 249.00 | 250.62 | +1.62 | 8.5 | 2.97 |  |
| 19 | 1 cup | 249.00 | 250.62 | +1.62 | 8.5 | 2.97 |  |
| 20 | Cashew paste | 264.00 | 264.90 | +0.90 | 8.5 | 2.97 |  |
| 21 | 2 tbsp | 264.00 | 264.90 | +0.90 | 8.5 | 2.97 |  |
| 22 | Cream | 279.00 | 279.18 | +0.18 | 8.5 | 2.97 |  |
| 23 | 3 tbsp | 279.00 | 279.18 | +0.18 | 8.5 | 2.97 |  |
| 24 | Garam masala | 294.00 | 293.46 | -0.54 | 8.5 | 2.97 |  |
| 25 | 1 tsp | 294.00 | 293.46 | -0.54 | 8.5 | 2.97 |  |
| 26 | Kasuri methi | 309.00 | 307.74 | -1.26 | 8.5 | 2.97 |  |
| 27 | 1 tsp | 309.00 | 307.74 | -1.26 | 8.5 | 2.97 |  |
| 28 | METHOD | 340.00 | 336.97 | -3.03 | 8.0 | 2.80 | YES |
| 29 | 1. | 354.00 | 353.58 | -0.42 | 8.5 | 2.97 |  |
| 30 | Mix the grated paneer, mashed potato, cornflour, chilli and | 354.00 | 353.58 | -0.42 | 8.5 | 2.97 |  |
| 31 | ginger-garlic paste. Knead into a soft dough and shape into 12 balls. | 365.47 | 366.24 | +0.76 | 8.5 | 2.97 |  |
| 32 | 2. | 382.95 | 386.70 | +3.75 | 8.5 | 2.97 | YES |
| 33 | Deep fry the balls on medium heat until golden. Drain on absorbent | 382.95 | 386.70 | +3.75 | 8.5 | 2.97 | YES |
| 34 | paper. | 394.42 | 399.36 | +4.94 | 8.5 | 2.97 | YES |
| 35 | 3. | 411.90 | 419.83 | +7.93 | 8.5 | 2.97 | YES |
| 36 | For the gravy, heat oil, add the tomato puree and cashew paste and | 411.90 | 419.83 | +7.93 | 8.5 | 2.97 | YES |
| 37 | cook for 6 minutes. | 423.37 | 432.49 | +9.12 | 8.5 | 2.97 | YES |
| 38 | 4. | 440.85 | 452.96 | +12.11 | 8.5 | 2.97 | YES |
| 39 | Add cream, garam masala, salt and 1 cup water. Simmer for 5 | 440.85 | 452.96 | +12.11 | 8.5 | 2.97 | YES |
| 40 | minutes. | 452.32 | 465.62 | +13.29 | 8.5 | 2.97 | YES |
| 41 | 5. | 469.80 | 486.09 | +16.29 | 8.5 | 2.97 | YES |
| 42 | Add the koftas, crush the kasuri methi over the top and simmer for 2 | 469.80 | 486.09 | +16.29 | 8.5 | 2.97 | YES |
| 43 | minutes. Serve hot with naan. | 481.27 | 498.75 | +17.47 | 8.5 | 2.97 | YES |
| 44 | Tip: add a pinch of sugar to balance the acidity of the tomatoes. | 781.89 | 780.55 | -1.34 | 7.5 | 2.62 |  |

**Tally: 17 spans out of tolerance, against an allowed budget of 3.**
Max `|dy| / tol` = **5.87** (the final span `minutes. Serve hot with naan.`, dy +17.47 pt against tol 2.97 pt), so the second condition of the check — *no single run more than twice its tolerance out* — is also breached (9 spans exceed 2×tol = 5.95 pt).

This reproduces the stored verdict exactly: `failed == ["18_displacement"]`, `runs_matched 45`, `n_out 17`, `budget 3`. (My dy values run **+0.06 pt higher** than the stored ones — e.g. `Paneer, grated` +4.09 vs +4.03, `METHOD` −3.03 vs −3.09 — a constant absolute-origin offset, not a slope difference: every *difference* between baselines matches to 0.01 pt.)

### The 5 Google-injected zero-width-space spans

| text | x | y | size | font |
|---|---:|---:|---:|---|
| U+200B | 51.35 | 353.58 | 11.0 | ArialMT |
| U+200B | 51.35 | 386.70 | 11.0 | ArialMT |
| U+200B | 51.35 | 419.83 | 11.0 | ArialMT |
| U+200B | 51.35 | 452.96 | 11.0 | ArialMT |
| U+200B | 51.35 | 486.09 | 11.0 | ArialMT |

They sit at x = 51.35, between the step number (`1.` at x = 39.75) and the step text (x = 54.00), one per METHOD step, and they are **11.0 pt** — not 8.5 pt.

---

## 3. Measured pitches — the two movers

### 3.1 Ingredient list (the two `tbl` blocks)

| | source | render | delta |
|---|---:|---:|---:|
| ingredient pitch (baseline-to-baseline, rows 1→2→3…) | **15.00** pt (116, 131, 146, 161, 176, 191, 206) | **14.28** pt (120.09, 134.37, 148.65, 162.93, 177.21, 191.49, 205.77) | **−0.72** pt per row |
| second block (FOR THE GRAVY, 5 rows) | 15.00 pt | 14.28 pt (250.62 → 307.74) | −0.72 pt per row |

Exact render pitch = 14.2803 pt, constant (measured 14.280334 / 14.280304 / 14.280334 / 14.280334 / 14.280304 / 14.280319).

**That is the decreasing dy.** dy walks down the page by exactly the pitch error each row:

```
Paneer, grated        +4.09   (= 120.09 - 116.00)
Boiled potato, mashed +3.37   (-0.72)
Cornflour             +2.65   (-0.72)
Green chilli, chopped +1.93   (-0.72)
Ginger-garlic paste   +1.21   (-0.72)
Salt                  +0.49   (-0.72)
Oil for frying        -0.23   (-0.72)
```

`dy` is not random — it is the **cumulative 0.72 pt shortfall per ingredient row**. By the 7th row the render is 0.23 pt *above* the source baseline; the second block restarts at +1.62 and walks down again to −1.26.

### 3.2 METHOD block

| | source | render | delta |
|---|---:|---:|---:|
| line pitch within a step | **11.47** pt | **12.66** pt | **+1.19** pt per line |
| step-to-step pitch (step number → next step number) | **28.95** pt | **33.128** pt | **+4.178** pt per step |
| gap, last line of a step → next step's first line | 17.48 pt | 20.468 pt | +2.99 pt |

Exact render values: within-step 12.660004 pt (identical on all 5 steps); step-to-step 33.127747 / 33.127747 / 33.127686 / 33.127777.

**That is the +4.18 pt per step**, reproduced from the render's own baselines:

```
step baselines  353.5754, 386.7031, 419.8309, 452.9586, 486.0863
deltas          33.1277  33.1277  33.1277  33.1278
source deltas   28.9500  28.9500  28.9500  28.9500
difference       4.1777   → the stored "+4.18 pt per METHOD step"
```

and the resulting dy ramp on the step markers: −0.42, +3.75, +7.93, +12.11, +16.29 (deltas 4.17 / 4.18 / 4.18 / 4.18).

---

## 4. Decomposition of the +4.18 pt per step

Each step is two lines. The step-to-step pitch decomposes exactly:

```
render:  33.1277 = 2 × 12.6600 (line boxes)  +  7.8077 (space-before the step)
source:  28.9500 = 2 × 11.4700               +  6.0100
delta:    4.1777 = 2 × 1.1900   = 2.3800     +  1.7977
```

So of the +4.18 pt/step, **+2.38 pt comes from the line pitch being 12.66 instead of 11.47**, and **+1.80 pt from the inter-step gap being 7.81 pt instead of 6.01 pt**.

The line pitch 12.66 is **not** 8.5 pt × the Arial-metric ratio. It is:

```
11.0 pt (the U+200B run)  ×  1.1499 (Arial-metric r_face)  =  12.6489  ≈ 12.66 measured
 8.5 pt (the body text)   ×  1.1499                          =   9.7741  ← what it should be
```

**The term that produces the +4.18 pt/step is the 11 pt run inside each METHOD paragraph.**
In the docx the run between the step number and the step text is `<w:r><w:t xml:space="preserve"> </w:t></w:r>` **with no `<w:rPr>` at all** (paragraphs 7, 9, 11, 13, 15 of `word/document.xml`). It therefore inherits `word/styles.xml` → `<w:docDefaults><w:rPrDefault>` → `<w:sz w:val="22"/>` = **11 pt**. Google re-emits it as a U+200B span at size 11.0, ArialMT, and because the METHOD paragraphs declare `w:lineRule="auto"` (single), **the tallest run in the paragraph sets the line box** — 11 pt, not 8.5 pt. Every METHOD line therefore gets a 12.65 pt line box instead of a 9.77 pt one.

Note this is an *engine* bug, not a Google-only artefact: Word/LibreOffice compute auto line height the same way from the tallest run, so the same 11 pt box would be laid there too. Google just makes it visible.

---

## 5. What the docx declares, and what Google lays

### 5.1 Ingredient paragraphs (table cells)

Declared: `<w:spacing w:before="79" w:after="0" w:line="201" w:lineRule="exact"/>`, `<w:sz w:val="17"/>` (8.5 pt), `w:rFonts w:ascii="DejaVuSans"` → rendered by Google as Verdana.

| model | arithmetic | pitch |
|---|---|---:|
| **declared** (exact 201 tw + before 79 tw) | 201/20 = 10.05 + 79/20 = 3.95 | **14.00 pt** |
| **what Google laid** | 8.5 × 1.2153 (Verdana/DejaVu-Sans r_face) = 10.3303 + 3.95 | **14.2803 pt** ✓ measured 14.2803 |
| **source** | — | **15.00 pt** |

**Google ignores `w:line="201"` under `w:lineRule="exact"`** — it re-imports the paragraph as single (auto 240) spacing and lays 8.5 × 1.2153 = 10.3303 pt, keeping only `w:before` = 3.95 pt. Proof: if it had scaled 201 as auto, the pitch would be (201/240) × 1.2153 × 8.5 + 3.95 = 12.60 pt; if it had honoured exact it would be 14.00 pt. It is 14.28. Confirmed: measured pitch − 3.95 = 10.3303 = 8.5 × 1.21533 exactly.

**Is the declaration itself wrong?** Yes. Declared 14.00 pt vs source 15.00 pt — **the engine under-declares by 1.00 pt per ingredient row** (cumulative 7.00 pt over the 7-row block). Google's mis-lay (14.28) happens to be *closer* to the source than the declaration (14.00) was, purely because single-spaced 8.5 pt Verdana (10.33) is taller than the exact line the engine asked for (10.05). So here the engine is wrong and Google is accidentally less wrong.

### 5.2 METHOD paragraphs

Declared: `w:line="240" w:lineRule="auto"`, `w:before="85"` (step 1) / `"155"` (steps 2–5) / `"35"` (continuation paragraphs), `w:sz w:val="17"` for the number (DejaVuSans) and body (DejaVuSerif), and — critically — the **rPr-less 11 pt space run** described in §4.

| model | line pitch | step-to-step |
|---|---:|---:|
| declared line box (single, tallest run = 11 pt) | 11 × 1.1499 = **12.649** | — |
| declared incl. before 35 tw (1.75) / 155 tw (7.75) | 12.649 + 1.75 = **14.40** | 14.40 + 12.649 + 7.75 = **34.80** |
| **what Google laid** | **12.660** | **33.128** |
| **source** | **11.47** | **28.95** |

Google lays the declared line box (12.66 ≈ 12.649) and the declared `w:before="155"` step gap (7.808 ≈ 7.75, residual +0.058 pt), but **drops the `w:before="35"` on the continuation paragraphs** — the within-step pitch is 12.6600, i.e. the line box alone, with no 1.75 pt added. (If the 35 tw had been applied the within-step pitch would be 14.40 pt.)

**Is the declaration itself wrong?** Yes, and more badly than Google. The source line pitch is 11.47 pt; the declared line box is 12.649 pt, **+1.18 pt too tall per line**, because of the 11 pt space run. The declared inter-step gap is 7.75 pt against the source's 6.01 pt, **+1.74 pt too large**. Had Google honoured everything declared, the step pitch would have been 34.80 pt against the source's 28.95 pt — a +5.85 pt/step error, *worse* than the +4.18 it actually produced. Google's dropping of the 35 tw before is the only thing that saved 1.75 pt per step.

### 5.3 Summary of the causal chain

| term | value | effect |
|---|---|---|
| `w:line="201" w:lineRule="exact"` on ingredient cells, **dropped** by Google's re-import to single | 10.33 pt instead of 10.05 (and source 15.00 − 3.95 = 11.05) | −0.72 pt/row, cumulative, **decreasing dy** in the ingredient list |
| engine's own `w:line="201"` (even if honoured) | 10.05 vs source 11.05 | −1.00 pt/row — the declaration is wrong independently of Google |
| the rPr-less space run inheriting `docDefaults sz=22` → **11 pt**, in every METHOD paragraph | 11 × 1.1499 = 12.649 pt line box instead of 8.5 × 1.1499 = 9.774 | +1.19 pt per line, **+2.38 pt per 2-line step** |
| `w:before="155"` on steps 2–5 | 7.808 pt laid vs 6.01 pt source gap | **+1.80 pt per step** |
| `w:before="35"` on continuation paragraphs | dropped by Google | −1.75 pt per line (masked part of the damage) |
| **total per METHOD step** | 2.380 + 1.798 | **+4.178 pt** ✓ measured 4.1777 |

---

## 6. The one-line answer

* **The term that produces the +4.18 pt per METHOD step:** the **11 pt line box forced by the unstyled (no-`<w:rPr>`) space run between the step number and the step text** — it inherits the document default `w:sz=22` and, under `w:lineRule="auto"`, drives each METHOD line's height to 11 × 1.1499 = 12.65 pt instead of 8.5 × 1.1499 = 9.77 pt (+1.19 pt/line, ×2 lines = +2.38 pt/step), on top of `w:before="155"` laying 7.81 pt against the source's 6.01 pt gap (+1.80 pt/step).
* **The term that produces the decreasing dy in the ingredient list:** the **render pitch of 14.28 pt against the source's 15.00 pt** (−0.72 pt/row, cumulative). Google drops `w:line="201"` under `w:lineRule="exact"` and lays 8.5 × 1.2153 (Verdana) = 10.3303 + `w:before` 79 tw = 3.95 = 14.2803 pt; the engine's own declaration (10.05 + 3.95 = 14.00 pt) was already 1.00 pt too tight.
* **Does Google lay what is declared?** For the METHOD line box, yes (12.66 vs 12.649 declared) and for the 155 tw step gap, yes (7.81 vs 7.75) — but it drops the 35 tw continuation before, and it drops the ingredient `w:line="201"` entirely.

---

## 7. Evidence files

* `365_recipe_card_GOOGLE_RENDER_02jan.pdf` — the Google-exported PDF that was measured
* `365_recipe_card_render_spans.csv` — all 45 aligned spans with src y, render y, dy, size, tolerance, out-of-tolerance flag, render font
* Drive Google Doc (left in place): `1LCAGpIr5hobz23PIaiy1e5iimmlc4TXfKY6O5__0qMA`
* GitHub release asset used for staging: `kavopdf/app` tag `p2w-365-render-02jan-1798846661`
