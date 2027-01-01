# Where `med_dy` comes from on the 44 documents that fail only `18_displacement`

Read-only analysis, 02 Jan 2027. Repo `/scratch/work/CS` at HEAD (engine fingerprint
`67b6838169db6e7a`), corpus built into `/scratch/work/p2w/out` (244 .docx), source PDFs in
`/scratch/work/p2w/corpus` (244).

**The store describes the bytes in the tree.** For all 44 documents the sha256 of
`word/document.xml` of the .docx built here equals the `docxml` field of
`benchmarks/gverify/<doc>.json` (44 of 44). Every docx-visible number below is therefore a number
about the document the stored verdict measured. (The stored verdicts were taken on six different
engine hashes; the docxml bytes still agree.)

Population: the 44 with `failed == ["18_displacement"]`. Median `med_dy` +10.95 pt, mean +10.50,
38 LOW / 6 HIGH. Stored `out_runs` total 1545; 1243 of them (80%) could be tied to a unique source
run (text[:40] + size) and so to a source y.

---

## 1. Decomposition, 3 documents

### 1.1 The first text baseline — `med_dy` is NOT there

Google lays a paragraph that has runs at `1.1499 em x size` whatever `w:lineRule` says, and puts the
baseline `0.905 em` below the box top. The engine sets `w:pgMar/@w:top` so that the source's first
baseline sits 13.66 pt below the text-area top (12 pt, `w:line="240"`, `w:lineRule="auto"`), while
Google's baseline lands 10.860 pt below it.

| | insurance-policy-schedule | 370_offer_letter | purchase-order |
|---|---:|---:|---:|
| `w:pgMar/@w:top` (tw / pt) | 777 / 38.85 | 987 / 49.35 | 817 / 40.85 |
| first `w:p` `w:before` (pt) | 0.00 | 0.00 | 0.00 |
| first `w:p` `w:line` / rule | 240 auto | 240 auto | 240 auto |
| Google box `1.1499 x 12` | 13.799 | 13.799 | 13.799 |
| Google ascent term `0.905 x 12` | 10.860 | 10.860 | 10.860 |
| **predicted Google first baseline y** | **49.71** | **60.21** | **51.71** |
| source first baseline y | 52.51 | 63.02 | 54.51 |
| **`dy_first`** | **−2.80** | **−2.81** | **−2.80** |
| stored `med_dy` | +19.0 | +9.1 | +9.6 |
| **`med_dy − dy_first` = accrued below line 1** | **+21.80** | **+11.91** | **+12.40** |

