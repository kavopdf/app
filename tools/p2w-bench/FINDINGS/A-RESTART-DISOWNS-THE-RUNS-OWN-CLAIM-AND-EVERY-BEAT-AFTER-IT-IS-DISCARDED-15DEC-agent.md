# A sandbox restart disowns a run's own claim, and every beat after it is discarded

15 Dec 2026, relay run. This file corrects an earlier version of the same finding
(`GVERIFY-WRITES-NO-BEACON-SO-A-LIVE-RUN-READS-DEAD-15DEC-agent.md`), which blamed the missing
`gverify.py` beat. That was wrong, and the evidence below is why. The old file is kept, not deleted;
read this one.

## What actually happened, from `TIMELINE.jsonl` and the beacon

| UTC | IST | event | where it went |
|:--|:--|:--|:--|
| 05:30:00 | 11:00 | fixer claims the slot (commit c0822dcaf) | ROUND.json on origin |
| 05:37:33 | 11:07 | beat: `corpus-slice: 1 of 1 converted` | **beacon branch** |
| 05:39:09 | 11:09 | beat: same | **beacon branch** |
| 05:59:20 | 11:29 | commit: 60 of 244 measured through Google | origin/main |
| 05:59:29 | 11:29 | beat: `gverify: 60 of 244 measured and committed; staging next batch` | **timeline only** |
| 06:03:06 | 11:33 | beat: `gverify: 120 of 244 committed; staging batch three` | **timeline only** |
| 06:06:29 | 11:36 | beat: `gverify: 180 of 244 committed; staging final 64` | **timeline only** |
| 06:10:01 | 11:40 | commit: 244 of 244 measured through Google | origin/main |
| 06:26:16 | 11:56 | relay force-releases the slot, 45.9 min since the last beacon | RUN-LOG.md |

All three late beats are recorded in `TIMELINE.jsonl` as
`heartbeat from a run that does not hold fixer`. `round.py` wrote that line itself:

    _owned = owned_slot(s2, prefer=_slot if _explicit else None)
    if _owned is None:
        _timeline("beat", "heartbeat from a run that does not hold %s: " % _slot ...)
        print("no %s claim held by this sandbox - beacon written, slot untouched" % _slot)

So the run did beat, on time, with a truthful `doing` text. The beats were discarded, and the run was
then reaped for being silent. The instrument was not blind; it refused the evidence.

## Why `owned_slot()` said no

`owned_slot()` compares two numbers: the sandbox-local marker `_own_claim_stamp(name)`, and the
committed `<slot>_started` in `ROUND.json`. It accepts the claim only when they agree within one
second. The marker's directory is

    OWN_CLAIM_DIR = os.environ.get("P2W_OWN_CLAIM_DIR", "/tmp")

and `/tmp` does not survive a sandbox restart - nor does `/scratch/work` between turns. A run whose
pod is replaced mid-slot keeps its conversation, its clone and its claim on origin, and loses the
only witness that the claim is its own. Every beat after the restart is refused, the beacon freezes
at the pre-restart beat, and `CLAIM_STALE_MIN["fixer"] = 45` reaps a run that is working: this one
was measuring 244 documents through Google at the time.

The two earlier beats at 05:37 and 05:39 are the control. The same run, the same claim, the same
tool - and they landed on the beacon. The only variable between 05:39 and 05:59 is the marker.

## Why this is the same defect as the 12 Dec rebase note, one step further

`round.py` already records that a `git pull --rebase` mid-run can make `_own` false and reset the
run's window. That was patched on the clock. This is the same false negative on the BEACON, where it
is worse: the clock reset understates a run, a refused beat kills it. And it is invisible from
outside, because the run's own heartbeat output says "no fixer claim held by this sandbox" while the
run believes - correctly - that it holds the claim.

## The fix, and how to prove it

1. **A refused beat must not be silent to the run.** It already prints, but the run's tools swallow
   that output (`beat()` in corpus-slice.py and score-slice.py sends it to DEVNULL). Have them
   surface a refusal in the tool's own output, so the run sees "your claim is not recognised" while
   it still has time to re-claim.
2. **A missing marker is not evidence of no claim.** When `_own_claim_stamp()` is absent but the
   committed `<slot>_started` is this run's and is younger than `CLAIM_STALE_MIN`, re-establish the
   marker (write it) and land the beat, recording on the timeline that it was re-established. The
   cost of being wrong is one doubled run - the same trade `claim_age_min()` already documents for a
   future timestamp. The cost of today's behaviour is a working run killed every time a pod moves.
3. Prove it with the negative control that already exists: `test_heartbeat_owns_slot.py` and
   `test_run_window.py`. Add a case - "marker deleted, committed claim live, beat must land" - and a
   case - "marker deleted, committed claim stale, beat must NOT land".

## What is NOT the defect, and must not be widened

Do not raise `CLAIM_STALE_MIN["fixer"]`. The window is 45 because a dead run costs one slot; today's
kill was the right call on the evidence the relay could see. The defect is that a live run's beat
was thrown away, not that 45 is too small.

`gverify.py` still writes no beat of its own (`grep -n "beat(\|heartbeat" gverify.py` is empty), and
adding one is still worth doing - it is the reason this run's driver had to beat by hand between
batches. But it would NOT have saved 15 Dec: the beats existed and were refused.
