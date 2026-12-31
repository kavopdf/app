# 18_displacement — which documents the attempt-98 face-box widening helps and which it hurts

**Agent, 31 Dec 2026. Read-only: no rebuild, no render, no repo change.**
Sources: the committed Google store `benchmarks/gverify/*.json` (HEAD state, the "before" leg of
attempt 98) and the 244 source PDFs fetched with `tools/p2w-bench/corpus-fetch.sh`
(`/scratch/work/p2w/corpus`, 244 PDFs, 0 missing against `benchmarks/RANKING.csv`).

---

## 0. The answer in one line

None of the three proposed hypotheses separates the 5 gains from the 11 losses.
(a) half-point-floor share: **4 errors of 16**; (b) sign of HEAD `med_dy`: **7 errors of 16**;
(c) failing runs all at one size: **8 errors of 16**.
What does separate them, 16 of 16, is a **two-quantity predicate**:

> **P:  `0 < k ≤ 42`, where `k = −med_dy / δ̄`**
> `δ̄` = the character-weighted mean per-line shortfall of the face box over the document's own
> text, `δ(size) = 1.15·size − 1.1499·floor(2·size)/2` pt (≈ 1.1499 × the size's off-grid remainder
> below the half-point grid); `med_dy` = the store's HEAD median displacement.

Read plainly: **the construct helps exactly those documents whose median displacement is negative
(render high) and equals a modest number of lines' worth of its own per-line correction — here 11 to
42 lines. It hurts when the displacement is positive, or is 51+ lines' worth (so it is not the floor
drift at all), or when the document has no off-grid size for the box to correct.**
Gains sit at k = 11.3 … 41.8; losses at k ≤ 0, k ≥ 51.5, or k in the hundreds (δ̄ ≈ 0).
The threshold gap is 41.8 → 51.5: any cut in that interval gives 16/16.

---

## 1. The per-line shortfall, and why it is a PDF quantity and not a docx quantity

Attempt 98 writes `boxTw = round(1.1499 · floor(2·size)/2 · 20)` where HEAD writes
`round(1.15 · size · 20)` (`DocxWriter.spacing`, `AUTO_LINE_EM = 1.15`; the face table
`autoBoxFaceEm` gives 1.1499 for Arial and Times New Roman). Since `w:before = before + line − boxTw`,
the face box **adds** `δ = 1.15·size − 1.1499·written` to `w:before` of each auto paragraph, which is
the amount each line of that paragraph was advancing short, and the drift it cancels accumulates
down the page: a run at line index *i* gets `+i·δ`.

`δ = 0.0001·size + 1.1499 · (size − floor(2·size)/2)`.

So `δ` is set by the **PDF** size's remainder below the half-point grid, not by `w:sz`:

| PDF size | `w:sz` written | remainder | δ pt/line |
|--:|--:|--:|--:|
| 8.8 | 8.5 (17) | 0.3 | 0.3459 |
| 9.3 | 9.0 (18) | 0.3 | 0.3459 |
| 6.8 | 6.5 (13) | 0.3 | 0.3457 |
| 7.2 | 7.0 (14) | 0.2 | 0.2307 |
| 8.9 | 8.5 (17) | 0.4 | 0.4609 |
| 8.6 | 8.5 (17) | 0.1 | 0.1159 |
| 10.0 | 10.0 (20) | 0 | 0.0010 |

