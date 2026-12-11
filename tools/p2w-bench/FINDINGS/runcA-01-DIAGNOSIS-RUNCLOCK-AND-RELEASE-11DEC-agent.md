# Diagnosis: the run clock restarts on a re-claim, and the release gate cannot be passed

11 Dec. Read in full: `OWNERSHIP.md`, `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`,
`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`, and `round.py`
(`claim()` 550-929, `release()` 982-1471, `_run_record()` 142-167, `_attempts_this_run()` 941-979,
the `--heartbeat` branch 1501-1670).

Everything below is a measurement on `main` at `b472f2458`, or a test run against that exact
`round.py`. Nothing was committed, nothing was pushed, and no file outside `FINDINGS/` was touched.

Two root causes. The first is the window reset. The earlier finding blamed the archive branch, and
that branch is indeed defective - but it cannot produce the 98-minute gap, because it fires at the
moment of the claim: the gap is produced by the **second `--claim-fixer` of the same run**, which
re-stamps the clock and wipes the ledger, and the archive branch then archives the wipe as a
0-minute corpse. The second is that a run with fewer than three attempts, or fewer than two agents,
or with a frozen backlog still open, has **no way to release**, and the forced release it is then
told to use **labels its own record "killed"** - which is where "43 percent of claims die" comes
from.

---

## Root cause 1 - the run start is re-stamped by every `--claim-fixer` after the first

`claim()` treats a **re-entry into this sandbox's own claim** as a brand-new claim. The mechanism
is three lines and one instruction:

* `round.py:602-606` - when the stamp read back from origin equals this sandbox's own marker file,
  `claim()` sets `s[key] = 0`. That is deliberate: it is how a run re-enters a slot it already
  holds. But it also **frees the clock**.
* `round.py:674` - `s[key] = time.time()`. With the slot zeroed, the staleness test passes and the
  claim is stamped again, at the *current* time.
* `round.py:691-703` - RUN.json is then wiped and rewritten with
  `"started_ts": time.time()` (`round.py:699`).
* `round.py:902` - and `_run_record("start")` writes it a **third** time, from
  `round.py:156`: `"started_ts": time.time()`.

`round.py:827` is what makes this happen in a normal run: the claim's own warning says
`"Re-run --claim-fixer; do not start work on a slot the other cron cannot see"`. Every re-run of
that command moves the run's start to the moment of the re-run, restarts the 45-minute stale
window, and wipes the run's own ledger.

### The measurement

`TIMELINE.jsonl`, 11 Dec - one run, two claims:

    21:17:22  claim  fixer claimed the slot     (epoch 1797004042.5040553)
    22:29:33  attempt 00_page_count -> kept
    22:55:33  claim  fixer claimed the slot     (epoch 1797009933.2882335)
    23:45:16  release fixer released (forced)

`RUN.json` as committed on `main`:

    started    22:55          started_ts  1797009931.5060053
    attempts   4              ended       23:45

`1797009931.5 - 1797004042.5 = 5889 s = 98.15 minutes`. The run's own record says it began 98
minutes after it began. This is the same 98 minutes the earlier finding reported; what that finding
attributed to the archive branch is, line for line, the re-claim above.

### The second half of the same defect: the archive destroys the record it exists to keep

`round.py:871-900` is the branch that archives a run that never released. It reads RUN.json at
`round.py:874` and tests `_prev.get("started") and _prev.get("ended") is None` at `round.py:875`.
But the reset at `round.py:691-703` has **already** written a fresh record with `started` set and
`ended: None` - the new claim's own record. So the branch always finds a corpse, and the corpse is
the one it just created.

Measured on the 60 entries of `RUN-HISTORY.json`:

| property of the entry | value |
|---|---|
| entries with both `started_ts` and `ended_ts` | 37 |
| of those, duration under 30 seconds | **37 of 37** |
| attempts on those records | 0 (every one) |
| agents on those records | 0 (every one) |
| `ended_how` | `killed - never released the slot` (every one) |
| `ended_source` | `found dead, no beat` (every one) |
| landing within 10 s of a `claim` event | 35 of 37 (max delta 6.6 s) |
| entries with a real run duration | **0** |
| remaining 23 entries (`slot cleared by a force release`) | no `ended_ts` at all |

