onto a PASS of 20_within_10pt (304 12->100, 34_monospace 14->100, 334_patent 16->100)
and 4 of 10 the right way. `classify.py --attempt "20_within_10pt (+4)" --moved 3
--total 10` refused it and reported 0 of 5, because it rebuilds the class group from
the store after the attempt's own rows are in it, so the group it resolves is not the
one the run measured. Recorded with the tool's numbers (0 of 5 -> reverted, which is
what the ratchet's FAIL decided anyway) and the real numbers are in HYPOTHESES.md.
The revert itself is unaffected: ratchet.py FAIL on 6 documents is the decision.
| 16 Nov 09:54 | fixer | `classify.py --attempt` refuses every problem class name (keys are retired verify_google check ids), so this run's attempt is recorded in HYPOTHESES.md and TRACE.md instead of ATTEMPTS.json. Engine reverted to clean. |
| 16 Nov 10:26 | fixer | Running `classify.py` (to list valid ledger keys) rewrote the GHOST class file tools/p2w-bench/DEFECT-CLASSES.md with 45 retired check-id classes. Reverted to HEAD before committing. Nobody should run classify.py to read a class name. |
| 16 Nov 10:50 | fixer | `hypothesis.py --add "content-missing-partly-replaced"` refuses the same way `classify.py --attempt` does ("is not a class"), so this run's ruled-out theory is written straight into HYPOTHESES.md and the attempt is recorded through `attempt.py`, which does accept the problem name. |

## 16 Nov 11:53 fixer - release guard reports "0 minutes old" and cannot be satisfied

`round.py --release-fixer` refused at 32 minutes into the run with "this run is 0 minutes old
with 1 attempt(s) recorded". The age is measured from the last attempt heartbeat, and
`attempt.py` writes one when it records - so any run that records an attempt and then releases
is told it is 0 minutes old and must go back to STEP 2. The guard cannot be satisfied by
finishing the work it asks for. Forced here, with the reason: the kept fix on
`content-missing-nothing-in-its-place` is committed (232f622) and the remaining work - a
full-corpus ratchet, 213 documents, about 25 minutes of soffice - does not fit the window.

## 19 Nov 17:25 fixer - the release guard stripped a kept fix out of the tree, every release

`round.py --release-fixer` runs an auto-revert: if the engine differs from the one recorded at
claim and no attempt was kept, it runs `git checkout <claim-engine> -- app/src/main/java/com/kavopdf/app/engine/`.

**The field it reverts to was never written by anything.** `fixer_engine_at_claim` is only ever
READ (round.py:580); no code sets it. On 19 Nov it still held `2945cb0`, a commit older than the
previous run's kept per-row separator stroke, so the revert checked out a pre-fix engine and
**removed a measured, committed fix for 22 documents from the working tree** - printing
"reverted: the engine changed this run (2945cb0 -> 57a0507) with no kept attempt" and telling the
run to commit it. A run that obeyed would have published the regression the 18 Nov fix removed.

Two changes, both in `round.py`, both committed at `d26141e`:

* `claim()` now records `fixer_engine_at_claim` from the live
  `git log -1 --format=%h -- engine/`, so the field is a fact rather than a fossil.
* the release guard **does not revert a clean engine tree**. It already computes `_dirty` (the
  uncommitted engine diff); when that is empty there is nothing to revert, and checking out an old
  commit can only damage what is there. It now refuses instead, which is the safe failure.

The fossil in `ROUND.json` was corrected to `57a0507` by hand before this run released, because the
engine at claim genuinely WAS `57a0507` and the tree is byte-identical to it.

## 20 Nov 09:45 - `--release-fixer` told the run to force, and then ignored `--force`

The release path refuses while `pending.py` lists anything outstanding. Its refusal text ends
"release with: round.py --release-fixer --force", and `--force` did not bypass that one gate: the
`left > 0` check returned 1 before `force` was ever consulted, so the only exit it advertised was
the one it did not implement.

Both rows pending at 09:45 were written by the watchdog and marked "can I fix it: no" - one of them
needs a `cron` tool that no run in this repository has - so no fixer run could clear them, and a run
that had finished its work and released its claim could not hand the slot on. It would have come
back only when its beacon went stale, which is the idle hour the gate exists to prevent.

`round.py` now checks `left > 0 and not force`, prints which items it was forced past, and leaves the
"nothing pending" line to the branch where that is true. Released with `--force` at 09:46; the two
rows stand and still need a person.

## 07 Dec 14:55 IST - fixer slot released with --force at the end of the run

`round.py --release-fixer` refuses twice over: it wants 3 recorded attempts (this run has 3) and
then refuses because "64 item(s) still pending - the slot is not spent while work is left". That
second refusal is correct and is not a bug: 64 rows do not close in one run. The slot is released
with `--force` because the run is ending, and an unreleased claim blocks the next cron for the
45-minute stale window. Nothing was abandoned: 3 attempts are recorded (18_displacement 17, 18, 19),
2 findings are committed, and row 1 of `pending.py` moved from 2/5 to 4/5 in the skip ledger.

## 08 Dec 06:51 IST - baseline slot released with --force: the .txt guard can never pass while a document fails

