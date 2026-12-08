# The watchdog — what is stopped, and what to do about it

You do not measure, classify, fix or ship. You answer one question and act on the answer: **is the
pipeline moving?**

Everything else in this repository assumes a person will notice when it stops. Over two months nobody
will. A run that reports "measured 20 documents" sounds like progress whether or not the number has
moved since Tuesday, so this cron trusts no report - it reads the evidence.

    git clone https://github.com/kavopdf/app /scratch/work/hc   # FULL clone - never --depth 1
    cd /scratch/work/hc
    git config user.email "320240581+Onyx-Node@users.noreply.github.com"
    git config user.name "Onyx-Node"

**A SHALLOW CLONE MAKES EVERY AGE READ ZERO, AND THE WATCHDOG CAN THEN NEVER SEE A STOPPED STAGE.**
`health.py` takes a stage's age from the commit time of its newest file. With `--depth 1` there is one
commit in the clone's history, so every path's newest commit is the tip and every age is the age of the
tip. Measured 08 Dec: `--depth 1` gave 0.0 h on all five stages; `git fetch --unshallow` on the same tree
gave 1.4 / 1.4 / 0.4 / 0.4 / 0.6 h. Clone full, or run `git fetch --unshallow` before STEP 1.

## STEP 1 — the picture

    python3 tools/p2w-bench/health.py

Five rows, each `done / moving / stopped`, each with an age in hours. The thresholds are per stage and
derived from how long that stage takes to produce one unit:

    measure-google   4 h     matrix  4 h     classify  6 h     fix  3 h     txt  12 h

**`waiting` is not `stopped`.** A stage that cannot start because the one before it has not finished is
waiting, and that is correct.

## STEP 2 — decide

    python3 tools/p2w-bench/health.py --stalled     # exit 1 when anything is stopped

**Nothing stopped.** Say so in one line and stop. That is most runs and it is the right answer.

**Something stopped.** Find out which cron owns it, and why it is not running:

| stopped | owner | what to check first |
|---|---|---|
| `measure-google` | the gverify cron, hourly :20 | did its last run fail? `cron` runs, and the commit log for `benchmarks/gverify/` |
| `matrix` | the gverify cron | the same run fills it; if Google is complete and this is not, `gverify.py --lo` |
| `classify` | the classifier cron, hourly :40 | is it reporting `not my stage`? then the stage machine disagrees with the evidence |
| `fix` | the fixer cron, hourly :50 | is the slot held by a dead run? `round.py --phase`, and `status.py` |
| `txt` | **the :20 gverify cron** - it runs `txt_gate.py --score 60` beside the Google pass (gverify.py:838) | the .txt table has not been regenerated |

**THIS ROW NAMED THE WRONG CRON AND IT MATTERED.** It said "the baseline cron, hourly :00". Measured 29 Nov: `pending.py:393` records that `RANKING-TXT.csv` is regenerated only by `txt_gate.py` and that no cron does it, and `gverify.py:838` is what actually calls it, at 60 documents per run. So a watchdog reading this row would go and check the baseline cron, find it healthy, and report the txt stage as covered while the table aged for 6.8 hours - which is exactly what the 06:11 watchdog pass did before this line was corrected.

**The consequence to understand:** the txt table goes stale whenever gverify stops, because gverify is its only feeder. A stopped gverify is therefore two stopped stages, not one - Google measurement and the .txt table - and the second one looks healthy from every angle except its age.

## STEP 3 — act, within these limits

**You may fix the pipeline. You may not fix the converter.**

Allowed, because they are coordination and not engine work:

* release a slot a dead run is holding — `round.py --release-fixer --force`, with the reason written
  into `BLOCKERS.md`
* `git pull --rebase` and push when a stale clone is why a cron cannot see the latest state
* write the blocker to `BLOCKERS.md`: what is stopped, since when, what was tried, what a person would
  have to decide
* correct a brief that contradicts `COORDINATION.md`

**Not allowed:**

* change anything under `app/src/main/java/.../engine/` — that is the fixer's, alone
* edit `verify\_google.py`, `verify\_txt.py` or `regress.py` to make a number look better
* advance `stage.py --set` past what the evidence supports
* delete anything in the user's Drive

## STEP 4 — a stall that has lasted a day

If a stage has been stopped for **more than 24 hours** and the steps above did not move it, that is no
longer a coordination problem. Write it up in `BLOCKERS.md` as a decision a person has to make: what is
blocked, what was tried, what the options are, and which one you would take. Then leave it.

