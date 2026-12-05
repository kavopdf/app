# t02 — unique pairing, with a measured abstain floor

**Question.** The shipped `t02_position` pairs a drawn cell's text with a `.txt` line's text
through `by_text[key].pop(0)` — a FIFO, not an identity. A reference implementation that pairs
only texts occurring **exactly once on the page on both sides** fixes that, and measures
225 pass / 0 fail / 19 abstain over the corpus. But an identity pairing buys soundness with
population: on some documents it judges a corner of the page. The owner's rule is that a check
that always passes is worse than no check, so **a document whose coverage is too low must
abstain, not pass.**

**Answer.** A coverage floor of **22 % of the document's drawn cells** — the corpus's own tenth
percentile of coverage, not a preference — was implemented in the reference implementation and
integrated into `verify_txt.py` as the replacement for the shipped `t02` pairing.

| | pass | fail | abstain |
|---|---|---|---|
| shipped `t02` (as found) | 229 | 0 | 15 |
| unique pairing, **no** floor | 228 | 0 | 16 |
| unique pairing, **22 % floor** (ships) | **219** | **0** | **25** |

Whole-document verdicts are unchanged: 227 pass / 17 fail before and after, and **not one
document's failed-check list moved**. The floor only ever withholds a PASS; a document whose
pairs disagree still FAILS, and a flattened `.txt` still FAILS (233 of 244 fail, 0 pass).

---

## 1. How it was measured

A fresh pod had no corpus, no JDK and no engine, so all three were rebuilt from the repo at
HEAD rather than trusted:

* `bash tools/p2w-bench/corpus-fetch.sh` → **244 PDFs**, 244 scored in `RANKING.csv`, 0 missing.
* `bash tools/p2w-bench/jdk-fetch.sh` → JDK 17 (Adoptium).
* `bash tools/p2w-bench/build-engine.sh` → engine built in 36 s.
* `python3 tools/p2w-bench/corpus-convert.py --ensure -j 8` → **244 `.txt` + `.docx`** in 4.0 min,
  cached for engine `80af8cbfd6c3df35`.

Every number below is that corpus, that engine, those `.txt` files, one process, one run. The
coverage statistic is defined identically in both readers:

```
coverage % = 100 * (identity-grade pairs formed) / (drawn cells the page carries)
```

Two readers were measured, because they differ and the difference matters (§5):

* **reference reader** — `FINDINGS/TXT-T02-UNIQUE-PAIRING.py`, which counts drawn **spans**;
* **integrated reader** — `verify_txt.py`, which counts drawn **cells** (`_src_pages` lines,
  printing annotations excluded). This is the object the shipped check already pairs against and
  the object the row format writes one `.txt` piece for.

## 2. The coverage distribution — all 244 documents

**Reference reader (spans), as specified:**

| p5 | **p10** | p25 | **median** | p75 | **p90** | p95 |
|---|---|---|---|---|---|---|
| 3.4 % | **22.2 %** | 52.1 % | **74.3 %** | 89.2 % | **95.7 %** | 100 % |

min 0.0 %, mean 66.4 %, max 100 %. 225 pass / 0 fail / 19 abstain. This reproduces the
reference implementation's own recorded measurement exactly (225 / 0 / 19).

**Integrated reader (cells), what actually ships:**

| p5 | p10 | p25 | median | p75 | p90 | p95 |
|---|---|---|---|---|---|---|
| 12.1 % | 28.3 % | 57.2 % | 75.9 % | 90.7 % | 95.8 % | 100 % |

228 pass / 0 fail / 16 abstain.

Histogram, documents per 10-point coverage band:

```
coverage   0-10 10-20 20-30 30-40 40-50 50-60 60-70 70-80 80-90 90-100
reference    18     6    13     9    11    20    27    43    39     58
integrated   10     8    10     7    10    21    28    47    39     64
```

Both distributions are strongly left-skewed with a long thin tail: half the corpus is above
75 %, but a tenth of it is below ~22 %, and that tenth is where the false passes lived.

