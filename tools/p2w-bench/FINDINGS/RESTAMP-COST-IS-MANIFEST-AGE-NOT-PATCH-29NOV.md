# The restamp costs what the MANIFEST AGE says, not what the patch says

**29 Nov 2026, fixer run 09:00 IST. Every number below was measured on this pod in this run.**

## What I believed going in

The 08:10 run's report said the docx restamp has "no equivalent single command in TOOLBOX.md", and that
the reason a fixer cannot land an engine change is that the restamp is unaffordable. `benchmarks/p2w.py`
carries the same figure in a comment: *"A restamp of all 213 is 54 minutes."*

I took that to mean the cost is intrinsic: to land an engine change you must re-score 213 documents, full
stop, and no 90-minute slot can do that and also make the change.

## What I measured

**The scoring rate, first-hand, not quoted.** `p2w.py --budget 200` on this pod:

```
[04:03:01] corpus 214/214  docx 75/214  measured 14/213  remaining 199
real 4m47.166s
```

287 s produced **14 measured** and **25 converted**. That is **14.3 s per document scored** and about
**4.3 s per document converted** (the four conversion slices ran 53 docs in 234 s, 240 s and 211 s).
A cold-cache restamp of all 214 is therefore **~51 min of scoring plus ~15 min of conversion - about 66
minutes.** The 54-minute figure in the code is the scoring half and it is close.

So the cost is real. But it is not intrinsic to the patch.

**The changed set, measured.** I applied the proved 15-twip patch, converted the whole corpus on the
patched engine (214/214, four slices), and asked `corpus-changed.py --record` what actually moved:

```
214 .docx recorded: 129 changed since the last record, 0 never measured, 129 to measure
```

**129 of 213.** This patch adds a branch guarded by `!ruledTable && pitchBinds && exactRows &&
rowHeightTw > 0` - it can only reach unruled tables with exact row heights. It cannot be responsible for
129 documents. The next question was whether those 129 are drift or my patch, and the split answers it:

```
changed documents: 129
  containing a table  : 129  (this patch can reach these)
  containing NO table : 0    (this patch CANNOT reach these - they are drift)
```

Every changed document contains a table and none without a table changed - a table-wide change, not a
row-guard change. The manifest `corpus-changed.py --status` reports was **recorded 2026-11-25T03:37:02**,
four days ago. The engine has moved since: the 08:10 report names `f6814b7` as "the cell-before rule",
and a cell-before rule reaches every table in the corpus. **The 129 is the drift from that commit, not
from mine.**

## What is now true

**The restamp costs what the manifest age says, not what the patch says.** A patch that touches a handful
of documents is charged for every document that moved since somebody last ran `--record`. Nothing has
recorded the manifest since 25 Nov, so every fixer since has been quoted 129 documents for a two-document
patch and could afford none of it. That - not the absence of a single command - is the mechanical reason
218 attempts produced 0 kept docx changes.

**The second half of the cost is removable, and I built and proved the tool for it.**
`tools/p2w-bench/seed-dist.py` (committed, `2c99cebb`). `rank()` reads twenty scalar fields from a cache
entry and every one of them is a column of `RANKING.csv`; it never reads the per-page array. So for a
document whose `word/document.xml` has not moved, the published row **is** the measurement. The tool
seeds the per-document cache from the committed table, and `--verify` falsifies it the only way that
counts - seed, run the real `rank()`, diff against the committed table:

```
seeded 213 entries into /scratch/work/p2w/dist2, skipped 0 rows with no score
PASS - the cache seeded from the table re-derives the committed table byte for byte
```

With the cache seeded, the restamp is `seed-dist --seed` then `seed-dist --drop` (which removes exactly
the entries `corpus-changed.py --list` names) then score only those. **The cost becomes the changed set,
and the changed set becomes small the moment `--record` is run after every corpus build.**

## What would prove me wrong

- If `--record` run today, on today's engine, still reports ~129 changed, then the drift is not from
  `f6814b7` and the manifest is not the lever. One command answers it: `corpus-changed.py --record`
  twice, with a full conversion between.
- If scoring a document whose `document.xml` is byte-identical to a published row returns a different
  score, the seed is unsound. The `--verify` PASS covers `rank()`'s aggregation, not the scorer; a direct
  spot-check (score 3 seeded documents from their PDFs, compare to their rows) is the test I did not run.

## What I did not finish, and why

I did not score the 129. 129 x 14.3 s is **31 minutes**, and the conversion that produces the changed set
took four slices (~15 min) before it. I reached the changed set at 1h00m into the slot with the report
still unwritten. **The patch is therefore not committed and no document moved.** It remains at
`tools/p2w-bench/FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch`, applies clean against
`d59155081f7800a2`, and is still the two-document fix the 08:10 run proved in Google.

The drift experiment I started - reconvert three changed documents with the patch reverted and compare
`document.xml` - was killed by the 300 s call limit when `pod-prep.sh` spent its budget on a corpus slice
instead of the recompile. It is not concluded, and the "129 is drift" conclusion above rests on the
table/no-table split and the manifest date, not on that experiment.

## The sequence the next run should execute

```
python3 tools/p2w-bench/corpus-changed.py --record   # record TODAY's engine first, then patch
git apply tools/p2w-bench/FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch
bash tools/p2w-bench/pod-prep.sh                     # recompiles; runs one 240 s corpus slice
python3 tools/p2w-bench/corpus-slice.py              # repeat until DONE (4 slices from cold)
python3 tools/p2w-bench/corpus-changed.py --record   # now the changed set is the patch's own
python3 tools/p2w-bench/seed-dist.py --seed
python3 tools/p2w-bench/seed-dist.py --drop          # drop only what --record named
P2W_ENGINE_SRC=/scratch/work/CS python3 benchmarks/p2w.py --budget 250   # score the changed set
python3 benchmarks/gate.py --budget 250              # publishes RANKING.csv + STATE.json
python3 tools/p2w-bench/regress.py --stamp
python3 tools/p2w-bench/regress.py --check
```

Recording the manifest **before** applying the patch is the whole point: it is the difference between
129 documents to score and the handful this patch actually moves.