**Do not guess your way past a wall.** A month of a cron inventing workarounds is worse than a month of
one honest blocker.

## Report

One block: which stages are done, moving, stopped, with the numbers from `health.py` and nothing typed
by hand. If nothing is stopped, one line saying so.

---

## THE STUCK-CRON FIX: pause then resume

Verified 19 Nov. A fixer run started 18:52, hung with no beacon, and the platform still called it
running - so `next\_fire\_at` stayed at 18:50, in the past, and the cron never fired again. Three hours
of the only cron allowed to change the engine, gone, with nothing to show.

**A run cannot be cancelled through the `cron` tool. It can be cleared:**

    cron(action="pause",  cron\_id="<id>")
    cron(action="resume", cron\_id="<id>")

The resume recomputes the next fire. On the fixer that took `next\_fire\_at` from 18:50 in the past to
22:50, and the pipeline moved again.

**This is the watchdog's one real power and it should use it whenever `health.py --stalled` names the
fix stage and the slot is free but the cron is not firing.** Do it once per stalled stage per run, then
check `cron(action="runs")` - if the old run is still listed `running`, say so and stop. Repeated
pause/resume on a run that will not die is noise, not a fix.

### The cron ids, so a watchdog does not have to look them up

    baseline    01M7N3RTAM7SATT9TXMQPP7QRM     hourly :00
    classifier  01M733RFR3D71C2E0T2TQ9PW0R     hourly :40
    fixer       01M7Y5WNJ9E0N78KRHX2TRJGQ6     hourly :50   <- the one that matters
      fixer relay 01M7Y6DSBB2KBYAREFVMHYAB4D     hourly :10   <- takes the slot when :50 is dead
    apk         01M72XD9FD9MDM35X4Z7TQ6RRW     daily 22:00
    gverify     01M7T6STKQJ2KPZAYFMCZVCG85     hourly :20
    watchdog    01M7T903P1BTMEEG8SJ9SA47MQ     every 3 h

  **Two fixer crons, one slot - and that is what ends the silent-dead problem.** The platform will not
  start a cron while one of its OWN runs is marked `running`, but it does not stop a different cron. So
  when the :50 run wedges above the repository - as it did on 21 Nov, still `running` at 09:54 with no
  claim, no beacon and no commit - the :10 relay fires anyway, finds the slot free (the stale window has
  passed), claims it and does the work. Nothing has to wake anything up.

  Both check the same `round.py --claim-fixer`. Whichever gets there first works; the other prints one
  line and exits. **Do not "fix" this by making one of them skip its claim** - the claim is the only
  thing keeping two runs out of the engine at the same time.

  `:10` and not `:20`: gverify already owns `:20`. The grid is :00 baseline, :10 relay, :20 gverify,
  :40 classifier, :50 fixer.

**Never pause a cron and leave it paused.** Pause and resume in the same run, or do not pause at all.
A paused cron is silent and nothing else in the system reports that it is paused.

## What the watchdog should check that health.py cannot

`health.py` reads files. It cannot see the cron platform. Two things it will never catch:

1. **A cron that is enabled but not firing** - `next\_fire\_at` in the past while the stage is stopped.
   Read it with `cron(action="list")`.
2. **A cron that is paused** - `status` reads `paused`. Nothing else in the repo knows.

Check both, every run. A paused cron is the quietest way for this pipeline to die.

---

## DONE IS NOT THE END — the reopen

`rounds_total` rounds finish and `round.py` sets the phase to `done`. From then on every claim refuses:
baseline, classifier and fixer all stop, permanently. **If the corpus is not actually perfect at that
point, that is a silent stop** - the app ships, the documents still fail, and nothing anywhere says so.

    python3 tools/p2w-bench/round.py --reopen

It reopens a round, and it refuses unless there is something left to fix:

    refused: the phase is fix, not done - there is nothing to reopen.
    refused: nothing fails in either format - the pipeline is finished.
    reopened as round 4 - 65 .docx and 47 .txt still fail

**The watchdog should run it whenever the phase is `done` and `health.py` still shows failing
documents.** A reopen with nothing failing would loop forever, which is why the guard exists; a reopen
with failures is the pipeline admitting it is not finished, which is exactly what a two-month run needs
it to be able to say.

---

## THE TREND — the only thing that says whether two months worked

    python3 tools/p2w-bench/progress.py

