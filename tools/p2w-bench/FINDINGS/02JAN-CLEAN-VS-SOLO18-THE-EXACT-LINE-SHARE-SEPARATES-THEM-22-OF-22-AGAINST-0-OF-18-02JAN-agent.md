# FINDINGS — what separates the 48 clean documents from the 44 whose only failing Google check is `18_displacement`

02 Jan 2027 · read-only analysis of `benchmarks/gverify/*.json` (244 verdicts) + the .docx files the
repo carries · no repository file was modified, committed or pushed.

Populations recomputed from the store, not taken on trust: **244 verdict JSONs; `failed == []` → 48 (A);
`failed == ["18_displacement"]` → 44 (B); the remaining 152 fail at least one other check.** All 48 A
and all 44 B carry `status: "ok"`. Counts match the brief exactly.

---

## 0. The .docx answer (with one correction to the premise)

**The premise is not quite true: 40 of the 92 .docx the verdicts describe ARE in the repo.** For each
document I compared `sha256(word/document.xml)` of every same-name `.docx` in the tree against the
`docxml` field of its verdict. A same-name file exists for all 48 A and all 44 B, and the hash matches
for **18 of the 48 A** and **22 of the 44 B** — those 40 files are the emitted document.xml Google
rendered (the other 52 same-name files are different builds; 30 A and 22 B are unmatched, so for those
52 documents the .docx features are **not computable from the store**).

On those 40 hash-verified documents the separation is one construct, and it is not close:

| docx feature (counted over `word/document.xml`) | A, n=18 | B, n=22 |
|---|---|---|
| paragraphs with `w:spacing w:lineRule="exact"`, share of all paragraphs | median **0.00**; 15/18 have **none**; max share **0.04** (1 paragraph) | median **0.92**; 22/22 have them (27–301 paragraphs); **min share 0.57** |
| documents with exact-line share ≥ 0.5 | **0 of 18** | **22 of 22** |
| `w:tbl` tables | 2/18 have one (1 table, 1–2 rows, 0–6 cells) | 22/22 (1–3 tables, 5–33 rows, 24–300 cells) |
| rows carrying `w:trHeight` | 2/18 (their 1–2 rows) | 22/22, **100 % of rows**, mean row height 238–1240 twips |
| empty exact-line paragraphs (spacer) | 3/18 have exactly 1 | 22/22, 1–17 (median 3) |
| body paragraphs after the last table | 1/18 has 1 | 19/22, median 3, max 11 |
| `w:docGrid/@w:linePitch` | 360 in all 18 | 360 in all 22 |

So: **B is the class of documents the engine emits as exact-line-spaced table rows** — every paragraph
carries an exact `w:line`, every row a `w:trHeight`, and the body text is inside tables. A is
auto-line body prose with no table. The best single discriminator is the exact-line paragraph share:
**≥ 0.5 → 22/22 B, 0/18 A** (perfect separation on the 40 readable documents).

Two honest limits. (1) This is a marker, not a lever: `02JAN-EXACT-LINE-LEVER-CEILING-IS-1-OF-44-...`
already measured that removing all three exact-line over-charges clears **1 of the 44**
(`303_discharge_summary`), so the construct identifies the class and does not by itself cause the fail.
(2) 52 of the 92 documents have no readable .docx here; §4 is how to close that.

---

## 1. Distributions, and how many A pass on a tiny run count

Store fields as written by `tools/p2w-bench/verify_google.py` (checks["18_displacement"], line 6592).

| | population A (48) | population B (44) |
|---|---|---|
| `runs_matched` | min 0 · Q1 16 · **median 24** · Q3 33.25 · max 258 | min 8 · Q1 45.75 · **median 79.5** · Q3 113.25 · max 304 |
| `med_dy` (pt) | min −2.4 · Q1 −1.52 · **median −0.65** · Q3 0.0 · max 1.6 | min −11.9 · Q1 5.92 · **median 10.95** · Q3 15.53 · max 27.1 |
| `worst_dy` (pt) | min 0 · Q1 1.38 · **median 2.2** · Q3 3.1 · max 5.8 | min 5.1 · Q1 16.95 · **median 49.1** · Q3 94.92 · max 565.9 |
| `pages` | 1–2 (median 1) | 1–3 (median 1) |
| `n_out` (store field) | 0 for all 48 | min 8 · Q1 34.5 · median 69.5 · Q3 100 · max 274 |

