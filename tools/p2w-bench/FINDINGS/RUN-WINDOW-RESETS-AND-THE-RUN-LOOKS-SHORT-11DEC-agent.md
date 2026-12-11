# The run window resets, so every run looks shorter than it was

Measured 11 Dec from the timeline and RUN.json, not from a report's prose.

## What the record says

    TIMELINE.jsonl   19:57:32  claim    fixer claimed the slot
                     21:00:02  killed   dead claim cleared by force release
                     21:17:22  claim    fixer claimed the slot

    RUN.json         started: 22:55    ended: None

The run claimed the slot at **21:17:22**. Its own record says it started at **22:55**.
Ninety-eight minutes of the run are missing from its own duration.

## Why

`round.py:_run_record("start")` stamps `started` once, at claim, and the docstring says it
deliberately does not refresh it on the heartbeat - because `attempt.py` used to reset it and
"how long did this run take" was always about seven minutes.

But the archive branch just above the call (round.py:833-868) fires when the previous RUN.json
has `ended: None`, which is the normal state of a run that died without releasing. It archives
that record and then calls `_run_record("start")`, which stamps a **new** start time. So a run
that inherits a dead predecessor gets its clock restarted at the moment of the new claim - and
if the claim happens more than once in a window (force release, a retried claim), the later one
wins and the earlier minutes vanish.

## Why it matters

This is the same symptom the user has reported for weeks: "the fixer runs are too short". The
duration in the report is read off this field. A run that worked 105 minutes is recorded as
having worked 7, and `chain.py` judges the next run's productivity against that understated
number.

## What is already right

`report.py`'s self-check **detects it** and prints:

    run window: RUN.json says this run began at 22:55 vs TIMELINE.jsonl records the claim at
    21:17, so the window was reset and the duration is short

So the pipeline is honest about this. The detector works. What is missing is the repair.

## The repair, for the fixer to verify and land

1. When the archive branch fires, the NEW record's start must not be stamped from the archive
   path's side effect. Either archive and stamp in one write, or stamp the start from the
   claim's own timestamp (`TIMELINE`'s claim line) rather than `time.time()` at write time.
2. Better still: derive the run's start from the FIRST claim line for this run in
   `TIMELINE.jsonl`, which is the only record that cannot be rewritten by a later claim.
3. Then the self-check's "window was reset" branch should never fire again. If it does, the
   derivation is still wrong.

Do not change the self-check to accept the reset. The check is right; the window is wrong.
