# P2W Watchdog - Run Report

**02 Dec 2026 · 18:12 IST**

> **1 stage(s) stopped: fix** - and it is a beacon left behind, not a wedged slot.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 2.6 h |
| matrix | done | 214 of 214 (212 on the engine in the tree) | 28.3 h |
| classify | superseded | | 0.6 h |
| fix | **stopped** | 1 attempt(s) in 3 h | 2.1 h |
| txt | moving | 211 clean, 3 failing | 4.6 h |

## Trend

| | 2026-12-01 | 2026-12-02 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **3** | -2 |
| Google measured | 206 | **206** | no change |
| Google clean | 52 | **52** | no change |

## What this pass found

**The fix row is a window, not a wedge.** RUN.json shows the run that started at 17:23 ended at 17:34 having recorded no attempts and deploying no agents. release() clears the claim but leaves the beacon behind, and health.py reads that beacon for the length of its own stale window - so a stage whose slot is free still prints stopped. The claim is free both locally and on origin, and the next fixer fire takes it. Nothing was released and nothing was reopened: the phase is fix, so --reopen refuses, and a second force release would push a commit that changes no state.

**Five days of .docx at 116.** The .txt half moved today (5 to 3 failing). The .docx number has not, and the cause is measured and already in BLOCKERS.md twice: rank.py will not publish below 212 of 212 scored, the pod falls short because the expensive documents get no soffice render inside the run's budget, and the same documents rendered on the same engine earlier today. That is the render budget, not the engine and not the class.

**Decision, STEP 5 - the stall is past a day.** The approach is wrong, not the class. A whole-corpus docx re-measure inside a single fixer slot cannot reach 212, so every docx landing attempt is spent and returns nothing. What replaces it: the expensive documents get a slice of their own, whose only job is to reach 212 of 212, and the next docx change then lands through the existing gate. The class was not exhausted - it holds an open lead and a measured improvement - and rank.py's floor was not lowered, because that would let an unmeasured change land.

**Throughput is the number to watch.** Of the recent RUN-HISTORY records, most ended without releasing the slot and several recorded no attempt at all; health.py reads 1 attempt in 3 h against the fixer's own floor of 1.5 an hour. The relay cron recovers every wedged slot, which is the pair working, but the attempt rate is roughly half what the fixer's instrument calls acceptable.

**No cron tool in this run.** No cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. Both fixer crons were left alone: the pair sharing one slot is what survives a wedged run, and deleting one puts the silent-dead failure back.

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py, round.py --phase and status.py.
* Appended nothing to PROGRESS.md - today already has a row, and no past row was edited.
* Wrote the finding and the STEP 5 decision into BLOCKERS.md.
* Touched nothing under the engine; verify_google.py, verify_txt.py, regress.py and progress.py are unmodified; stage.py --set was not called.
