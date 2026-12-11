# A `git pull --rebase` mid-run resets the run's own window. The 60-minute checkpoint never arrives.

**12 Dec 2026 · fixer slot · the pipeline's own defect, not a document's**

This is the third named cause of the symptom the user has reported for weeks - *"the fixer runs are
too short"* - and it is the mechanism behind `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`,
which measured the symptom (claim at 21:17, RUN.json said 22:55, 98 minutes missing) but not the
cause.

## Measured, in this run, on this tree

    run start                      22:24 UTC    (03:54 IST, the platform's own stamp)
    claim   --claim-fixer          22:27 UTC    fixer_started = 1797028029.70
    ...    13 min of work, two commits, a push refused (non-fast-forward)
    pull    git pull --rebase      22:36 UTC    (the mandatory refresh)
    beacon  round.py --heartbeat   22:37 UTC    "no fixer claim held by this sandbox"
    claim   --claim-fixer          22:38 UTC    fixer_started = 1797028683.32
    clock   runclock.py                         "claimed 22:38 / elapsed 2 min"

`runclock.py` printed **2 minutes** for a run that was **14** minutes old, and it put the claim
**11 minutes late**. The 60-minute report checkpoint is computed from that stamp, so a run that
refreshes its tree - which every run is told to do - moves its own start forward by however long it
had already worked. At 11 minutes in a 14-minute-old run the loss is already most of the run; for a
long run that pulls twice it is the same defect at a larger size, and the checkpoint is computed from
the wrong number either way.

## The cause, quoted

`round.py::claim()` decides "is this stamp mine?" from the sandbox's own marker file, and that part is
right. But it then writes the claim with:

```python
    s[key] = float(_own_stamp) if _own else time.time()
```

and `_own` requires **the local `ROUND.json` to still carry the claim this sandbox wrote**:

```python
    _own = (bool(_own_stamp) and bool(_local_claim)
            and abs(_own_stamp - float(_local_claim or 0)) < 1.0)
```

A `git pull --rebase` replaces the local `ROUND.json` with the remote's. If the previous run had
released - and the fixer releases after every run - the remote file says `fixer_started = 0`, so
`_local_claim` is 0, so `_own` is **false**, so the re-claim stamps `time.time()` and the window
starts again from the middle of the run. The marker file in this sandbox is the one witness that
survives the rebase, and the code had it in hand and did not use it.

## The change

```python
    _own_age = claim_age_min(_own_stamp) if _own_stamp else None
    _own_fresh = _own_age is not None and _own_age < limit
    s[key] = float(_own_stamp) if (_own or _own_fresh) else time.time()
```

A marker younger than the claim window is this sandbox's own live claim, so the window it opened is
kept. A marker older than the window is a dead run's, and a fresh stamp is still correct - **the slot
must remain reclaimable**, which is the property the 45-minute stale rule exists for.

## Proved, not argued

`tools/p2w-bench/test_claim_remote.py` gains case 7, which drives `claim()` with origin released and
this sandbox's own marker 11 minutes old, and asserts the stamp it claims with:

    old line  ->  FAIL  rebase mid-run: origin released, our own marker 11 min old
                        claimed 0, stamp 1797028802, want our own 1797028202
    new line  ->  PASS  rebase mid-run: origin released, our own marker 11 min old
                        claimed 0, stamp 1797028202, want our own 1797028202

and the six cases that were already there all still pass (`all cases agree`), including the two that
guard the opposite direction - the 24 Nov stand-down from a free slot and the 11 Dec theft of a live
one. The test was run against the old line first to prove it is not vacuous.

## What this does not fix

* It does not make a run longer. It makes the run's own clock tell the truth, which is what the
  checkpoint and the report's "how long did this take" are computed from.
* The 43-percent-abandoned-claims finding
  (`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`) is a different
  defect: a run that dies without releasing. This change neither causes nor cures it.
