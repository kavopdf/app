# The phantom claim: a released fixer slot that could be neither taken nor freed

**21 Dec 2026, fixer run 17:02 IST.** Found on the claim, before any document work.

## What happened

This run cloned at 11:24:05Z and `--claim-fixer` answered, at 11:30:

    fixer busy - last activity 32 min ago (stale after 45 min)

`--release-dead-fixer` then refused it too:

    refused: the fixer claim is 32 min old and still beating (stale after 45 min).
    A slot that is beating is not yours to release - OWNERSHIP.md §5.

So the slot could not be **taken** and could not be **freed**. The next run would have hit the same
wall for thirteen more minutes, and every run that stood down in that window reported nothing.

## The evidence, from origin's history of ROUND.json

    $ git log --format='%h %ci %s' origin/main -- tools/p2w-bench/ROUND.json
    70915de32 11:27:36Z release: classifier frees the slot
    aed9c6c13 11:26:53Z claim: classifier takes the slot
    60bd52d15 11:24:36Z release: fixer frees the slot
    121a7486f 11:21:24Z relay 21 Dec: attempt 5 reverted ...

    $ git show <commit>:tools/p2w-bench/ROUND.json | .fixer_started
    121a7486f  1797847478.4  = 10:04:38Z   (the 15:34 IST run's claim)
    60bd52d15  0                          <- RELEASED
    aed9c6c13  1797847478.4  = 10:04:38Z   <- resurrected, three minutes after the release
    70915de32  1797847478.4  = 10:04:38Z   <- still there

The fixer released at 11:24:36Z. At 11:26:53Z the **classifier** claimed its own slot, and its tree
still carried the fixer's pre-release copy of ROUND.json, so its `save()` wrote the whole file -
including `fixer_started = 10:04:38` - back over the release. A free slot became busy.

## Why every existing guard let it through

* `claim()` reads origin's ROUND.json, which is exactly the file that carries the resurrected value.
  It has no way to tell a live claim from a value written back over a release.
* `--release-dead-fixer` asks "is it still beating?", and the record says yes: last beat 10:58Z, a
  beacon at 10:58Z, claim 10:04Z. Every field is internally consistent with a live run. The one
  fact that is not in the record is that the run **ended** - and that fact is in git, not in the
  file.

The bug is structural: **every slot writes the whole ROUND.json, so one slot's save() erases another
slot's release.** `claim()` already merged its OWN three fields from origin; nothing merged the other
slots' fields, and `release()` merged nothing at all.

## The fix, two parts, both general

1. **`_other_slots_merge(s, name)`** - before `claim()` or `release()` writes ROUND.json, take every
   other slot's fields (`_started`, `_last_beat`, `_doing_since`, `_doing`, `_engine_at_claim`) from
   origin into the working copy. A slot can no longer erase another slot's state, in either
   direction. It prints the fields it took, so the merge is visible and never silent.

2. **`_phantom_claim(name, started)`** - a claim is a phantom when origin's history proves it was
   released **after** it was stamped:

       release_ts  = newest commit > started whose ROUND.json has <slot>_started == 0
       newer_claim = newest <slot>_started value across those commits
       phantom     = release_ts > started and newer_claim <= release_ts

   The proof is arithmetic, not judgement: `time.time()` only moves forward, so a run that claims
   after a release always stamps a number **larger** than the release's commit time. A stamp
   **smaller** than a release that came after it cannot belong to a run that survived that release.
   It is only consulted when the claim already looks live, so the free-slot path pays nothing.

## What was measured

| | before the fix | after the fix |
|---|---|---|
| `--claim-fixer` on the phantom | `busy - last activity 33 min ago` (exit 1) | `fixer: the claim on origin is a PHANTOM ... Taking the slot` (exit 0) |
| `_phantom_claim('fixer', 1797847478.4)` (the resurrected stamp) | n/a - no such check | `True` |
| `_phantom_claim('fixer', 11:25:00Z)` - a stamp genuinely made after the release | n/a | `False` (no false positive) |
| `_phantom_claim('fixer', 0)` - no claim at all | n/a | `False` |

The false-positive test is the one that matters: a claim stamped **after** the release is a real
claim and is still honoured. The check narrows nothing and loosens nothing - a live slot still
refuses every other run.

## What would overturn it

If a run could legitimately write a `<slot>_started` value older than its own claim - a re-claim that
restores an earlier run's window on purpose - the arithmetic would misread it as a phantom. `claim()`
does not do that: it stamps `time.time()` (the "re-run --claim-fixer" re-entry path explicitly
refuses to move the stamp forward or backward, it keeps the first stamp of *this* run). A future
change that writes a historical stamp into `<slot>_started` would have to bypass this check.

The root cause is fixed by part 1, so the phantom should stop being created. Part 2 is the recovery
for the phantoms already in the file, and for any that a stale tree creates before it pulls.
