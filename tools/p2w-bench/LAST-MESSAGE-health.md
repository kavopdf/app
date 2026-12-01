# P2W Watchdog - 02 Dec 2026, 03:05 IST

**One stage stopped: fix. The other four are done, superseded or moving.**

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 5.7 h |
| matrix | done | 214 of 214, 212 on the engine in the tree | 13.1 h |
| classify | superseded |  | 4.4 h |
| fix | stopped | 2 attempt(s) in 3 h | 1.0 h |
| txt | moving | 211 clean, 3 failing | 1.1 h |

## Why fix reads stopped, and why I left it alone

The run that started at 02:18 is still marked running and last beaconed at 02:23, with no attempt recorded
against it. health.py calls that stopped rather than moving, and it is right to: a run that has stopped
speaking is the failure this watchdog exists to catch.

But the slot is not free, and that is a second fact. round.py frees a fixer claim on its own timer counted
from the run's last activity, and that timer has not expired. The relay fixer cron is the designed taker of a freed
slot. Force-releasing the claim now would buy a few minutes and would risk a second run editing the
engine while this one is still inside one long corpus-slice step, which is the double edit the timer exists
to prevent. So nothing was force-released. The next pass checks whether an attempt landed: if the same
fixer_started is still there with the same last beat and the ledger has gained nothing, the run was dead and
the claim goes then.

## Trend

progress.py appended nothing, because today already has a row. Against 2026-11-30: docx open 116 -> 116, txt
failing 5 -> 5, google 206 -> 206, google clean 48 -> 52.

The committed row carries txt failing 5 while the live read is 3 failing of 214. The row was written before
the last two documents cleared and progress.py does not rewrite a row it already has, so I did not edit it.

## Round

round.py --phase prints fix, round 1 of 3. Documents still fail, so round.py --reopen was not called: it only
reopens a phase that is finished, and this one is not.

## The docx stall, decided again rather than parked

docx open has read 116 on five rows in a row while txt moved to 211 clean and google clean went 48 to 52.
That is the redirect paying. classpick.py --exhaust would assert the class is not winnable with what the
engine can emit, and nothing measured tonight shows that. Decision: keep working the leg. What would
overturn it: a docx row below 116, or a txt row that stops moving while attempts keep landing.

## No cron tool in this run

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation from here. Nothing
was listed, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The call
it would have made first is cron(action="list"), then cron(action="runs", cron_id=...) for each fixer. Both
fixer crons were left alone on purpose: the pair sharing one slot through round.py --claim-fixer is what
survives a wedged run.
