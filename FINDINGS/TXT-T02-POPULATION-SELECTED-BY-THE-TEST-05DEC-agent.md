# t02_position — what it certifies, and what it should

Engine at HEAD (`f563bd6b`), corpus 244/244 (four release zips + repo extras, `corpus-fetch.sh`
reports `0 missing`). Two .txt corpora converted with `ConvertAll` from the same tree:

* **row format** — HEAD `TxtWriter.java` (post-`b8447c4a`, one line per table row)
* **split format** — `TxtWriter.java` from `b8447c4a^` (one line per cell), rebuilt and converted
  separately. `b8447c4a` touched exactly two files (`TxtWriter.java`, `verify_txt.py`), so this is
  the old writer and nothing else.

`33_filter_chain_reversed` is **not** in the fetched corpus (no file, no `RANKING.csv` row); the
"40 pairs → 9, 89 %" case in the brief could not be reproduced on that name. Everything below is
measured over all 244 documents instead.

---

## 1. What t02 certifies today, exactly

Population (`verify_txt.py`, `_ruler`):

```python
by_text = {}
for ln in lines:
    _k = ln.strip()
    if not _k: continue
    by_text.setdefault(_k, []).append(_column(ln))
for ln in lines:                        # a row's cells, too
    if "  " not in ln: continue
    _pos = 0
    for _seg in re.split(r"(?: {2,})", ln):
        if _seg.strip():
            _at = ln.index(_seg, _pos)
            by_text.setdefault(_seg.strip(), []).append(_at)
            _pos = _at + len(_seg)
by_text = {k: v for k, v in by_text.items() if len(set(v)) == 1 and len(k) > 1}
pairs = []
for x, _y, t in runs:
    key = t.strip()
    if by_text.get(key):
        pairs.append((x, by_text[key].pop(0)))      # k-th occurrence -> k-th column
```

Verdict:

```python
good = sum(1 for x, col in pairs
           if abs(col - round(x / mid)) <= max(POS_TOLERANCE, POS_DRIFT * round(x / mid)))
share = round(100.0 * good / len(pairs))
c["t02_position"] = (len(pairs), share, share >= 90, True)
```

with `mid` the leverage-weighted least-squares slope through the origin over the pairs, guarded by
a median and by `2 <= mid <= 20`, and with three escape hatches: `< 3` pairs → abstain, `mid`
outside 2–20 → abstain, and *no pair at a positive column* → fail.

**The property, stated precisely.** t02 certifies:

> There is a single characters-per-point ruler `mid ∈ [2,20]` such that at least 90 % of the pairs
> formed by matching each drawn span to the next unconsumed .txt line (or cell) of the same text,
> in page order, satisfy `col == round(x/mid)` within `max(2, 0.08·col)` — over a population that is
> silently restricted to texts whose .txt columns happen to be identical everywhere they occur.

Two things follow, and both are load-bearing:

* **The pairing is a FIFO, not an identity.** `by_text[key].pop(0)` assigns the k-th occurrence's
  column to the k-th drawn occurrence's x. The filter `len(set(v)) == 1` removes keys whose .txt
  columns disagree, but not keys that repeat at one column — and it never checks that the *drawn*
  occurrences agree. Where a text repeats, the pair is arbitrary.
* **The population is chosen after the fact.** A text whose .txt columns disagree is dropped from
  the key map; a text with no .txt occurrence simply produces no pair. So the check judges a
  subset selected by the very property it is testing, and reports the score as if it were the
  document's.

That is why the row format hurt it: joining a row moved each cell's text off its own line, the
whole-line key vanished, and the population collapsed. On this corpus the collapse is measurable —
**16 608 pairs in the split format → 14 846 in the row format**, with 30 documents losing ≥ 20 % of
their population (`64_newspaper_uneven_columns_ad_boxes` 77→12, `360_restaurant_menu` 51→9,
`bus-timetable-station-left-times-right` 149→88, `very-long-single-column-table` 344→100).

The shipped check's own verdicts moved on 6 documents between the two formats — 4 old failures now
pass (`eq-display-02` 14 pairs/71 % → 5/100, `eq-integral-04` 15/80 → 6/100, `script-telugu-03`
3/33 → 5/100, `eq-inline-01` 3/0 → 1/abstain) and 2 abstentions now pass. Three of those four wins
are wins of a **smaller population**, not of better position.

