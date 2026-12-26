# 26 DEC — a `git pull --rebase` over this run's own beacon commit reverted `RUN.json` to the DEAD run's record

**Run:** fixer, 26 Dec 15:26 UTC slot. **Found by** reading the numbers the report printed about
itself, not by reading code.

## What happened

The run's claim reset `RUN.json` correctly: the beacon commit `e8d447559` carries

    "started_ts": 1798299052.9133909, "started": "21:00", "attempts": 0, "agents": []

Then `git pull --rebase origin main` (origin had moved by the watchdog commit `0f16947c5`) replayed
the beacon commit, and the replayed commit `fdd361ab7` carries **only** `TRACE.md`. The committed
`RUN.json` after the rebase is the dead predecessor's record:

    "started_ts": 1798295481.7008064, "started": "20:01", "attempts": 2,
    "agents": ["defeA-01", "defeB-02"]

So `report.py` printed `slot 20:01 → running IST · 1h 32m` and listed `defeA-01` / `defeB-02` as
this run's subagents, and the release guard reads exactly those two fields.

## Why the window exists

`claim()` commits **only** `ROUND.json` (`git add tools/p2w-bench/ROUND.json`). The reset that
`_run_record("start")` writes to `RUN.json` therefore sits uncommitted until the next
`round.py --heartbeat` commits it as part of the beacon. Any rebase inside that window — and a claim
is exactly when origin tends to have moved — can drop it.

## What was done about it, this run

Nothing was changed in the tool. The record was repaired to the values the tool itself had written
(`started_ts 1798299052.9133909`, `started 21:00`, `attempts 0`, `agents []`), the two agents were
re-recorded with `round.py --agent defeA-02` / `defeB-03`, and `report.py`'s self-check then read
**"every field agrees with its second source"**.

## The change that would close it (not made this run — no engine file, one line)

Make the claim commit `RUN.json` with `ROUND.json`: `git add tools/p2w-bench/ROUND.json
tools/p2w-bench/RUN.json` in the claim's push. That is the commit that already carries the claim, and
a run's own start record then cannot be reverted by a later rebase.
