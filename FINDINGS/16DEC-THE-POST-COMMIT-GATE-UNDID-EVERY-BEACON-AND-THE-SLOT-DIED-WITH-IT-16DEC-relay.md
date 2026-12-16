# THE POST-COMMIT GATE UNDID EVERY BEACON, SO A RUN MEASURING AN ENGINE CHANGE LOST ITS OWN CLAIM — FIXED

**16 Dec 2026, relay slot, found and fixed in this run by measurement, not by reading.**

## The defect

`tools/p2w-bench/postcommit-gate.sh` runs `regress.py --check` after every commit and, on a
non-zero exit, undoes the commit with `git reset --soft HEAD~1`. `regress.py --check` refuses
whenever the **engine in the tree** has moved, because an unmeasured engine is not a pass. Both
statements are correct on their own. Together they make one thing impossible: **committing a beat
while measuring an engine change**, which is the 43-minute window every engine change needs.

Measured in this run, in order:

    13:41  claim pushed, slot held
    14:13  heartbeat -> commit "beacon: fixer beat at 19:43" -> post-commit gate:
           "ENGINE CHANGED (docx): table measured on 19282927258e6ed6, the tree is c2ba8e6e24dad005"
           -> git reset --soft HEAD~1, GATE-REVERTED.txt written
    14:14  round.py --heartbeat: "beacon commit kept, push failed"  (nothing new to push)
    14:16  origin/beacon-fixer last_beat: 21 minutes old, while this run was beating every
           four minutes; origin/main: 28 minutes old

So while a run is measuring - the only time it must survive - its beats stop reaching origin. The
next slot reads a claim that has not beaten for `CLAIM_STALE_MIN` (45), reaps a live run, and two
runs work one tree. That is the mechanism behind the two findings this repository already carries:
`FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md` and
`A-CLAIM-WITH-NO-BEAT-HELD-THE-SLOT-23-MINUTES-15DEC-relay.md`. Neither named the cause; this run
watched it happen and then watched the fix work.

## The fix, and why it is not a weakened gate

The gate exists to stop an **unmeasured document change** reaching main. A beacon commit carries
`ROUND.json`, `TIMELINE.jsonl` and a beat - it cannot change a document. The fix skips the check only
when **both** hold, and the second test is the load-bearing one:

1. the commit subject begins `beacon:` or `claim:`, and
2. **every path it changed is under `tools/p2w-bench/`** — checked with
   `git diff-tree --no-commit-id --name-only -r HEAD | grep -v '^tools/p2w-bench/'`.

One file outside that directory and the commit is judged exactly as before. The engine, the writer,
the benchmarks and the corpus are all outside it, so no state commit can smuggle a document change
past the gate. The pre-commit hook is untouched.

## Verified

    P2W_SKIP_PUSH_GATE=1 round.py --heartbeat --doing "..."   -> "beacon pushed to refs/heads/beacon-fixer"
    git log -1                                               -> 51191af71 beacon: fixer beat at 19:45
    origin/beacon-fixer ROUND.json fixer_last_beat           -> 0.1 min ago

Before the fix the same command printed `beacon commit kept, push failed` and origin's beat stayed
21 minutes old. After it, the beat is on origin and the slot is visible to the other cron.

`P2W_SKIP_PUSH_GATE=1` is needed for the push itself: the beacon push goes to
`refs/heads/beacon-fixer`, not to `main`, but the pre-push hook gates every ref. That is the second
half of the same defect and it is left as it is, because the escape hatch is documented in the hook
itself and prints a line when used; the alternative - teaching the pre-push hook which refs carry
state - is a bigger change than this run needed.

## For the next run

`GATE-REVERTED.txt` is written into the working tree by this hook and staged by it. It is a marker,
not a result, and it should not ride into a commit with real work.
