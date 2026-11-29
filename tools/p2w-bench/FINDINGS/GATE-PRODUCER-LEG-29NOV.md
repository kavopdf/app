# The gate's starved leg: the engine stamp, and where rank.py must be called

**Answer.** The starved leg is the **engine-stamp leg** (`tools/p2w-bench/regress.py:543-586`). Its evidence is
`benchmarks/RANKING.csv` + `benchmarks/STATE.json`, and the producer of those two files is
`tools/p2w-bench/rank.py`. The producer **exists at HEAD and works** (verified below). What is starved is the
**wiring**: `regress.py --check` never calls `rank.py`, and its only builder call, `corpus-slice.py`
(`regress.py:696`), converts the corpus but never scores or publishes it. So after any engine change the gate
converts 213 documents and then refuses at `regress.py:583-586` with "ENGINE CHANGED (docx): table measured on
<old>, the tree is <new>" — reproduced in this run.

## 1. The legs, and what each reads

| # | leg | reads | line |
|:--|:--|:--|:--|
| 1 | docx content | `benchmarks/RANKING.csv` (`:42`) vs `RANKING-BASELINE.csv` (`:43`) vs `git show HEAD:benchmarks/RANKING.csv` | `regress.py:601` → `docx_regressions()` `:278` |
| 2 | txt content | `tools/p2w-bench/txt/RANKING-TXT.csv` (`:44`) vs its baseline (`:45`) | `regress.py:644` → `txt_regressions()` `:394` |
| 3 | **engine stamp** | `tools/p2w-bench/txt/ENGINE-STAMP.json` (`:46`) vs a live hash of the engine sources (`:108-121`) | `regress.py:543-586` |
| 4 | google-safe | runs `corpus-slice.py` (`:696`) then `google_safe.py --corpus --check` (`:724`) | `regress.py:674-735` |

Leg 3 is the blocker (`tools/p2w-bench/BLOCKERS.md:32`, 2026-11-29 09:07): "benchmarks/RANKING.csv is the docx
score table and no script in tools/p2w-bench writes it". The stamp leg is checked for *every* format whenever
`scope.py` reports an engine change, and again whenever scope is empty (`regress.py:572-586`).

## 2. Why it starves (measured, this run)

* Fresh clone, no change: `--check` PASSes (`docx: not re-measured … (f4ce54f257d15f1c)`), because the committed
  table happens to carry the current engine. The defect is invisible until the engine moves.
* In a copy with one comment appended to `DocxWriter.java`: `scope.py` → "docx, txt", then
  `ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 5f550f9ea9ad2bf3` → REFUSED.
  `corpus-slice.py` had already run and had nothing to hand the stamp.
* `rank.py`'s own input does not exist on a fresh clone: results live in `/scratch/work/p2w/dist2`
  (`benchmarks/p2w.py:66,89`), outside the repo, so R1 refuses until `p2w.py --budget` has run
  (`rank.py:137-141`). That is why "the corpus was converted" is not enough: conversion ≠ measurement.

## 3. The producer, and that it works

`rank.py` is a publisher, not a measurer: score from `p2w.rank(out_dir=tmp)` (`rank.py:262`), publish via
`gate.publish_ranking()` (`rank.py:301`, `benchmarks/gate.py:216`), state via `gate._write_state()`
(`rank.py:304`). Ten named refusals (`rank.py:33-43`), notably R2 stale corpus (`:151`), R3 score older than its
`.docx` (`:175`), R6 coverage (`:189`), R9 no baseline (`:288`).

Verified here: `rank.py --dry-run` → 213 rows, 213 scored, **1.6 s**; real run in a tree copy → published
`benchmarks/RANKING.csv` + `STATE.json`, `engine 50e48e1+7bb7a4f045`, and
"regress.py accepts this STATE.json as evidence … --stamp can be earned", **3.5 s**. After `--stamp --only docx`,
leg 3 flipped to PASS on the modified tree. `test_rank.py` → `RESULT: 0 failure(s)`.
The txt table has its own producer (`txt_rank.py`, `restamp_txt.py --apply`, `txt_rank.py:31,49`) — also not called
by the gate; a `DocxWriter.java` edit moves the txt fingerprint too (`regress.py:105`), so both stamps must be earned.

## 4. Exact sequence after a corpus conversion (verified in a copy)

    python3 tools/p2w-bench/corpus-slice.py --budget 240 -j 4   # repeat until DONE; writes /scratch/work/p2w/.stamp
    python3 benchmarks/p2w.py --budget 250                      # repeat until "remaining 0"; fills /scratch/work/p2w/dist2
    python3 tools/p2w-bench/rank.py                             # publishes RANKING.csv + STATE.json   (~1.6-3.5 s)
    python3 tools/p2w-bench/measure_gate.py                     # must say READY
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

Safety: **no Google** (the google-safe leg reads `.docx` bytes locally, `regress.py:724`). Network is needed only
for the baseline ratchet, one GET to `raw.githubusercontent.com` (`benchmarks/gate.py:68,123-134`); `--allow-no-baseline`
(`rank.py:242`) publishes without it. Needs JDK + soffice for conversion/scoring, **not** for `rank.py`. Long part:
conversion ~9 min for 214 documents in three slices (`rank.py:15-17`); scoring ≈7 s/document ≈25-45 min and does not
resume across calls. `rank.py` itself is seconds.

## 5. Where the call belongs

* **In the gate (structural):** `check()` builds the corpus at `regress.py:696-723`, but the stamp leg
  (`:543-586`) and the docx content leg (`:601`) run *before* it. So wiring `rank.py` requires hoisting the
  corpus-build block (`regress.py:674-723`) above `:543`, then invoking
  `python3 tools/p2w-bench/rank.py` as a subprocess **immediately after `regress.py:723` and before
  `google_safe.py` at `:724`**, so both legs read a table published seconds earlier. A call without the
  `p2w.py --budget` pass in front of it would refuse R1 — that 25-45 min scoring pass is the real reason the
  gate does not self-measure.
* **The caller (design intent, cheapest):** the author runs it between conversion and the gate, exactly as
  `rank.py:46-51` documents; the hook stays a ~1 s comparator because "re-measuring … is the author's job BEFORE
  asking to commit" (`tools/install-gate.sh:11-13`).
* Cost of the added call: **~1.6 s (dry run) / ~3.5 s (publish incl. ratchet GET)**.

**Caveat carried forward:** `rank.py` publishes whatever `dist2` holds; a stale-but-present measurement under a new
engine id is only caught by R3's mtime rule (`rank.py:175`) — the forgery path recorded in `LAST-MESSAGE.md`
(`corpus-changed.py --record` rotating its manifest) is a gate/record defect, not fixed here.