---

## 2. The four candidates, measured

All four were implemented against the same source side as the shipped check (`rawdict`, first-inked
glyph for indents ≥ 8 spaces, never RTL), page by page. The ruler for the pairing-free forms is
fitted without text: every (x, column) pair of a page is a hypothesis `charW = x/c`; the hypothesis
with the most inliers — each column counted once if it lands within tolerance of some x on its own
page — is taken, then refined by least squares. (A ratio-histogram mode was tried first and is
wrong: on `legal-indian-court-03` it peaks at 3.70 against a true 6.90 and charges the document
28 %.)

Negative controls — the same .txt with only the horizontal position destroyed, everything else
(line count, text, order, page separators) byte-identical:

| control | what it does |
|---|---|
| `flat` | every line's indent removed |
| `rand` | every line a random indent 0–60 (fixed seed) |
| `perm` | the page's own indents shuffled among its lines — the multiset of columns is preserved exactly |
| `shift` | +7 columns on every line |

### Results

Real corpus, row format (n = 244):

| check | pass | fail | abstain |
|---|---|---|---|
| t02 shipped | 228 | 0 | 16 |
| A order | 133 | **98** | 13 |
| B line (nearest drawn x) | 229 | **7** | 8 |
| B piece | 165 | **67** | 12 |
| D2 unique-text pairing | 225 | **0** | 19 |

Catch rate, counted only on documents the control actually moved (≥ 50 % of lines changed):

| control | docs | t02 shipped | A order | B line | B piece | D2 |
|---|---|---|---|---|---|---|
| flat | 236 | 223 fail | 120 | **0** | **0** | 223 |
| rand | 236 | 215 | 231 | 219 | 231 | 206 |
| perm | 124 | 110 | 124 | **7** | 117 | 106 |
| shift | 236 | 205 | 98 | 54 | 181 | 207 |

### Reading each candidate

**A — order / permutation test. Unsound.** It compares the sequence of line columns against the
sequence of drawn row x's by quantile index. It fails 98 of 244 real documents, and it cannot see a
flattened file: median score on `flat` is 89 against 94 on the real corpus. A monotone distortion —
a global scale, a constant shift — leaves order intact by construction, and both score **exactly**
what the real corpus scores (median 94, identical p5 and min). A check that ranks a destroyed file above a
real one is not measuring position.

**B — line column against the set of drawn x. Sound but strictly weaker, and it abstains on the
plainest fault.** It passes 229 real documents (min 59 %) and fails only 7. But:

* it is **blind to `perm` by construction** — 7 of 124, because the shuffled columns are the page's
  own columns, so every line still sits on a real x. A file where every line has another line's
  indent passes at 100 %.
* it **fails 0 of 236 flattened files**, and not because it judges them: with every column at 0 the
  ruler has no column ≥ 4 to fit from, `mid` is `None`, and the check produces no population at
  all. The one fault it exists to find makes it silent. (Adding the shipped check's "no pair at a
  positive column → fail" arm would repair this particular case; it would not repair `perm`.)
* 7 real documents fall below the 90 % bar; 5 of them are documents the shipped check passes
  (`newsletter-3col-header-footer` 59, `eq-mixed-06` 87, `eq-fraction-03` 85, `eq-integral-04` 82,
  `352_certificate_ornate_border` 89), so it would newly fail them.

**B piece (every cell, not every line). Unsound.** It is the same statement at cell granularity and
it fails 67 real documents, because a drawn span can contain two cells' worth of text (a
"Notice No. … Date: …" line is one span and two .txt cells) — the .txt is right and the check is
wrong.

**C — histogram / distribution. Unsound, by construction.** The 1-D earth-mover distance between
the column distribution and the drawn row-left x distribution is 0.02–2.9 on most real documents
and 20+ on random indents, so it separates those — but `perm` scores **identically to the real
file** (median 1.71 vs 1.60) because a permutation preserves the multiset exactly. It also has a
tail: p95 = 20.16 on real documents against a median of 20.73 on random indents, so no threshold
both passes the corpus and catches `rand`.

