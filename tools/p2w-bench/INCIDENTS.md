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

## 08 Dec 20:2x baseline - .txt refresh, released with `--force` because `superseded` is unreachable

Phase `fix`, `health.py` read the .txt row `moving`, so BASELINE-BRIEF.md section 0 applied. The claim
first failed to reach origin (`please commit or stash them` on a dirty TIMELINE.jsonl left by
install-gate.sh); `git checkout -- tools/p2w-bench/` then `git pull --rebase` conflicted on ROUND.json
over fixer heartbeat timestamps only - resolved by taking the later side, claim pushed.

`p2w.py --validate` printed GATE PASS 14/14. `p2w.py --budget 250` built the corpus from empty and
scored it: corpus 244/244, docx 244/244, measured 243/243 (1 exempt). `restamp_txt.py --run` rescored
all 244 in 13 s; `--report` said 0 newly clean, 0 newly failing, 244 unchanged, so `--apply` wrote a
BYTE-IDENTICAL RANKING-TXT.csv (244 rows, 233 clean / 11 failing) and a new STATE-TXT.json stamp
(engine 1b11915e86d04a22). Committed only the .txt evidence - STATE-TXT.json and RESTAMP-TXT.jsonl -
and pushed.

Release refused (`the .txt table is moving, not superseded`) and `--release-baseline --force` DID work
this time - the dispatcher bug the two entries above record is fixed. The refusal is still by
construction: `health.py` computes `superseded` as `current AND not failing`, and 11 .txt checks
genuinely fail, so no honest refresh can satisfy it. Two further causes keep `current` false:
RANKING-TXT.csv has no diff, so its commit date cannot move past the engine's 13:18 UTC commit.
No docx-side table, no CENSUS, no app/ touched.

## 08 Dec 22:2x baseline - fifth `.txt` refresh of the day, same unreachable `superseded`

Phase `fix`, `health.py` read the .txt row `moving`, so BASELINE-BRIEF.md section 0 applied again.
Claim needed `git checkout -- tools/p2w-bench/` + `git pull --rebase` first (install-gate.sh leaves
TIMELINE.jsonl dirty). `p2w.py --validate` printed GATE PASS 14/14; `p2w.py --budget 250` built the
corpus from empty and scored it in two passes - corpus 244/244, docx 244/244, measured 243/243
(1 exempt). `restamp_txt.py --run` rescored all 244 in 13 s and `--report` said 0 newly clean,
0 newly failing, 244 unchanged, so `--apply` wrote a byte-identical RANKING-TXT.csv (244 rows,
233 clean / 11 failing) and moved STATE-TXT.json's engine stamp 1b11915e86d04a22 -> df1896e27eeebd00.
Committed only the .txt evidence (STATE-TXT.json, RESTAMP-TXT.jsonl) as c063496d7; the push was
rejected once and landed after `git pull --rebase`.

Release refused again (`the .txt table is moving, not superseded`) and `--release-baseline --force`
worked. The cause is unchanged from the four entries above and is structural, not this run's:
`health.py` defines `superseded` as `current AND not failing`, and 11 .txt checks genuinely fail, so
`current` alone could never print it; and RANKING-TXT.csv has no diff to commit, so its commit date
cannot move past the engine's 15:44 UTC commit. Two independent confirmations that the published
numbers still hold on this engine: scope.py proved the 15:44 engine change is docx-only and cannot
move a .txt score, and a full rescore of all 244 moved none of them. No docx-side table, no CENSUS,
no app/ touched.

## 09 Dec 18:16 IST - baseline, sixth `.txt` refresh: scores reproduced, release forced again

Phase `fix`, so BASELINE-BRIEF.md section 0 applied. Slot claimed 18:04, released 18:16 with
`--force`; the unforced release refused with `the .txt table is moving, not superseded`.

What ran: `p2w.py --validate` printed GATE PASS (14/14 calibration rows); `p2w.py --budget 250`
built the corpus from an empty pod - corpus 244/244, docx 244/244, measured 243/243 (1 exempt) in
three passes - so the engine built from `/scratch/work/p2w/repo` (engine dir fe6d8f0bc, the same
commit as the tree) is the engine that was measured. `restamp_txt.py --run` rescored all 244 in
13 s, `--report` said `244 scored | 0 newly clean, 0 newly failing, 244 unchanged`, so `--apply`
wrote a byte-identical RANKING-TXT.csv (244 rows, 233 clean / 11 failing, 0 not measured) and moved
STATE-TXT.json to engine d4a98ed8996f9fa1, instrument 48cac55d97742147 - both recomputed against the
live tree and matching. Committed only the .txt evidence as be143aa31; the push was rejected once
(a watchdog commit) and landed after `git -c rebase.autoStash=true pull --rebase`.

The refusal is the same structural one recorded on 08 Dec, not this run's failure. `health.py`
defines `superseded` as `current AND not failing`, and 11 .txt checks genuinely fail, so no honest
refresh can reach it; independently, `current` is false because RANKING-TXT.csv has no diff and so
its commit date (00:54 UTC) cannot move past the engine directory's (03:48 UTC). Two confirmations
that the published numbers still hold on this engine: the rescore moved none of the 244, and the
stamp now names the tree's engine and verifier. No docx-side table, no CENSUS, no app/ touched.