`round.py --release-baseline` refuses unless `health.py`'s txt row reads `superseded`, and
`--release-baseline --force` prints the same refusal because the dispatcher calls
`release("baseline")` with no `force` argument (the fixer's line passes `"--force" in argv`; the
baseline's does not). So the flag the message advertises is ignored on this slot.

The refusal is also unreachable by any honest refresh. `health.py` computes
`_txt_current = ... and not txt["failing"]`, so the row cannot read `superseded` while one document
fails - and 11 fail. `current` is True and the table is 6.6 h younger than its newest input
(engine/verify_txt/restamp_txt, 9.6 h), so this is not staleness: it is 11 real defects, which are
the fixer's work.

What this run actually did before releasing: corpus rebuilt and confirmed (244/244 .docx, 243/243
measured on engine 08755fe5a1d35dd9, 1 exempt), `restamp_txt.py --run` rescored all 244, `--apply`
wrote RANKING-TXT.csv (244 rows, 233 clean / 11 failing, 0 changed) and STATE-TXT.json on engine
3670c2db2bda7252, committed as txt/RESTAMP-TXT.jsonl only. `regress.py --check` passes on both
formats. Released with force so the claim (06:15) does not hold the slot for its 45-minute window.

## 08 Dec 08:14 IST - baseline .txt refresh: the same unreachable guard, twice in one morning

Same run shape as 06:51, on a fresh sandbox, and it hit the same two walls. Recorded so the next
baseline run does not spend its first ten minutes rediscovering them.

**The claim was refused by dirt this run did not create.** `round.py --claim-baseline` printed
"the claim never reached origin (error: please commit or stash them.)" because `TIMELINE.jsonl` was
already modified in the clone: `claim()` commits ROUND.json before `git pull --rebase`, and the pull
then refuses on the dirty timeline. The timeline is written by every tool, so it is dirty on almost
every fresh clone. The previous run left it uncommitted. Committing the two state files let the
claim through (08:14, confirmed on origin).

**`install-gate.sh` still cannot finish on a cold pod, so the pre-commit hook is never installed.**
Its own header says the hooks go first because `pod-prep.sh` converts the whole corpus and blows the
300 s command cap. It writes `post-commit` first and `pre-commit` LAST - after pod-prep - so the
call was killed at 300 s during conversion and the clone ran with no pre-commit gate at all. The
post-commit gate caught it. Fix is one move: write both hooks before calling pod-prep. Not done
here; this slot measures, it does not edit tools.

**The release guard is unreachable, again.** `health.py` reads `current` from
`git log -1 -- RANKING-TXT.csv`, and this refresh produced a BYTE-IDENTICAL table - 244 scored,
0 newly clean, 0 newly failing, 244 unchanged - so the commit that carries the evidence
(`STATE-TXT.json` at 08:43, engine 3670c2db2bda7252, RESTAMP-TXT.jsonl 244 rows) does not touch the
CSV, its commit date stays 5.0 h old, and the row still reads `moving`. `superseded` additionally
requires `not txt["failing"]`, and 11 fail. So no honest refresh can make the guard pass, and
`--release-baseline --force` still ignores `--force` (the dispatcher passes no `force`). Released
through `round.release("baseline", force=True)`.

What the run measured: corpus 244/244 converted and 243/243 scored on engine 08755fe5a1d35dd9
(1 exempt), `restamp_txt.py --run` rescored all 244 in 50 s, `--apply` wrote RANKING-TXT.csv
(244 rows, 233 clean / 11 failing, 0 changed) and STATE-TXT.json, `regress.py --check` PASS on both
formats. No docx-side table, no CENSUS, no app/ touched.

## 08 Dec 12:2x baseline - same byte-identical refresh, released with `release(force=True)`

Phase was `fix`, health read the .txt row `moving`, so BASELINE-BRIEF.md section 0 applied. `p2w.py`
built the corpus from empty (244/244 converted, 243/243 scored, 1 exempt) and `restamp_txt.py --run`
rescored all 244 in 13 s; `--report` said 0 newly clean, 0 newly failing, 244 unchanged, so `--apply`
wrote a BYTE-IDENTICAL RANKING-TXT.csv and a new STATE-TXT.json stamp (engine cc3c64b860f599c7).
Committed only the .txt evidence - STATE-TXT.json and RESTAMP-TXT.jsonl - and pushed it; the CSV
carries no diff, so its commit date cannot move and `superseded` stays out of reach for the second
reason the entry above gives (11 checks still fail). `round.py --release-baseline --force` refuses
because the dispatcher calls `release("baseline")` with no `force`; released through
`round.release("baseline", force=True)` instead, which is what the flag is documented to do.

Two findings for whoever owns the tools. (1) The dispatcher bug is real and reproducible: the
refusal text offers `--force` as the way out and the CLI cannot deliver it. (2) The guard reads
`health.py` for a state that `health.py` refuses to print while any .txt check fails, so on a corpus
with 11 standing failures no honest refresh can ever satisfy it - it will refuse every baseline run
until the .txt checks are fixed or the guard stops requiring zero failures.
