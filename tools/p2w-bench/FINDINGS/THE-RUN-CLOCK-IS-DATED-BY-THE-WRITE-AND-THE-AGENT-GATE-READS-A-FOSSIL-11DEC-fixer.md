# The run clock is dated by the write, and the agent gate reads a fossil

**11 Dec 2026 · fixer slot 00:00 IST · pipeline repair, not a document class**

Three defects in `round.py`, each measured in this run's own slot before it was touched, each fixed
without moving a single gate threshold. The gate numbers in `release()` are unchanged: `_agents < 2`,
`done < 3` and the frozen-backlog test are exactly what they were. What changed is that the stores
those gates read now describe the run they are printed against.

---

## 1. The run clock was stamped by the write, not by the claim

`round.py:156` wrote `"started_ts": time.time()` inside `_run_record("start")`, and `claim()` called
it ten seconds after it had taken the claim stamp. Measured in this slot:

```
ROUND.json fixer_started : 1797013779.30679   23:59:39   <- the claim
RUN.json   started_ts    : 1797013789.443418  23:59:49   <- the record
```

Ten seconds on a first claim. On the re-claim the same warning tells a run to make — "Re-run
`--claim-fixer`" — `claim()` sets `s[key] = 0` to free its own slot and then re-stamps it with
`time.time()`, so the whole run moves forward. Measured 11 Dec: claims at 21:17:22 and 22:55:33 in
one run, and `RUN.json` came out dated 22:55 — **98.15 minutes of a run's life missing from its own
record.** That is the user's "the fixer runs are too short", in the pipeline's own numbers.

**Fixed:** `_run_record(action, ts=None)` dates the record by the stamp the claim took
(`ist_at(ts)`), and `claim()` keeps its first stamp on a re-entry into this sandbox's own claim
(`s[key] = float(_own_stamp) if _own else time.time()`). A re-entry is the same run, not a new one.

## 2. A re-entry archived the live run as dead, and reset its attempts

The archive branch at `:875` closes a record whose `ended` is `None` as "killed - never released the
slot". On a re-entry that record is the live run's own, 98 minutes into its work. Then
`_run_record("start")` reset `attempts` to 0, and `_attempts_this_run()` windows on `started_ts` —
so a run that had recorded attempts released as if it had recorded none. That is how 43 % of claims
came to "die" without releasing, and how 77 claims produced 38 attempts.

**Fixed:** a `_resume` test (this sandbox's own claim marker against the record's `started_ts`,
within 120 s) suppresses both the archive and the ledger reset on a re-entry. The record being
archived is now the predecessor's, which is what the branch was written for.

The same branch also read `_prev.get("last_beat_ts")`, which **nothing writes** — the heartbeat
writes `<slot>_last_beat` into `ROUND.json`. So every archived run fell through to `now` and was
labelled "found dead, no beat". It now reads `ROUND.json` as well.

## 3. The agent gate read a fossil, and nothing maintained the field

`round.py:1089`:

```python
_agents = len((s.get("fixer") or {}).get("agents") or []) or \
          len((_rr.get("agents") or []))
```

`grep` finds this reader and **no writer** in `tools/p2w-bench/*.py`. `claim()` never cleared it.
Measured live in this slot, before any change:

```
ROUND.json fixer.agents : [('07:10','Pending findings triage'), ('07:24','Instrument defect check')]
this run's agents       : (two, deployed 00:02)
```

Two entries from a run seventeen hours earlier, counted as this run's. A run that deployed no agent
would have passed the "two agents" refusal on the strength of someone else's work — a gate reading
PASS while the thing it guards is absent, which is the exact failure this repository keeps naming.

**Fixed:** `claim()` clears `fixer.agents` on a fresh claim (never on a re-entry), stamps
`agents_for_claim`, and a new `round.py --agent "<title>" --role R --result "..."` writes the entry
into **both** stores — `ROUND.json` (the gate's first read) and `RUN.json` (what the brief's own
`handoff.py --agent-add` writes). `FIXER-BRIEF.md` § Subagents now names the call.

This makes the gate **stricter**, not looser: it can no longer pass on a previous run's work.

---

## What was NOT changed, and why

The agent's diagnosis also proposed demoting three release gates — `_agents < 2` → allow if any
attempt, `done < 3` → `done < 1`, and the frozen-backlog test. None of those landed. A gate that
refuses is evidence; the defect was that the numbers it read were wrong, and fixing the numbers is
the repair. If `done` still reads low after this patch, the run genuinely recorded few attempts.

## What would prove this wrong

A run that claims once, works 40 minutes, records two agents and one attempt through the tools, and
still finds `RUN.json` dated later than `ROUND.json`'s `fixer_started`, or `fixer.agents` holding an
entry it did not record. Both are one `cat` away at any release.