Term-by-term for the −2.80 (insurance-policy-schedule, 12 pt; the other two differ only in the
source's ascent):

| term | pt |
|---|---:|
| `w:pgMar/@w:top` (38.85) — set to absorb the source's own top gap, contributes | 0.00 |
| first `w:before` = 0 | 0.00 |
| `w:line` 240 auto: Google box 13.799 vs declared `1.15 x 12` = 13.800 | −0.001 |
| **face em box**: Google ascent `0.905 em` = 10.860 vs source ascent 9.310 (0.7758 em) | **+1.55** |
| source's own leading above the ink top (`52.51 − 38.85 − 9.310`) | **−4.35** |
| **sum** | **−2.80** |
| residual | 0.00 |

(370: ascent 9.114 = 0.7595 em → +1.75, leading 4.556 → −4.556, sum −2.81.
purchase-order: ascent 9.310 → +1.55, leading 4.35 → −4.35, sum −2.80.)

**So the first line is 2.2–4.8 pt HIGH, not 10–20 pt low.** Across all 44: `dy_first` is
−2.23 … −4.75 pt for 43 of them, and +13.95 for `417_rotate180_and_mirrored` (whose first
`w:before` is 61.35 pt, the only large one). `w:pgMar/@w:top` ranges 0.00–49.35 pt and the first
`w:before` is 0 for 41 of the 44. **A constant at the top is refuted.**

### 1.2 The first table row

Layout walked in two semantics: **declared** (exact box = `w:line/20`, baseline at 0.8 x box;
auto box = `w:line/240 x 1.15 x size`, baseline at 0.936 x size) and **Google** (runs → box
`1.1499 x size`, baseline `0.905 x size`; empty exact → box `max(2.65, 2.29 x declared)`,
baseline 0.8 x box; row height = `max(w:trHeight, tallest cell)` in each).

**insurance-policy-schedule**, first cell `Policy number` (y = 91.92 predicted, 87.11 source):

| term | pt |
|---|---:|
| `w:pgMar/@w:top` | 38.85 |
| block 0 box (240 auto, 12 pt) | 13.799 |
| block 1 `w:before` 47 tw / box (240 auto, 8.5 pt) | 2.35 / 7.474 |
| **spacer** block 2: empty, `w:line="87"` exact = 4.35 declared → Google `2.29 x 4.35` = 9.9615 | **+5.61** vs declared |
| **cell paragraph** `w:line="175"` exact = 8.75 declared: declared baseline 0.8x = 7.000, Google 0.905 x 7 = 6.335 | **−0.665** |
| block 0 / block 1 ascent: 10.860 vs 11.232, 5.883 vs 6.084 | −0.372 / −0.201 |
| **`w:trHeight`** 350 tw = 17.5 atLeast; row height 17.5 in BOTH semantics | 0.00 |
| `w:tblCellMar` top/left/bottom/right = 0 | 0.00 |
| **delta (Google − declared)** | **+4.94** |
| engine error (declared − source) | −0.14 |
| **dy at the first table row** | **+4.80** |
| `med_dy` | +19.0 |
| **residual still unexplained** | **+14.2** |

The stored out-runs of this document sit at y = 311–609 with dy +20.60 … +23.47 (median +21.63),
i.e. the +19 is reached inside the two body tables, below the first table row.

**purchase-order**, first cell `Sl.` (y = 184.22 predicted, 158.71 source) — `dy = +25.51`,
delta (Google − declared) **+32.03**, engine error −6.52. The terms are all of one kind: paragraphs
whose `w:lineRule="exact"` declares a hairline box and which Google lays at `1.1499 em`:
cell `w:line="10"` = 0.50 pt → declared baseline 0.400 vs Google 6.335 (**+5.935**); block 1 box
10.924 vs 5.280 (+5.644); block 2 (+4.297); block 7 (+2.682); block 8 (+6.707); spacer block 10
`w:line` 105 tw, box 12.023 vs 5.250 (+6.773). Sum ≈ +32.0. But the document's stored out-runs sit
at y = 232–443 with dy +10.87 … +14.62 (median +12.76), so **the model over-predicts here by
~13–20 pt** — the residual is the same size as the effect.

**370_offer_letter**, first cell `Component`: `dy = −0.92` (delta −2.09, engine error +1.17);
the stored dy for that exact run is **+8.67**, so the residual is −9.59. The document's out-runs
sit at y = 306–600 with dy +7.05 … +10.67. Here the offset is acquired in the **table rows**:
deriving the render's row height from consecutive stored dy
(`h = (render_y[i+1] − render_y[i]) − (before[i+1] − before[i])`) gives

| `w:trHeight` (atLeast) | implied render row height |
|---:|---:|
| 350 tw = 17.5 pt | 18.0 pt |
| 370 tw = 18.5 pt | 19.5 pt |

and the same two pairs come out of `insurance-policy-schedule`'s premium table. Across all 44 the
derived row heights scatter from −0.5 to +1.5 pt about `w:trHeight` (no clean mapping; n = 32–36
per bucket).

---

## 2. Constant at the top, or accumulation? The slope

`dy` against source y, per document, over the stored out-runs matched to a unique source run
(1243 of 1545). Robust (Theil–Sen) slope, pt of dy per pt of source y:

| statistic | value |
|---|---:|
| median slope | **+0.0278 pt/pt** (2.78 pt per 100 pt of page) |
| range | −0.0132 … +0.5768 |
| documents with slope > +0.02 | 28 of 44 |
| documents with slope < −0.02 | **0** |
| median implied change of dy across the document's own out-run y-span | 6.69 pt |
| median `med_dy` | 13.41 pt (over the same matched subset) |

Ordinary least squares gives a strongly **negative** slope on 11 documents (down to −0.789 on
`341_shipping_manifest`, R² 0.98) — every one of those is a single bottom-of-page run with a large
negative dy (e.g. `eway-bill` dy −162.07 at y = 816, `bus-timetable` −119.39 at y = 808) pulling
the line. Theil–Sen removes them; the honest reading is **slope ≈ 0 to +0.03 pt/pt, never
negative**.

So: **not a constant at the top and not a per-line ramp either.** dy starts at −2.8 pt at line 1
and arrives at +10…+20 pt by the middle of the page in steps — the steps sit at hairline-exact
paragraph boxes and at table rows (§1.2), not at a uniform rate.

---

## 3. What carries it — no single docx-visible quantity does

Correlation of `med_dy` with every docx-visible aggregate I could read off the 44 (Pearson, n=44):

| quantity | range | median | r with `med_dy` |
|---|---|---:|---:|
| `w:pgMar/@w:top` (pt) | 0.00 – 49.35 | 38.35 | **−0.018** |
| `dy_first` (first baseline) | −4.75 – +13.95 | −2.80 | **−0.129** |
| Σ over empty exact paragraphs of `max(2.65, 2.29x decl) − decl` | 0.00 – 101.23 | 9.50 | **−0.077** |
| Σ over run-bearing exact paragraphs of `1.1499 x size − decl` | −145.75 – +573.35 | −8.48 | **+0.099** |
| count of run-bearing exact paragraphs | 0 – 300 | 63 | **+0.272** |
| count of empty exact paragraphs | 0 – 39 | 3 | **−0.114** |
| Σ `w:trHeight` (pt) | 0.0 – 862.5 | 220.0 | **−0.190** |
| count of table rows | 0 – 47 | 12.5 | **+0.115** |

None carries it. The two candidates with the right *magnitude* are the spacer inflation
(median 9.50 pt against a median `med_dy` of 10.95) and `dy_first` (−2.80, the wrong sign) — and
both correlate at |r| < 0.13.

A second, sharper test: the full two-semantics layout of §1.2 was run on all 44 and its predicted
dy compared with the stored dy of the 844 out-runs that tie to a unique source run **and** a unique
docx block.

| residual (stored dy − predicted dy) | value |
|---|---:|
| median | **+10.11 pt** |
| mean | −3.46 pt |
| p10 / p90 | −6.54 / +21.52 |
| within ±2 pt | 61 of 844 (7%) |
| within ±4.5 pt (the check's own cap) | 202 of 844 (24%) |
| corr(predicted delta at the median-run position, `med_dy`), n = 44 | **+0.034** |

**The docx-visible terms I can read leave a residual the size of the effect.** I therefore cannot
name the quantity that carries it. What the evidence does fix:

* it is **not** `w:pgMar/@w:top` (r = −0.018, range 0–49.35);
* it is **not** the first paragraph's `w:before` (0 on 41 of 44);
* it is **not** the first line's declared `w:line` (39 of 44 are `240 auto`, and the first baseline
  lands 2.2–4.8 pt high on all of them);
* it is acquired **below line 1**, and the stored dy ramp inside tables (§1.2, +0.67 pt per row on
  `insurance-policy-schedule`) says part of it is the render's row height exceeding `w:trHeight`.

**One rule does not fix all of them.** No candidate quantity is even monotone in `med_dy`.

---

## 4. How many of the 44 would clear `18_displacement`

First, the premise re-measured from the stored `out_runs` alone (best single per-document constant
c, `|dy − c| <= clamp(0.35 size, 1.5, 4.5)`, remaining out-runs ≤ the stored page budgets):

* **19 of 44** — c between **−7.48 and +22.38 pt**. This reproduces the quoted 19 / −7.4 … +22.4.
* **8 of 44** if the criterion is "every stored out-run inside tolerance" (no budget slack).
* **9 of 44** if the tail clause `max|dy|/tol <= 2.0` is also applied to what is left out.

All three are **upper bounds**: in-tolerance runs are not stored, so subtracting c can push a run
that was inside tolerance out again, and 23 of the 44 store only the worst 40 of `n_out`.

**Under a change I can actually name in the .docx: 0 of 44 that I can defend.** The reason is
§2–§3: the required correction is per-document a *constant* c, but the measured offset is not a
constant — it starts at −2.8 pt at line 1, and rises to +10…+20 pt in steps with a slope of
0.028 pt/pt and a residual of ~10 pt in any docx-visible model I can build. A docx edit that is a
single rule over these constructs would move the top of the page as well as the middle; the
documents in the 19 that need the *smallest* |c| (c = −7.48, −6.53, +3.55) are the ones whose
`med_dy` is −4.2, +1.7 and +4.8, where the correction is not a page-wide block shift at all.

---

## 5. What I could not measure, and confidence

**Not measured**
* **The render's own y.** Every "Google" number above is a *model* of the Google layout built from
  the two rules stated in the brief, not a measurement. There is no stored per-run render y
  (`out_runs` carries `dy`, `abs_pt`, `size`, `text` and nothing else — `verify_google.py:6590`).
  The residual in §3 is the price of that.
* **Which source run an out-run belongs to**, for 302 of 1545 (20%) — repeated text at the same
  size. Those were dropped, not guessed; the slope and residual therefore rest on the 1243 unique
  matches, which are biased towards the distinct (longer) strings.
* **In-tolerance runs.** Not stored, so nothing here can say whether a shift would push a passing
  run out. §4's numbers are upper bounds by construction.
* **Why Google's table row height exceeds `w:trHeight`** by 0.5–1.0 pt. I derived the excess from
  the stored dy (it is consistent across two documents) but could not find a docx-visible rule
  that produces it — no cell margin, no border width, no `w:line` I read explains it.
* **Multi-page and multi-column documents.** `landscape-page-inside-portrait-document`,
  `balance-sheet-and-profit-loss`, `table-inside-two-column-page`,
  `annual-review-2col-uneven-columns`, `417_rotate180_and_mirrored` produce residuals of
  −809, −786, +112, +107, −126 pt in the model, i.e. the single-flow walk does not describe them.
  Their slope numbers in §2 are from the stored dy and stand; their §1.2-style decomposition does
  not.
* **A page-broken layout.** No pagination in the model, so nothing here speaks to page 2 onwards.

**Confidence**
* High (measured directly, 44/44 bytes match): `dy_first` = −2.2 … −4.8 pt on all 44; the top
  margin, the first `w:before` and the first `w:line` are not the carrier; the constant-at-the-top
  hypothesis is refuted.
* High: the slope result — median +0.028 pt/pt, no document below −0.02, and the negative OLS
  slopes are outlier artefacts.
* High: the 19 / −7.48 … +22.38 reproduction of the ceiling, and 8 / 9 under the stricter
  readings.
* Medium: the term-by-term attribution in §1.2 for the first table row. The terms are read from
  the docx and are exact; the *prediction* they feed is a model, and it is off by −9.6 pt on
  `370_offer_letter` and +13…+20 pt on `purchase-order`.
* Low: any claim about what a docx change would achieve. 0 of 44 is what the evidence supports,
  and the 19 is a ceiling that no single rule I can name reaches.
