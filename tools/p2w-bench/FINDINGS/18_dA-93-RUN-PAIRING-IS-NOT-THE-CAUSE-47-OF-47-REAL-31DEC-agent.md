# Is `18_displacement` mis-pairing runs? — the 47 solo-18 documents

**Answer in one line.** The matcher *can* mis-pair a repeated token and the huge single-run
outliers named in the brief are exactly the shape that produces — but it is not the reason any
of the 47 documents fails: **0 of the 47 would pass `18_displacement` if the pairing were
correct**, because in all 47 the failure is carried by runs whose text occurs **exactly once on
its page**, which the matcher cannot pair with anything else.

Repository: `https://github.com/kavopdf/app` (shallow read-only clone, no commits, no pushes).
Corpus PDFs fetched from the repo's own release `corpus-v1` with `gh release download`
(the same four zips `tools/p2w-bench/corpus-fetch.sh` uses). All 47 documents have a source PDF.

---

## 1. The matcher: the exact lines that decide the pairing

`tools/p2w-bench/verify_google.py`, the exact-text pass. `pairs` is built once, at file scope of
the compare function, and `18_displacement` later reads only `pairs` (line 6546/6554).

```
6223:    by_page = collections.defaultdict(lambda: collections.defaultdict(list))
6224:    for j, c in enumerate(g_runs):
6225:        by_page[c["page"]][norm_word(c["text"])].append(j)
...
6262:    cand = []
6263:    for i, r in enumerate(s_runs):
6264:        for j in by_page.get(r["page"], {}).get(norm_word(r["text"]), []):
6265:            cand.append((abs(g_runs[j]["ry"] - r["ry"]) + abs(g_runs[j]["rx"] - r["rx"]), i, j))
6266:    cand.sort()
6267:    taken = {}
6268:    for d, i, j in cand:
6269:        if i in taken or j in used:
6270:            continue
6271:        taken[i] = j
6272:        used.add(j)
```

**Order-anchored? No.** Nothing in the assignment uses reading order, run index, or line
number. The only keys are:

* **page** — `by_page[c["page"]]` (line 6224/6264): a source run may only pair with a render
  run on the same page;
* **normalised text** — `norm_word()` (line 352): whitespace, C0 controls and case dropped,
  digits and punctuation kept. So `₹`, `Diesel`, `INNSA`, `Pass`, `4`, `6` are all valid
  candidates for *any* other `₹`/`Diesel`/… on the page;
* **distance** — `|Δry| + |Δrx|` in reading space, greedily claimed smallest-first (line 6266).

There is **no distance gate and no same-line test in this pass**: any two runs with equal
normalised text on the same page are candidates however far apart they are. The two other
passes in the same matcher *do* have one, and the code says why:

* `_split_span()` (6231–6236): `abs(c["ry"] - r["ry"]) <= 1.0` — the joined render runs must be
  on the source run's own baseline;
* `_inside()` (6349): `if min(c["ry1"], r["ry1"]) - max(c["ry"], r["ry"]) < 0.5: continue`,
  with the comment "Without the baseline test this pass pairs a footnote marker '1' at the foot
  of the page with the '1' inside a header 620 pt above it — measured on
  journal-2col-with-footnotes, three such pairs, and 18_displacement read a 619.5 pt
  displacement on a page where nothing moved."

That is the identical failure mode, documented and fixed for the other two passes, left
unfixed in the exact-text pass.

**What the check does with `pairs`** (lines 6506–6548):

```
6506:    def _tol(size):
6507:        return min(max(0.35 * size, 1.5), 4.5)
6512:    TAIL_FACTOR = 2.0
6546:        worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
6548:        _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)
```

Clause 3 (the "no single run more than twice its own tolerance out") is `worst_here >
TAIL_FACTOR` on line 6548 — it is a `max()` over every pair on the page, so **one** badly
paired duplicate token is enough to fail the whole document.

### Consequence for a repeated token

