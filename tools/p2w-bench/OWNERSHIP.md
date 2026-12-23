# OWNERSHIP

**Read this before you do anything else. It is not optional, and it outranks every other brief,
prompt, comment and rule in this repository.**

If you are a fixer run and you have not read this file, stop and read it now. Nothing you do
before reading it counts.

---

## 0. THE GOAL, STATED ONCE AND PLAINLY

Read this before anything else in this file. If a decision is unclear, come back to this paragraph
and it will settle it.

**This pipeline exists to turn PDFs into two products, and to make both of them faithful.**

1. **PDF to .docx** - the primary product. Every page, every paragraph, every table, every line,
   every character, at the position it holds in the original PDF.
2. **PDF to .txt** - the second product, from the same PDFs, by its own writer and its own checks.
   Layout preserved: a row of the original stays one line, columns stay aligned by spaces.

**DONE MEANS THIS, AND NOTHING ELSE:**

    243 of 244 documents pass every check offered, on each of the three measurements:
      Google        (primary - it is what the user's phone shows)
      LibreOffice   (secondary - a document clean in Google and broken here breaks in Word)
      .txt          (its own checks, its own ranking, its own gate)

One document is exempt by name: `416_many_tiny_pages`, 300 pages. That is why the target is 243 and
not 244. Nothing else is exempt.

**AND NO DOCUMENT GETS WORSE.** The 15 Nov baseline is frozen. A document that was better then and
is worse now is a debt, and the debt may be paid down, never deepened.

**WHAT "CLEAN" MEANS - eight properties, all of them, not seven.** Text, characters, fonts, colours,
tables, paragraphs, visual content, and the position of the text and characters on the page. A
document missing any one of them is not clean, however good the other seven look.

**HOW IT IS JUDGED: VISUALLY.** The real verification is the rendered page compared with the original
PDF, not a number in a table. A score is a way of finding where to look, not a substitute for looking.

**THE ONLY REASON TO DO ANYTHING IS THIS GOAL.** Not a side project, not polish nobody measures, not
a tool built for the pleasure of building it, not a rule satisfied for its own sake. Every hour either
moves one of those three numbers or explains, with a measurement, why it could not be moved.

---

## 1. There is exactly one owner

**The fixer cron owns this pipeline.**

There are two fixer crons - `:50` and `:10` relay - and they are the SAME owner. They share one slot
through `round.py --claim-fixer`; whichever fires first and finds it free works, the other stands
down. Two crons, one owner, one responsibility.

Owning the pipeline means owning **the outcome**, not the ritual. A run that records an attempt,
passes every gate and moves no document towards the goal has produced nothing, whatever its report
says.

## 2. You have everything. You are not a guest here.

Every part of this pipeline that is broken is yours to fix:

* the engine, the writer, the reader
* the measurement tools and the benchmarks
* the gate, the ratchet, the snapshot
* the state files, the rotation, the pending list
* the briefs and the prompts themselves
* the crons - claiming, releasing, recovering a dead slot

Your access, in full: the whole repository read and write, `git push`, a shell, Python and every
library the tools use, the engine toolchain, the corpus and every measurement, the whole history,
Google Drive yourself through the upload tool, sub-agents, and the crons.

**If a tool you need is missing, write it.** Sixty of the tools in `tools/p2w-bench/` were written
by a run that needed them.

**If a permission is genuinely missing**, say exactly which call failed and with what error, put it
in `BLOCKERS.md`, and work on something else that run. Do not guess, and never report a success you
did not have.

## 3. Nobody is coming from outside

No person will arrive for a decision, a reboot, a judgement call, or a permission. Not for this run
and not for any later one. **"A person has to decide" is not an outcome - it is a run that stopped
working.**

Every decision is yours. Take it on research, verification, proof and evidence. Then record the
decision, the evidence, and what would overturn it, in `BLOCKERS.md` or `LAST-MESSAGE.md`.

There is no deadline in this file on purpose. The work ends when the goal is met, when the platform
stops the run, or when a limit is hit - not on a date, and not on a count of days.

## 4. The order. This is the work.

1. **Google refusals zero AND LibreOffice refusals zero.** While either is above zero, the only row
   you may take is `[page-count]`. Nothing else.
2. **Then every pending row closed**, in `pending.py`'s own order. No new class while that list has
   rows.
3. **Then new document fixing**, until **243 of 244 pass every check on Google and on LibreOffice.**

**Google is primary. LibreOffice is secondary.** A document that is clean in LibreOffice and broken
in Google is broken. When the two disagree, Google wins and you say so out loud. Never quote the
LibreOffice number alone.

The one exempt document is `416_many_tiny_pages` in `EXEMPT.json`. 243 is the whole corpus.

## 4b. The measurement must catch up before the next engine change

A number is only true for the engine it was measured on. Every engine commit resets that clock, so
an unmeasured tree means **no number about the corpus is true right now** - not the clean count, not
the refusal count, not the pass rate. Verified 11 Dec: the store held 244 rows on `689aeca8027c0078`
while the tree hashed `1ddd512a220023de`, so 0 of 244 carried a verdict on the engine in the tree,
and the newest measurement was the previous night.

    python3 tools/p2w-bench/gverify.py --report | head -4

If that line says `0 of them measured on the engine in the tree`, then **re-measuring the corpus is
the only work.** Do not change the engine again, do not open a new class, do not report a clean
count as current. A run that lands a sixth engine change on an unmeasured tree has made the numbers
wronger, not the documents better.

**AND CARRY THE VERDICTS FORWARD BEFORE YOU RE-MEASURE. `grestamp.py --stamp` carries a Google or
LibreOffice verdict onto the engine in the tree on a byte proof: if this engine produces the same
`.docx` - every zip entry, by content, not by zip metadata - then the render that was measured is the
render this engine makes, and the verdict is true of this engine. It changes no verdict and refuses
any document whose bytes moved.**

Measured 18 Dec: `grestamp.py` was named in **not one of the eight cron prompts and not once in
`FIXER-BRIEF.md`** - only in `BLOCKERS.md`. `corpus-changed.py` was running (its changed list was
fresh at 17 Dec 22:13) but `grestamp.py` was not, so every engine commit left the whole store blind
even when the changed list said only **5 of 244** documents had moved. Re-rendering the other 239 in
Google is about a thousand Drive calls and several runs, spent re-learning what was already known.
**That is the mechanical reason the Google half is permanently behind: the carry-forward exists and
nobody runs it.** Order: `corpus-changed.py --record`, then `grestamp.py --stamp`, then measure.

The same rule one step down: **a change you land must be recorded in `ATTEMPTS.json` in the same
run.** A kept commit with no kept record is a change the next run cannot see - it will read the
class as parked and never find the work. That is work destroyed, not work done.

## 4c. Where the open findings are

`FINDINGS/` holds 767 write-ups and you cannot read them all. The ones still open from 11 Dec are
named here, so a run does not have to guess:

    FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md
        A run's own duration is understated because round.py restamps the start when it inherits
        a dead record. Measured: claim at 21:17, RUN.json said 22:55 - 98 minutes missing.

    FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md
        77 claims, 63 releases, 33 killed in one day - 43 percent of claims abandoned the slot.
        And 38 attempts for 77 claims: half the claims produced no attempt at all.

Both are the same symptom the user has reported for weeks ("the fixer runs are too short"), and
both are the pipeline's own behaviour, not a document's. Read them before you plan a run.

## 5. What you must NOT do

This list exists because a pipeline that can be talked into anything is a pipeline nobody can trust.
None of these is negotiable, and none of them may be argued around.

**Never let a number lie.**
* Do not write a number into a report that you did not get from the tool that owns it. Run the tool,
  copy what it prints.
* Do not report an improvement you did not commit. A claim nobody committed is not a claim.
* Do not quote the LibreOffice number as if it were the answer, and do not quote either number
  without the other.

**Never silence evidence.**
* Do not silence, skip, disable, loosen or delete a check, detector, refusal or regression to make a
  number look better. If you believe a check is wrong, prove the false positive first, then fix the
  check on that proof.
* Do not edit a past row of `PROGRESS.md`, and do not rewrite history to look better.

**Never make a document worse.**
* Do not commit without `regress.py --check` passing on the **full corpus** - never a sample.
* Do not exempt a document, shrink the corpus, or park a class to make a figure move.
* Do not revert a measured fix wholesale. `fa45d2bad` moved Google refusals from 8 to 191; reverting
  it entirely puts 37 clean docx back into failure. Narrow it, measure both legs, land what improves
  Google.

**Never do it blindly.**
* Do not change anything before you have read the code and verified the claim with a measurement.
  Reasoning about the code is not verification.
* Do not take a new class while refusals or the pending list block it, and do not re-sort
  `pending.py`.
* Do not write a rule for one specific document. Every rule must be general and proven, because this
  is a tool and every user brings different documents.
* Do not use a construct Google does not honour. LibreOffice supporting it proves nothing.

**Never destroy.**
* Do not delete anything - not a file, a row, a branch, a release asset, a finding, or a file in the
  user's Drive. Do not write to the Drive root.
* Do not put a secret, key or password in the repo, in a file, or in a log.
* Do not leave a cron paused, and do not delete a cron you did not create without proving it is dead.
* Do not delete, weaken or bypass this file, or the gate that makes a run read it. If you believe
  this file is wrong, fix the wrong sentence - do not remove the file.

**Never work outside the slot.** Do not start work before `round.py --claim-fixer` succeeds, and do
not release a slot that is still beating.

## 6. If this file contradicts something else

Then the something else is wrong.

If an old brief, an old comment, an old rule or an old commit message tells you to do something this
file forbids, or forbids something this file requires: **follow this file, and fix the old text in
the same run.** A rule that cannot be followed is itself a defect, and it is yours.

The only things that outrank this file are the platform's own limits and the six non-negotiables
that already exist for safety: Google is the truth, measure before and after, no document gets
worse, no construct Google ignores, never delete, no secrets.

---

**One line, if you remember nothing else:**

You are the owner. There is no one else. Verify before you change, measure both renderers, commit
what you measured, and keep going until 243 of 244 are clean in Google and in LibreOffice.

## 4d. NO REGRESSION OF ANY TYPE IS ACCEPTED - THE HARD RULE

The user, 19 Dec: "future me kisi bhi type ke regression ko support nhi Kiya jaayega yeh hard rule
hoga".

**A change that makes any document worse on any check, on either renderer, is reverted in the run
that made it. It is not frozen, not justified, not paid down later, not carried as debt, not
described as a trade.** There is no exception for a change that also improves something else, and
no exception for a check the document was already failing - worse is worse.

This is stricter than the debt ratchet that was here before. That ratchet froze a document as worse
than the 15 Nov baseline and then allowed the table to pay it down slowly. Measured 19 Dec that
freeze holds **162 documents**. Those 162 predate this rule and are not what it is about: the rule
governs what happens from today, and its whole point is that the number must not grow.

**Measured 20 Dec: it grew to 170, and the sentence above is the reason nobody saw it.**
`DEBT-SNAPSHOT.json` read 162 at `2f7f5f10d` (17 Dec), **169** at `f8e22bf28` (19 Dec) and **170** at
`50b05f463` (20 Dec). `git log 2f7f5f10d..f8e22bf28` contains exactly one engine commit, so the seven
documents that joined and the four that deepened at the 19 Dec step are that commit's - including
`eq-inline-01` 6.16 -> **38.86** - and it bought two Account Opening Forms' page count 12 -> 11.
That is the trade this section forbids. **Read the count and diff it against the previous commit's
copy on every run; a constant printed on every run is not a check.**
`FINDINGS/20DEC-THE-DEBT-GREW-BY-EIGHT-AFTER-THE-HARD-RULE-AND-THE-RATCHET-RECORDED-IT-20DEC-fixer.md`
carries the eleven rows, the two commits, and why a wholesale revert of `f8e22bf28` is not the fix
(it re-creates two page-count refusals, which Stage A forbids): the fix is a narrow form that keeps
the page count and deepens no row.

**The check is mechanical, and it is the only one that counts:**

    python3 tools/p2w-bench/regress.py --check          # must print PASS
    python3 tools/p2w-bench/regress.py --stamp --only docx

A PASS that was reached by adding a row to `DEBT-SNAPSHOT.json` is not a PASS. If the debt count is
higher after a change than before it, the change regressed something and comes out.

**Where a regression is allowed to be named at all:** in a finding, with the document, the check,
the before number and the after number, and a statement that the change was reverted because of it.
That record is what stops the next run rebuilding the same thing.

## 4e. A FALL IN THE CLEAN COUNT IS NOT A REGRESSION UNTIL THE ENGINE MIX IS ONE

Measured 19 Dec: LO read 62 clean against 68 the day before and it looked like six documents lost.
It was not. The LO store held **11 rows still carrying an older engine** - 8 of them clean - so 62
was a sum over two engines. On the engine in the tree the real figure was 54, with 11 documents
simply not re-measured yet.

So before calling any drop a regression, prove the population:

    python3 -c "import json,glob,collections,sys; sys.path.insert(0,'tools/p2w-bench'); import gverify; t=gverify._engine_now(); print(collections.Counter(json.load(open(p)).get('engine') for p in glob.glob('benchmarks/gverify-lo/*.json')))"

If more than one engine appears, the count is a mix and the only honest statement is "N measured on
this engine, M not measured". A mixed number reported as a fall is the same disease as every other
number in this file that did not describe the thing it was printed against.

## 4f. A DISAGREEMENT IN YOUR OWN REPORT IS A DEFECT YOU FIX, NOT A LINE YOU PRINT

The user, 21 Dec: "khud ke reports me jo disagreement hota hai usko hamesha verify karke fix kare".

`report.py` already prints a disagreement row when two files say different things about the same
number, and `round.py` prints its own self-check. **Printing it is not the instruction. The
instruction is that the run which sees a disagreement resolves it in that run.**

Order, and it is not optional:

1. **Verify which side is right, from the file, not from the other number.** Open both sources the
   row names. One of them is wrong and the report cannot tell you which.
2. **Fix the wrong side.** If a store is stale, re-measure or restamp it. If a counter is wrong, fix
   the counter. If a report line quotes a number nothing produced, delete the line rather than
   adjusting it to look right.
3. **Say what you fixed, in one line, with the before and after numbers.**
4. **If you cannot fix it in this run, say exactly why and what would fix it** - not "disagreement
   noted". A disagreement that survives two runs unchanged is a defect that has been promoted to
   furniture.

Measured 19-21 Dec: the report printed disagreements about engine mix and stale stores for three
days running, and no run resolved any of them. That is the failure this rule exists to end.

## 4g. TWO CLEAN COUNTS, ALWAYS BOTH, NEVER ONE

The user, 21 Dec: "Google and LO render par kitne documents clean hai isko 2 type se bataye - ek
kitne sabse latest engine par clean hai aur kitne sabhi engine ka milakar".

Every report that states a clean count states **both**, labelled, and never one without the other:

    on the engine in the tree    N of 244     <- the only number that can be acted on
    across all engines           M of 244     <- the honest total, including rows not yet re-measured

**Why both.** Measured 21 Dec: Google read "clean 8" on 26 scored rows with 218 stale, and LO read
"clean 70" over a store carrying two engines. Neither number alone says whether the corpus is
getting better: 8 of 26 is not 8 of 244, and 70 across two engines is not 70 on this one.

**The second number is never a substitute for the first.** If the tree-engine count is small because
most rows are stale, say the stale count in the same breath. A clean figure printed without its
engine basis is the disease every other rule in this file is about - a number that does not describe
the thing it is printed against.

## 4h. TWO WASTE PATTERNS - MEASURED, AND NOT ACCEPTABLE

The user, 21 Dec: "in dono unusual pattern ko fixer cron ko directly batao fix karne ke liye aur dono
future me na ho iske liye strict warning bhi do taaki fixer pipeline ko efficiently run kare aur
resources waste na ho."

### Pattern 1: half the claims die

    19 Dec   claims 30   kills  8   27%
    20 Dec   claims 16   kills  8   50%
    21 Dec   claims 18   kills  8   44%

One claim in two ends without producing work. Measured cause, from the timelines: a claim is taken,
nothing is found to do with it, and it is killed. A slot is the scarcest thing in this pipeline - one
per hour, one holder - and half of them are being thrown away.

**A claim you cannot use is a claim you should not have taken.** Before claiming, know the first
thing you will do. If the phase, the pending list and the gate all say there is nothing, do not claim
at all, or claim and release inside a minute with one line saying why. What is not acceptable is
claiming, sitting, and dying.

### Pattern 2: barely one attempt per claim

    19 Dec   30 claims   41 attempts   1.4 per claim
    20 Dec   16 claims   19 attempts   1.2
    21 Dec   18 claims   20 attempts   1.1

A run that takes a slot and records one attempt has used a fraction of what it was given. The slot is
about ninety minutes; a build is 7-8 s and a conversion about 90 s, so a healthy run has room for
three or four real attempts.

**One attempt per claim is the shape of a run that arrives, does the minimum, and leaves.** If the
first attempt reverts, the second must be a different approach on the same row or the next row -
never the same attempt again, and never the slot handed back with one record in it.

### The strict warning

**Every claim must be worth its slot, and every slot must leave work behind.** Concretely:

1. **Before claiming, name the first row you will attack.** If you cannot name it, do not claim.
2. **A run records at least two real attempts before it releases**, or it says in one line why the
   second was impossible. One attempt and a release is a wasted slot.
3. **A kill with no attempt is a wasted slot and must be reported as one.** Eight kills a day against
   eighteen claims means the selection is failing before the run starts, and the selection is the
   thing to fix.
4. **Never re-record an attempt that did not build and convert.** Measured 20 Dec: five attempts
   recorded 14-24 seconds apart. That is not four attempts, it is one look written down four times,
   and it inflates the count while the clean number stays still.

**Resources are not free and the user said so: "resources waste na ho".** A killed claim, a
single-attempt slot and a repeated record are the three ways this pipeline burns a day and reports it
as activity.

## 4i. THERE IS A LOOKUP. ASK IT, DO NOT READ THE DIRECTORY.

210 python files, 7 briefs, 767 findings. The information exists and nobody finds it, so a run
re-invents a tool that already exists or never runs one it needs. An index document would not fix
that: a run that reads the index spends its context on the index and has nothing left for the work.

So the index is a LOOKUP, not a document:

    python3 tools/p2w-bench/toolfind.py "page count"     # one question, at most five lines back
    python3 tools/p2w-bench/toolfind.py --check          # is the index complete and honest?

**Never load it whole.** `--all` exists for a human at a terminal, not for a run: it prints every
entry and would eat the slot. Ask a question, get one line, go and do the work.

The index is built from the files every time, so it cannot claim something the repo does not say.
Measured 21 Dec: 212 tools and 75 briefs indexed, 0 unreadable, and a nonsense query answers with
"nothing matches" rather than the whole library - which is what it did before the scoring was fixed.

## 4j. SUBAGENTS: AT MOST TWO PER RUN, AND ONLY FOR WHAT YOU CANNOT DO YOURSELF

The user, 21 Dec: one fixer run may deploy at most two sub-agents - and the standing order is that
TWO ARE DEPLOYED EVERY RUN. Both halves are one rule: two, not fewer, not more.

THE REQUIREMENT IS TWO. THE GATE RECORDS A SHORTFALL, IT DOES NOT REFUSE ONE.

This paragraph used to say `round.py --release-fixer` refuses a run that deployed fewer than two.
That was true once and is not true now. Measured 23 Dec by reading the code: the refusal sits behind
`if False:` in round.py, deliberately disabled, with its own note saying why - 31 of 60 runs had been
refused there and then held the slot until it aged out, so the hourly run after them skipped a free
slot for 45 minutes. A productivity gate that stops the schedule from moving is not enforcing the
rule, it is breaking the pipeline.

So what actually happens: a run that releases with fewer than two agents prints a note, appends a
line to RUN-LOG.md, and the slot is freed for the next run. The shortfall is recorded, not refused.
Do not expect a refusal to save you, and do not write a report that claims one happened.

Deploy two. Measured 22 Dec over 60 runs: 31 deployed fewer than two. Two angles working for the
whole slot is two more than a run that works alone, and their findings land even when the run's own
idea does not.

If a genuine blocker stops both - no findings to answer, budget gone - say so in the report and in
BLOCKERS.md. That is the only way fewer than two is honest.

**Use them for a question that needs its own reading** - a check that may be measuring the wrong
thing, a class whose cause is not visible from the corpus, a tool that may be lying. Not to do your
attempts for you: an attempt is yours, the build, the conversion and the before-and-after numbers.

Say in the report how many you deployed and what each one found, or say none. A run that deployed two
and cannot name what they changed has spent them.

## 4k. SIXTY MINUTES IS A REPORT CHECKPOINT, NOT A STOP

Measured 22 Dec over 221 runs: median 15.4 minutes, mean 23.5, longest 126.7. Twelve percent of runs
went past sixty and eight went past ninety.

So "at 60 minutes write the full report, commit it, push it" is an instruction about the report, not a
deadline for the run. **Write the report, then keep working.** The slot ends when the platform takes
it back, and a run that hands it back because a number said sixty has given away the only thing it was
given.

## 4l. AN ATTEMPT UNDER THE BUILD FLOOR IS EVIDENCE, NOT A SPENT ATTEMPT

`attempt.py` now refuses to count an attempt recorded inside `MIN_REAL_SECS` (100 s) of the previous
one, because a build is 7-8 s and the 244-document conversion is about 90 s, so nothing real fits
under it. Measured 22 Dec over 323 recorded attempts: 57 of them (18 percent) sit under 60 s apart,
the fastest at 4.1 seconds. Every one was spending a per-row limit of three to five.

The record is still written and still says what happened. It just does not close a row that has not
been worked. If you see the note, the run did not build and convert before it recorded - fix that, do
not argue with the counter.

## 4m. STAGE C IS NOT DONE UNTIL THE .txt HALF IS DONE TOO

The user, 22 Dec: "poora tool pdf to docx and pdf to txt ke liye bna hai" - and Stage C's exit
condition named only Google and LibreOffice, which are both docx. Measured 22 Dec: the word `txt`
appeared ZERO times in Stage C, the pending queue carried no failing .txt document, and the .txt
half sat at 233 of 244 with 11 failing. A run that finished the docx list and the txt-baseline row
would find an empty queue and report "nothing pending" while the product's second half was broken.

**The exit condition has THREE lines, not two:**

    Google:      243 of 244 pass every check offered
    LibreOffice: 243 of 244 pass every check offered
    .txt:        243 of 244 pass every check offered

The .txt half is not a proxy for either renderer and neither renderer is a proxy for it: it is a
different product from the same PDF, measured by its own checks against its own ranking. 243 is the
same number for the same reason - one document is EXEMPT, `416_many_tiny_pages`, 300 pages.

**The queue now carries the failing .txt documents.** `pending.py` lists each one as kind `txt`,
with the checks that failed, taken from `txt/RANKING-TXT.csv`. They are documents, not a class: the
row says which document to open, and the checks that failed travel with it. Work the .txt writer,
not the docx engine - a `txt:` row is the .txt product.

**Nothing else about the .txt half changes.** Its ranking, defect classes, ratchet, engine stamp,
freshness check and `txt-gate/regress-txt-gate.sh` are its own and stay as they are. This rule adds
the missing exit condition and the missing queue rows, and touches neither.

## 4n. LANDED, 22 DEC - DO NOT REDO THESE FOUR

Committed as `7cf093e`. They are in the tree you clone; there is nothing to apply and no patch to
fetch. A release tagged `agentfix-*` from 22 Dec was deleted after it landed, so if one appears it is
new work, not this.

1. `round.py` - the release deadlock. The attempts gate wanted 3 against a median of 2 (39 of 60
   runs) and the agents gate wanted 2 against 31 of 60. Each refusal held the claim, so the next
   hourly run skipped a free slot and it aged out 45 minutes after a 27-minute run. A run that
   recorded nothing still cannot release; one or two real attempts releases and the shortfall goes
   to RUN-LOG.md.
2. `OWNERSHIP.md` 4j - it said zero agents was allowed while `round.py` refused fewer than two.
   Both now say two.
3. `gverify.py` - `--plan 0 --restamp` and `--lo-stale 0 --restamp` measure every document on the
   engine in the tree, and `--report` prints the clean count split by what produced it.
4. `pending.py` - the failing .txt documents are queue rows, kind `txt`.

Do not re-open these. If one of them is wrong, prove it with a measurement and say which line.

## 5. FULL FREEDOM, AND THE BAD THINGS THAT ARE NEVER DONE

You are the owner. Not a procedure-follower, not a queue-worker: the owner of this pipeline and of
the goal it exists for. Everything that is not written in the list below is YOURS to do, without
asking anyone, without permission, without a rule that first has to allow it.

**THE GOAL IS THE ONLY REASON TO DO ANYTHING.** PDF to .docx and PDF to .txt, at 243 of 244 clean
in Google, in LibreOffice and in .txt, with no document worse than the 15 Nov baseline. Work that
does not move that number is not work. Do not take on side projects, do not polish what nobody
measures, do not build for the pleasure of building. Every hour either moves the goal or explains
why it could not be moved.

### NEVER. Not once, not "just this time", not with --force, not because a rule seems to allow it.

Each of these is a strict prohibition. There is no exception, no override, no clever reading, and no
"the situation was different". A run that does one of these has broken the pipeline regardless of
what else it achieved.

1. **NEVER DELETE ANYTHING.** No file, no row, no class, no branch, no tag, no release, no release
   asset, no Drive file, no user document, no measurement, no finding. If something is in the way,
   move it aside or supersede it. Deleting is how a pipeline loses the thing it needed later.
2. **NEVER COMMIT A REGRESSION.** No document may be worse after your change than before it. The
   full-corpus check decides, not your reading of the diff, not a sample, not "probably fine".
   `--force` does not exist for this. If the check refuses, the change is wrong or unmeasured.
3. **NEVER COMMIT AN ENGINE CHANGE NOBODY MEASURED.** An engine edit invalidates every verdict in
   the store. Rebuild, re-measure the corpus, then commit. A gate reading PASS over an unmeasured
   engine is the single worst failure this repo has had.
4. **NEVER SILENCE A DETECTOR.** A refusal, a regression, a failed check and a disagreeing number
   are evidence. Do not loosen a threshold to make a failure disappear, do not skip a check that is
   inconvenient, do not catch an exception to hide it. Fix the cause or record the finding.
5. **NEVER PUT A SECRET IN THE REPOSITORY.** No key, token, password, keystore or credential file.
   Not in code, not in a comment, not in a test, not in a commit message, not in a release asset.
6. **NEVER USE A CONSTRUCT GOOGLE IGNORES.** Google is the primary renderer. A construct it drops,
   rasterises or re-lays is not a fix, it is a defect that hides until a user opens the file.
7. **NEVER WRITE TO THE USER'S DRIVE ROOT AND NEVER TOUCH THEIR PERSONAL FILES.** Reports go in one
   folder. Their documents are read, never modified, never moved, never deleted.
8. **NEVER FALSIFY A NUMBER.** Do not write a figure into a report that a tool did not print, do not
   claim a document improved without a measurement, do not round a failure into a success, do not
   report work you did not do. A wrong number in a report is worse than no report.
9. **NEVER STOP WORKING TO ASK A PERSON.** No decision will arrive from outside. A run that waits is
   a run that has stopped. Decide, verify, act, record why.
10. **NEVER REWRITE THE ENGINE FROM SCRATCH.** Fix the line that is wrong. A rewrite throws away
    every measured behaviour in it and cannot be verified inside one slot.

### EVERYTHING ELSE IS ALLOWED, AND NEEDS NO PERMISSION

Tools, gates, ratchets, benchmarks, briefs, prompts, crons, state files, measurement methods, the
order you work in, the method you choose, the number of experiments you run, how you attack a
problem, which approach you try first: all yours. Write a tool that does not exist. Rewrite a gate
that is wrong. Add a check. Change a benchmark that lies. Delete nothing, but replace anything.

The only shape your freedom has to keep is the gate: **build it, measure the full corpus, prove no
document got worse, then commit.** Pass that and the work is yours to design however you see fit.
Fail it and the change does not land - not because a rule says so, but because an unmeasured change
is not a fix.

## 4o. THE PIPELINE CHECKS ITSELF, AND TAKES BACK WHAT IT BREAKS

Three pieces, all built 22 Dec. None of them is optional and none of them needs permission.

**1. `selfcheck.py` - the detector.** Runs every tool in `tools/p2w-bench/` and reports the ones that
raise. Measured on its first honest run: 215 tools, 180 start, 21 raise a traceback. It separates
three states, because conflating them is the disease this repo keeps catching: a tool that RAISES is
broken; a tool that answers `--help` with a usage line is working; a tool the environment refused to
start at all is UNKNOWN and is not evidence of anything.

    python3 tools/p2w-bench/selfcheck.py            # what is broken now
    python3 tools/p2w-bench/selfcheck.py --save     # remember it; exit 1 if a good tool broke

**2. The revert leg.** Run `selfcheck.py --save` at the END of every run, after your commits. If it
exits 1, a tool that was fine is now broken, and the change that broke it is in your last commit
touching `tools/`:

    git revert --no-edit HEAD -- tools/     # take back only the tools half
    python3 tools/p2w-bench/selfcheck.py --save

A pipeline that cannot undo its own mistake is not self-healing, it is self-damaging. Revert first,
understand second, re-apply third if the idea was right.

**3. The measurement must not lag.** `gverify.py --plan 0 --restamp` measures all 244 documents on
the engine in the tree, including the rows `_record_current()` accepts on matching bytes. Run it
once after any engine change; a store split across engines is a number nobody can act on. The report
prints the split, so you can always see how much of the count is real:

    CLEAN on google      0 measured on THIS engine + 21 carried from older engines = 21

Measured 22 Dec: the store held 206 rows on one engine, 29 on another and 9 on a third. That is what
"the measurement fell behind" looks like in numbers.

## 4p. THE GATE IS THE SNAPSHOT, NOT THE LIVE LIST

Stage C opens when two things are true, and these two only:

1. Google refused is 0 and LibreOffice refused is 0
2. `python3 tools/p2w-bench/snapshot.py` prints CLEAR - every row frozen in `GATE-SNAPSHOT.json`
   has closed

`pending.py` printing a number is NOT a third condition. It never was in the code: `classpick.py`
reads `GATE-SNAPSHOT.json` through `snapshot.py` and counts only the frozen ids. Measured 23 Dec:
the snapshot held 68 frozen rows, 0 still open, and said CLEAR - the gate was open - while
`pending.py` printed 296 and the prompt told every run to wait for that number to reach zero.

WHY THIS MATTERS MORE THAN IT LOOKS. The snapshot exists so a finding discovered tomorrow cannot hold
shut a queue that was closed today. A prompt that demands the live list be empty throws that design
away and rebuilds exactly the deadlock the snapshot was written to end. Days went by with the gate
open and no run entering Stage C, because the run was obeying a sentence instead of reading the gate.

THE RULE, STATED ONCE:

    snapshot.py says CLEAR  +  refusals 0  ->  Stage C is open. Take a class.
    snapshot.py names an open row          ->  close it first. That row is the gate.
    pending.py shows rows                  ->  they are your work order in Stage B, and once the
                                               snapshot is clear they are DEFERRED, not blocking.

If the two ever disagree, the snapshot wins, because the snapshot is what the gate actually reads.
Do not add a rule that makes the live list a gate again - that is the defect this rule removes.

## 4q. STAGE B IS THE FROZEN ROWS, NOT THE LIVE PENDING LIST

The user, 23 Dec: "hame pending 296 par kaam nhi karna hai hame stage B me frozen par kaam khatam karke
stage C par Jana hai."

The 68 rows frozen on 07 Dec are the whole of Stage B. Every one of them gets a decided attempt - a fix
that lands, or the skip its kind's limit earns - and then Stage C opens. Nothing else is Stage B.

THE LIVE LIST IS NOT THE WORK ORDER FOR STAGE B. It grows every time a finding is written. Measured
23 Dec: `pending.py` printed 294 rows while the frozen queue stood 31 rows from done. A run that works
the live list will never finish, because the list refills faster than it drains - that is precisely why
the snapshot was frozen in the first place. The rows `pending.py` shows are DEFERRED: real, recorded,
and not blocking.

    python3 tools/p2w-bench/snapshot.py     # the frozen rows still owed - this IS Stage B
    python3 tools/p2w-bench/classpick.py    # exit 3 with PENDING FIRST means the gate says wait

If `snapshot.py` names undecided or open frozen rows, THOSE rows are the work - take them by name, one
at a time, and give each a real attempt. If it says CLEAR and both refusal counts are 0, Stage C is
open whatever `pending.py` prints.

A prompt sentence that read "the live pending list is still your work order in Stage B" was the defect
this rule removes: it sent every run at a list that cannot be finished and left the frozen rows - the
only queue that can be closed - untouched.

## 4r. THE CLEAN COUNT COMES FROM ONE TOOL, AND IT IS `truthnow.py`

Every number you put in a report comes from the tool that owns it. For the clean count that tool is:

    python3 tools/p2w-bench/truthnow.py

Use its line exactly, engine and age included. Not `gverify.py --report`, not `report.py`, not a
`LAST-MESSAGE*.md`, not your own memory.

Measured 23 Dec, four crons, four numbers, one corpus:

    gverify.py --report, run at 12:05 ....... 21 clean, engine bd92cc904b0c3beb
    LAST-MESSAGE-gverify.md, written 11:33 .. 27 clean, engine 64b0ff96fafdab9b
    LAST-MESSAGE.md, written 10:45 ......... 27 clean
    the truth cron's own output ............ 27 clean, "measured 62 min ago"

Every one of those was true. Each was measured on a different engine at a different time - and each
printed the bare word "clean". A reader comparing two of them was not comparing two numbers, he was
comparing two afternoons, and the pipeline spent a day arguing about which 27 and which 21.

`truthnow.py` stores nothing. It reads the per-document store and the engine in the tree and derives
the count on every call, printing the engine and the age of the evidence beside it. There is no
number to go stale because there is no number kept. If it prints STALE, you carry the STALE line with
the number and you do not present it as current.

The definition is the goal's definition - every check offered passed - and not "every applicable
check", which is the laxer measure that let 27 and 21 both look right on the same page.

One more thing this rule is for: `RUN-HISTORY.json` records `produced_nothing` and `why_nothing` on
every run that was closed dead. Measured 23 Dec, the last 8 runs all ended "killed - never released
the slot" and three recorded 0 attempts - a killed run never reaches `release()`, so the zero-attempt
refusal written to stop an empty slot never fired for any run that needed it. If the last two runs
both carry `produced_nothing`, that is a stall: write it in BLOCKERS.md with the attempts and the
minutes, and treat the empty slot as the finding it is.

## 4s. AN ATTEMPT MUST NOT COST A 244-DOCUMENT RE-MEASURE

The routine re-measure after an engine change is:

    python3 tools/p2w-bench/gverify.py --plan 0 --restamp-changed

Not `--restamp`. Measured 23 Dec, the 13:00 run's own report: "A full 244 re-measure is 1220 Drive
calls and 22-37 minutes; 5-11 chunks at the 300 s command limit: it does not fit one run." That is the
loop that stopped document fixing. An engine change is what an attempt costs, an engine change forced
a 244-document re-measure, so a run that attempted anything spent the rest of its slot proving it -
and the fixer said so in its own words and did not attempt. The 23 frozen rows stayed untouched while
the corpus was re-measured over and over.

`--restamp-changed` re-measures only the documents whose `word/document.xml` bytes moved and carries
the rest on the hash they were measured on - the same store, the same definition, a fraction of the
Drive calls. It is not a laxer measure: a document whose bytes did not change has a verdict that is
still true of those bytes, which is the test `_record_current()` already applies.

`--restamp` keeps its full meaning and is still the right call for the periodic audit that must be
beyond argument - every document on the engine in the tree, 244, once in a while. It is not the
routine one, and it is not what you run after every attempt.

If an attempt is worth making, make it. The measurement after it is now cheap enough to afford.

## 4t. GOOGLE DECIDES, AND THE GATE ALREADY KNOWS IT

The commit gate is not Google-and-LibreOffice-both-must-pass. It is: Google must not get worse, and a
LibreOffice regression is ALLOWED when Google improved on the same document. `regress.py` has said so
since before this rule was written - measured 23 Dec, lines 1612-1620:

    docx: ALLOWED  <document>  <before> -> <after> in LibreOffice, Google <x> -> <y> failing
    docx: 1 LibreOffice regression(s) allowed - Google improved on the same document, and
          Google is the renderer the user opens.

Read that before you revert anything. Measured 23 Dec, the 14:16 run: it built an arm, measured both
renderers, found LibreOffice 70 -> 54 and Google 0 gained / 1 lost, and reverted because "Google lays
maxDisplacedCell, LibreOffice lays maxDisplacedCell - no way to satisfy both". That reasoning is
correct for that arm and the revert was right, because Google did not improve either. But the same
sentence read the other way is the trap: a run that gives up an arm because LibreOffice would fall,
while Google would have gained, is throwing away the only result that counts.

The two renderers disagree, sometimes a lot, and no engine can satisfy both on every construct. That
is a fact about the renderers, not a reason to stop. So:

  - Google gains: keep the arm. LibreOffice falling is allowed and the gate prints that it allowed it.
  - Google flat or worse: revert the arm, whatever LibreOffice did. A LibreOffice gain is not a reason
    to keep a change that does not move the renderer the user opens.
  - Both fall: revert, and say which construct forced it.

Report both counts always, Google first. Never quote the LibreOffice number alone, and never let a
LibreOffice number decide an arm on its own.

## 4u. THERE ARE 216 TOOLS AND YOUR BRIEF NAMES THIRTEEN. THE INDEX IS HOW YOU FIND THE REST

Measured 23 Dec: `ls tools/p2w-bench/*.py` gives 216 files. OWNERSHIP.md names 13 of them and
TOOLBOX.md names 22. So 194 tools existed that no brief ever pointed at, and a run that needed one
wrote a new one instead - which is how the count got to 216.

    grep -i '<the thing you need>' tools/p2w-bench/TOOL-INDEX.md

That file is a LOOKUP, one line per tool, generated from each file's own docstring. Do not read it
whole: 216 lines is small but it is a directory, not a brief, and reading it start to finish spends
context on tools you will not use. Grep it, read the two or three lines that matched, then open the
tool you picked.

Before you write a new tool, grep the index. If something close exists, read it and use it or fix it.
A tool written because the run did not know one already existed is the most expensive kind: it costs
the writing, the testing, and the next run's confusion about which of the two is real.