**A's `n_out == 0` is definitional, not evidence.** In the code `n_out = sum(p["n_out"] for p in
page_report)` (line 6595) and `page_report` is appended **only for failing pages** (line 6550), so a
passing document always stores 0. Confirmed: all 48 A have `pages == []`. The check that A really is
clean is elsewhere — `worst_dy` ≤ 5.8 pt and |`med_dy`| ≤ 2.4 pt on every A.

**A does not all pass on merit.** A's smallest `runs_matched`:

* **8 at 0** — `hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`,
  `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08`.
  These are **passes by silence**: the check scores a page only when it has upright source runs
  (`if not flat_src: continue`), and a page with upright runs and no matched pair is *failed*
  (`if not ds: bad_pages.append(pg)`). Passing with 0 matched pairs therefore proves there was **no
  upright source run on any page** — no text layer at all. 18_displacement never judged them.
* **3 at 2** — `413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`.
  With 2 runs the budget is `max(2, ceil(0.05*2)) = 2`, so the count clause cannot fire; they can only
  fail on `every_run_out` or the 2× clause. Their `worst_dy` is 2.2 pt.
* **1 at 7** — `410_form_xobject_reused`, `worst_dy` 2.4 pt.
* Cumulative: **≤ 2 runs: 11 of 48 · ≤ 7 runs: 12 of 48 · ≤ 20 runs: 17 of 48 · ≤ 30: 32 of 48.**

So 12 of the 48 clean documents (25 %) are clean on a run count where the per-page budget is 2, and 8 of
those 48 are clean because the check found no text to judge.

**A is not out-free either** — 9 of the 48 store `out_runs` (1–3 entries each, 14 runs in total:
`62_two_col_newsletter_pull_quote` 1, `334_patent_document` 1, `70_magazine_drop_cap_photo_caption` 1,
`63_three_column_brochure` 2, `310_court_judgment` 2, `legal-pleading-us-01` 1, `29_dot_leaders_txtpos` 2,
`362_price_list_dense` 3, `601_fillable_admission_form` 1). Those runs were out but forgiven by the
per-page budget — `out_runs` is document-wide and never scored.

---

## 2. Which clause convicts each of the 44

Rule as implemented (lines 6547–6553): `_budget = max(2, ceil(0.05 * runs_on_page))`;
`_fails = n_out > _budget or n_out == runs or worst_over_tolerance > 2.0`. Note the 2× clause is on
`worst_over_tolerance = max(|dy| / tol(size))` — tol is per run, so "worst_pt > 2*tol" has to be read
through that ratio; `worst_pt` alone is not comparable to a single tolerance.

44 documents produce **47 failing pages** (3 documents have two: `417_rotate180_and_mirrored` pages 1–2,
`landscape-page-inside-portrait-document` pages 2–3, `balance-sheet-and-profit-loss` pages 1–2; B carries
48 pages in total, so exactly 1 of those pages passes).

**Per failing page (47 pages):**

| clauses true on the page | pages |
|---|---:|
| budget **and** 2×-tol | 42 |
| budget only | 2 |
| budget **and** every_run_out **and** 2×-tol | 2 |
| 2×-tol only | 1 |

**Per document (44):**

| document-level conviction | documents |
|---|---:|
| budget + 2×-tol | 41 |
| budget only | 2 |
| budget + 2×-tol + every_run_out | 1 |

* **At least one failing page has `n_out > budget`: 44 of 44.** The count clause alone convicts every
  one of the 44 documents; nothing in B fails on the tail alone.
* At least one failing page has `worst_over_tolerance > 2`: **42 of 44**.
* At least one failing page has `every_run_out`: **1 of 44** (`417_rotate180_and_mirrored`, both pages,
  n_out = runs = 4 against a budget of 2).
* **Convicted by the 2×-tolerance clause alone (`n_out <= budget` and not every_run_out, `worst_over_tolerance > 2`): 0 of 44.**
* Convicted by the budget clause alone (no other clause on any failing page): **2 of 44** —
  `annual-review-2col-uneven-columns` and `report-2col-table-spanning-both-columns`.
* `worst_over_tolerance` over the failing pages: min 1.54 · Q1 6.26 · **median 18.03** · Q3 38.51 ·
  max 199.63. The tail is enormous in 42 documents, but it never decides one on its own.

---

## 3. Judgement: a uniform drift, not a localised defect

**Most runs are out, and by more than any tolerance the rule allows.** The counts behind that:

* **`n_out / runs_matched` for B: median 0.913** (min 0.211, Q1 0.806, Q3 0.956, max 1.000).
  **40 of 44 ≥ 0.5 · 36 of 44 ≥ 0.75 · 26 of 44 ≥ 0.90.** Only 4 documents sit below half their runs out.
* Per failing page `n_out / runs`: median **0.923** over 47 pages; 42 of 47 pages above 0.5.
* **`med_dy` median 10.95 pt** against a tolerance that is capped at **4.5 pt**. **36 of 44 have
  |med_dy| ≥ 4.5** and **42 of 44 ≥ 1.5** (the floor) — the *typical* run is further out than the
  largest tolerance the rule can grant. 42 of 44 are positive (content rendered lower).
* **`worst_dy / |med_dy|`: median 4.46** (min 1.04, Q1 2.76, Q3 10.60, max 35.82); 10 of 44 ≤ 2,
  19 of 44 > 5. No document has `med_dy == 0`.
* `worst_over_tolerance` median 18.03 (§2).

Reading: the page is displaced as a block (a constant offset of ~11 pt, up to 27 pt) and the bulk of
runs are out with it, so the budget clause fires everywhere — this is the "whole page moved" shape, not
a stray-run defect. The ratio distribution shows a real tail riding on top of that drift (median 4.5×
the median, and 19 of 44 above 5×), which is why the 2× clause also fires on 42 of 44 — but it fires
alongside the budget, never alone, and never decides a document.

Two caveats that belong with this number rather than hidden:

1. `n_out` in the store is summed over **failing pages only**, while `runs_matched` is document-wide, so
   `n_out/runs_matched` is a **lower bound** on the out-share; the per-page ratio above is the
   like-for-like one and reads the same (0.923).
2. `18_dresid-02-01-...` established, from the matcher code (`verify_google.py::_match`), that on
   **duplicated table-cell text** the reported `dy` is wrapped/inflated by whole multiples of the table
   row pitch, so part of B's tail — and part of the out-count on table documents — is a measurement
   defect, not displacement. That is the same construct the .docx separation in §0 finds, and it is why
   the ceiling finding clears only 1 of 44 when the exact-line charge is removed.

---

## 4. The one thing I would measure next

**Question:** rebuild the 52 documents whose .docx is not in the repo (30 of A, 22 of B) with the
current engine, hash `sha256(word/document.xml)` against the verdict's `docxml` to prove identity, and
compute for each the share of paragraphs carrying `w:spacing w:lineRule="exact"` — **do the unmatched
documents show the same split, exact-line share ≥ 0.5 in 22/22 of the unmatched B and 0/30 of the
unmatched A?**

**Predicted numbers:** 22 of 22 unmatched B at ≥ 0.5 (median ≈ 0.9), and 0 of 30 unmatched A — a
prediction that is falsifiable, and that also settles whether §0's discriminator is a property of the
class or of the 40 documents that happen to be readable. A secondary check on the same rebuild: the
12 clean documents with `runs_matched ≤ 7` (§1) — 8 of them should come back with **no upright source
run at all** (no text layer), so 18_displacement can never judge them.

---

## Provenance

* `benchmarks/gverify/*.json` — all counts above (244 files; A = 48 `failed == []`, B = 44
  `failed == ["18_displacement"]`).
* `tools/p2w-bench/verify_google.py` — the rule and the stored fields: docstring lines 37–42, the check
  body lines 6445–6600 (`_tol` 6510, `_budget` 6547, `_fails` 6548, `page_report` append 6550–6556,
  `out_runs` 6581–6591, `checks["18_displacement"]` / `n_out` sum 6592–6596), matcher note in
  `FINDINGS/18_dresid-02-01-...`.
* `.docx` files under `benchmarks/gv-auto/`, `tools/engine-verify/--help/` — the 40 whose
  `sha256(word/document.xml)` equals the verdict's `docxml` (18 A, 22 B; the list is reproducible from
  the store + tree).
* Read, not redone: `02JAN-EXACT-LINE-LEVER-CEILING-IS-1-OF-44-RESIDUAL-IS-TABLE-ROW-PITCH-02JAN-agent.md`,
  `18_drowstair-01-ROW-STAIRCASE-CEILING-IS-0-OF-44-PER-ROW-02JAN-agent.md`,
  `18_dresid-02-01-THE-RESIDUAL-IS-A-CONSTANT-OFFSET-AND-A-PAGE-FOOT-BLOCK-...-02JAN-agent.md`,
  `18_dd365-render-01-REAL-GOOGLE-RENDER-OF-365-RECIPE-CARD-02JAN-agent.md`.
* Not computable from the store: the .docx features of the 52 documents with no hash-matching file
  (30 A, 22 B); any per-run dy for A's 8 zero-run documents (no runs exist).