**D — text pairing restricted to text unique on its page. Sound, and it is the only one that
keeps identity.** The first version paired against *line* columns and failed 51 real documents; the
bug was mine — a unique text that is the second cell of a merged row was paired with the line's
leading column. Pairing against *piece* columns, and fitting the ruler from those same pairs (the
shipped estimator, unchanged), gives:

* real corpus: **225 pass, 0 fail, 19 abstain** — the two documents it scores below 90
  (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`) are exactly the two whose
  ruler collapses outside 2–20 pt, where the shipped check abstains too, so they are abstentions.
* coverage: median **75 %** of drawn spans, p10 29 %, p90 95 % — reported, not hidden.
* `flat`: 223 of 236 destroyed files fail (94.5 %), the single survivor is `eq-display-02` on 3
  pairs.
* `shift`: 207 of 236 fail. `perm`: 106 of 124 fail.

### Where D2 is still blind, stated plainly

* **A global scale is absorbed by the ruler** — any self-calibrating check has this property, the
  shipped one included. `scale` (×1.5) fails 180 of 244 only because the refitted ruler often drops
  below 2 pt and the guard abstains; that is the guard, not a detection.
* **A constant shift is invisible at large columns** — the tolerance is 8 % of the column, so +7
  columns is inside tolerance past column ~88. 17 documents pass `shift` for this reason.
* **`perm` on a page whose lines all share one column is a no-op** — 66 of 244 documents pass
  `perm`, and for the table-heavy ones that is the mutation's fault, not the check's (e.g.
  `324_loan_amortisation_schedule`: 779 pairs, 95 %, because shuffling 1 496 near-identical row
  indents changes almost nothing).

---

## 3. Recommendation

**Replace the FIFO pairing with the identity pairing (D2).** Keep everything else — the source
reader, the estimator, the 90 % bar, the `max(2, 8 %)` tolerance, the three escape hatches. What
changes is which pairs are allowed in:

> For every text that occurs exactly once among a page's drawn spans **and** exactly once among the
> page's .txt pieces, the piece sits at `col == round(x/mid)` within `max(2, 0.08·col)`. The ruler
> is fitted from those pairs. Pass at 90 %. Report the covered fraction of drawn spans beside the
> score.

This is not a weaker statement than t02's — it is the same statement, asked only where the
correspondence is a fact rather than a guess, and it is the only candidate of the four that keeps
identity (and therefore the only one that catches a column moved to another line).

It costs: 19 abstentions against the shipped 16, and 3 documents judged on < 3 pairs now abstain
(`410_form_xobject_reused`, `script-kannada-05`, `script-malayalam-06`, all of which the shipped
check judges on 7, 4 and 3 pairs). It buys: no arbitrary pair anywhere, a population that does not
depend on the .txt's column agreement, and — measured — the same verdicts on the real corpus as the
shipped check (0 failures either way) with the same catch rates on four destroyed corpora.

Reference implementation: `t02_position_unique.py` (drop-in, same tuple shape plus coverage).

---

## 4. Per-document comparison against the old split-format scores

`t02-position-per-document.csv`, 244 rows, one per document:

| column | meaning |
|---|---|
| `t02_old_format` | shipped t02 on the **split** .txt, with the pre-`b8447c4a` `verify_txt.py` (the historical score) |
| `t02_row_format`, `_pairs`, `_verdict` | shipped t02 on the row .txt, HEAD verifier |
| `d2_row_format`, `_pairs`, `_coverage_pct`, `_verdict` | recommended check, row .txt |
| `d2_old_format` | recommended check, split .txt (format independence) |
| `b_line_row_format`, `a_order_row_format` | candidates B and A, for reference |
| `d2_flat`, `d2_rand`, `d2_perm`, `d2_shift`, `t02_flat`, `t02_perm` | the same document's score under each destroyed control |

Corpus totals:

| | pass | fail | abstain |
|---|---|---|---|
| shipped t02, split format | 223 | 4 | 17 |
| shipped t02, row format | 228 | 0 | 16 |
| recommended, row format | 225 | 0 | 19 |
| recommended, split format | 225 | 0 | 19 |

The recommended check gives the same verdict as the shipped one on the row format for all 244
documents except the 3 that move to abstain; it does not move any document to fail, and it is
format-independent (identical counts on both writers).
