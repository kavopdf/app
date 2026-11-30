# The published RANKING.csv is not a HEAD baseline: 67 of 213 documents disagree with HEAD

Measured 30 Nov, slot 15:54 IST, on this pod.

## What was done

`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` was applied to the clone, the engine built from it
(`P2W_ENGINE_SRC=/scratch/work/CS` - this answers the open question from the 14:17 run: the patch
belongs in the clone p2w.py is pointed at, not in `/scratch/work/p2w/repo`, which does not exist),
the corpus fetched from the cached release zips (214/214, 20 s), and the **whole corpus converted and
measured: 213/213**, engine docx fingerprint `cb087222b584f145`.

## The result that matters

Comparing those 213 measurements to `benchmarks/RANKING.csv`:

    changed 67   better 58   worse 9

The patch touches only unruled tables with `keepRows >= 8`. It cannot move 67 documents. The proof
that the difference is drift and not the patch:

| document | table rows in the .docx | patch can fire? | published share@5 | measured at HEAD+patch |
|:--|--:|:--|--:|--:|
| `36_embedded_subset_font` | **7** | **no** (`keepRows >= 8`) | 4.91 | **0.00** |

A document the patch is provably inert on moved 4.91 -> 0.00. So `benchmarks/RANKING.csv` does not
describe the tree it is compared against: it is **67 documents out of date**, and every
better/worse verdict computed against it - including `verify-change.py`, whose "before" column is
`pub[row["document"]]` read straight from that file - is partly measuring drift.

**This includes the 14:17 run's "better 8, worse 0" on this patch.** That verdict is not wrong about
the nine documents it looked at, but it is not a measurement of the patch either. A patch measurement
needs a HEAD .docx set produced on the same pod, which is one more full conversion and 213
measurements (~25 min on this pod, measured above).

## The second defect: a p2w.py loop can never publish a table

    rank.py: engine docx cb087222b584f145, expecting 212 document(s), 1 exempt
    REFUSED: no corpus stamp - the .docx on disk do not say which engine built them
             expected /scratch/work/p2w/.stamp (corpus-convert.py:55,183)

`p2w.py` writes `dist2/*.json` but never `/scratch/work/p2w/.stamp`; only `corpus-convert.py` writes
it. The FIXER-BRIEF's documented loop is `p2w.py --force`. **So a run that follows the brief exactly
can measure all 213 and still be refused by `rank.py` at the last step**, and the published table can
only ever be refreshed by the other tool. That is a mechanical reason the table goes stale, and it is
why 213 complete measurements produced no publishable table this slot.

## What the next run does

1. `bash tools/p2w-bench/corpus-convert.py --ensure` (writes the stamp), not `p2w.py`, for the
   publishable half.
2. A HEAD baseline on the same pod before any patch verdict: revert, `corpus-convert.py --ensure`,
   `score-slice.py` to a stamp.
3. Only then apply the patch and compare like with like.

Nothing was deleted. The engine tree is back at HEAD with `app/` clean.
