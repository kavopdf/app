# Twenty-four hours of fixer runs: the pattern

Measured 15 Dec from TIMELINE.jsonl, the window being the 24 hours to 15 Dec ~16:00.

## The numbers

    claims      20
    attempts    23
    kills       10
    releases    16
    kept         0
    lead         6
    reverted    17

**Not one attempt landed in twenty-four hours.** Six reached `lead`, which is partial knowledge, and
seventeen were reverted outright.

## Pattern 1: half the slots end the minute they are taken

Fourteen occupancies ended inside the window. Their lengths:

    18:59   0.0 min   killed
    21:51   0.0 min   killed
    22:57   0.0 min   killed
    23:18  19.0 min   release
    02:51   0.0 min   killed
    03:54   0.0 min   killed
    04:20  42.8 min   release
    06:47   0.6 min   release
    07:53   0.0 min   killed
    09:33   0.5 min   release
    09:59  49.0 min   release
    11:56  24.9 min   release
    13:00  23.2 min   release
    15:14   0.0 min   killed

Seven at zero minutes, two more under one minute. **Nine of fourteen slots used less than a minute.**
The seven 0.0-min entries are the archiver closing a record that had already released - not a live
run being killed - but the two sub-minute releases are real: a run that claims and gives the slot
back in thirty seconds did nothing with it.

## Pattern 2: one class, four documents, seventeen times

    page-count / 00_page_count                     8
    page-count:price-list-2col-dense-right-aligned  3
    page-count:330_cad_drawing_sheet                3
    page-count:itr-computation-with-slab-table      3
    bus-timetable-station-left-times-right          1
    59_landscape_mixed_portrait                     1
    price-list-right-aligned-amounts                1
    Account_Opening_Form_Fillable_filled            1

Every attempt is the page-count class. Four documents absorbed seventeen of the twenty-three. No
other class was touched in a day.

## Pattern 3: the owner's instruction was not followed

On 14 Dec the owner said: if the refusals are not clearing, work the pending 54 instead. That is
written in `FINDINGS/OWNER-INSTRUCTION-IF-REFUSALS-STALL-WORK-THE-PENDING-54-14DEC-agent.md`.

**Zero attempts went to a pending row in twenty-four hours.** The fixer is still doing STAGE A only,
on the same four documents, and landing nothing.

## What the fixer must do

1. **Break the loop after three reverts on the same document.** If three attempts on one document
   all revert, that document is not one lever away. Move to the next row on the pending list and
   say so. Seventeen reverts across four documents is the same attempt seventeen times.
2. **Take the pending 54.** `python3 tools/p2w-bench/pending.py` prints them in order. They are
   actionable, they need no decision, and they have been untouched for a day. A run that cannot
   move a refusal can still close a pending row, and closing one is work.
3. **Do not claim a slot you will give back in under a minute.** If the first thing a run finds is
   that it has nothing to do, it releases and says why in one line - that is correct - but two runs
   in a day doing it means the selection is failing before the run starts, and the selection is the
   thing to fix.
4. **Report per run: refusals cleared, pending rows closed, attempts kept.** A run that did none of
   the three says so plainly instead of reporting a lead as progress.