**This is why a docx-only predicate cannot find it.** The docx records only `w:sz`; `9.3 → 18` is an
*even* half-point value yet is still 0.3 pt short. Measured on the committed
`tools/engine-verify/--help/*.docx`, the docx-visible "share of runs at an odd `w:sz`" is
0.868, 0.104, 0.619, 0.112, 0.956 for the gains and 0.087, 0.812, 0.000, 0.018, 0.875, 0.067, 0.723,
0.976, 0.803, 0.031, 0.162 for the losses — no separation at all, because it misses 9.3, 7.2, 6.8.
The shortfall needs the source PDF (or the engine's own `size`), and `δ̄` below is measured from the
PDF text layer with PyMuPDF (`page.get_text("dict")`, character-weighted over every span).

---

## 2. The 16 documents, all quantities

`frac` = share of characters at a size whose `2·size` is not an integer; `δ̄` = char-weighted mean δ;
`k = −med_dy/δ̄`; `|med|/tol` uses the tolerance at the document's dominant size.
Verdicts and before-counts are the ones in the brief; every store record's `passed/total` matches its
"before" count (41, 41, 39, 44, 44 / 42, 42, 42, 40, 38, 46, 38, 40, 39, 39, 40).

| verdict | document | med_dy | worst | n_out/runs | frac | δ̄ pt/line | k | \|med\|/tol | P |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|:--:|
| GAIN | `61_two_col_abstract_spanning` | −3.3 | 3.4 | 26/39 | 0.843 | 0.2916 | 11.3 | 1.07 | ✔ |
| GAIN | `annual-review-2col-uneven-columns` | −4.2 | 6.9 | 42/44 | 0.961 | 0.3224 | 13.0 | 1.29 | ✔ |
| GAIN | `brochure-3col-with-sidebar-box` | −5.8 | 7.8 | 83/87 | 0.908 | 0.3104 | 18.7 | 1.88 | ✔ |
| GAIN | `form16-part-b` | −6.8 | 144.5 | 98/114 | 0.721 | 0.1650 | 41.2 | 2.70 | ✔ |
| GAIN | `table-across-page-break-repeated-header` | −14.0 | 375.9 | 451/468 | 0.946 | 0.3352 | 41.8 | 5.88 | ✔ |
| LOSS | `70_magazine_drop_cap_photo_caption` | +0.7 | 5.1 | 0/24 | 0.667 | 0.1544 | −4.5 | 0.22 | ✘ |
| LOSS | `checkbox-mixed-07` | −0.4 | 3.1 | 0/37 | 0.003 | 0.0018 | 222.2 | 0.11 | ✘ |
| LOSS | `legal-pleading-us-01` | −1.2 | 4.7 | 0/112 | 0.000 | 0.0012 | 1000.0 | 0.29 | ✘ |
| LOSS | `12_stamp_across_page_break` | +1.5 | 3.0 | 0/48 | 0.000 | 0.0010 | −1500.0 | 0.43 | ✘ |
| LOSS | `28_value_overflows_cell_txtpos` | +1.7 | 4.1 | 11/45 | 0.000 | 0.0009 | −1888.9 | 0.57 | ✘ |
| LOSS | `balance-sheet-and-profit-loss` | −11.9 | 40.0 | 168/172 | 0.920 | 0.2311 | 51.5 | 4.72 | ✘ |
| LOSS | `journal-2col-with-footnotes` | −27.3 | 104.0 | 67/67 | 0.978 | 0.4132 | 66.1 | 8.76 | ✘ |
| LOSS | `legal-indian-court-03` | −53.1 | 119.7 | 110/110 | 0.000 | 0.0011 | 48272.7 | 13.19 | ✘ |
| LOSS | `newsletter-3col-header-footer` | −70.4 | 75.8 | 127/129 | 0.915 | 0.1195 | 589.1 | 23.39 | ✘ |
| LOSS | `newspaper-2col-fullwidth-headline` | −49.4 | 102.0 | 56/61 | 0.101 | 0.0378 | 1306.9 | 15.68 | ✘ |
| LOSS | `table-of-contents-dot-leaders` | +1.2 | 5.8 | 17/76 | 0.950 | 0.4347 | −2.8 | 0.33 | ✘ |

`P` is `0 < k ≤ 42`. **16 of 16 correct.**

---

## 3. (a) Share of runs at a half-point-floored size — REFUTED

Gains: 0.843, 0.961, 0.908, 0.721, 0.946 (min 0.721, mean 0.876).
Losses: 0.667, 0.003, 0.000, 0.000, 0.000, 0.920, 0.978, 0.000, 0.915, 0.101, 0.950 (mean 0.412).

* Best single threshold, `frac ≥ 0.721 → GAIN`: **4 errors** — `balance-sheet-and-profit-loss`
  (0.920), `journal-2col-with-footnotes` (0.978), `newsletter-3col-header-footer` (0.915),
  `table-of-contents-dot-leaders` (0.950). All five gains clear the line; four losses clear it too.
* Any higher cut only trades those for gains: `frac ≥ 0.85` is **6 errors**.
* Span-weighted instead of character-weighted: identical (0.727 min for gains, the same 4 losses).
* It is a *reachability* condition, not a *sign* condition: a share near 0 means the construct is
  inert (δ̄ ≈ 0.001 pt/line — the five losses at 0.000–0.003, plus `newspaper-2col-fullwidth-headline`
  at 0.101 whose dominant size is an integral 9.0), but among the documents where it bites, the
  share says nothing about the direction.

**Verdict: the floor share separates nothing on its own.**

---

## 4. (b) Sign of HEAD `med_dy` — REFUTED alone (necessary, not sufficient)

* Gains: **5/5 negative** (render high) — −3.3, −4.2, −5.8, −6.8, −14.0. Consistent with the
  mechanism: the construct only ever adds to `w:before`, i.e. only pushes text **down** (`dy`
  increases), so it can only help a document that is displaced up.
* Losses: 7 of 11 are also negative (−0.4, −1.2, −11.9, −27.3, −53.1, −70.4, −49.4). Four are
  positive (0.7, 1.5, 1.7, 1.2) — the construct pushes them further out.

`med_dy < 0 → GAIN`: **7 errors** (7 false positives, 0 false negatives).

A magnitude band does better but is not clean either: `−15 ≤ med_dy ≤ −3 → GAIN` gives
**1 error** (`balance-sheet-and-profit-loss`, −11.9, a loss). And `|med_dy|/tolerance` does **not**
separate — gains span 1.07–5.88 and losses 0.11–23.39 with `balance-sheet` at 4.72 inside the gain
range.

**Verdict: sign is the right side of the story but 7 of 11 losses are on the correctable side too.**

---

## 5. (c) Failing runs all at one size — REFUTED

From the store's `out_runs` (note: **capped at 40 entries** — see §8):

| verdict | document | n_out | out_runs listed | modal size | at modal | share | one size? |
|:--|:--|--:|--:|--:|--:|--:|:--:|
| GAIN | `61_two_col_abstract_spanning` | 26 | 26 | 8.8 | 26 | 1.00 | yes |
| GAIN | `annual-review-2col-uneven-columns` | 42 | 40 | 9.3 | 35 | 0.88 | no |
| GAIN | `brochure-3col-with-sidebar-box` | 83 | 40 | 8.8 | 33 | 0.82 | no |
| GAIN | `form16-part-b` | 98 | 40 | 7.2 | 22 | 0.55 | no |
| GAIN | `table-across-page-break-repeated-header` | 451 | 40 | 6.8 | 29 | 0.72 | no |
| LOSS | `70_magazine_drop_cap_photo_caption` | 0 | 1 | 24.0 | 1 | 1.00 | yes |
| LOSS | `checkbox-mixed-07` | 0 | 0 | – | 0 | – | no |
| LOSS | `legal-pleading-us-01` | 0 | 1 | 12.0 | 1 | 1.00 | yes |
| LOSS | `12_stamp_across_page_break` | 0 | 2 | 8.0 | 2 | 1.00 | yes |
| LOSS | `28_value_overflows_cell_txtpos` | 11 | 11 | 8.5 | 11 | 1.00 | yes |
| LOSS | `balance-sheet-and-profit-loss` | 168 | 40 | 7.2 | 32 | 0.80 | no |
| LOSS | `journal-2col-with-footnotes` | 67 | 40 | 8.9 | 37 | 0.93 | no |
| LOSS | `legal-indian-court-03` | 110 | 40 | 8.5 | 21 | 0.53 | no |
| LOSS | `newsletter-3col-header-footer` | 127 | 40 | 8.6 | 39 | 0.97 | no |
| LOSS | `newspaper-2col-fullwidth-headline` | 56 | 40 | 9.0 | 35 | 0.88 | no |
| LOSS | `table-of-contents-dot-leaders` | 17 | 17 | 10.4 | 11 | 0.65 | no |

`one size → GAIN`: **8 errors**. `one size → LOSS`: **8 errors**. The four losses with a single
size are exactly the four documents with `n_out = 0` and one or two stray runs (the "clean" losses),
so the feature is picking up "n_out is tiny", not the shape of the failure.

**Verdict: no.**

---

## 6. What does separate: `k = −med_dy / δ̄ ∈ (0, 42]`

Gains: 11.3, 13.0, 18.7, 41.2, 41.8 — all inside.
Losses: −4.5, −2.8 (displacement is on the wrong side), 51.5, 66.1, 589.1, 1306.9 (displacement is
far more than a page of floor drift), 222.2, 1000.0, 48272.7 (δ̄ ≈ 0 — there is nothing for the box
to correct, so k is only noise divided by noise), −1500.0, −1888.9 (wrong side) — all outside.

The gap is 41.8 → 51.5, i.e. the threshold is not sitting on a data point. The single threshold
gives 5/5 gains and 0/11 losses.

**Why the normalisation is the whole finding.** In raw points the same data does *not* separate:
gains span |med_dy| 3.3–14.0 and `balance-sheet-and-profit-loss` sits at 11.9 in the middle of that
range. Divided by each document's own per-line shortfall, the same 11.9 pt is 51.5 lines of
correction — the construct cannot supply 51 lines' worth of its own correction in one page, so the
displacement is not the floor drift and the construct does not fix it. `form16-part-b` (δ̄ 0.165)
and `table-across-page-break-repeated-header` (δ̄ 0.335) are the mirror image: |med_dy| 6.8 and 14.0
looks large in points but is 41 lines of their own shortfall, which the construct does supply.

`k` is a scale-free reading of "is this document's displacement the half-point-floor drift, and is it
small enough for the construct to cover". Only a document where the answer is yes can gain.

---

## 7. Corroboration from the two measured runs (not new measurement)

From `tools/p2w-bench/ATTEMPTS.json` (attempt 97 and 98 records), the effect on `med_dy` is always
**positive** (down), as the mechanism requires:

* attempt 97 (no previous-line weighting): `61_two_col_abstract_spanning` −3.3 → −1.6 (Δ +1.7, and it
  went CLEAN); `70_magazine_drop_cap_photo_caption` +0.7 → +3.6 (Δ +2.9, and it LOST CLEAN).
* attempt 98 (0.2·box_prev + 0.8·box_this): `70_magazine…` +0.7 → +9.6.

Both fit P: 61 is the only one of the two that is on the correctable side. The measured Δ on 61
(+1.7 pt = 4.9·δ) is smaller than its k (11.3), so **k is not the line count the construct actually
delivers** — it is only a scale-free size of the displacement in units of the document's own
shortfall. Do not read it as a prediction of the shift in points.

---

## 8. What this does not establish (read before using it)

1. **n = 16, two fitted numbers.** The predicate was found on the 16 verdicts of one attempt. The
   threshold 42 is a free parameter (any value in 41.8–51.5 works). This is a fit, not a law.
2. **The 244-document census is a falsification attempt, and it fails.** Applying P to all 236
   documents that have a store record selects **13** documents. All 5 gains are among them, but so
   are 8 that did not gain in attempt 98: `304_package_insert_small_print` (k 6.6),
   `one-page-rotated-180-degrees` (7.4), `27_two_column_left_short_txtpos` (8.8),
   `392_statistical_console_output` (14.1), `delivery-challan` (14.8), `343_air_waybill` (24.3),
   `very-long-single-column-table` (27.2), `67_two_col_with_sidebar` (30.5).
   Three of them (`304`, `392`, `343`) carry no Arial/Times New Roman `w:lineRule="auto"` paragraph
   at all — the construct cannot reach them, so they are explained away by reachability. The other
   five (`one-page-rotated-180-degrees`, `27_two_column_left_short_txtpos`, `delivery-challan`,
   `very-long-single-column-table`, `67_two_col_with_sidebar`) are reachable and are genuine false
   positives unless they did not move in attempt 98. **P is necessary, not sufficient.**
   (`27_two_column_left_short_txtpos` is named in the attempt-96 record as a document that gets
   worse under a neighbouring variant, which is a second warning about it.)
3. **`out_runs` is capped at 40** in the store, so everything in §5 about the shape of the failure is
   a sample, not a population, for the 9 documents with `n_out > 40`.
4. **9 of the 16 store records are stale against the committed .docx.** The store's `docxml` sha256
   matches `tools/engine-verify/--help/<name>.docx` for only 7 of the 16 (70_magazine, checkbox,
   12_stamp, 28_value, journal, legal-indian-court-03, table-of-contents). It does **not** match for
   61_two_col, annual-review, brochure, form16, table-across, legal-pleading, balance-sheet,
   newsletter, newspaper. Their `passed/total` still equals the "before" count the brief gives, so
   the verdicts used here are HEAD-consistent, but the `med_dy`/`worst_dy`/`n_out` in those 9
   records were produced by a `word/document.xml` that is not the one committed. P was checked
   against the store's `med_dy`, which is what the brief supplied.
5. **Two of the five gains may not be the 18_displacement check.** `form16-part-b` and
   `table-across-page-break-repeated-header` go 44→45 out of 47 and both already fail
   `44_header_footer` and `59_shape_anchor`; the brief does not say which check each gained. For
   them `n_out` (98/114 and 451/468) is far above any budget, so 18_displacement itself almost
   certainly still fails. If the gained check is `44_header_footer`, then P is separating "this
   document has a correctable upward displacement" from "it does not", which happens to coincide
   with the gained check rather than causing it.
6. No render was run. Nothing here was re-measured; every number is read from the store or the PDF.

---

## 9. Reproduce

```python
# python3, PyMuPDF installed.  corpus at /scratch/work/p2w/corpus, clone at /scratch/work/CS
import fitz, json, math
def delta(sz):                      # pt/line the face box adds to w:before
    w = math.floor(round(sz, 3) * 2) / 2.0
    return 1.15 * sz - 1.1499 * w
def feats(name, corpus, store):
    disp = json.load(open(f"{store}/{name}.json"))["displacement"]
    doc, chars, dsum, frac = fitz.open(f"{corpus}/{name}.pdf"), 0, 0.0, 0
    for page in doc:
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    t = s["text"].strip()
                    if not t: continue
                    sz, c = round(s["size"], 2), len(t)
                    chars += c; dsum += c * delta(sz)
                    if abs(2 * sz - round(2 * sz)) > 0.02: frac += c
    dbar = dsum / chars
    k = -disp["med_dy"] / dbar
    return dict(med=disp["med_dy"], dbar=round(dbar, 4), frac=round(frac / chars, 3),
                k=round(k, 1), P=bool(0 < k <= 42))
```

`bash tools/p2w-bench/corpus-fetch.sh` first; it reported "corpus: 244 PDFs, 244 scored in
RANKING.csv, 0 missing".

---

## 10. Open questions

* Which check each of the five gains actually gained (`form16-part-b`, `table-across-page-break-repeated-header`
  and `brochure-3col-with-sidebar-box` gained more than 18_displacement can account for on `n_out`
  alone) — the brief gives the count, not the check.
* Whether the five reachable false positives in §8.2 moved in attempt 98; if they did and stayed
  put, P is refuted as a sufficiency claim and survives only as a necessary condition.
* Whether the 9 stale store records' `med_dy` equals the current build's — that needs a rebuild,
  which this task excluded.