Because the greedy claims smallest-distance first, a source run only ever gets a far-away
counterpart when its own counterpart is missing from the render (lost, merged into a longer
run, or re-laid out). The reported `dy` is then the distance to the **nearest still-available
same-text run**, not the run's displacement. `₹` occurs 38 times on the price-list page, so
there are 37 wrong answers available to it.

I could not prove a specific pair *was* wrong, because the render runs are not in the
repository: `benchmarks/gverify/<doc>.json` stores only `med_dy`, `worst_dy`, `runs_matched`,
`pages[]` and the top-40 `out_runs` — not the two run lists. Everything below is therefore
proved from the **source** side, where the evidence is exact.

---

## 2. Per-document verdict

Method. I re-extracted the source runs with PyMuPDF 1.28.7 using the same rules as `runs()`
(reading-space `ry` = projected origin − ascent, `roy` = projected origin, `angle` from the
line direction, `size`), and checked the extractor against the store: for **42 of 47** documents
my source-run count equals the stored `runs_matched` exactly (the other 5 are 1–3 short, i.e.
unmatched runs), so the extraction is faithful.

For each `out_runs` entry I looked up the source run by its recorded text and counted how many
source runs on that page share its `norm_word`. **A run whose text occurs once on its page
cannot be a pairing artefact**: it has exactly one possible partner, and if that partner exists
at all the greedy picks it.

A document is then proven to fail *regardless of pairing* when either

* (count clause) more than `budget` out-runs in the top-40 are unique-text — the top-40 is a
  subset of `n_out`, so this is a lower bound; or
* (tail clause) at least one unique-text out-run has `|dy| / tol > 2`.

Result: **47 of 47 documents are proven to fail regardless of pairing** (45 by the tail clause
on unique text, the remaining 2 by the count clause on unique text alone).

### The seven named documents

| document | the huge outlier | source occurrences of that text | verdict |
|---|---|---|---|
| `price-list-right-aligned-amounts` | `₹` +565.94 (199.6× tol) | **38** on page 1, roy 119.02 → 696.2, pitch 15.60, x 508.3/514.9 | outlier is **pairing-ambiguous**; document is **REAL** (27 of top-40 out-runs are unique text, worst `KAS-SG-01` +34.75 = 13.4× tol; n_out 162 vs budget 11; med_dy 15.8) |
| `table-with-no-header-row` | `Diesel` +371.71 (143.5× tol) | **26** on page 1, roy 97.12 → 557.1, pitch 18.40 | outlier is **pairing-ambiguous**; document is **REAL** — footer `Vehicle log sheet · MH-12-KT-4471 · ` and `Page 1 of 1`, each **once**, at −191.47 = **85.5× tol**, plus 11 unique-text out-runs = budget 11; n_out 196 vs budget 11 |
| `341_shipping_manifest` | `INNSA` +328.26 (151.3× tol) | **24** on page 1, roy 65.6 → 364.6, pitch 13.0 | outlier is **pairing-ambiguous**; document is **REAL** (17 unique-text out-runs > budget 16; worst unique `This manifest is generated from the vess…` −143.26 = 68.2× tol; med_dy 20.8) |
| `eway-bill` | −162.07 | the two −162.07 runs are `e-Way bill 3410 2288 4471 · generated …` and `Page 1 of 1`, **each occurring once** (roy 816.38, the page footer) | **REAL**, not a pairing artefact — the footer's own run is 162 pt out = 72.4× tol. (n_out 124 vs budget 7; 29 unique-text out-runs) |
| `mobile-bill` | −174.87 | `Vistara Telecom · +91 98200 44112 · …` and `Page 1 of 1`, **each once** (roy 816.38) | **REAL** — footer 174.87 pt out = 78.1× tol. (n_out 107 vs budget 6; 31 unique-text out-runs) |
| `320_balance_sheet_statutory` | −143.00 | `As per our report of even date attached.` — **once** (roy 751.89); the next three (−142.31, −141.75) are also once each | **REAL** — the whole signature block sits ~142 pt high, 54–58× tol. (n_out 72 vs budget 4; 34 unique-text out-runs) |
| `marksheet-university-consolidated` | `Pass` +163.26 (64.8× tol) | **9** on page 1, roy 185.3 → 332.5, pitch 18.4 | outlier is **pairing-ambiguous**; document is **REAL** (footer `Consolidated statement of marks · Seat…` and `Page 1 of 1`, each **once**, at −82.73 = 36.9× tol; 24 unique-text out-runs > budget 9) |

