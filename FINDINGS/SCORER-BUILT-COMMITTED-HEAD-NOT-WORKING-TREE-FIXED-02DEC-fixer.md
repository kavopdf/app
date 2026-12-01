# The scorer built committed HEAD while the converter built the working tree — fixed in score-slice.py

**02 Dec 2026 · fixer slot 04:00– IST · HEAD `521f52a1` · engine at HEAD `e0388ef4306576d8`**

## The defect, in one sentence

`corpus-convert.py` runs the engine in `tools/engine-verify/out`, which `build-engine.sh` writes
from the **working tree**. `score-slice.py` drove `p2w.py`, whose `ENGINE_SRC` is
`os.environ.get("P2W_ENGINE_SRC") or REPO` — a clone at `/scratch/work/p2w/repo` that it fetches
and `git checkout -f FETCH_HEAD`s, i.e. **committed HEAD with no patch in it**. So an uncommitted
engine change was converted by one engine and scored by another.

## What that looks like when you hit it

With the two `18_displacement` patches applied and the corpus converted on engine
`3ee9ea38920b2eca`, four consecutive `score-slice.py` calls logged:

    [23:20:09] engine -- building from /scratch/work/p2w/repo
    [23:20:12] engine: ok head=Completed engine=Completed
    [23:20:12] corpus : could not be prepared (2) - the pass below converts from scratch
    ... 13 chunks, each "measured 58 of 213", budget exhausted, 0 new documents

and `p2w.py`'s own `docx()` pass then re-converts the corpus **from committed HEAD**, so the patch
in `out/` is overwritten as well as unscored. Measured directly at that moment:

    /scratch/work/p2w/repo   git HEAD 521f52a1   grep "rowParts <= 1 && rowTwHere"  -> 0 hits
    /scratch/work/CS         working tree        grep "rowParts <= 1 && rowTwHere"  -> 1 hit

## The fix

One line in `tools/p2w-bench/score-slice.py` (`one_slice`):

    _env.setdefault("P2W_ENGINE_SRC", ROOT)

`setdefault`, not assignment: `p2w.py` already has a local-tree path for this variable and a run may
point it elsewhere on purpose; an explicit value from the caller still wins.

## The proof it works, and what it does not yet prove

    python3 tools/p2w-bench/score-slice.py --budget 90
      [23:22:37] engine -- building from /scratch/work/CS
      [23:22:37] engine -- local tree, not syncing to origin

Before the change the same command built from `/scratch/work/p2w/repo`. After it, from the tree.

**It does not make a score finish on its own.** The next slice still measured 0 new documents,
because `p2w.py` rebuilds the engine inside its own pass, which makes
`tools/engine-verify/out/.../PdfToWord.class` newer than every `.docx` — so `docx()` treats all 213
as stale and spends the budget re-converting. **The order a run must use with this fix is:**

    build-engine.sh                      # engine first
    corpus-convert.py --ensure -j 8      # then the .docx, so every one is newer than the class
    corpus-changed.py --record           # then the manifest
    score-slice.py                       # now nothing is stale and the slice measures

That ordering is the remaining work, and it is cheap: 36 s + 63 s + a hash pass.

## Why this is the run's landing

It changes no document and no construct, so `regress.py --check` passes on it unchanged, and it is
the mechanical reason a slot could not score an uncommitted engine change at all. 218 attempts have
produced 0 kept changes; this is the step where they died.

## What would overturn this

A `score-slice.py` call that prints `engine -- building from /scratch/work/p2w/repo` after this
change, or a run that converts on the working tree, scores on it, and gets a different document
count from `corpus-convert.py --status`'s engine fingerprint.
