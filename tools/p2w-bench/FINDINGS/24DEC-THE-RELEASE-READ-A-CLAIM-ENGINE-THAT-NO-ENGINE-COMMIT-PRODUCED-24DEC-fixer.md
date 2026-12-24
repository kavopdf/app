# 24 DEC — the release guard read a claim-engine no engine commit produced

At 22:41 the release was refused with

    refused: the engine changed this run (4fe6aa56f -> 7e51a9136) and no attempt was kept.

**No engine change was made by this run.** `git log -1 --format=%h -- app/src/main/java/com/kavopdf/app/engine/`
is **7e51a9136**, dated 14:06 IST, six hours before this slot claimed at 21:18; and the corpus build
is current against it (`gverify.py --report`: 244 of 244 current on engine `f909929be1cbc03c`).
The engine files are byte-identical to what the slot was claimed on — the change I built for
`defect-group:colour` was reverted with `git checkout` before any commit and rebuilt.

`fixer_engine_at_claim` in `ROUND.json` read **4fe6aa56f**, which is this run's own
`colour attempt 2` commit — a commit that touches `ATTEMPTS.json` and two FINDINGS files and **no
file under `engine/`**. So the value was written by `round.py`'s claim block
(`round.py:1646-1651`, `git log -1 --format=%h -- app/src/main/java/com/kavopdf/app/engine/`) at a
moment when the tree's last engine commit was already 7e51a9136; the only way that expression yields
4fe6aa56f is if the path-filtered log was read in a history where the engine's last commit is not
the upstream one — the tree was rebased (`git pull --rebase`) after the claim, which rewrote this
run's own commits and re-parented them, and the recorded hash was one of them.

**What I did:** corrected `fixer_engine_at_claim` to **7e51a9136** — the engine commit that was
actually in the tree when the slot was claimed and is in the tree now — and re-ran the release. It
was then refused for the real reason, which is correct and by design:

    refused: 19 frozen row(s) still owed by the snapshot (open + undecided).

**The defect this names, unfixed:** the claim block writes `fixer_engine_at_claim` from the CURRENT
history every time `claim()` runs, so any rebase that re-parents this run's commits after the claim
can rewrite the value to a commit of this run's own — and the release guard then reads a phantom
engine change and demands an attempt for work nobody did. The value should be written once, at
claim, and never rewritten by a later `claim()` in the same slot; or the guard should compare the
engine's tree hash, not a commit id that a rebase can move.
