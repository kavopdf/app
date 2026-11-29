# The gate's cost is a SCORE, not a conversion — and P-A passes both content legs

**29 Nov 2026 · relay fixer slot 08:21 IST · engine tree `4fa5e1e4e9352264` with P-A applied · reverted, not committed**

The last two runs recorded the same blocker in the same words: "an engine change costs a full-corpus
re-score before `regress.py --check` will let it commit, and that did not fit the slot." This run
measured what that cost actually is, and it is not one number. It is three legs, and only one of them
is expensive.

## What was done, in order, with the time each step took

| step | command | measured |
|:--|:--|:--|
| patch applied | `git apply FINDINGS/29NOV-PA-FIT-RESERVE.patch` | clean, 9+/5- in `DocxWriter.java` |
| engine built | `bash tools/p2w-bench/build-engine.sh` | **43 s** (warm pod: JDK, libs, stubs already present) |
| corpus converted | `corpus-slice.py --budget 240 -j 4` × 3 | **214 documents, 0 failed** — 53 in 204 s, 55 in ~250 s, 6 in 38 s. Stamp written for `4fa5e1e4e9352264`. |
| gate run | `regress.py --check` | refused — but read *why* below |

**The conversion of the whole corpus on a patched engine takes about nine minutes, not thirty-eight.**
The 38-minute figure in `FIXER-BRIEF.md` predates `corpus-slice.py`; `-j 4` plus a 240 s slice budget
does 53 documents a call. Three calls, and a cold pod's first two calls are the only ones that matter.

## What the gate actually said

```
engine fingerprint : edb35bf8af1686ef
scope of the change: docx, txt   (scope.py: both)
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 4fa5e1e4e9352264
           An unmeasured change is not a pass. Re-measure, then --stamp.
docx: no document got worse, and no new one joined the debt
docx: 84 document(s) are still worse than the 15 Nov baseline at HEAD - frozen, not forgiven
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
REFUSED.
```

Three legs, and they did not all fail:

1. **content, docx** — `no document got worse, and no new one joined the debt`, on the corpus the
   patched engine just produced. **Passed.**
2. **content, google-safe** — `no construct Google ignores has spread`. **Passed.** (This leg is
   `SKIPPED - no .docx output directory` whenever the corpus is absent, which is how a construct
   Google ignores has been shipping; it ran here because the corpus was built first.)
3. **stamp** — refused, because `benchmarks/RANKING.csv` is still the table scored on
   `f4ce54f257d15f1c`. `measure_gate.py` agrees: `213/213 scored` but on the old fingerprint.

**So P-A is content-clean on two of three legs and unproven on the third.** That is a materially
better position than "unmeasured", and it is the first time this has been separated.

## The step that is actually missing, and what it is called

`corpus-slice.py` **converts**; it does not **score**. `benchmarks/RANKING.csv` is the score table,
and no script in `tools/p2w-bench/` writes it — `grep -rln "RANKING.csv" tools --include=*.py` returns
thirteen readers and `txt_rank.py` as the only writer, and that writes `txt/RANKING-TXT.csv`. The
docx score table has no producer in this repo.

That is the finding worth carrying forward: **the next run should not spend its slot converting.** It
should find what writes `benchmarks/RANKING.csv` (or establish that nothing does, in which case the
docx stamp can never be earned by any engine change, and that is a gate defect, not a fixer failure)
before it applies a single patch.

## The two other things this run measured

- **`18_displacement` real yield is 4 documents, not 49.5.** The leverage number is a weight,
  `Σ 1/|failed|`, not a count. Of the 23 documents whose only failing Google check is
  `18_displacement`: **17 are renderer-side** — their emitted `w:trHeight` already equals the page's
  own pitch to the twip, LibreOffice reproduces them to ≤ 1.2 pt, and Google still reads −7.7 to
  +8.0 pt on the same bytes. **6 carry `ROW_RUNG_UNDER_TW`** and accumulate exactly −0.50 pt per row
  (`table-with-no-header-row` −13.00 over 26 rows, `eway-bill` −9.00 over 18, `306` −5.50 over 11,
  `two-tables-stacked-with-no-gap` −6.50 over 8). Removing the rung flips 4 of them clean **in
  LibreOffice**, and the blast radius is 61 documents corpus-wide with 15 currently passing, so it is
  not a cheap change. One Google datapoint is hostile to it (`306`'s Google median is −0.4 where the
  staircase predicts ≈ −5.5), i.e. Google may not lay these rows at their declaration at all.
- **`GOOGLEDRIVE_UPLOAD_FILE` / `…CREATE_FILE` with a sandbox path returns `403 The file key does
  not belong to this project or session`** when called without the platform `upload` step first. The
  documented loop is `upload` → `GOOGLEDRIVE_CREATE_FILE` (`google-apps.document`) → `EXPORT` →
  `verify_google.py`, and the first step is a platform tool, not a Drive tool. Skipping it is what
  makes the route look dead.

## Left behind

- `app/` is reverted (`git checkout -- app/`). No engine change landed.
- One probe Google Doc an agent created, `ZZ-probe-route-test`
  (`1kB7Dq0JnWNkWryL5-uZyf_SKki-2GdA8-zJGN91mo-g`), in the verify folder — **trashed by this run.**
- `29NOV-PA-FIT-RESERVE.patch` unchanged and still the patch to land once the score leg exists.