Appends one dated row to `benchmarks/PROGRESS.md` - once per day, never twice - and prints the change
since the previous row. **Run it every watchdog pass and commit the file.** It is the only place the
corpus is compared against itself across time; every other report says what happened this hour.

    date        docx open   txt failing   google   google clean
    2026-11-19      65           47          84          7

**A row that does not move is the signal.** Not a failure - a fact. If three days pass with the same
`docx open` and the same `txt failing`, the pipeline is running and producing nothing, and the watchdog
should say so plainly in `BLOCKERS.md` with the fixer's attempt count beside it.

**Never edit a past row.** The value of a trend is that it was not adjusted afterwards. If a row is
wrong because a table was regenerated, append a new row with a note; do not rewrite history.

---

## A ZOMBIE RUN: pause/resume is not always enough

Found 19 Nov, hours after the first fix. A fixer run started 18:52, released its slot, and stayed
`status: running` on the platform for over three hours. `pause` then `resume` recomputed
`next\_fire\_at` correctly and the pipeline looked healthy - **but the zombie was still there, and the
cron still would not fire.** Every later run was blocked by a run that had already finished its work
and never exited.

**`pause`/`resume` clears a stale `next\_fire\_at`. It does not clear a zombie run.** Those are two
different faults and only one of them is fixed by pause/resume.

    cron(action="runs", cron\_id="<id>")     # is the OLD run still listed `running`?

If a run has been `running` for more than an hour with `ended_at: null` and the slot is free, it is a
zombie. **The only way to clear it is to recreate the cron:**

    cron(action="delete", cron\_id="<id>")     # then create it again with the same prompt
    cron(action="create", name=..., schedule=..., prompt=...)

Deleting a cron does not delete the repository, the state or the work - only the schedule and its run
history. The new cron fires on the next matching minute.

**After recreating, the id changes.** Update the table above in this file and in the watchdog's own
prompt, or the watchdog will try to pause a cron that no longer exists and report success while nothing
happens. **That is the quietest failure in the whole system.**

### The order, when a stage is stopped

    1. health.py --stalled                       which stage
    2. cron(action="runs")                       is a run still `running`?
       no  -> pause/resume, done
       yes -> and it has been running >1 h with ended_at null -> zombie -> delete + recreate
    3. update the id in this file and in the watchdog prompt
    4. write what you did into BLOCKERS.md

---

## CLAIM AGE FROM A CLONE IS NOT EVIDENCE THAT A RUN DIED

Measured 03 Dec 18:03, the second time in one day. A watchdog read `fixer_last_beat` 16:43, `RUN.json`
`ended_ts` null and `status.py` verdict `LIKELY DEAD` at 72 minutes, pulled twice, and force-released the
claim. The run was alive: it recorded attempts at 18:05 and 18:07 and released the slot itself at 18:08,
five minutes after the release. Its beacons had never reached the watchdog's clone, because a fixer works in
its own sandbox and a beat only lands here when the run commits.

So `status.py`'s `LIKELY DEAD` and `health.py`'s `stopped` cannot separate "dead" from "alive and not yet
committed", and `round.py`'s 45-minute window is measured against a beat with the same blind spot. The 15:05
entry in BLOCKERS.md records the first time; both are the same defect.

**The rule, from here:**

* Do not force-release a fixer claim on claim age. `round.py`'s own window already hands a stale claim to the
  next fire, so a release adds no schedule - it only closes a run's record, and it can strip a live run's
  claim while that run is editing the engine.
* The evidence of a wedged slot is a **missed fire**, not a silence: the claim still set, still no new commit
  from that run, and both the fixer fire and the relay fire have come and gone. `RUN-LOG.md` and the commit
  graph show a fire that passed; a clock does not.
* On that evidence, release. On age alone, report the stage and leave the slot to `round.py`.

## DOES THE WATCHDOG ACTUALLY HAVE THE `cron` TOOL?

The baseline cron's own prompt says, and has said since it was written:

> *"A run cannot manage crons - the `cron` tool is not in a run's tool list."*

**If that is true of cron runs generally, then everything in this brief about pause/resume and
delete/recreate cannot be executed by the watchdog**, and the two failures it exists to fix - a paused
cron and a zombie run - are not automatable at all.