## 3. Choosing the threshold — from the distribution, not from taste

The floor is the **corpus's tenth percentile**: **22.2 % → 22 %**.

Why the tenth percentile, stated as a rule rather than a feeling: a check that reports PASS is
claiming something about *the document*. Below the bottom decile of the corpus's own coverage it
is no longer describing the document, it is describing a corner of it — and the corpus says
where that corner begins. Rounding **down** (22, not 23) is deliberate: a document sitting
exactly on the decile is not excluded by rounding.

The two documents the brief names, as the reference reader measures them — the numbers the
brief quotes — both fall below it:

| document (reference reader) | pairs | coverage | before | after |
|---|---|---|---|---|
| `eq-display-02` | 3 | **1.5 %** | PASS | **abstain** |
| `360_restaurant_menu` | 8 | **11.6 %** | PASS | **abstain** |

One of the two is fixed by the pairing rather than by the floor, and it is worth saying which:
under the **integrated** (cell) reader `eq-display-02` forms 13 pairs over **40.6 %** of the page
and passes on its merits — the 1.5 % was an artefact of reading spans, where a cell set in
several faces splits into several non-unique spans. `360_restaurant_menu` is 8 pairs / 11.6 % in
both readers, and the floor is the only thing that stops it passing.

Sensitivity — every count, so the owner can move the floor with numbers in hand
(integrated reader, 244 documents, fails are 0 at every threshold):

| floor | 10 % | 15 % | **22 %** | 25 % | 28 % | 30 % | 35 % | 40 % |
|---|---|---|---|---|---|---|---|---|
| pass | 226 | 221 | **219** | 216 | 213 | 209 | 207 | 202 |
| abstain | 18 | 23 | **25** | 28 | 31 | 35 | 37 | 42 |

Reference reader, same exercise: 218 / 214 / **212** / 206 / 204 / 200 passing at 10 / 15 / 22 /
25 / 28 / 30 %.

**Why 22 % and not the shipped reader's own decile (28 %).** The instruction was to derive the
number from the reference measurement, and the constant has to be one number in both files or
they disagree about the same corpus. 22 % is below the integrated reader's decile (28.3 %)
because that reader forms more pairs per page, so the same absolute floor is the *conservative*
side there: it withholds 9 passes, not 15. If the owner prefers the shipped decile, 28 % gives
213 / 0 / 31 and nothing else in this report changes shape.

**Which 9 documents the floor withholds, and were they judged before?** All nine were judged by
the shipped check (i.e. every one of them was a live false pass), and all nine passed it:

| document | coverage | pairs | shipped `t02` |
|---|---|---|---|
| `375_attendance_register` | 6.8 % | 31 | judged, pass |
| `404_sudoku_grid` | 9.1 % | 3 | judged, pass |
| `script-malayalam-06` | 11.4 % | 4 | judged, pass |
| `360_restaurant_menu` | 11.6 % | 8 | judged, pass |
| `34_monospace_document` | 11.9 % | 5 | judged, pass |
| `script-kannada-05` | 13.0 % | 3 | judged, pass |
| `64_newspaper_uneven_columns_ad_boxes` | 14.3 % | 11 | judged, pass |
| `eq-matrix-05` | 18.4 % | 16 | judged, pass |
| `very-long-single-column-table` | 19.5 % | 100 | judged, pass |

Note `very-long-single-column-table`: 100 pairs, and still only 19.5 % of the page — the
pair count alone would not have caught it, which is why the gate is on coverage and not on pairs.

## 4. What was implemented

**`FINDINGS/TXT-T02-UNIQUE-PAIRING.py`** (the reference implementation) now carries
`COVERAGE_MIN = 22.0` and the gate, with the derivation and the sensitivity written into its
docstring. Its verdict logic is now, in order:

1. no pairs at all → **abstain** (nothing is unique on the page);
2. pairs but not one at a positive column → **FAIL** (every line flat against the margin);
3. ruler collapsed outside 2–20 pt → **abstain**;
4. fewer than 3 pairs → **abstain**;
5. **share < 90 % → FAIL, whatever the coverage**;
6. share ≥ 90 % but coverage < 22 % → **abstain**;
7. otherwise → **PASS**.

**`tools/p2w-bench/verify_txt.py`** — the shipped pairing is replaced, not supplemented:

* new `_txt_pieces_by_page()` — the `.txt` read as pieces, page by page (a row splits at its
  cells; page breaks are TxtWriter's `\f` line);
* new `_unique_pairs()` — a text is evidence only if it occurs **exactly once** among the page's
  drawn cells *and* exactly once among the page's `.txt` pieces. One-character keys are dropped
  (no identity, same reason `_ruler` drops them);
* new `_t02_position()` — the whole check, returning the tuple and stashing its detail;
* `compare()` calls it. **The tuple shape is unchanged: `(pairs, share, passed, applicable)`** —
  abstention is still `(pairs, share, True, False)`, so `main()`, `txt_rank.py`, `restamp_txt.py`
  and the ratchet read exactly what they read before;
* **coverage is reported alongside**, in three places: `_LAST_T02` (module level, like
  `_LAST_TRUTH`), a `"t02"` object in the `--json` output (coverage, pairs, share, fitted ruler,
  verdict, reason, and the floor itself), and a printed line per document whenever t02 abstains:
  `t02_position ABSTAINED (coverage 11.6 %, 8 pairs): measured 11.6 % of the page's drawn cells, below the 22 % floor …`;
* `_ruler()` is left exactly as it was and still feeds `t08_line_order` and `t13_amount_columns`,
  so replacing t02's pairing moves t02 and nothing else. t02 fits **its own** ruler on the
  identity-grade pairs, which is the ruler its share is a share of.

**Drawn object: cells, not spans.** `verify_txt.py` already paired against cells for a documented
reason (b8447c4a writes one `.txt` line per row; a cell set in two faces is two spans and one
cell). Pairing *spans* under the unique rule drops such a cell twice over — neither span is unique
— so the span reader abstains on documents it could judge. Measured, same corpus, same `.txt`:
spans → 225 / 0 / 19, cells → **228 / 0 / 16**; the three documents that differ
(`eq-inline-01`, `script-kannada-05`, `script-malayalam-06`) are all abstentions in the span
reader for a reason that is not position. `eq-inline-01` alone goes from 1 pair / 0.4 % coverage
to 9 pairs / 39.1 %.

## 5. Proofs

**(a) A deliberately flattened `.txt` still FAILS.** Every line of every `.txt` had its
indentation stripped and was re-judged against the same source model:

```
flat (indent gone)   233 fail / 11 abstain / 0 pass
rand indents         224 fail / 20 abstain / 0 pass
every indent +7      212 fail / 20 abstain / 12 pass
```

**No flattened document passes.** Crucially, the floor does not become an escape hatch: the flat
arm is tested *before* the coverage gate, and flattening does not change which texts are unique,
so a document keeps the coverage it had. All nine coverage-floor abstentions fail when flattened:

```
375_attendance_register   fail  360_restaurant_menu  fail   eq-matrix-05         fail
404_sudoku_grid           fail  34_monospace_doc     fail   very-long-single-col fail
script-malayalam-06       fail  script-kannada-05    fail   64_newspaper_...     fail
```

(two of them — `404_sudoku_grid`, `script-kannada-05` — fail on the "not one pair at a positive
column" arm with share 100, i.e. the fault is caught by the arm built for it.)

The 11 flat abstentions are all documents with nothing to judge: the 8 that carry no
unique text at all (the four `hand-note-*` and four `scan-*` fixtures — 0 pairs), the two
`Account_Opening_Form` files (ruler collapses at mid 1.25/1.26 once flattened) and
`78_mixed_english_devanagari_line` (ruler at 35.8) — the pre-existing ruler-collapse arm, not the
new floor. They abstained before this change too.

Honest limit: **12 documents still pass a uniform "+7 columns everywhere" shift** (share 93–100 %
at coverage 29–100 %). A self-calibrating ruler absorbs part of a uniform shift, and the 8 %
proportional tolerance covers the rest on documents whose columns are all large. This is
pre-existing behaviour, not introduced here — the reference implementation recorded 207 of 236
failing the same mutation before the floor existed — and no floor fixes it, because those
documents are measured on 29–100 % of the page.

**(b) Nothing that passes today flips to fail.** The whole verifier was run over all 244
documents before (HEAD) and after (the integration), same corpus, same `.txt`:

* document-level verdicts: **227 pass / 17 fail both runs**;
* documents whose **failed-check list changed: 0**;
* **pass → fail flips: 0**.

The only movement is `t02` pass → abstain, and the counts on each side sum to 244.

**(c) The abstain list is reported, not hidden.** Three surfaces:

* per document, `verify_txt.py` prints the abstention and its reason (above), and writes the same
  into `--json` under `"t02"`;
* corpus level, **`t02-abstain-list.csv`** — all 25 abstentions with coverage, pairs, share,
  fitted ruler, whether the shipped check judged the document, and the reason;
* the floor's own derivation is in the source next to `COVERAGE_MIN` in both files.

The 25 abstentions, by cause:

| cause | count |
|---|---|
| below the 22 % coverage floor (would have passed) | 9 |
| no text is unique on its page on both sides (4 `hand-note-*` + 4 `scan-*` fixtures) | 8 |
| fewer than 3 pairs | 6 |
| the fitted ruler collapsed outside 2–20 pt | 2 |

One document that the shipped check judged is now abstained for a reason other than coverage:
`410_form_xobject_reused` — shipped formed 7 pairs, the identity rule can form 1 (and its coverage
is 14.3 %, so the floor would have caught it anyway).

## 6. Final counts

**Unique pairing with the 22 % floor, 244 documents:**

```
pass 219   fail 0   abstain 25
```

Coverage distribution: **p10 28.3 %, median 75.9 %, p90 95.8 %** (integrated reader);
**p10 22.2 %, median 74.3 %, p90 95.7 %** (reference reader, the distribution the floor was
derived from).

Falsifiability on destroyed `.txt`: flat 0 pass / 233 fail, randomised indents 0 pass / 224 fail.

Regression suite `test_txt_checks.py`: **7 of 8 cases behave as claimed, identical before and
after** — the one failure ("rows glued onto one line fires only t04") is pre-existing at HEAD and
unrelated to this change; verified by running the same suite against the unmodified file.

## 7. Files

| file | what it is |
|---|---|
| `verify_txt.py` | the integrated verifier (drop-in replacement for `tools/p2w-bench/verify_txt.py`) |
| `TXT-T02-UNIQUE-PAIRING.py` | the reference implementation with the floor (`FINDINGS/`) |
| `t02-coverage-floor.patch` | the same two changes as a `git diff` against HEAD |
| `t02-abstain-list.csv` | all 25 abstentions, with cause and prior behaviour |

## 8. Not done / out of scope

* `t08_line_order` still pairs through `_ruler()`'s `pop(0)` and therefore still inherits the FIFO
  ambiguity on repeated texts. It was deliberately left untouched so that this change moves t02
  and nothing else; the same unique-pairing rule would apply to it and should be measured
  separately.
* The corpus was rebuilt on a fresh pod, so the `.txt` files are this engine's output
  (`80af8cbfd6c3df35`); the shipped check's own 229/0/15 on that same corpus is the before-state
  used throughout, not a number carried over from a store.
* The floor is a floor on *coverage*, not on *pairs*. `404_sudoku_grid` (3 pairs) and
  `very-long-single-column-table` (100 pairs) are both caught, which is the argument for the
  coverage form — but a minimum-pair gate at ~29 pairs (the count at which a 100 % share is
  still 90 % at 95 % confidence) would additionally withhold passes the coverage floor lets
  through. It is not implemented, because the policy asked for is about coverage.