### The two documents that fail on the count clause only

| document | n_out / budget | unique-text out-runs in top-40 | worst unique | verdict |
|---|---|---|---|---|
| `27_two_column_left_short_txtpos` | 12 / 2 | 12 of 12 | −5.30 (1.72× tol) | **REAL** — every out run is unique text; no duplicated token appears in the list at all |
| `report-2col-table-spanning-both-columns` | 19 / 5 | 19 of 19 | −5.09 (1.84× tol) | **REAL** — same, all 19 unique text |

### The one document that fails on the tail clause only (the only candidate for a pairing artefact)

`334_patent_document`: `n_out` 2 against budget 2 (so the count clause passes), `every_run_out`
false, and the single tail run is

```
"Dated this 18th day of March 2024.  Appl"   dy −25.93   size 7.0   tol 2.45   = 10.58x
```

which occurs **exactly once** on the page. It cannot be paired with another occurrence. The
repo's own finding `tools/p2w-bench/FINDINGS/334 dated-gap mechanism-31DEC-agent.md` traces the
25.93 pt independently to the engine (a 5644 tw gap solved correctly, then squeezed to 5089 tw
by `DocxWriter.java`'s auto-line rewrite and `fitReserveTw` shave). **REAL displacement.**

### Whole-population check

Of the 191 documents that fail `18_displacement` in `benchmarks/gverify/`, exactly **one** fails
by the tail clause alone (`334_patent_document`, unique text) — there is no document anywhere in
the store whose only `18_displacement` failure is a duplicated-token outlier.

---

## 3. How many of the 47 would pass if the pairing were correct

**0 of 47.**

* 45 of 47 have a unique-text run more than twice its own tolerance out — the tail clause fires
  on a run the matcher has no alternative candidate for.
* the other 2 (`27_two_column_left_short_txtpos`, `report-2col-table-spanning-both-columns`)
  have more unique-text out-runs than their page budget, so the count clause fires on unique
  text alone.
* the duplicated-token outliers (`₹` 565.94, `Diesel` 371.71, `INNSA` 328.26, `Pass` 163.26,
  `Nos`/`18%` 126.33, `—` 47.64 …) are real candidates for mis-pairing, but on every one of the
  documents that carries them the page is also displaced on unique text — `med_dy` alone is
  15.8 / 11.1 / 20.8 / 15.6 pt against tolerances of 2.2–2.9 pt.

Across the visible top-40 lists of the 47 there are 1263 unique-text out-runs and 322
duplicated-token out-runs. Even if all 322 were artefacts, no verdict changes.

---

## 4. The defect and the smallest fix

**Defect.** `verify_google.py:6262-6272` — the exact-text pass is the only one of the matcher's
three passes with no plausibility test. `_split_span` requires the joined render runs to be
within 1.0 pt of the source baseline (line 6236) and `_inside` requires box overlap in reading
space (line 6349); the exact-text pass pairs a source run with any same-text render run on the
same page at any distance. When a token repeats (38 `₹`, 26 `Diesel`, 24 `INNSA`, 24 `LKCMB`),
the leftover source occurrence is paired with a run hundreds of points away and charged to
`18_displacement` as clause-3 tail outlier — the same "619.5 pt displacement on a page where
nothing moved" the code already documents for `_inside`.

**Smallest concrete change** — a distance gate in the candidate loop, applied only where the
pairing is ambiguous (the text has more than one render candidate on the page), set at the
check's own tail threshold so a duplicated token can never be the run that trips clause 3:

```python
    cand = []
    for i, r in enumerate(s_runs):
        js = by_page.get(r["page"], {}).get(norm_word(r["text"]), [])
        # A token that repeats on the page has more than one possible partner, so a partner
        # hundreds of points away is a choice, not a match: the same hazard _inside() and
        # _split_span() already refuse with a same-line test. Gate it at the tail threshold.
        gate = None if len(js) == 1 else TAIL_FACTOR_DUP * min(max(0.35 * r["size"], 1.5), 4.5)
        for j in js:
            d = abs(g_runs[j]["ry"] - r["ry"]) + abs(g_runs[j]["rx"] - r["rx"])
            if gate is not None and abs(g_runs[j]["ry"] - r["ry"]) > gate:
                continue
            cand.append((d, i, j))
    cand.sort()
```

with `TAIL_FACTOR_DUP = 2.0` defined beside the existing constants (the `_tol` helper is defined
at line 6506, *after* this loop, so the inline `min(max(0.35 * r["size"], 1.5), 4.5)` is used
rather than calling `_tol`). A source run left with no candidate is then simply unmatched and
counted by `17_matched_runs`, which is the check that already owns "the render lost this run".

**Which documents it would affect** (measured on the 47 solo-18 documents):

* **Verdicts on `18_displacement`: none.** 0 of 47 move from fail to pass, for the reasons in
  §3. Across the whole store, 0 of the 191 failing documents flip, since the only tail-only
  failure is 334 and its outlier is unique text.
* **304 duplicated-token pairs** visible in the top-40 lists of the 47 are beyond 2× tolerance
  and would be dropped (a lower bound — `out_runs` is truncated at 40).
* **9 of the 47 would trade `18_displacement` for a `17_matched_runs` failure**, because
  dropping those pairs takes their matched share below 90 %:
  `table-with-no-header-row` (215→186 of 215), `bus-timetable-station-left-times-right`
  (177→152 of 177), `306_clinical_protocol_synopsis` (75→63 of 75), `gst-invoice-3line-items`
  (106→93 of 106), `payslip-label-left-amount-right` (117→105 of 117),
  `salary-slip-corporate` (155→128 of 155), `325_demat_holdings_statement` (84→73 of 84),
  `25_signature_block_underscores_txtpos` (39→35 of 39), `table-with-merged-cells`
  (87→73 of 87). Those documents still fail — they just fail on the truthful charge (runs the
  render lost) instead of a fabricated displacement.
* **Instrument honesty**: `worst_dy`, `med_dy` and `out_runs` would stop reporting 565.94 pt /
  371.71 pt / 328.26 pt displacements that no reader sees. That is the real gain.

An alternative one-line change that leaves `pairs` untouched and moves no charges — exclude
pairs whose normalised text repeats on the page from `worst_here` in clause 3 — would fix the
false tail outlier without touching `17_matched_runs`, but it would also blind the check to a
genuinely displaced table of repeated values (`0.00`, `Pass`, `INNSA`). I would not recommend it.

---

## What is not determined

* Whether any specific outlier pair in these 47 documents was *actually* wrong. The render run
  lists are not stored in the repository and cannot be regenerated here (no Google Docs render,
  no JDK/engine build in this sandbox), so I can prove the pairing *could* have chosen another
  occurrence and that the source has 38 / 26 / 24 / 9 of them — not which one the greedy picked.
  The reported `dy` is however the nearest available same-text run, so a 565.94 pt value means
  the render's own `₹` runs were laid out differently, which is itself a real difference.
* The effect of the proposed gate on documents outside the 47 and outside the `18_displacement`
  class (e.g. on `43_within_10pt_x`, which reads the same `pairs`).

## Files

* `table47.csv` — one row per solo-18 document: source run count, `runs_matched`, `n_out`,
  `budget`, `med_dy`, `worst_dy`, unique-text vs duplicated-token out-runs in the top-40, and
  the worst run of each kind with its ratio to its own tolerance.