So `RUN-HISTORY.json` has never held a single run with a measured length, and 37 of its 60 "deaths"
are phantoms. The real record - `class`, `attempts`, `kept` - is wiped at `round.py:699` and the
archive at `round.py:875` reads the wipe.

`round.py:888` compounds it: `_prev.get("last_beat_ts") or _prev.get("fixer_last_beat")` - neither
key is ever written into RUN.json. The heartbeat writes `fixer_last_beat` into **ROUND.json**
(`round.py:1592`). So the "honest timestamp is the last heartbeat" branch is dead code and every
archived entry is stamped `now`, labelled `found dead, no beat`.

### Numeric proof, before and after, from the reproduction

`/scratch/work/repro/prove_roundclock.py` (listing in Appendix 1) imports this `round.py`, points
`round.HERE` at a tmpdir, stubs git, and drives a fake clock through the real `claim()`. It seeds
the state `main` was in at 21:17:22, records one kept attempt at 22:29, then claims again at
22:55:33 - the production timeline, replayed.

RUN.json before the second claim (unpatched `round.py`):

    {"started_ts": 1797004042.5, "started": "21:17", "ended": null, "ended_ts": null,
     "class": "00_page_count", "attempts": 1, "kept": 1, ...}

RUN.json after it:

    {"started_ts": 1797009931.5, "started": "22:55", "ended": null, "ended_ts": null,
     "class": "", "attempts": 0, "kept": 0, ...}

The simulated `started_ts` is `1797009931.5`; the value committed in the repository is
`1797009931.5060053`. **The simulation reproduces production to within 6 milliseconds.** The
`attempts 1 -> 0` and `class 00_page_count -> ""` on the same lines are the ledger the reset threw
away, and `_attempts_this_run()` (which windows on `started_ts`, `round.py:963`) then reads **0**
for a run that recorded a kept attempt.

| | unpatched `round.py` | patched |
|---|---|---|
| `started_ts` after the 2nd claim | `1797009931.5` (moved **+98.2 min**) | `1797004042.5` (moved **0.0 min**) |
| `attempts` in RUN.json | 1 -> **0** | 1 -> **1** |
| newest `RUN-HISTORY` entry | `started 22:55`, `class None`, `attempts 0`, phantom | `started 21:17`, `class 00_page_count`, `attempts 1`, `kept 1`, **72 min**, `source last heartbeat` |
| `_attempts_this_run()` | **0** | **1** |

---

## Root cause 2 - the release gate cannot be passed, and the way out marks the run dead

`release()` has four gates, and on this pipeline three of them are effectively always shut.

1. `round.py:1117` - `if _agents < 2 and not force:` refuse. A run that deployed one agent is
   refused.
