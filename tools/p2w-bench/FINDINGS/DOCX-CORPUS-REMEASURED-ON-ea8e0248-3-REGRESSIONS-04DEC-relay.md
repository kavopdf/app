# The docx corpus, measured on the engine that is actually in the tree: 243/243, and it names three regressions

04 Dec 2026, relay slot 23:19-00:49 IST. Engine in tree: `ea8e0248e6d72c51` (docx), `48b1bda5babbf637`
(txt), head commit `5f025c38`.

## Why this run measured instead of patching

`bash tools/install-gate.sh` installed the pre-commit hook and the hook refused **every** commit:

    ENGINE CHANGED (docx): table measured on 070054f9fae91c57, the tree is ea8e0248e6d72c51
    ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is 48b1bda5babbf637

`measure_gate.py` said the same thing from the other side: `docx 243/244 scored, 1 exempt, 0 blocking`
and `NOT READY - RANKING.csv was measured on docx engine 070054f9fae91c57 and the tree is
ea8e0248e6d72c51`.

So the corpus had not been measured on the engine in the tree since commit `accfd263` (14:03), and the
two commits after it - `0f1abfc7` (TxtWriter) and `5f025c38` (PdfToWord widget appearance +
`attachSuperscripts`) - landed unmeasured. `PdfToWord.java` is in the DOCX fingerprint by design
(`DOCX_EXCLUDES` holds only `TxtWriter.java`), so the docx table was stale by a commit that can reach
a docx byte. No fixer run can land anything while this is true, which makes the measurement the work.

## What was measured

    python3 tools/p2w-bench/score-slice.py --budget ~200      # 7 slices
    python3 tools/p2w-bench/rank.py
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

* 244 documents, **243 scored, 1 exempt** (`416_many_tiny_pages`), 0 unmeasured.
* `rank.py`: `STATE.json engine 5f025c38, verdict 'OK: no regressions against baseline'` - nothing is
  worse than the 15 Nov `RANKING-BASELINE.csv`.
* The full table is preserved beside this file: **`RANKING-04DEC-ea8e0248.csv`** (244 rows, the
  measurement of this exact tree). `benchmarks/RANKING.csv` was deliberately **not** committed - see
  "Why the table is not in the repo" below.

## What the measurement found: three documents got worse than the last committed table

`regress.py --check` compares against the 15 Nov baseline **and** the last committed table
(`db0f2c12`, measured on `accfd263`). Against the last committed table:

| document | share@5 before (`accfd263`) | share@5 now (`ea8e0248`) | delta |
|---|---:|---:|---:|
| `eq-inline-01` | 3.36 | **6.16** | +2.80 |
| `eq-display-02` | 4.35 | **9.54** | +5.19 |
| `eq-fraction-03` | 31.73 | **31.83** | +0.10 |

All three are single-page `content-missing-partly-replaced` equation documents, and all three are worse
against the last commit while still no worse than the 15 Nov baseline - which is exactly the damage a
baseline-only ratchet cannot see.

## The cause is very likely `attachSuperscripts()`, and the commit says so itself

`5f025c38` added two things: reading a ticked widget's `/AP` state appearance, and `attachSuperscripts()`
- "raised <=3 glyph marker ko us line mein fold karta hai jise woh annotate karta hai". An equation's
exponent **is** a raised small glyph. Folded into the body line it stops being an exponent.

That commit's own message already reports the first instance of this cost:
`eq-mixed-06 t02_position kho deta hai (91->88) kyunki exponent geometrically footnote marker jaisa hai`.

**This is a hypothesis, not a measurement, and the next run can settle it in ~15 minutes** without a
corpus pass:

1. `git checkout 5f025c38 -- app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, then comment out
   the `attachSuperscripts(...)` call only (leave the widget-appearance fix in), build with
   `bash tools/build-engine.sh`.
2. Convert `eq-inline-01`, `eq-display-02`, `eq-fraction-03` with the variant and with the tree engine.
3. If the variant returns 3.36 / 4.35 / 31.73 the fold is the cause and the rule needs a guard - a
   raised glyph inside a line whose own glyphs are an equation (or simply: do not fold when the raised
   glyph is a digit and the line already ends in a variable) - measured on the three documents, then on
   the whole corpus.

## Second refusal, independent of the first: the engine spread a construct Google ignores

`google_safe.py --corpus --check`:

| construct | now (documents) | mark | now (instances) | mark |
|---|---:|---:|---:|---:|
| `w:spacing-letter` | **27** | 26 | **406** | 397 |
| `w:drawing` | 228 | 228 | **14034** | 13983 |
| `wp:anchor` | 228 | 228 | **14034** | 13983 |
| `w:before-any` | 244 | 244 | **22639** | 22595 |

One document gained `w:spacing-letter` and 9 instances of it; the corpus gained 51 anchored drawings and
44 `w:before` instances. Two commits are candidates (`0f1abfc7`, `5f025c38`) and neither was measured for
this. `--mark` was **not** run: re-basing the mark is how a spread becomes the new floor.

## Why the table is not in the repo

Committing `benchmarks/RANKING.csv` at these numbers would make 6.16 / 9.54 / 31.83 the "last committed"
floor that `regress.py` compares against, and the three regressions would stop being visible - the exact
laundering the two-floor rule exists to prevent. So the table stays as evidence under `FINDINGS/` and the
repo's table is left at `HEAD`. The next run re-measures after the engine is fixed, and that measurement
is the one that gets committed.

## Cost, measured, so the next run can plan

* 7 `score-slice.py` calls, **~26 minutes of wall clock** for 243 documents on a warm pod.
* Early slices measured **~50 documents per 200 s**; the last six documents are the whole tail and cost a
  slice each: `041122-Account_Opening_Form`, `324_loan_amortisation_schedule`, `412_page_labels_roman`,
  `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`.
  Rendering those six by hand into `p2w/PRE` (one soffice launch, 45-70 s each) and then scoring once
  finished the pass in one call - **that is the cheaper route for the tail**.
* Every slice lost **60-90 s** when a 12-document soffice batch produced nothing and `prerender` had no
  budget left to retry one at a time (`prerender: 0s of budget left - not launching the rest`). A slice
  that reserves `PER_DOC` for the retry rather than half the remaining budget would measure more.

## One thing that is not a finding, only a nuisance

`benchmarks/p2w.py` writes `RANKING.partial.csv` into `/scratch/output`, which is the directory whose
contents are delivered to the user at the end of the turn. A partial table is not a deliverable.
