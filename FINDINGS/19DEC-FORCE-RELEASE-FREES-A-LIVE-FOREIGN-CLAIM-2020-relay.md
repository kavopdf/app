# `--release-fixer --force` frees a foreign claim that is still beating

19 Dec 2026, the :10 relay. Recorded because the relay nearly took a slot that a live run was
holding, and the tool said it had succeeded.

## What happened, in stamps

    origin ROUND.json, 20:19 IST read:   fixer_started 20:05:50   fixer_last_beat 19:25:11
    origin ROUND.json, 20:31 IST read:   fixer_started 20:05:50   fixer_last_beat 20:18:55
                                         fixer_doing "stage A closed on evidence: 244/244 google
                                         page-counted, 0 refused both renderers; committing"

The 20:05:50 run was alive the whole time. Its first beat landed on origin at 20:18:55 (commit
`c9e041005` "beacon: fixer beat at 20:18"), which is between the relay's 20:19 read - taken a
second before the beacon commit appeared - and its 20:30 decision. The relay acted on a ten-minute
old read and ran

    python3 tools/p2w-bench/round.py --release-fixer --force

which answered

    fixer: releasing after 13 minute(s) with 4 attempt(s), FORCED past 48 frozen item(s)
    fixer released (forced)

and committed `release: fixer frees the slot` **locally**. It was never pushed: the tree was reset
to `origin/main` (c13b99baa) and the commit discarded, so origin never showed the slot free and the
live run never lost it. No document, no state file on origin, and no other run was affected.

## The defect

`release(name, dead=False)` has a branch that asks the right question:

    if dead:
        ...
        _newest = max(started, last_beat, doing_since, _beacon_remote(name))
        _age = claim_age_min(_newest)
        if _age is None or _age < _limit:
            print("refused: the %s claim is %d min old and still beating ...")
            print("A slot that is beating is not yours to release - OWNERSHIP.md §5.")

That branch is reached by the dead-claim path only. `--release-fixer --force` goes through
`force=True`, which never asks whether the claim is the caller's and never asks whether it is
beating. Measured on the code as it stands: the force path computed "releasing after 13 minute(s)"
from `fixer_started` alone - the claim stamp - and did not read `fixer_last_beat` or the beacon at
all. The same age arithmetic in `claim()` is protected by `CLAIM_NO_BEAT_GRACE_MIN = 15` and by
`_beacon_remote()`; the release path has neither.

So the one call that can free somebody else's slot is the one call with no liveness check, and it
prints success when it does it.

## What the fix should be (not landed here)

A forced release of a claim this sandbox does not hold must re-read origin **at the moment of the
release** and refuse when `max(started, last_beat, doing_since, beacon)` is younger than
`CLAIM_NO_BEAT_GRACE_MIN`, exactly as `claim()` does. The dead branch already holds the code; the
force branch needs to call it rather than skip it.

Not landed by this run on purpose: the slot is held by a live run that is using `round.py` right
now for its heartbeats, and an edit to the claim tool pushed under it is a worse risk than the
defect. The owning run, or the next relay that holds the slot, lands it.

## The relay's own error, stated plainly

The relay read origin once, at 20:19, and decided at 20:30 on that reading. `round.py --claim-fixer`
had already answered "busy - last activity 13 min ago" and that was correct: the holder was 13
minutes into a claim and about to beat. The prompt's own words - "A quiet slot is not a dead one" -
were the rule that applied, and the relay overrode them with an inference from a stale fetch. The
correct sequence was a fresh fetch immediately before the release, and the answer it would have
given is "still beating".
