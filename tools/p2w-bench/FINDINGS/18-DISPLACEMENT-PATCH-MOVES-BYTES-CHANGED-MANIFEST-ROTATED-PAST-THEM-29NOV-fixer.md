# The row-snap patch moves documents, and `corpus-changed.py --record` said it moved none

**29 Nov 2026 · fixer slot 12:57 → · measured on engine `94a1bbbf417eb7d0` (HEAD) and `d59155081f7800a2` (patch applied)**

## What this run set out to do

Land `FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch` - the unruled-row 15-twip snap, which the
07:13 run measured in Google as `16_right_aligned_amounts_txtpos` 41/42 → **42/42** and
`22_invoice_four_columns_txtpos` 41/42 → **42/42**, `n_out` 24→0 and 41→0. Two documents, in the renderer
the user opens.

The route this run inherited was: apply the patch, rebuild, convert the corpus, record what changed, score
only that, publish `RANKING.csv` with the new engine, `--stamp`, commit.

## Step 1 worked: the patch is real, and its bytes are measurable

Applied clean, `pod-prep.sh` rebuilt the engine, `corpus-slice.py` converted all 214 documents with **0
failures** and wrote the stamp for the patched engine `d59155081f7800a2`.

## Step 2 refused to look: the changed manifest had already rotated past the comparison

```
$ python3 tools/p2w-bench/corpus-changed.py --record
  214 .docx recorded: 0 changed since the last record, 0 never measured, 0 to measure
  the engine did not move a single document - nothing needs re-measuring
```

That is false, and it is checkable in one command. The same two documents, converted on the patched engine
and then on HEAD, differ in every byte:

| document | patched (`d59155081f7800a2`) | HEAD (`f4ce54f257d15f1c`) |
|---|---|---|
| `16_right_aligned_amounts_txtpos` | `5dedbd1ffb95bb73…` | `f58a910143ac0729…` |
| `22_invoice_four_columns_txtpos` | `7a0feaa72c3bc000…` | `7af65a59bf2e25f5…` |

**The mechanism.** `--record` diffs the new build against the manifest it last wrote, and rotates that
manifest forward. A previous run (07:13 today) had already built and recorded a *patched* corpus, so the
manifest in the tree describes patched bytes. This run rebuilt the same patched bytes, compared them with
themselves, and concluded the engine had moved nothing - while the published `RANKING.csv` is measured on
`f4ce54f2`, the *unpatched* engine.

**Why it matters beyond this patch.** `P2W_CHANGED_ONLY=1 p2w.py` refuses a *stale* manifest (newer corpus
stamp than manifest) but not a manifest that is newer than the table it is compared against. So the chain
"record → score nothing → rank.py publishes the old numbers under the new engine id → `--stamp`" completes
without a single document being measured. That is exactly the forgery `regress.py:429-439` exists to
prevent, reached through the tool built to make measurement cheap. `rank.py` (this run's other change)
refuses a partial table, but it cannot see that its inputs were never re-measured.

**What the tool should ask.** Not "did the bytes change since I last recorded" but "did the bytes change
since the table I am about to replace was measured" - the table's own engine id is the comparison point, and
it is already in `benchmarks/RANKING.csv`.

## So this run did not land the patch

Not because the construct is unproven - it is proven twice over - but because landing it needs a scoring
pass on the patched engine, and the honest path to that pass is broken in a way this run could not fix and
prove inside the slot. The engine is back at HEAD, the corpus is rebuilt on HEAD, and the gate passes with
all three legs, including `google-safe`, which was **skipped** ("no .docx output directory") for every run
that tried to commit before this one.

## The next run, in order

1. Fix `corpus-changed.py --record` to diff against `RANKING.csv`'s engine id, not its own last write. It is
   a few lines and it makes every later attempt affordable.
2. Apply the patch, rebuild, convert (4 slices, ~14 min, 0 failures measured this run), `--record`, then
   `P2W_CHANGED_ONLY=1 p2w.py --budget 250`.
3. `rank.py`, `measure_gate.py`, `regress.py --stamp`, commit. Two documents go clean on the Google side the
   moment it lands, and the class's remaining 24 solo documents are the same row-height mechanism, split by
   whether the table is ruled (`census` in `FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`).