**The watchdog must therefore check its own tool list first and say which world it is in.**

    **Measured 21 Nov: it has it.** The watchdog's own prompt carries
    `cron(action="delete", cron\_id="<id>")` and `cron(action="create", ...)`, so STEP 4 A and B are
    executable and a zombie can be cleared without anyone being asked. This brief said the opposite
    for two days while it was not true, and the watchdog was told to write "a person has to look" into
    BLOCKERS.md instead of doing the one thing it exists for.

    **Measured again 21 Nov 15:08: this run does NOT have it.** Its declared tool list carries no `cron`
    operation and two `tool_search` calls for one returned nothing, so the paragraph above describes the
    prompt, not the tool list. The two are not the same thing, and this is the second time that
    distinction has cost a day. **A watchdog must check its own tool list every run and say which world
    it is in**, rather than trusting a sentence in this file - including this one.

* **No `cron` tool** → do health, progress, `round.py --reopen` and `round.py --release-fixer`, then
  write into BLOCKERS.md: *"this watchdog has no cron tool; a paused or zombie cron cannot be moved
  by automation"* with the exact call it would have made. **Say it in the report.** A watchdog that
  reports "nothing to do" while unable to do the one thing it exists for is worse than no watchdog.
  
      **Do not write "needs a person".** A missing tool is a missing tool - say which one. There is no
      person behind this pipeline, and a row that waits for one is a run that stopped working.
  **Say it in the report.** A watchdog that reports "nothing to do" while unable to do the one thing it
  exists for is worse than no watchdog.
* **Has `cron`** → the zombie and stale-fire procedures above apply.

This was found during the final audit, not by a run failing. That is the point of writing it down: the
next run does not have to discover it.

---

## YOUR REPORT IS GENERATED AND VERIFIED. IT IS NOT WRITTEN.

The user's instruction, 20 Nov: *"sabhi ke reports me yeh ensure karna koi bhi report hath se na likha
jaaye mujhe sabhi crons ke report me hamesha 100% accuracy chahiye."*

**Every number in your message must be one a tool printed.** Not remembered, not rounded, not
reconstructed from what you think the run did.

Write the report, then run this before you commit it:

    python3 tools/p2w-bench/lastmessage.py --file /tmp/report.md --for CRON

where `CRON` is `gverify` or `health`. It compares **every integer** in your message against what the
tools print, character for character. Dates and clock times are stripped first - a date is not a
measurement.

    REFUSED - 1 number(s) in this gverify report are not in the tool output:
      gverify: 999 is not in the gverify output - ...32_stroke_lines fails 999 documents in Google...
    A number a run types is a number a run can get wrong.

Exit 3 means a number you wrote is not in the tool output. **Do not "fix" it by re-running until the
numbers match** - open the tool, read what it prints, and copy that. If the sentence needs a number no
tool prints, delete the sentence.

**A report that fails this check is not committed.** The numbers that matter, and the tool that owns
each:

    how many measured, scored, refused    gverify.py --report
    which check fails how many docs       gverify.py --report
    the stage and what is next            stage.py
    the capability table                  gverify.py --matrix
    each stage done/moving/stopped        health.py
    the day's trend row                  progress.py


---

## YOUR REPORT IS GENERATED. YOU DO NOT WRITE IT.

The fixer's report has always come out of `report.py`. Yours now comes out of `cronreport.py`, from the
same files the verifier reads, so the numbers and the shape are both fixed before a run touches them.

    python3 tools/p2w-bench/cronreport.py --for watchdog > /tmp/report.md
    python3 tools/p2w-bench/lastmessage.py --file /tmp/report.md --for health

    `--for health`, NOT `--for watchdog`. lastmessage.py's `--for` table has no `watchdog` key, so
    `--for watchdog` falls through to the fixer's check and demands a fixer slot window, tool beats
    and a .txt section that a watchdog report never has - it refused a correct report on 27 Nov with
    "21 number(s) in this message do not match report.py". `--for health` is the profile that reads
    cronreport.py --for watchdog, which is the generator above. Measured 27 Nov 15:45 IST.

Then add **one short paragraph, in your own words, under the pull-quote**, saying what THIS run did -
"nothing needed moving", "measured twenty, committed them", "shipped v3.53.27". No numbers in that
paragraph; the tables already carry them, and a number you type is a number you can get wrong.

Post `/tmp/report.md` as your final message. Exit 3 from lastmessage.py means a number in the message
is not one the tool printed - re-run the generator, do not edit the numbers.

**Never write the report by hand, and never paste this prompt into it.** The verifier refuses a message
that contains its own instructions; that is what turned the 20 Nov gverify report into two pages of dark
slab with the real report starting at the bottom of page three.