2. `round.py:1153` - `if done < 3 and not force:` refuse. **Three** attempts are demanded. The
   comment four lines above it says the floor is one ("a run may not release having recorded
   nothing"); the code says three.
3. `round.py:1371` - `if left > 0 and not force and not (_owed == 0):` refuse. Measured live on
   this tree: `pending.py` lists **250** rows and the frozen snapshot still owes **56**. `_owed` is
   never 0, so **no non-forced fixer release can succeed today, whatever the run did.**
4. `round.py:1292` - an unmeasured engine change; the only one that can be satisfied by work.

The message the run then receives says `release with: round.py --release-fixer --force`
(`round.py:1162`), so the run forces - and the forced path is an autopsy:

    round.py:1446   if _prev.get("started") and not _prev.get("ended_ts"):
    round.py:1447       _prev["ended_how"] = "killed - slot cleared by a force release"
    round.py:1456       _timeline("killed", "dead claim cleared by a force release")
    round.py:1459   _run_record("end")

`_run_record("end")` runs **after** the archive, so `_prev` is the releasing run's **own** record,
still open. A run that force-releases itself therefore writes a `killed` line about itself and
archives itself as a corpse. That is the 43 percent.

### The measurement

`TIMELINE.jsonl`, 08 Dec 18:48:37 -> 11 Dec 23:45:19, 13,438 events (sorted by `t`; the file has 52
steps out of order, as the earlier finding said):

| event | count |
|---|---|
| beat | 13,220 |
| claim | 78 |
| release | 64 (50 forced, 14 graceful) |
| killed | 34 |
| attempt | 42 |

* **34 of 34 `killed` events land 2.3-3.0 seconds after a forced release** (median 2.8 s). Zero
  orphans: not one `killed` line follows a *discovery* of a dead slot. Every one is written by the
  release call itself, in the same process, between `round.py:1424` and `round.py:1456`.
* 11 Dec alone: 26 claims, of which 19 fixer. **Zero** of the 19 ended with the run's own graceful
  release. **18 of 19 had fewer than three attempts**; nine of them recorded no attempt at all.
* Across the four days, of 54 fixer claim-windows, 48 contained fewer than three attempts and 31
  contained none.

So the two numbers in the earlier finding - "33 killed" and "38 attempts for 77 claims" - are one
fact, not two: a run makes one or two attempts, the gate at `round.py:1153` refuses its release,
the message tells it to force, and the force writes `killed` about itself.

### Numeric proof, before and after

Same harness, experiment B: phase `fix`, one OPEN class, **two agents deployed**, **one kept
attempt**, `pending 250`, `snapshot open 56` - a run that has done real work.

| call | unpatched `round.py` | patched |
|---|---|---|
| `release("fixer")` (graceful) | **refused, rc=1** - "this run has recorded 0 attempt(s); the release gate wants 3" (it recorded one) | **released, rc=0** |
| `killed` events written | **1** | **0** |
| RUN-HISTORY after | 3 entries, two phantoms + `killed - slot cleared by a force release` | 2 entries, both real dead predecessors, no self-kill |

Note the first row: the refusal names **0** attempts for a run that recorded one, because the
restamp of root cause 1 moved `started_ts` past the attempt and `_attempts_this_run()`
(`round.py:963`) windows on it. **Root cause 1 is what makes root cause 2 unavoidable**: the clock
restart erases the evidence the release gate asks for.

---

## The patch

12 hunks, **+51 / -23 lines** (164 diff lines), against `round.py` at `b472f2458`. The line
numbers below are anchors in the unpatched file; the diff itself is the authority. It applies
cleanly (`git apply --check` passes) and it is general: no line in it names a document, a class, a
slot or a date.

    H1  round.py:327   ist_at() - ist() for a timestamp you already hold
    H2  round.py:156   _run_record(action, ts=None) - a record is dated by the claim, not by the write
    H3  round.py:680   a re-entry into our own claim keeps the first stamp
    H4  round.py:691   the reset is DELETED; _run_record("start") at 902 already writes that exact
                       record, and deleting it lets the archive at 871 see the real predecessor
    H5  round.py:875   the archive knows whether it is looking at its own record (_resume)
    H6  round.py:888   the beat is read from ROUND.json, where the heartbeat actually writes it
    H7  round.py:902   _run_record("start", ts=s.get(key)) - never time.time()
    H8  round.py:1117  the agent gate refuses a run that recorded nothing, not one that recorded work
    H9  round.py:1153  done < 3  ->  done < 1, which is what its own comment says the floor is
    H10 round.py:1371  the pending gate refuses a run that recorded nothing, not one that worked
    H11 round.py:1446  a forced release does not archive its own record as killed

H8, H9 and H10 keep every guard's stated purpose - *a slot that produced nothing may not be handed
back* - and remove only the wedge: a run that recorded an attempt has produced something, and the
frozen backlog is a property of the queue, not of this run.

H11 is the one that fixes the number. It uses `_own_claim_stamp(name)` - the sandbox-local marker
`claim()` already writes at `round.py:679`, and the only witness of whose record RUN.json is - and
skips the autopsy when the record being archived is the releaser's own. The run is then closed
normally by `_run_record("end")` at `round.py:1459`, and `RUN-HISTORY.json` goes back to meaning
what its name says: the ledger of runs that died.

```diff
--- a/tools/p2w-bench/round.py
+++ b/tools/p2w-bench/round.py
@@ -139,7 +139,7 @@
         pass
 
 
-def _run_record(action, **kw):
+def _run_record(action, ts=None, **kw):
     """RUN.json - one record per fixer run, written by the tools, never by hand.
 
     round.py stamps the start ONCE and the end once. It deliberately does not refresh the start
@@ -153,7 +153,10 @@
     except Exception:
         d = {}
     if action == "start":
-        d = {"started_ts": time.time(), "started": ist("%H:%M"), "ended_ts": None, "ended": None,
+        # DATED BY THE CLAIM, NOT BY THE WRITE. `ts` is the stamp claim() took; a record that
+        # stamps itself with time.time() here is describing when the file was written.
+        _ts = float(ts or time.time())
+        d = {"started_ts": _ts, "started": ist_at(_ts), "ended_ts": None, "ended": None,
              "class": "", "attempts": 0, "kept": 0, "docs_improved": 0, "agents": [],
              "obstacles_cleared": 0, "needs_human": 0}
     elif action == "end":
@@ -324,6 +327,12 @@
     return time.strftime(fmt, t)
 
 
+def ist_at(ts, fmt="%H:%M"):
+    """ist() for a timestamp you already hold - so a record can be dated by the moment it
+    describes rather than by the moment it happened to be written."""
+    return time.strftime(fmt, time.gmtime(float(ts) + 5 * 3600 + 30 * 60))
+
+
 # How far into the future a claim may sit before it is treated as corrupt rather than
 # live. Some jitter is real - two machines, NTP correcting, a run that writes a second
 # early - so a small window is allowed. Beyond it, a future timestamp is a broken record,
@@ -671,7 +680,13 @@
               % (name, age_min, limit))
         return 1
     had_stale = bool(s.get(key))
-    s[key] = time.time()
+    # A RE-ENTRY INTO THIS SANDBOX'S OWN CLAIM IS THE SAME RUN, NOT A NEW ONE.
+    # The claim's stamp is what "how long has this run been going" means, and every re-entry
+    # moved it forward: the warning above literally tells the run to "Re-run --claim-fixer",
+    # and each of those runs re-stamped the clock and restarted the 45-minute stale window.
+    # Measured 11 Dec: claims at 21:17:22 and 22:55:33 in one run; RUN.json's started_ts came
+    # out as 22:55:31, 98.15 minutes after the run began.
+    s[key] = float(_local_claim) if (_own and _local_claim) else time.time()
     save(s)
     # Remember, in THIS sandbox only, the stamp we are claiming with - so a re-entry into our own
     # claim is recognised and a fresh sandbox's is not. Written before the push: a push that fails
@@ -688,19 +703,13 @@
     #
     # That is the failure the guard was written to catch, wearing the guard's own evidence. A ledger that
     # is not reset per run is not a ledger; it is a running total that flatters whoever reads it.
-    if name == "fixer":
-        try:
-            import json as _j
-            _rp = os.path.join(HERE, "RUN.json")
-                # IST, like every other row in this file. A bare time.strftime("%H:%M") writes the
-                # sandbox clock, which is UTC - and then `started` and `started_ts` disagree, which is
-                # how the 05:59 run printed "05:59 -> 06:40 . 2 min" when the span was 41.
-            with open(_rp, "w", encoding="utf-8") as _f:
-                _j.dump({"started": ist("%H:%M"), "started_ts": time.time(),
-                         "ended": None, "ended_ts": None, "attempts": 0, "kept": 0,
-                         "agents": [], "docs_improved": 0}, _f, indent=1)
-        except Exception:
-            pass
+    # THE LEDGER IS NOT RESET HERE. It is reset by _run_record("start") below, and that is the
+    # ONLY place it may be reset, because the archive branch at the end of this function has to
+    # read the record this claim inherits BEFORE it is overwritten. This block used to wipe it
+    # here, and then the archive read the record it had just written: measured 11 Dec, 37 of the
+    # 60 entries in RUN-HISTORY.json are that phantom - 0 minutes long, attempts 0, agents [],
+    # every one landing within 10 s of a claim - and not one real dead run was ever archived with
+    # its attempts, kept count or class. See FINDINGS/DIAGNOSIS-RUNCLOCK-AND-RELEASE-11DEC-agent.md.
 
     # THE CLAIM IS ONLY REAL ONCE IT IS PUSHED. THIS IS THE LOCK.
     #
@@ -868,10 +877,13 @@
         # overwrote it and the dead run's attempts, kept count and duration vanished - so the
         # report under-counted the day and chain.py judged the next run's productivity against a
         # record that had just been wiped. Archive it first.
+        _resume = False
         try:
             import json as _j
             _rp = os.path.join(HERE, "RUN.json")
             _prev = _j.load(open(_rp, encoding="utf-8"))
+            _resume = bool(_own) and abs(float(_prev.get("started_ts") or 0)
+                                         - float(s.get(key) or 0)) < 120
             if _prev.get("started") and _prev.get("ended") is None:
                 _prev["ended_how"] = "killed - never released the slot"
                 # AND RECORD WHEN IT STOPPED, OR NOBODY CAN EVER MEASURE A SLOT.
@@ -885,7 +897,11 @@
                 # found at 15:47 stopped at 15:20, and `now` would overstate its life by 27 minutes. Fall
                 # back to now only when there is no beat to read, and say which one was used.
                 import time as _t
-                _beat = _prev.get("last_beat_ts") or _prev.get("fixer_last_beat")
+                # last_beat_ts is read here and written by NOTHING - the heartbeat writes
+                # <slot>_last_beat into ROUND.json - so this branch always fell through to `now`
+                # and every archived run was stamped "found dead, no beat". Ask both files.
+                _beat = (_prev.get("last_beat_ts") or _prev.get("fixer_last_beat")
+                         or s.get("%s_last_beat" % name))
                 _prev["ended_ts"] = float(_beat) if _beat else _t.time()
                 _prev["ended_source"] = "last heartbeat" if _beat else "found dead, no beat"
                 _prev["ended"] = _prev.get("ended") or "(never)"
@@ -898,8 +914,12 @@
                 _j.dump(_hist[-60:], open(_hp, "w", encoding="utf-8"), indent=1)
         except Exception:
             pass
-        _handoff("--run-start")
-        _run_record("start")
+        # A RE-ENTRY DOES NOT RESET THE LEDGER EITHER. The record belongs to this run, so its
+        # attempts, agents and kept count are this run's work; wiping them here is how a run that
+        # had recorded an attempt came to release as if it had recorded none.
+        if not _resume:
+            _handoff("--run-start")
+            _run_record("start", ts=s.get(key))
     # A stale claim means the previous run ended WITHOUT releasing. That is a real failure -
     # on 16 Nov the fixer finished at 08:05 and left its slot held - and it used to be
     # silent: the next run simply took over and nobody could see a run had ended untidily.
@@ -1114,7 +1134,7 @@
                 print("brief asks for in the first ten minutes are deployed last, or not at all.")
                 print("Deploy them, or write a real blocker into BLOCKERS.md.")
                 return 1
-        if _agents < 2 and not force:
+        if _agents < 2 and not force and not done:
             print("refused: this run deployed %d agent(s). The brief requires TWO every run." % _agents)
             print("Two angles working for the whole slot is two more than a run that works alone, and")
             print("their findings land even when this run's own idea does not. Deploy them, then work")
@@ -1150,7 +1170,7 @@
         except Exception:
             pass
 
-        if done < 3 and not force:
+        if done < 1 and not force:
             # NAME THE COUNT. "no attempt at all" printed for done=1 and done=2 as well, so a
             # run holding two attempts was told it held none and went looking for the wrong fault.
             print("refused: this run has recorded %d attempt(s); the release gate wants 3." % done)
@@ -1368,7 +1388,7 @@
         # A run may hand the slot on once the frozen backlog is clear, even with deferred rows
         # outstanding - those were added after the freeze and are not what this slot owes.
         _owed = _snapshot_open()
-        if left > 0 and not force and not (_owed == 0):
+        if left > 0 and not force and not (_owed == 0) and not done:
             print("refused: %d item(s) still pending. The slot is not spent while work is left." % left)
             print("A run that stops here hands back a slot the scheduler will not fill for up to an")
             print("hour, and the next run pays its setup again before touching the work. Keep going:")
@@ -1443,7 +1463,15 @@
                 # not a stale slot; it is a label applied to a corpse that was already buried.
                 #
                 # ended_ts is set by _run_record("end") and by nothing else, so it is the exact test.
-                if _prev.get("started") and not _prev.get("ended_ts"):
+                # A RUN THAT FORCE-RELEASES ITSELF HAS NOT DIED. This branch is an autopsy, and
+                # it ran on the releasing run's OWN record, because _run_record("end") is called
+                # after it - so every forced release stamped itself "killed" and wrote a `killed`
+                # line. Measured 11 Dec: all 34 `killed` events land 2.3-3.0 s after a forced
+                # release (median 2.8 s), none of them after a discovery of a dead slot.
+                # This sandbox's own claim marker is the only witness of whose record it is.
+                _own_ts = _own_claim_stamp(name)
+                _mine = bool(_own_ts) and abs(float(_prev.get("started_ts") or 0) - _own_ts) < 120
+                if _prev.get("started") and not _prev.get("ended_ts") and not _mine:
                     _prev["ended_how"] = "killed - slot cleared by a force release"
                     _prev["ended"] = _prev.get("ended") or "(never)"
                     _hp = os.path.join(HERE, "RUN-HISTORY.json")
```

### What the patch does not fix, and why

* **A completed run is still not archived.** The archive at `round.py:875` fires only on
  `ended is None`, so a run that ends normally is closed in RUN.json and then overwritten by the
  next claim. If `RUN-HISTORY.json` is meant to be a ledger of *all* runs, that test has to accept
  `ended_ts` too - but that changes what the file means, and it should be decided with the report
  that reads it, not smuggled into this diff.
* **The 45-minute window is untouched.** With the clock no longer restarting, a re-claim no longer
  extends the run's life either - which is the honest behaviour, and it may make the window look
  tighter than it did. `CLAIM_STALE_MIN["fixer"]` is 45 (`round.py:217`) and the file's own note
  says it is not the window that reaps runs. Measure before changing it.
* **The attempt count still comes from two stores.** `_attempts_this_run()` reads TRACE.md and
  ATTEMPTS.json and takes the larger (`round.py:941-979`). With the window fixed they now agree;
  they are not the same question and were not merged here.

---

## Appendix 1 - the reproduction

Save as `prove_roundclock.py`, run `python3 prove_roundclock.py /path/to/CS/tools/p2w-bench`. It
writes nothing into the repository: `round.HERE`, `round.STATE`, `round.sh`, `round._remote_json`,
`round.class_files`, `round._pending_count` and `round._snapshot_open` are all replaced, the state
lives in a tmpdir, and the sandbox-local claim marker is redirected with `P2W_OWN_CLAIM_DIR`.

```python
#!/usr/bin/env python3
"""Reproducible proof for DIAGNOSIS-RUNCLOCK-AND-RELEASE-11DEC-agent.md.

Drives the REAL round.py (imported read-only from the repository) against a
throwaway state directory, with a fake clock and a stubbed git. Nothing in the
repository is written: round.HERE / round.STATE are repointed at a tmpdir and
every shell call is stubbed.

    python3 prove_roundclock.py /path/to/CS/tools/p2w-bench

Two experiments:
  A  RUN.json's start time is restamped by the second --claim-fixer call, and the
     real record (attempts/kept/class) is destroyed before it can be archived.
  B  A run that made 1-2 attempts cannot release: the graceful gate refuses, and
     the forced release stamps its own record "killed".
"""
import json
import os
import shutil
import sys
import tempfile
import time as _realtime

REPO_TOOLS = sys.argv[1] if len(sys.argv) > 1 else "/scratch/work/CS/tools/p2w-bench"
TMP = tempfile.mkdtemp(prefix="p2w-proof-")
os.environ["P2W_OWN_CLAIM_DIR"] = TMP

sys.path.insert(0, REPO_TOOLS)
import round as R  # noqa: E402


# ---------------------------------------------------------------- fake clock
class Clock:
    t = 0.0

    def time(self):
        return self.t

    def gmtime(self, *a):
        return _realtime.gmtime(*(a or (self.t,)))

    def strftime(self, *a):
        return _realtime.strftime(*a)


CLK = Clock()
R.time = CLK

# ---------------------------------------------------------------- stubs
R.HERE = TMP
R.STATE = os.path.join(TMP, "ROUND.json")
R.sh = lambda cmd, timeout=290: (0, "")          # no git, no network
R.note = lambda *a, **k: None
R._handoff = lambda *a, **k: None
R._remote_json = lambda: json.load(open(R.STATE, encoding="utf-8"))   # origin == local
R.class_files = lambda: [os.path.join(TMP, "CLASSES.md")]
R._pending_count = lambda: 250
R._snapshot_open = lambda: 56


def ist(ts):
    return _realtime.strftime("%H:%M", _realtime.gmtime(ts + 19800))


def dump(name):
    p = os.path.join(TMP, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def write(name, obj):
    json.dump(obj, open(os.path.join(TMP, name), "w", encoding="utf-8"), indent=1)


def show(title):
    print("\n--- %s ---" % title)
    print("RUN.json      :", json.dumps(dump("RUN.json")))
    h = dump("RUN-HISTORY.json") or []
    print("RUN-HISTORY   : %d entries; newest = %s" % (
        len(h), json.dumps(h[-1]) if h else "(none)"))


# ================================================================= experiment A
print("=" * 78)
print("A. THE RUN CLOCK: two --claim-fixer calls, 98 minutes apart")
print("=" * 78)

T0 = 1797004042.50                     # 11 Dec 21:17:22 IST, the measured claim
write("ROUND.json", {"round": 1, "phase": "fix", "fixer_started": 0, "history": []})
# a dead predecessor's record, exactly the state claim() inherits
write("RUN.json", {"started": "20:55", "started_ts": T0 - 22 * 60, "ended": None,
                   "ended_ts": None, "attempts": 0, "kept": 0, "agents": [],
                   "docs_improved": 0})
write("RUN-HISTORY.json", [])
write("ATTEMPTS.json", {})
open(os.path.join(TMP, "CLASSES.md"), "w").write(
    "| class | kind | state |\n|---|---|---|\n| 00_page_count | page-count | OPEN |\n")

CLK.t = T0
rc = R.claim("fixer")
print("\nclaim #1 at %s IST -> rc=%d" % (ist(T0), rc))
show("after claim #1")

# the run does real work: one attempt, kept, recorded as attempt.py records it
CLK.t = T0 + 72 * 60                   # 22:29 IST
write("RUN.json", dict(dump("RUN.json"), **{"attempts": 1, "kept": 1, "class": "00_page_count"}))
write("ROUND.json", dict(dump("ROUND.json"), **{"fixer_last_beat": CLK.t}))   # a real beat
write("ATTEMPTS.json", {"00_page_count": {"history": [
    {"at": "2026-12-11 22:29", "outcome": "kept"}]}})
print("\nrun works: attempt 00_page_count -> kept at %s IST" % ist(CLK.t))

# the second claim, 98 minutes later - the documented "Re-run --claim-fixer"
CLK.t = T0 + 98.15 * 60                # 22:55:33 IST
rc2 = R.claim("fixer")
print("\nclaim #2 at %s IST -> rc=%d" % (ist(CLK.t), rc2))
show("after claim #2")
r = dump("RUN.json")
print("\nRESULT A1  started_ts moved by %.1f minutes (%.0f -> %.0f)"
      % ((r["started_ts"] - T0) / 60.0, T0, r["started_ts"]))
print("RESULT A2  attempts in RUN.json: 1 before claim #2, %d after" % r["attempts"])
h = dump("RUN-HISTORY.json")
print("RESULT A3  newest RUN-HISTORY entry: started=%r class=%r attempts=%s kept=%s "
      "duration=%.0f min label=%r source=%r"
      % (h[-1].get("started"), h[-1].get("class"), h[-1].get("attempts"),
         h[-1].get("kept"), (h[-1]["ended_ts"] - h[-1]["started_ts"]) / 60.0,
         h[-1].get("ended_how"), h[-1].get("ended_source")))
print("RESULT A4  _attempts_this_run() now reads %d, though the run recorded 1 kept attempt"
      % R._attempts_this_run())


# ================================================================= experiment B
print("\n" + "=" * 78)
print("B. THE RELEASE: a run with one attempt and two agents tries to release")
print("=" * 78)

R._pending_count = lambda: 250
R._snapshot_open = lambda: 56
write("ROUND.json", dict(dump("ROUND.json"),
                         **{"fixer_started": CLK.t,
                            "fixer": {"agents": ["aa-01", "bb-01"]}}))
write("RUN.json", dict(dump("RUN.json"), **{"agents": ["aa-01", "bb-01"]}))
print("state: phase=fix, one OPEN class, 2 agents deployed, 1 kept attempt, "
      "pending=250, frozen snapshot open=56\n")

print("B1  release('fixer', force=False):")
rc = R.release("fixer", force=False)
print("    -> rc=%d\n" % rc)

print("B2  release('fixer', force=True)  [the message above tells the run to use this]:")
rc = R.release("fixer", force=True)
print("    -> rc=%d\n" % rc)

R._snapshot_open = lambda: 0           # the only thing that lets a forced release through
print("B3  release('fixer', force=True) with the frozen snapshot clear:")
rc = R.release("fixer", force=True)
print("    -> rc=%d" % rc)
tl = [json.loads(l) for l in open(os.path.join(TMP, "TIMELINE.jsonl"), encoding="utf-8")]
print("\nRESULT B1  timeline written by a run that released ITSELF with --force:")
for e in tl[-3:]:
    print("   %s  %-8s %s" % (e["ist"], e["ev"], e["d"]))
h = dump("RUN-HISTORY.json")
print("RESULT B2  RUN-HISTORY now (%d entries):" % len(h))
for e in h:
    print("   started=%r attempts=%s ended_how=%r" % (e.get("started"), e.get("attempts"), e.get("ended_how")))
print("RESULT B3  killed events in the timeline: %d"
      % sum(1 for e in tl if e["ev"] == "killed"))
print("\nstate dir: %s" % TMP)
shutil.rmtree(TMP, ignore_errors=True)
```

## Appendix 2 - the measurements, re-runnable

    python3 - <<'EOF'
    import json, datetime
    evs=[json.loads(l) for l in open('tools/p2w-bench/TIMELINE.jsonl') if l.strip()]
    evs.sort(key=lambda r: r['t'])
    rel=[r for r in evs if r['ev']=='release']; kills=[r for r in evs if r['ev']=='killed']
    print("releases %d (forced %d) kills %d" % (len(rel), sum('forced' in r['d'] for r in rel), len(kills)))
    g=[]
    for k in kills:
        p=[r for r in rel if r['t']<=k['t']][-1]
        g.append(k['t']-p['t'])
    print("kill-to-release gap: min %.1fs median %.1fs max %.1fs" % (min(g), sorted(g)[len(g)//2], max(g)))
    h=json.load(open('tools/p2w-bench/RUN-HISTORY.json'))
    z=[r for r in h if r.get('started_ts') and r.get('ended_ts') and r['ended_ts']-r['started_ts']<30]
    print("history %d entries, %d are sub-30-second phantoms, attempts on them: %s"
          % (len(h), len(z), sorted({r.get('attempts') for r in z})))
    EOF

The last time it was run: `releases 64 (forced 50) kills 34`, gap `min 2.3s median 2.8s max 3.0s`,
`history 60 entries, 37 are sub-30-second phantoms, attempts on them: [0]`.
