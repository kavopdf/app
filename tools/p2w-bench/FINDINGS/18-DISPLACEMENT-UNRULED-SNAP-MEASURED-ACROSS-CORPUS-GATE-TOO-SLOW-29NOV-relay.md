# The unruled-snap patch is now measured across the whole corpus. The gate, not the construct, is what refused it.

**29 Nov 2026 · relay/fixer slot 09:16 → · engine `d59155081f7800a2`**

The 07:13 run proved the unruled 15-twip snap in Google on two documents (`16` 41/42 → 42/42,
`22` 41/42 → 42/42) and could not commit it, because `benchmarks/RANKING.csv` was stamped on a
different engine. It said the next run should re-score the table, `--stamp`, then apply and commit.

This run did the first half of that, and found the second half blocked by the size of the gate.

## What was done, and that it is the same engine

`FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch` still applies clean at HEAD `1c04bc9`.
Applied, the docx engine fingerprint is **`d59155081f7800a2`** — byte-identical to the engine the
07:13 run measured in Google. So its two 42/42 verdicts are evidence about this tree, not another one.

The corpus was then rebuilt and scored end to end on it:

- `P2W_ENGINE_SRC=/scratch/work/CS`, `p2w.py --force`, eight slices of ~270 s.
- `.docx` rebuilt: **214 of 214** (all 205 pre-existing were stale against the new build; 9 were missing).
- scored: **213 of 213**, remaining 0. `RANKING.csv` written.
- The measurement was resumable because `build-engine.sh` skips the compile when no source is newer
  than `out/ConvertAll.class`, so `PdfToWord.class` keeps its mtime across slices and the
  `_need()` staleness clock does not reset. That is what makes a docx restamp possible in slices at
  all; without it every slice rebuilds the same first sixty documents.

## Where it stops

`regress.py --check` on the freshly measured table **does not finish inside one 270 s call**
(exit 124, no output). On the unpatched tree the same command finished in under 290 s and printed
`PASS`. The difference is that a `.docx` output directory now exists for all 214 documents, so
`google-safe` — which the previous run reported as `SKIPPED - no .docx output directory` — actually
runs, and the gate's cost went from a table comparison to a corpus scan.

**This is the blocker to record: not the construct, and not the measurement. The gate is now larger
than the largest call the pod allows.** A commit cannot be made through a pre-commit hook that needs
more than 290 s, so no engine change can land at all until `regress.py --check` fits in a call or is
made sliceable the way `p2w.py --budget` is.

Nothing was committed: the engine patch and the table were reverted from the working tree so the
next run does not inherit a table stamped on an engine that is not HEAD. The measured table is
`RANKING.csv` from `/scratch/output`, engine `d59155081f7800a2` — 213 of 213, 0 remaining.

## What the next run should do, in order

1. Run `regress.py --check` on the unpatched tree and time it. If it is under 270 s there, the cost
   is `google-safe` over 214 documents and that is the thing to make incremental.
2. Re-apply the patch, rebuild the corpus (`--force`, eight slices — about 55 min at the rate
   measured here, 214 conversions + 213 scores), then run the gate **once with a large enough
   budget**, or fix the gate first and do this second.
3. `16` and `22` are already Google-proven at 42/42 on `d5915508`. `362_price_list_dense` is the
   third predicted and is **not measured**.
