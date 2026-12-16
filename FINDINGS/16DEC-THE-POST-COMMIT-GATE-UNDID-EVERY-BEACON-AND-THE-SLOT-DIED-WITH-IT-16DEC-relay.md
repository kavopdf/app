# THE POST-COMMIT GATE UNDID EVERY BEACON, SO A RUN MEASURING AN ENGINE CHANGE LOST ITS OWN CLAIM — FIXED, AND THE FIRST FIX HAD A HOLE THAT IS NOW CLOSED

**16 Dec 2026, relay slot. Found by measurement, fixed, then corrected after an adversarial audit in
the same run (`16DEC-THREE-FINDINGS-ADVERSARIAL-REVIEW.md`).**

## The defect

`tools/p2w-bench/postcommit-gate.sh` runs `regress.py --check` after every commit and, on a non-zero
exit, undoes the commit with `git reset --soft HEAD~1`. `regress.py --check` refuses whenever the
**engine in the tree** has moved, because an unmeasured engine is not a pass. Both statements are
correct on their own. Together they make one thing impossible: **committing a beat while measuring an
engine change**, which is the window every engine change needs.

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
runs work one tree.

**This was already known and already prescribed.** CORRECTED: the first version of this file said
"neither finding named the cause". `BLOCKERS.md` names it twice — 04 Dec 23:19 ("the pre-commit hook
refuses EVERY commit, including a state commit ... the hook is not scoped to the files a commit
touches") and 06 Dec 18:45 ("the post-commit gate refuses a RESULTS commit, and the results win") —
with the fix spelled out ("skip when `scope.py` says the change is neither docx, txt nor engine").
`scope.py` exists. What this run adds is the measurement of the consequence on the slot (21 minutes
of dead beacon, origin 28 minutes behind) and a working implementation.

## The fix, and the hole the first version had

The gate is skipped only when the commit subject begins `beacon:` or `claim:` **and every path it
changed is one of the seven state files `round.py`'s own beacon writes** (`_push_beacon`:
`ROUND.json`, `RUN.json`, `TIMELINE.jsonl`, `TRACE.md`, `HANDOFF.json`, `HANDOFF.md`, `RUN-LOG.md`).

CORRECTED, and this was a real hole: the first version exempted *anything under
`tools/p2w-bench/`*. That directory also holds this gate, `regress.py`, `scope.py`, the `.txt` table
`--check` compares, `DEBT-JUSTIFIED.json`, `DEBT-SNAPSHOT.json` and every conversion and measurement
tool — so a commit with subject `beacon:` could have moved the gate's own inputs, or pre-justified a
debt, and been skipped. The audit constructed the two-commit case. The exemption is now an exact
seven-file list, not a directory and not a prefix.

Tested both directions before landing:

    ROUND.json + TIMELINE.jsonl                      -> SKIP
    ROUND.json + DEBT-JUSTIFIED.json                 -> GATE
    regress.py                                       -> GATE
    txt/RANKING-TXT.csv                              -> GATE
    DocxWriter.java                                  -> GATE
    ROUND.json + any app/ file                       -> GATE
    (empty commit)                                   -> GATE

## Verified end to end

    P2W_SKIP_PUSH_GATE=1 round.py --heartbeat --doing "..."   -> "beacon pushed to refs/heads/beacon-fixer"
    git log -1                                               -> 51191af71 beacon: fixer beat at 19:45
    origin/beacon-fixer ROUND.json fixer_last_beat           -> 0.1 min ago

Before the fix the same command printed `beacon commit kept, push failed` and origin's beat stayed
21 minutes old.

## The remaining hole, stated

`P2W_SKIP_PUSH_GATE=1` is needed for the beacon push itself: the push goes to
`refs/heads/beacon-fixer`, not to `main`, but the pre-push hook gates every ref — `install-gate.sh`
returns before the ref is read. So a shell that exports it and then pushes `main` has **no gate on
the way out at all**. That is bigger than the hole this file closes, it is documented in the hook and
it prints a line when used, and it is left alone deliberately: teaching the pre-push hook which refs
carry state is a change that needs its own measurement, and this run could not give it one.
