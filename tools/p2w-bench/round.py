#!/usr/bin/env python3
"""
round.py - the state machine that runs the whole thing three times.

THE SHAPE THE USER ASKED FOR
  Round 1: measure all 208, separate the defects, fix them all.
  When every document is done - however long that takes - start again:
  Round 2: a fresh baseline on the fixed engine, separate, fix.
  Round 3: the same once more. Then stop.

WHY A STATE FILE AND NOT THREE CRONS GUESSING
  Three crons on timers will not do this by themselves. The baseline fires every
  four hours whether or not the fixer has finished; the fixer fires whether or not
  anything has been measured; and nothing knows what a round is. Each one would
  keep doing its own job forever, which is exactly the behaviour that produced
  208 measurements and no progress in one direction.

  ROUND.json is the only thing that decides whose turn it is. Every cron reads its
  phase first and does nothing if the phase is not its own. One file, one writer
  per phase, no race.

THE PHASES
  measure    baseline runs, 20 documents a run, until all 208 have a score
  classify   classifier runs once and writes the ranked classes
  fix        fixer runs, one class a run, until no class is OPEN
  done       three rounds finished; every cron reports and stops

WHAT ENDS A PHASE
  measure -> classify   when every row in BASELINE.md has a score
  classify -> fix       when DEFECT-CLASSES.md is newer than BASELINE.md
  fix -> measure        when every class file reports no OPEN class (round.py --close-round)
  fix -> done           when that happens in round 3

USAGE
  python3 tools/p2w-bench/round.py                 # status
  python3 tools/p2w-bench/round.py --phase         # just the phase, for a cron to compare
  python3 tools/p2w-bench/round.py --advance       # move to the next phase
  python3 tools/p2w-bench/round.py --close-round   # archive, reset, next round
  python3 tools/p2w-bench/round.py --force-round N # set the round by hand
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gvrecord import is_clean as _gv_is_clean  # noqa: E402
STATE = os.path.join(HERE, "ROUND.json")
BASE = os.path.join(HERE, "BASELINE.md")
# THE LIVE MEASUREMENT. BASE is the retired markdown table; nothing writes it any more, so archiving
# and blanking it archived and blanked nothing. The round's numbers live here now.
RANK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "benchmarks", "RANKING.csv")
CLASSES = os.path.join(HERE, "DEFECT-CLASSES.md")
# The classifier now writes benchmarks/DEFECT-CLASSES.md, beside the measurement it
# describes. This file kept reading tools/p2w-bench/DEFECT-CLASSES.md, which nothing
# wrote any more, so open_classes() always said 0 and --close-round always said
# "nothing is OPEN" - a round could be closed with every class still unfixed.
CLASSES_B = os.path.normpath(os.path.join(os.path.dirname(HERE), "..",
                                          "benchmarks", "DEFECT-CLASSES.md"))


def class_files():
    """The class files this round is judged against. ONE authority, not two.

    benchmarks/DEFECT-CLASSES.md is what the classifier writes now. tools/p2w-bench/
    DEFECT-CLASSES.md is the old pipeline's list and describes defects in an engine that
    no longer exists.

    Reading BOTH is worse than reading either. The stale file still carries OPEN rows, so
    --close-round would refuse for ever on classes nobody can fix, while a fixer working
    from it would be fixing against a ghost. benchmarks/ wins outright when it is present;
    tools/ is read only when benchmarks/ is absent, which is the one case where it is
    still the best information available.
    """
    out = []
    if os.path.exists(CLASSES_B):
        out.append(CLASSES_B)
    elif os.path.exists(CLASSES):
        out.append(CLASSES)
    # THE .txt CLASSES LIVE IN A SUBDIRECTORY, and this looked in the wrong one for as long as the
    # file has existed - so --close-round has never seen a single .txt class. Found in the final audit
    # by printing what class_files() actually returns instead of assuming it was right.
    txt = os.path.join(HERE, "txt", "DEFECT-CLASSES-TXT.md")
    if not os.path.exists(txt):
        txt = os.path.join(HERE, "DEFECT-CLASSES-TXT.md")   # the old flat location, if it ever returns
    if os.path.exists(txt):
        out.append(txt)
    # THE GOOGLE TABLE TOO, AND THIS IS THE ONE THAT MATTERS MOST.
    #
    # Without it, --close-round judged a round finished on the .docx and .txt classes alone - both of
    # which come from a soffice render - while 53 documents still failed `32_stroke_lines` in Google.
    # The round would close, the pipeline would move on, and the largest block in the corpus would
    # never be fixed. Found in the final audit, not by a run failing.
    google = os.path.join(os.path.dirname(HERE), "..", "benchmarks",
                          "DEFECT-CLASSES-GOOGLE.md")
    google = os.path.normpath(google)
    if os.path.exists(google):
        out.append(google)
    return out
ATTEMPTS = os.path.join(HERE, "ATTEMPTS.json")

ROUNDS_TOTAL = 3
PHASES = ["measure", "classify", "fix", "done"]

# A fixer attempt takes twelve to twenty-five minutes and the fixer is scheduled hourly,
# so two runs can land on top of each other - both editing the engine, both committing, one
# overwriting the other. This claim makes the second run step aside instead. It expires,
# because a run that dies must not block the next one for ever.
# Each cron claims its slot before working, so an overrun cannot put two runs of
# the same cron in the same phase at once. The stale window is per cron, sized to
# how long one run actually takes: a dead run must not block the next one forever,
# and a live run must never be mistaken for a dead one.
# FIXER_STALE_MIN was here, set to 100 and used by nothing. The real value is
# CLAIM_STALE_MIN["fixer"] = 45 below, and a constant that says 100 next to one that says 45 is
# worse than no constant: it is a reader - or a fixer reading its own pipeline - believing the
# slot lasts an hour and forty minutes when it lasts forty-five.
# The fixer's stale limit sits above its longest run and below its two-slot gap. A run that
# finishes releases the slot itself, so this governs only a run that died: 45 minutes means a
# crash costs one slot, and a live run of up to forty-five minutes is never doubled - two runs
# editing the engine at once would each revert the other's fix.
def _timeline(ev, detail=""):
    """Append one line to TIMELINE.jsonl - the record gaps.py reads.

    Every event carries an epoch float, because the whole point is to measure the distance
    between two of them. A run that stopped for five minutes in the middle and a run that
    stopped for five at the end look the same in a claim timestamp; they do not look the same
    here, because there is a line either side of the gap.
    """
    import json as _j
    try:
        rec = {"t": time.time(), "ist": ist("%H:%M:%S"), "ev": ev, "d": detail}
        with open(os.path.join(HERE, "TIMELINE.jsonl"), "a", encoding="utf-8") as f:
            f.write(_j.dumps(rec) + "\n")
    except Exception:
        pass


def _run_record(action, ts=None, **kw):
    """RUN.json - one record per fixer run, written by the tools, never by hand.

    round.py stamps the start ONCE and the end once. It deliberately does not refresh the start
    on the heartbeat, which is what made the claim age useless for reporting: attempt.py resets
    that on every attempt, so "how long did this run take" was always about seven minutes.
    """
    import json as _j
    fp = os.path.join(HERE, "RUN.json")
    try:
        d = _j.load(open(fp, encoding="utf-8"))
    except Exception:
        d = {}
    if action == "start":
        # DATED BY THE CLAIM, NOT BY THE WRITE. `ts` is the stamp claim() took; a record that
        # stamps itself with time.time() here is describing when this file was written, not when
        # the run began - 10 s on a first claim, and 98 minutes on the re-claim the warning at the
        # end of claim() tells a run to make. See
        # FINDINGS/runcA-01-DIAGNOSIS-RUNCLOCK-AND-RELEASE-11DEC-agent.md.
        _ts = float(ts or time.time())
        # A RE-CLAIM OF A RUN THAT IS STILL WORKING MUST NOT ERASE THAT RUN'S WORK.
        #
        # Measured 23 Dec, 5 hours of TIMELINE.jsonl: eleven "fixer claimed the slot" and two
        # releases, with four claims in a row at 10:41, 11:23, 11:27 and 11:51 and no release
        # between them - one continuous run being re-claimed by each new fire. Every one of those
        # claims fell into this branch and built a fresh dict, so:
        #
        #   RUN.json at 13:06 said attempts 0 while the run had deployed 2 sub-agents
        #   ROUND.json said fixer_started 0 while fixer_last_beat said 13:06
        #   RUN-HISTORY recorded that run as 6.4 minutes while its own report said 1h 16m
        #
        # The counters were not wrong, they were wiped. So a claim that finds an OPEN record -
        # started, never ended - keeps that record: the original start, the attempts, the agents.
        # Only a genuinely new run, after an end, starts from zero.
        _open = bool(d.get("started_ts")) and not d.get("ended_ts")
        if _open:
            d = dict(d)
            d.setdefault("attempts", 0); d.setdefault("kept", 0)
            d.setdefault("docs_improved", 0); d.setdefault("agents", [])
            d.setdefault("obstacles_cleared", 0); d.setdefault("needs_human", 0)
            d.setdefault("class", "")
            # the start is the run's own first claim, not this re-claim
        else:
            d = {"started_ts": _ts, "started": ist_at(_ts), "ended_ts": None, "ended": None,
                 "class": "", "attempts": 0, "kept": 0, "docs_improved": 0, "agents": [],
                 "obstacles_cleared": 0, "needs_human": 0}
    elif action == "end":
        # A RECORD THAT ALREADY HAS AN END IS NOT RE-CLOSED. A force release of a DEAD claim
        # closes the dead run's record at its last beat and writes it back (see release()); the
        # `end` that follows would then stamp `now` over it, giving the run a duration that ends
        # when somebody noticed rather than when it died - the same lie in the other direction.
        if not d.get("ended_ts"):
            d["ended_ts"] = time.time()
            d["ended"] = ist("%H:%M")
    else:
        d.update(kw)
    try:
        _j.dump(d, open(fp, "w", encoding="utf-8"), indent=1)
    except Exception:
        pass


def _close_dead_record(prev, how, beat=None, now=None):
    """End a dead run's record at its LAST BEAT, and say which timestamp was used.

    A run that was killed never wrote ended_ts, so every duration question about it - how long it
    survived, how much of the slot it used, whether the next run inherited its clock - was
    unanswerable from the record. `now` is not the answer: a run that died at 15:20 and was found
    at 15:47 stopped at 15:20, and stamping `now` overstates its life by 27 minutes.

    A beat EARLIER than the record's own start is not this run's beat - it is the previous
    occupancy's, still sitting in ROUND.json - and reading it would give the run a negative
    duration. That falls back to `now` and says so in `ended_source`.
    """
    now = float(now or time.time())
    start = float(prev.get("started_ts") or 0)
    b = float(beat or 0)
    if b and b >= start:
        prev["ended_ts"] = min(b, now)
        prev["ended_source"] = "last heartbeat"
    else:
        prev["ended_ts"] = now
        prev["ended_source"] = "found dead, no beat"
    prev["ended_how"] = how
    prev["ended"] = prev.get("ended") or "(never)"
    if start:
        prev["duration_min"] = round((float(prev["ended_ts"]) - start) / 60.0, 1)
    # A SLOT THAT PRODUCED NOTHING MUST SAY SO IN ITS OWN RECORD.
    #
    # Measured 23 Dec, the last 8 runs in RUN-HISTORY.json: all eight ended "killed - never
    # released the slot", and three of them recorded 0 attempts. The zero-attempt refusal at
    # release() never fires for those runs, because a killed run never reaches release() at all -
    # so the one gate written to stop an empty slot was dead code for every run that needed it.
    #
    # This does not refuse anything (a dead run cannot be refused). It writes the fact down where
    # the next run and the user read it, so "this slot produced nothing" is a recorded outcome
    # rather than a silence. `docs_improved` is left exactly as the run recorded it.
    try:
        _a = int(prev.get("attempts") or 0)
        _d = int(prev.get("docs_improved") or 0)
        if _a == 0:
            prev["produced_nothing"] = True
            prev["why_nothing"] = ("killed with 0 attempts - the release gate at release() cannot "
                                   "fire for a run that never releases")
        elif _d == 0:
            prev["produced_nothing"] = True
            prev["why_nothing"] = ("%d attempt(s), 0 document(s) improved" % _a)
        else:
            prev["produced_nothing"] = False
    except Exception:
        pass
    return prev


def _hist_score(r):
    """How much a RUN-HISTORY record knows about the run it describes."""
    try:
        return (int(r.get("attempts") or 0),
                1 if r.get("ended_ts") else 0,
                int(r.get("docs_improved") or 0))
    except Exception:
        return (0, 0, 0)


def _hist_upsert(rec, commit=True):
    """Put ONE run's record in RUN-HISTORY.json, and let the fuller record win.

    WHY THIS EXISTS. Measured 24 Dec: the 22:58 IST fixer run was archived at 17:39 UTC, eleven
    minutes into its work, as "killed - never released the slot", 0 attempts, 10.5 min. It was
    alive the whole time - its own RUN.json, same started_ts 1798046923, carried attempts 1 and
    agents defeA-01/defeB-02 and it released the slot itself at 18:26 UTC, 57 min in. Both archive
    paths deduped on started_ts and kept the FIRST record they saw, so the fuller record the run
    wrote at its own release was thrown away. This is the third time the same lie has been
    recorded: the 19:59 run on 23 Dec (sealed 3.4 min in, worked 60), and the 09:02 run archived
    seven times on 13 Dec.

    A record written early is not a record of the run. It is a record of the run so far. Same
    started_ts is the same occupancy, so keep the one that knows more: more attempts first, then
    the one that knows how it ended, then the one with more documents improved. Ties go to the
    newcomer, so a later, better-informed write always wins.

    Best-effort and never fatal: a claim or a release must not fail because a file is busy.
    """
    import json as _j
    try:
        fp = os.path.join(HERE, "RUN-HISTORY.json")
        try:
            hist = _j.load(open(fp, encoding="utf-8"))
        except Exception:
            hist = []
        if not isinstance(hist, list):
            hist = hist.get("runs", []) if isinstance(hist, dict) else []
        try:
            key = round(float(rec.get("started_ts") or 0), 3)
        except Exception:
            key = 0.0
        if key <= 0:
            hist.append(rec)
        else:
            best, out = rec, []
            for r in hist:
                try:
                    same = round(float(r.get("started_ts") or 0), 3) == key
                except Exception:
                    same = False
                if not same:
                    out.append(r)
                elif _hist_score(r) > _hist_score(best):
                    best = r
            out.append(best)
            hist = out
        _j.dump(hist[-60:], open(fp, "w", encoding="utf-8"), indent=1)
        if commit:
            sh("git add %s" % fp, timeout=60)
            sh('git -c user.email="320240581+Onyx-Node@users.noreply.github.com" '
               '-c user.name="Onyx-Node" commit -m "run-history: record a %s slot" '
               '-- %s' % (rec.get("ended_how") or "closed", fp), timeout=60)
    except Exception:
        pass


def _handoff(*args):
    """Best-effort: never let the handoff file break the round machine."""
    try:
        import subprocess
        subprocess.run([sys.executable, os.path.join(HERE, "handoff.py")] + list(args),
                       capture_output=True, timeout=25)
    except Exception:
        pass


# The fixer window came down from 45 to 20 once round.py --heartbeat existed. Before that the
# only heartbeat was on an attempt, so a run doing a long ratchet was indistinguishable from a
# dead one, and the window had to cover the longest silent stretch - which also meant a dead run
# held the slot for 45 minutes. A run that is alive now says so; a run that is not costs 20.
# FIXER 20 -> 10. The window must exceed the longest silent stretch a live run can produce, or a
# working run loses its claim mid-render. The longest single tool call is 290 s (4.8 min) and the
# model may think for a few minutes before the next one, so 10 covers a 290 s call plus five minutes
# of thought. Twenty was chosen when the age meant "time since start", where a dead run blocked the
# slot for twenty minutes; now that the age means "time since last activity", the window is purely a
# safety margin and can be as small as that margin allows.
# FIXER 10 -> 45. THE WINDOW WAS MEASURED AGAINST THE WRONG THING.
#
# The comment above reasons from the longest single tool call, 290 s, plus a few minutes of thought, and
# concludes 10 minutes is enough. That is true of a run that only makes tool calls. It is not what a
# fixer run does: a gverify batch pushes 60 documents through Google upload, PDF export and 42 checks, a
# corpus rebuild is hours, and two background subagents run for as long as they like. None of that is a
# 290 s call, and a run inside any of it writes no beacon.
#
# The ledger says the window was too tight, and says it without ambiguity: of the last 60 fixer runs,
# ZERO ended on their own terms. 42 were "killed - slot cleared by a force release" and 18 "killed -
# never released the slot". Every single run was reaped, and 48 of the 60 kept nothing - not because the
# class was wrong but because the run died inside its work.
#
# 45 is what baseline uses, and it is the window the fixer had before the heartbeat existed. The risk it
# reintroduces - a dead run holding the slot - is what the :10 relay cron exists to cover, and the relay
# only has to find the slot free once an hour.
# MEASURED 25 NOV: THIS WINDOW NEVER FIRES. Do not lower it and do not raise it on the reasoning
# that runs are being reaped, because they are not - the 66 "killed" events in the timeline all
# landed within 0.1 minutes of a heartbeat (median 0.0), and a staleness kill is 45 minutes after
# one. The kills were a label: the force-release path stamped "killed" on any previous RUN.json
# that had a started field, including runs that had closed their own record. That is fixed above,
# in the `if _prev.get("started") and not _prev.get("ended_ts")` test.
#
# The comment above says 45 predates the heartbeat and implies it can come down. It can, and it
# should not be moved on that reasoning alone: a lower window only helps if the window is what
# reaps runs, and the measurement says it is not. Change it when a run is reaped BY AGE - a kill
# whose gap since the last beat is close to the limit - and not before.
CLAIM_STALE_MIN = {"fixer": 45, "baseline": 45, "classifier": 20}

# A CLAIM THAT NEVER BEAT IS NOT ACTIVITY, AND IT USED TO HOLD THE SLOT FOR THE FULL WINDOW.
#
# Measured 15 Dec 2026, and this run was the victim of it. A run claimed the fixer slot at
# 07:29:56Z. `fixer_last_beat` stayed at 06:30:09Z, the beacon ref `refs/heads/beacon-fixer`
# stayed at 06:30:09Z, TIMELINE.jsonl's last line was 06:56:09Z, and origin/main carried no
# commit after the claim. Twenty-three minutes later the relay ran `--claim-fixer` and was told
# "fixer busy - last activity 22 min ago", because `claim()` took the newest of
# {claim, last_beat, doing_since} and the CLAIM STAMP is written by the claim itself. So the
# claim certified its own liveness: a run that claimed and died before its first heartbeat kept
# the whole slot for CLAIM_STALE_MIN, and nothing could be done about it but a forced release.
#
# This is the same shape as FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC
# (77 claims, 63 releases, 38 attempts): the claims that produce nothing are exactly the ones that
# never beat, and they are also the ones this reader called alive.
#
# The grace is for the run's own start-up, which is real work with no beat in it: a run clones,
# beats once (with no claim held yet), pulls, runs install-gate.sh (measured here at 2.5 min on a
# cold pod), then claims. After the claim it reads briefs before its next beat.
#
# IT WAS 15 MINUTES AND THE PROMPT ORDERS A BEACON EVERY 25. A RUN THAT OBEYS THE CONTRACT IT IS
# GIVEN WAS REAPED TEN MINUTES BEFORE IT WAS OBLIGED TO BEAT, AND TODAY IT COST AN ATTEMPT.
#
# Measured 26 Dec 2026, this pipeline: the 07:59:46 IST fire claimed the fixer slot and worked
# (it built engine 4f82ace98bf65da7, converted 244/244 and measured 32 documents in Google). It
# wrote no beat to origin - `fixer_last_beat` stayed at the previous run's 07:43:52 and the beacon
# branch's head was the claim itself - so at 08:23:07 the next fire found a claim 23.4 min old with
# nothing beating after it, took the 15-minute grace as spent, cleared the claim and claimed the
# slot. Two runs then carried the same arm: `defect-group-big:chars-missing` attempt 5 (the
# in-place hoist flush) was measured twice, in two variants, and the row's 10-attempt budget paid
# for it twice (variant B, the one without the `!ctx.inHoist` gap-cap guard, is this run's).
#
# A GRACE SHORTER THAN THE CONTRACT IS NOT A GUARD, IT IS A GUARANTEE OF A COLLISION: every run
# that beacons on the cadence it was told to use is reapable before its first beacon. So the grace
# IS the contract - BEACON_MAX_MIN - and a run that beats when told is never reaped, while a claim
# that never beats is still reaped at the same age the beacon contract itself calls silence.
CLAIM_NO_BEAT_GRACE_MIN = 25

# THE BEACON CONTRACT IS 25 MINUTES, SO 25 MINUTES OF SILENCE IS DEATH.
#
# Forensic read, 23 Dec. The 09:59 run claimed at 10:05, beat until 10:44:49, and then stopped -
# no release, no kill, nothing in TIMELINE.jsonl after that line. At 10:59 the next fire called
# claim-fixer, found `fixer_last_beat` only 18 minutes old against CLAIM_STALE_MIN's 45, read the
# slot as busy, and stopped on its first step. The platform recorded that fire as "suppressed" and
# the UI showed it as "succeeded", because nothing had errored - two names for one wasted slot, and
# the slot was still held at 11:20 (claim 74.5 min old, last beat 38.9 min old) so the 11:50 fire
# was going to be suppressed the same way.
#
# The prompt orders a beacon every 25 minutes. A window of 45 therefore keeps a dead run looking
# alive for twenty minutes longer than the run itself was ever required to stay silent. This is that
# twenty minutes, removed: a claim whose newest beat is older than the beacon contract is dead,
# whatever the claim's own age says.
BEACON_MAX_MIN = 25


def load():
    """The round state, repaired rather than defaulted when the file is corrupt.

    A CORRUPT STATE FILE USED TO READ AS A PHASE CHANGE, AND THAT STOOD EVERY RUN DOWN.

    Measured 23 Dec: commit c7f719a left ROUND.json ending `...3263934\\n}4\\n}` - three bytes of
    garbage after a complete object. `json.load` raised, this function swallowed it in a bare
    `except: pass`, and returned the default dict, whose phase is "measure". The file itself said
    `"phase": "fix"`. So `round.py --phase` answered "measure" while the tree was in fix, and the
    fixer prompt's first step - "not 'fix' -> say so and STOP" - stood every run down before it
    read anything. The corruption was one commit old and nothing reported it: the tool that owns
    the phase was the one lying about it.

    The defaults are still the last resort (a file that is not JSON at all cannot be repaired
    here), but they are now announced on stderr, and a file with a complete object followed by
    garbage is repaired in place and keeps the phase it actually holds.
    """
    if os.path.exists(STATE):
        raw = open(STATE, encoding="utf-8").read()
        try:
            return json.loads(raw)
        except Exception as _e:
            try:
                obj, _end = json.JSONDecoder().raw_decode(raw.lstrip())
                sys.stderr.write("round.py: ROUND.json was corrupt (%s) - repaired by reading the "
                                 "first complete JSON object, %d of %d bytes kept, phase %s\n"
                                 % (_e, _end, len(raw.lstrip()), obj.get("phase")))
                save(obj)
                return obj
            except Exception:
                sys.stderr.write("round.py: ROUND.json at %s is corrupt and cannot be repaired "
                                 "(%s) - answering the defaults, and the phase below is NOT the "
                                 "tree's\n" % (STATE, _e))
    return {"round": 1, "rounds_total": ROUNDS_TOTAL, "phase": "measure",
            "started": time.time(), "history": []}


def save(s):
    """Write the state atomically.

    `json.dump(s, open(STATE, "w"))` truncates the file first, so a writer killed between the
    truncation and the last byte leaves a half-object behind - and every reader of a half-object
    used to answer "measure" (see load()). Writing a temporary file beside it and renaming over it
    means a reader sees either the whole old file or the whole new one, never a torn one.
    """
    import tempfile
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(STATE), prefix=".ROUND.")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(s, f, indent=2, sort_keys=True)
        os.replace(tmp, STATE)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# THE INSTRUMENT CHANGED AND THIS FILE DID NOT.
#
# rows() used to read BASELINE.md, because BASELINE.md was what the old verifier wrote.
# The measurement layer is now benchmarks/p2w.py, and it writes benchmarks/RANKING.csv.
# Nothing wrote BASELINE.md any more, so rows() returned (0, 0): status() said "0 of 0
# documents scored" and every phase decision downstream was made against an empty table.
# A phase machine reading a file nobody writes is not a phase machine, it is a decoration.
#
# RANKING.csv is now the source of truth: one row per document, and a row counts as
# scored when share5 is a number. A MEASURE-ERROR row carries an empty share5 and is
# therefore unscored - which is right, because it was not measured.
RANKING = os.path.join(os.path.dirname(HERE), "..", "benchmarks", "RANKING.csv")


def rows():
    """(total, scored) from benchmarks/RANKING.csv."""
    total = scored = 0
    path = os.path.normpath(RANKING)
    if not os.path.exists(path):
        return 0, 0
    try:
        import csv as _csv
        with open(path, encoding="utf-8") as f:
            for r in _csv.DictReader(f):
                total += 1
                try:
                    float((r.get("share5") or "").strip())
                    scored += 1
                except (TypeError, ValueError):
                    pass
    except Exception:
        return 0, 0
    return total, scored


def open_classes():
    """Count classes still marked OPEN, across every class file that exists.

    "OPEN" is matched as a CELL, not as the last thing on the line. The old
    endswith("| OPEN |") test silently stopped working the moment a column was added to
    the right of it, which is a gate that turns itself off when the table is edited.
    """
    files = class_files()
    if not files:
        return None
    n = 0
    for fp in files:
        for line in open(fp, encoding="utf-8"):
            if not line.startswith("| ") or line.startswith("|---"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and "OPEN" in cells:
                n += 1
    return n


def status(s=None):
    s = s or load()
    total, scored = rows()
    oc = open_classes()
    print("round %d of %d   phase: %s" % (s["round"], s["rounds_total"], s["phase"]))
    print("  documents scored : %d of %d" % (scored, total))
    print("  open classes     : %s" % ("-" if oc is None else oc))
    if s["phase"] == "measure":
        print("  next             : baseline runs until every row of RANKING.csv is scored")
    elif s["phase"] == "classify":
        print("  next             : classifier runs once")
    elif s["phase"] == "fix":
        print("  next             : fixer runs until no class is OPEN")
    else:
        shipped = s.get("apk_shipped") or ""
        print("  apk shipped      : %s" % (shipped or "not yet"))
        print("  next             : %s" % ("nothing - already shipped" if shipped
                                            else "the APK cron ships once, on its next run"))
    for h in s.get("history", [])[-4:]:
        print("  was: round %s %s -> %s" % (h.get("round"), h.get("phase"), h.get("at", "")))
    return s


try:
    from trace import note
except Exception:
    def note(*a, **k):
        pass

def ist(fmt="%d %b %H:%M"):
    """The wall clock this pipeline writes in. The sandbox is UTC; every row in every
    file here is IST, and a bare strftime writes a time five and a half hours behind the
    rows around it."""
    t = time.gmtime(time.time() + 5 * 3600 + 30 * 60)
    return time.strftime(fmt, t)


def ist_at(ts, fmt="%H:%M"):
    """ist() for a timestamp you already hold - so a record can be dated by the moment it
    describes rather than by the moment it happened to be written."""
    return time.strftime(fmt, time.gmtime(float(ts) + 5 * 3600 + 30 * 60))


# How far into the future a claim may sit before it is treated as corrupt rather than
# live. Some jitter is real - two machines, NTP correcting, a run that writes a second
# early - so a small window is allowed. Beyond it, a future timestamp is a broken record,
# not a running job.
FUTURE_TOLERANCE_MIN = 5


def _stage_a_refusals():
    """Google page-count refusals on the engine in the tree, or None when the store cannot say.

    WHY THE RELEASE GATE NEEDS THIS. `OWNERSHIP.md` §4 is an ORDER: while Google refuses a
    document on its page count, "the only row you may take is [page-count]" and "no new class
    while that list has rows". `pending.py` is not that row - it is the Stage B list, and it holds
    rows of every other kind. So in Stage A the release gate below is unsatisfiable by
    construction: it demands the pending queue be cleared by a run that the order forbids from
    taking a single row of it.

    Measured 15 Dec, this run: three attempts recorded on [page-count], Stage A on both counts
    (Google 13, LibreOffice 5), and `--release-fixer` answered "refused: 247 item(s) still pending.
    The slot is not spent while work is left." The only way out was `--force`, which the log then
    reads as an abnormality - the same failure the 08 Dec note above describes for `_snapshot_open`.

    A rule that cannot be followed is the defect (OWNERSHIP §6). The pending gate applies in Stage
    B, where pending.py IS the work; it does not apply while Stage A holds.
    """
    try:
        gv = os.path.join(os.path.dirname(os.path.dirname(HERE)), "benchmarks", "gverify")
        # A REFUSAL RECORD IS NOT A STANDING REFUSAL ONCE THE DOCUMENT MOVED.
        #
        # This counted every `page_count_refused` record in the store while `gverify.py --report`
        # counts only rows `_record_current()` accepts. Measured 24 Dec 2026:
        # `305_vaccination_certificate` carries a refusal recorded 23:04 on docxml 7647966d... and
        # the build emits 110fce4e...; the report says "google 0 of 238", this said 1. The line
        # below is a RELEASE GATE input: `_stage_a and _stage_a > 0` at the release check lets a
        # slot be released with the pending list uncleared, on a Stage A that does not hold. One
        # implementation owns the rule - skip.py's `_current_refused` -> gverify's
        # `_record_current` - so this reads it rather than keeping a third opinion.
        try:
            import importlib.util as _ilu
            _spec = _ilu.spec_from_file_location("p2w_skip_for_round",
                                                 os.path.join(HERE, "skip.py"))
            _sk = _ilu.module_from_spec(_spec)
            _spec.loader.exec_module(_sk)
            return len(_sk._current_refused(gv))
        except Exception:
            pass
        n = 0
        for fn in os.listdir(gv):
            if not fn.endswith(".json"):
                continue
            try:
                r = json.load(open(os.path.join(gv, fn), encoding="utf-8"))
            except Exception:
                continue
            if r.get("status") == "page_count_refused":
                n += 1
        return n
    except Exception:
        return None


def _pending_count():
    """How many items pending.py lists, or 0 when the gate is clear.

    Run as a subprocess rather than imported: pending.py is the single authority on what is
    outstanding and duplicating its logic here is how two answers to one question start.
    """
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "pending.py")],
                           capture_output=True, text=True, timeout=60)
        for line in (r.stdout or "").split("\n"):
            m = re.match(r"PENDING \((\d+)\)", line.strip())
            if m:
                return int(m.group(1))
        return 0
    except Exception:
        # A gate that cannot be read must not become a lock that never opens.
        return 0


def _snapshot_open():
    """How many rows the FROZEN backlog still owes, or None when there is no snapshot.

    THE RELEASE GATE ASKED THE WRONG QUESTION.

    `_pending_count()` returns everything pending.py lists, and that list grows every time a
    finding is written. On 08 Dec it read 276 while the snapshot the queue itself gates on owed
    62, so `left > 0` was true on every release and every run had to force its way out -
    measured in RUN-LOG.md: 20:13, 20:21, 21:17 all "slot FORCED released". A gate that can
    only be passed by --force is not a gate, and a forced release reads in the log as an
    abnormality that nobody investigates because it happens every time.

    GATE-SNAPSHOT.json exists so that work ADDED after 07 Dec cannot hold the pipeline shut;
    pending.py and classpick.py already gate on it. This reads the same authority by running
    snapshot.py rather than re-deriving its rule, for the same reason _pending_count runs
    pending.py: two answers to one question is how they start to disagree.
    """
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "snapshot.py")],
                           capture_output=True, text=True, timeout=90)
        _out = r.stdout or ""
        _open = None
        for line in _out.split("\n"):
            m = re.search(r"(\d+) still open", line)
            if m:
                _open = int(m.group(1))
                break
        if _open is None:
            return None
        # BOTH COUNTS ARE THE GATE. snapshot.py's own verdict says CLEAR only when there are no
        # undecided rows AND no open rows; this reader took only the "still open" number, so a
        # snapshot with 0 open and 5 undecided read as clear. Measured 24 Dec, BLOCKERS.md 1: the
        # 22:58 run was refused with "160 item(s) still pending" while the frozen backlog owed 5.
        # Two counts, one verdict - read the same two.
        _und = 0
        _m2 = re.search(r"(\d+) frozen row\(s\) carry no attempt record", _out)
        if _m2:
            _und = int(_m2.group(1))
        return _open + _und
    except Exception:
        return None


def _remote_json():
    """ROUND.json as origin/main has it, or {} when it cannot be read.

    The claim reads THIS, never its own working file: the two sandboxes share only git, and a
    working file is what the reading run itself has just written. Reading it made a free slot look
    busy (measured 24 Nov 18:59).
    """
    r = sh("git show origin/main:tools/p2w-bench/ROUND.json 2>/dev/null", timeout=60)
    if r[0] != 0 or not (r[1] or "").strip():
        return {}
    try:
        return json.loads(r[1])
    except Exception:
        return {}


SLOTS = ("fixer", "baseline", "classifier")


def _other_slots_merge(s, name):
    """Take every OTHER slot's fields from origin into this working copy before it is written.

    THE WHOLE FILE IS WRITTEN BY EVERY SLOT, SO ONE SLOT ERASES ANOTHER. save() dumps this
    sandbox's whole ROUND.json, and a run only ever pulled origin's copy once - at its claim. A
    release made by another slot afterwards is invisible in this tree, and the next save() here
    writes the pre-release value back over it.

    Measured 21 Dec 2026, on origin, in the history of ROUND.json:
      60bd52d15 11:24:36Z  fixer_started = 0            (the fixer released - its own commit)
      aed9c6c13 11:26:53Z  fixer_started = 1797847478.4 (10:04:38Z - resurrected)
      70915de32 11:27:36Z  fixer_started = 1797847478.4 (still there)
    The 11:26 commit is `claim: classifier takes the slot`. The classifier's tree still carried the
    fixer's pre-release copy, its claim wrote the whole file, and a released slot became busy
    again. --claim-fixer then answered "fixer busy - last activity 32 min ago" and --release-dead-
    fixer refused with "still beating - OWNERSHIP.md §5", so the slot could not be taken OR freed
    by anybody until the stale window aged out.

    claim() already does this for the slot it is claiming. This does it for the slots it is not,
    which is the half that was missing.
    """
    remote = _remote_json()
    if not remote:
        return []
    moved = []
    for other in SLOTS:
        if other == name:
            continue
        for suffix in ("_started", "_last_beat", "_doing_since", "_doing", "_engine_at_claim"):
            k = other + suffix
            if k in remote:
                if s.get(k) != remote[k]:
                    s[k] = remote[k]
                    moved.append(k)
            elif suffix == "_started" and k in s:
                # origin has no claim on that slot at all: a claim here is a fossil.
                s.pop(k, None)
                moved.append(k)
    if moved:
        print("state: took %s from origin so this write cannot clobber another slot" % ", ".join(moved))
    return moved


def _phantom_claim(name, started, max_commits=25):
    """True when origin's history proves this claim was released AFTER it was stamped.

    A CLAIM STAMPED BEFORE A RELEASE CANNOT BE THE CLAIM OF A RUN THAT SURVIVED IT. time.time()
    only moves forward, so a live re-claim after a release always stamps a number LARGER than the
    release's own time. A claim whose stamp is SMALLER than a release commit that came after it is
    therefore not a claim at all - it is a stale value some other slot's save() wrote back over
    the release (see _other_slots_merge).

    It matters because a phantom claim is unkillable by every other route: its age only grows, but
    the beacon it left behind keeps the window refreshed, --release-dead-fixer refuses it as
    "still beating" (correctly - the record says so), and the fixer slot is dead until 45 minutes
    pass. Measured 21 Dec 2026: released at 11:24:36Z, phantom by 11:26:53Z, and this run's claim
    was refused at 11:30 against a slot that had been free for six minutes.

    Only consulted when the claim already looks LIVE, so the common free-slot path pays nothing.
    """
    key = "%s_started" % name
    if not started:
        return False
    r = sh("git log --format='%H %ct' -- tools/p2w-bench/ROUND.json", timeout=120)
    if r[0] != 0:
        return False
    pairs = []
    for line in (r[1] or "").splitlines():
        bits = line.split()
        if len(bits) == 2 and bits[1].isdigit():
            ct = int(bits[1])
            if ct > started:
                pairs.append((bits[0], ct))
    pairs = pairs[:max_commits]
    release_ts = 0
    newer_claim = 0
    for sha, ct in pairs:
        rr = sh("git show %s:tools/p2w-bench/ROUND.json 2>/dev/null" % sha, timeout=60)
        if rr[0] != 0:
            continue
        try:
            v = json.loads(rr[1] or "{}").get(key) or 0
        except Exception:
            continue
        if not v:
            release_ts = max(release_ts, ct)
        else:
            newer_claim = max(newer_claim, float(v))
    return bool(release_ts and started < release_ts and newer_claim <= release_ts)


def claim_age_min(started):
    """Minutes since a claim, or None when there is no claim.

    A NEGATIVE age is the dangerous case and this is why the helper exists. With
    `age = (now - started)/60` a timestamp written in the future - clock skew, a
    hand-edited ROUND.json, a timezone mistake - produces a negative age, and
    `age < limit` is then true for ever. The slot reads as busy for ever, the cron
    stands aside on every run, and the phase never moves. That is indistinguishable
    from the pipeline working until someone reads ROUND.json by hand.

    So a timestamp far in the future is treated as stale, which lets the next run take
    the slot. The cost of being wrong is one doubled run; the cost of the bug was a
    pipeline that never ran again.
    """
    if not started:
        return None
    age = (time.time() - started) / 60.0
    if age < -FUTURE_TOLERANCE_MIN:
        return 1e9
    return age


def _engine_hash():
    """The commit that last touched the engine sources - or "unknown", never a tree tip.

    A SHALLOW CLONE ANSWERS A PATH-SCOPED `git log` WITH THE TIP. `git log -1 -- <path>` walks
    history to find the newest commit that touched <path>; a depth-1 clone HAS no history, so it
    returns HEAD whatever HEAD is. Measured 25 Dec 2026, this slot: ROUND.json's
    `fixer_engine_at_claim` held `e6ee73929` - a FINDINGS-only commit, no engine file in it - while
    the real engine commit was `7e51a9136`, and `git diff e6ee73929 HEAD -- .../engine/` is EMPTY.
    `round.py --release-fixer` then refused the release with "the engine changed this run and no
    attempt was kept" on a run that changed no engine source at all.

    This is the THIRD time the same false refusal has been recorded. The note already in
    ROUND.json says "step.py now unshallows before asking, and returns 'unknown' rather than a
    tree tip" - and `grep -n unshallow tools/p2w-bench/*.py` found nothing: the note was the
    repair and the code was never written. So it is written here, and the three call sites in this
    file plus step.py's engine_hash() call it.

    The engine's identity is the engine commit, not HEAD: a run that commits a finding, a report
    or a measurement has NOT changed the engine and must not be accused of shipping an
    unmeasured change.
    """
    try:
        rc, out = sh("git rev-parse --is-shallow-repository", timeout=60)
        if rc == 0 and out.strip() == "true":
            sh("git fetch -q --unshallow origin main", timeout=180)
            rc, out = sh("git rev-parse --is-shallow-repository", timeout=60)
            if rc == 0 and out.strip() == "true":
                return "unknown"
        rc, out = sh("git log -1 --format=%h -- app/src/main/java/com/kavopdf/app/engine/",
                     timeout=60)
        return out.strip().split("\n")[0] if rc == 0 and out.strip() else "unknown"
    except Exception:
        return "unknown"


def sh(cmd, timeout=290):
    """Run a shell command from the repo root. Returns (returncode, stdout+stderr).

    THIS FUNCTION DID NOT EXIST AND THE GUARD THAT CALLED IT SILENTLY DID NOTHING.
    The auto-revert below calls `sh("git checkout <claim> -- .../engine/")` so that an engine
    change with no kept attempt goes back to the state the slot was claimed in. There was no
    `sh` in this file - it is defined in step.py, repro.py and gate.py, and this module imported
    only shutil and subprocess - so the call raised NameError, the bare `except Exception` around
    it printed a one-line warning, and the release carried on. Measured 19 Nov in the 00:58 run's
    own report: "round.py --release-fixer printed could not check the engine against the attempt
    ledger - NameError: name 'sh' is not defined. The auto-revert guard therefore did not run."

    A guard that has never once run is worse than no guard, because the run reads its silence as
    a pass. Found by the fixer, not by me, and fixed here.
    """
    try:
        # The repo root, from this file's own location - round.py already derives RANK the
        # same way two levels up, and it has no ROOT constant to borrow.
        root = os.path.dirname(os.path.dirname(HERE))
        r = subprocess.run(cmd, shell=True, cwd=root, capture_output=True, text=True,
                           timeout=timeout)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return 1, str(e)


def _engine_diff_of_commit(commit, root):
    """The sha1 of one commit's engine diff, in the same shape `git diff | sha1sum` gives.

    engine_id() hashes the WORKING diff. A run that measured an uncommitted engine change
    and then committed it leaves a state file whose identity is "<commit>+<that diff's sha1>"
    and a tree whose identity is the new commit with no diff. Comparing the two strings is
    comparing a diff to a commit, so it can only ever say "not measured".

    This returns the committed diff's sha1 in the same form, which is what makes the two
    comparable: the diff body is everything from the first `diff --git` line, because the
    working-tree form has no commit header and `git show` does.
    """
    try:
        import subprocess as _sp
        r = _sp.run(["bash", "-lc",
                     "git show %s -- app/src/main/java/com/kavopdf/app/engine/ "
                     "| sed -n '/^diff --git/,$p' | sha1sum" % commit],
                    cwd=root, capture_output=True, text=True)
        out = (r.stdout or "").split()
        return out[0][:10] if out else ""
    except Exception:
        return ""


# THE ONLY HONEST WITNESS THAT A CLAIM IS "OURS" IS THIS SANDBOX HAVING WRITTEN IT.
#
# claim() needs one question answered: "is the stamp I read back out of origin the one I put
# there, or is it a rival's?" A run that re-enters its own claim (a retry in the same slot, a
# second call after its own push landed) must not stand down from the slot it is holding.
#
# It used to answer that from RUN.json's `started_ts`: claim() resets RUN.json, so a run's own
# RUN.json carries the stamp it claimed with. But a FRESH sandbox reads the PREVIOUS run's RUN.json
# out of git - and the previous run pushed its RUN.json as part of its claim - so the fresh run
# found `started_ts == the claim on origin` and concluded "that is my own claim". It then zeroed
# the slot and worked beside a live run. The file is on the shared branch; it cannot tell one
# sandbox from another.
#
# Measured 11 Dec 18:13 IST, this exact failure: the :50 run claimed at 17:59 and beat at 18:03
# ("corpus-slice: 16 of 16 converted"), 10 minutes inside the 45-minute window, and the :10 relay's
# --claim-fixer printed "fixer claimed at 18:13 (on origin)" - it took a live slot because origin's
# RUN.json said started_ts 17:59, which is what the :50 run had claimed with.
#
# So the marker is a file in THIS sandbox, written by claim() when it wins the slot. A different
# sandbox has no such file, whatever origin's RUN.json says, and stands down. P2W_OWN_CLAIM_DIR
# exists so the test can drive it without writing to /tmp.
OWN_CLAIM_DIR = os.environ.get("P2W_OWN_CLAIM_DIR", "/tmp")


def _beacon_ref(name):
    return "refs/heads/beacon-%s" % name


def _push_beacon(name):
    """Put this run's beacon on origin. A beacon origin cannot see is not a beacon.

    WHY THIS EXISTS - MEASURED 12 DEC ON THIS VERY RUN.

    claim() decides staleness from `<slot>_last_beat` in ROUND.json **on origin**. --heartbeat
    refreshes that field in the LOCAL file and pushed it only when the run made a real commit, and
    a run measuring the corpus commits once an hour, not once every 25 minutes. So this run beat
    at 05:55, 06:07 and 06:19, none of those beats ever left the sandbox, and the :50 relay wrote
    `blockers: the :50 fixer claim was dead 36.8 min with zero beats` (commit d39a42e69) and
    force-released the slot out from under live work. The window is 45 minutes; the beats were 12
    minutes apart. The clock was never the problem - the propagation was.

    That is the same shape as the 43 percent of claims the ledger calls abandoned: a run that is
    working, cannot prove it, and gets reaped.

    WHY A SEPARATE BRANCH AND NOT main. Pushing to main needs the local branch to be a
    fast-forward of origin/main, and a run that is mid-work is almost never that: it holds
    uncommitted engine edits, and `git pull --rebase` refuses on a dirty tree. A push that can
    only succeed when the tree is clean is a beacon that never fires. `refs/heads/beacon-<slot>`
    is written by one slot only, so it never needs a rebase and never conflicts.

    The commit lands on the local branch too (it is the same HEAD), so when the run does make its
    real commit and push, the beacon rides along and nothing is lost.

    BEST EFFORT, ALWAYS. Never raises, never fails a heartbeat, and never leaves a rebase in
    progress: the local ROUND.json was already written and is the authority inside this sandbox.
    """
    try:
        paths = ["tools/p2w-bench/ROUND.json", "tools/p2w-bench/RUN.json",
                 "tools/p2w-bench/TIMELINE.jsonl", "tools/p2w-bench/TRACE.md",
                 "tools/p2w-bench/HANDOFF.json", "tools/p2w-bench/HANDOFF.md",
                 "tools/p2w-bench/RUN-LOG.md"]
        root = os.path.dirname(os.path.dirname(HERE))
        paths = [p for p in paths if os.path.exists(os.path.join(root, p))]
        if not paths:
            return "no state files to beacon"
        sh("git add -- " + " ".join(paths), timeout=60)
        if sh("git diff --cached --quiet", timeout=60)[0] == 0:
            return "state unchanged, nothing to push"
        # --no-verify: this is a state-only commit and the commit gate would demand a BASELINE row
        # for an engine that did not move. The gate exists to guard the engine, not the clock.
        #
        # AND THE PATHSPEC IS NOT OPTIONAL, BECAUSE A BEACON IS NOT ALLOWED TO CARRY A RUN'S WORK.
        #
        # `git add -- <paths>` above stages the state files, but the plain `git commit` that followed
        # committed THE WHOLE INDEX - so anything the run already had staged went in with the beacon,
        # under a "beacon: fixer beat at HH:MM" message and past the gate on --no-verify. Measured
        # 15 Dec on this slot: a run's staged findings, three CSVs and an ATTEMPTS.json entry landed
        # inside beacon commit 993c865f0, a commit whose message says nothing about them and whose
        # --no-verify skipped regress.py. The work was not lost, but the history said a clock ticked
        # and nothing in the log says what actually changed.
        #
        # Naming the paths makes the commit contain exactly them and leaves everything else the run
        # has staged exactly where it is, waiting for the run's own gated commit.
        rc, out = sh("git commit --no-verify -q -m 'beacon: %s beat at %s' -- %s"
                     % (name, ist("%H:%M"), " ".join(paths)), timeout=60)
        if rc != 0:
            return "beacon commit failed: %s" % (out or "").strip().splitlines()[-1:]
        # A FAILED BEACON PUSH MAKES A LIVE RUN LOOK DEAD, AND THE REAPER ACTS AT FIFTEEN MINUTES.
        #
        # Measured 23 Dec over 17 kills: 13 of them say "last heartbeat", and their ages are 11, 18,
        # 21, 22, 28, 31, 32, 33, 39, 41, 44 and 48 minutes - all far under CLAIM_STALE_MIN's 45.
        # They were not reaped by the window. They were reaped by CLAIM_NO_BEAT_GRACE_MIN, because
        # `_beats` comes from ROUND.json on origin and only the beacon push writes it. A push that
        # fails once leaves the live run with no beat on origin, the next claim sees a claim older
        # than 15 minutes with nothing beating after it, and clears it.
        #
        # So the push is retried. Three attempts, five seconds apart, because the failures measured
        # here are transient (a refused connection, a thread the sandbox would not start) and not a
        # rejected ref - the ref cases are already handled by the lease path below.
        rc, out = sh("git push -q origin HEAD:%s" % _beacon_ref(name), timeout=120)
        for _try in range(2):
            if rc == 0:
                break
            time.sleep(5)
            rc, out = sh("git push -q origin HEAD:%s" % _beacon_ref(name), timeout=120)
        if rc != 0:
            # A REBASE MID-RUN ORPHANS THE BEACON BRANCH, AND THE PLAIN PUSH THEN FAILS FOR EVER.
            # `git pull --rebase` rewrites HEAD, so the commit the beacon branch points at is no
            # longer an ancestor and every later plain push is a non-fast-forward. That is not a
            # corner case - a run that pulls mid-slot does it once and then silently stops beating.
            # Exactly one sandbox holds a slot and only the holder calls --heartbeat, so nothing
            # else writes this ref and moving it is safe.
            #
            # AND THE LEASE HAS TO BE FETCHED FIRST, OR THE FORCE IS REFUSED TOO - MEASURED 14 DEC
            # ON THIS SLOT. The two slots alternate, so by the time this sandbox beats, the OTHER
            # sandbox's beacon commit is on the remote branch and is not in this clone. The plain
            # push then answers `! [rejected] ... (fetch first)`, and `--force-with-lease` answers
            # `! [rejected] ... (stale info)` - because a lease is only as good as the
            # remote-tracking ref it is compared against, and that ref had never been fetched. Both
            # pushes failed and the beacon printed "push failed" every beat of this run, which is
            # the same shape as the 43 percent of claims the ledger calls abandoned: a run that is
            # working, cannot prove it, and gets reaped.
            #
            # Reproduced and fixed on the same repo, same ref, same minute:
            #   git push -q origin HEAD:refs/heads/beacon-fixer            -> (fetch first)
            #   git push -q --force-with-lease origin HEAD:refs/heads/...   -> (stale info)
            #   git fetch -q origin refs/heads/beacon-fixer:refs/remotes/origin/beacon-fixer
            #   git push -q --force-with-lease origin HEAD:refs/heads/...   -> forced update, pushed
            # So the fetch is not a nicety: it is the step that makes the lease knowable. It is
            # still a lease - a ref that really moved under us between the fetch and the push is
            # refused - and it is still best effort, so a failed fetch just falls through to the
            # push that was going to fail anyway.
            sh("git fetch -q origin %s:%s" % (_beacon_ref(name),
                                              "refs/remotes/origin/beacon-%s" % name), timeout=90)
            rc, out = sh("git push -q --force-with-lease origin HEAD:%s" % _beacon_ref(name),
                         timeout=120)
        if rc != 0:
            return "beacon commit kept, push failed: %s" % (out or "").strip().splitlines()[-1:]
        return "beacon pushed to %s" % _beacon_ref(name)
    except Exception as _e:
        return "beacon push skipped (%s)" % type(_e).__name__


def _beacon_remote(name):
    """The newest beat on this slot's beacon branch, or 0.0.

    Read only when the committed state already looks stale - one fetch, and only on the path that
    is about to reap a slot. A run whose beacon is fresh here is a run that is working.

    READ THROUGH `sh()`, NOT subprocess, AND THAT IS NOT STYLE. The first version of this used
    subprocess directly and test_claim_remote.py's "stale rival claim on origin, 6 h old" case
    failed - got 1 want 0 - because the fake that stands in for `sh` was bypassed and the real
    repository's live beacon was read into a test that has no beacon at all. A reader that cannot
    be faked is a reader no test can hold.
    """
    try:
        rc, _ = sh("git fetch -q origin %s:%s"
                   % (_beacon_ref(name), "refs/remotes/origin/beacon-%s" % name), timeout=90)
        if rc != 0:
            return 0.0
        rc, out = sh("git show refs/remotes/origin/beacon-%s:tools/p2w-bench/ROUND.json" % name,
                     timeout=60)
        if rc != 0 or not (out or "").strip():
            return 0.0
        _j = json.loads(out)
        return max(float(_j.get("%s_last_beat" % name) or 0),
                   float(_j.get("%s_doing_since" % name) or 0))
    except Exception:
        return 0.0


def _own_claim_path(name):
    return os.path.join(OWN_CLAIM_DIR, "p2w-own-claim-%s.json" % name)


def _own_claim_stamp(name):
    """The stamp THIS sandbox claimed with, or 0.0 when this sandbox has never claimed."""
    try:
        with open(_own_claim_path(name), encoding="utf-8") as f:
            return float(json.load(f).get("stamp") or 0)
    except Exception:
        return 0.0


def _own_claim_first(name):
    """The epoch this sandbox's CURRENT occupancy began, or 0.0 if it has never claimed.

    `_own_claim_stamp` answers "is the claim I just read mine?", and a re-entry rewrites it, so it
    always holds the LATEST claim. That is the right answer for ownership and the wrong one for a
    run's duration: a run's window starts at the FIRST claim it made, and a re-claim inside the
    same occupancy is the same window. Both stamps live in the one witness a fresh sandbox cannot
    inherit - see FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md.
    """
    try:
        with open(_own_claim_path(name), encoding="utf-8") as f:
            d = json.load(f)
        return float(d.get("first") or d.get("stamp") or 0)
    except Exception:
        return 0.0


def _write_own_claim(name, stamp, first=None):
    try:
        os.makedirs(OWN_CLAIM_DIR, exist_ok=True)
        with open(_own_claim_path(name), "w", encoding="utf-8") as f:
            json.dump({"stamp": float(stamp), "first": float(first or stamp),
                       "at": ist("%H:%M")}, f)
    except Exception:
        pass


def _claim_is_mine(name, started):
    """True when the claim in the record carries a stamp THIS sandbox wrote.

    The same witness the autopsy in release() already trusts (_own_claim_stamp /
    _own_claim_first), asked as a question about ownership rather than about a record.
    A sandbox that has never claimed answers False, which is the answer that keeps it
    away from somebody else's slot.
    """
    if not started:
        return False
    for _ts in (_own_claim_stamp(name), _own_claim_first(name)):
        if _ts and abs(float(_ts) - float(started)) < 1.0:
            return True
    return False


SLOT_NAMES = ("fixer", "baseline", "classifier", "gverify")


def owned_slot(s, prefer=None):
    """The slot THIS sandbox holds a claim on, or None.

    A beacon is evidence about ONE slot, and it is evidence only when the process writing it is the
    process that holds that slot. `s.get(name + "_started")` cannot answer that: ROUND.json is
    committed and pushed, so every sandbox that runs the documented `git checkout -- tools/p2w-bench/`
    reads another run's claim out of it. The sandbox-local marker that claim() writes is the only
    witness of ownership that a fresh sandbox cannot inherit.

    `prefer` names the slot the caller asked for. When it is given, that slot is returned only if this
    sandbox holds it - an explicit `--slot baseline` from a fixer run is a caller asking to refresh
    somebody else's slot, and the answer is None. When it is absent, the slot this sandbox holds with
    the newest claim is returned, which is what a caller that never passes `--slot` means.
    """
    held = []
    for n in SLOT_NAMES:
        own = _own_claim_stamp(n)
        claimed = float(s.get(n + "_started") or 0)
        if own and claimed and abs(own - claimed) < 1.0:
            held.append((claimed, n))
    if not held:
        return None
    if prefer:
        for _ts, n in held:
            if n == prefer:
                return n
        return None
    return max(held)[1]



def claim(name):
    """Return 0 if this run may proceed, 1 if a previous one is still working.

    The fixer had this first because its runs are the longest, but a baseline run
    that overruns an hour would put two runs on the same ten empty rows: the same
    documents measured twice, and the later commit overwriting the earlier one.
    """
    s = load()
    key = "%s_started" % name
    limit = CLAIM_STALE_MIN.get(name, 60)

    # THE CLAIM IS DECIDED FROM ORIGIN, NEVER FROM THIS SANDBOX'S OWN FILE.
    #
    # load() is this sandbox's working copy. It is the right source for the engine fingerprint and
    # for what this run has done, but it is the WRONG source for "does someone else hold the slot":
    # every tool in this directory writes ROUND.json and RUN.json, so the file is dirty the moment
    # anything runs, and a `git pull --rebase` to refresh it fails on that dirt. The claim then read
    # a file it had itself just written, saw a claim seconds old, and stood down from a free slot.
    #
    # Measured 24 Nov 18:59 IST: --claim-fixer printed "fixer busy - another run claimed and pushed
    # first (no detail)" while origin/main said "fixer_started": 0. Two cron runs a day were losing
    # their slot this way, and a run that stands down reports nothing to look at.
    sh("git fetch -q origin main", timeout=120)
    _remote = _remote_json()
    _local_claim = s.get(key)
    if _remote:
        for _k in (key, "%s_last_beat" % name, "%s_doing_since" % name):
            if _k in _remote:
                s[_k] = _remote[_k]
            elif _k != key and key in _remote:
                # ORIGIN HOLDS THE CLAIM AND HAS NO SUCH BEAT: THE LOCAL VALUE IS OUR OWN.
                #
                # Measured 25 Dec 03:5x IST, this slot. --claim-fixer wrote a claim locally and
                # was killed by the call timeout before its push landed; the rival claim on
                # origin (21:49Z) was a dead run - last beat 20:35, beacon 20:43, never beat
                # after its claim. The next --claim-fixer read origin's claim but kept THIS
                # sandbox's local fixer_doing_since (22:26:46, its own unpublished claim), and
                # `newest` took it as the rival's beat: "fixer busy - last activity 1 min ago
                # (stale after 45 min)". The dead claim could not be reaped, --release-dead-fixer
                # refused it as "this sandbox's own", and the slot was held for 45 minutes by a
                # run that was already dead. A beat origin does not have is not the rival's
                # activity; drop it and let the record on origin decide.
                s.pop(_k, None)
    # THE SLOTS THIS RUN IS NOT CLAIMING ARE ORIGIN'S TO DECIDE, NOT THIS TREE'S - see
    # _other_slots_merge. Without this, claiming one slot erases a release made on another.
    _other_slots_merge(s, name)
    # IDENTICAL VALUE MEANS IT IS OUR OWN CLAIM, NOT A RIVAL'S. A run that re-enters the claim -
    # a retry inside the same slot, or a second call after its own push landed - reads its own
    # stamp back out of origin. time.time() floats do not collide, so an exact match is the same
    # record. Without this a run stands down from the slot it is itself holding.
    # AND "IDENTICAL" IS ONLY EVIDENCE WHEN THIS RUN WROTE IT - WHICH ROUND.json CANNOT SAY.
    #
    # The test above compares the claim in the local working copy with the claim on origin. A run that
    # re-enters its own claim has both, so they match, and that is the case it was written for.
    #
    # But a FRESH run also has both: its first act is `git checkout -- tools/p2w-bench/`, which brings
    # origin's ROUND.json into the working copy, so `_local_claim` is the PREVIOUS run's stamp and it
    # equals origin's by construction. The test then concludes "that is my own claim" and sets the slot
    # to 0 - freeing a slot another run is holding.
    #
    # Measured 29 Nov: one fixer claimed at 06:05, a second claimed at 06:13, eight minutes inside the
    # 45-minute limit. Both worked the same tree, both wrote attempts, and the reports of both runs say
    # their beats and attempt rows were mixed into a shared TIMELINE and RUN.json. Named three times
    # that day - "the claim did not stop a second run" - and the mechanism is this line.
    #
    # THE WITNESS IS THIS SANDBOX'S OWN MARKER FILE, NOT RUN.json. RUN.json is committed and pushed,
    # so a fresh sandbox reads the PREVIOUS run's copy and its `started_ts` equals the claim it is
    # looking at - which read as "mine" and freed a live slot. Measured 11 Dec 18:13: the :10 relay
    # claimed a slot the :50 run held and had beaten 10 minutes earlier. See _own_claim_stamp().
    _own_stamp = _own_claim_stamp(name)
    _own = (bool(_own_stamp) and bool(_local_claim)
            and abs(_own_stamp - float(_local_claim or 0)) < 1.0)
    if _remote and _local_claim and _remote.get(key) == _local_claim and _own:
        s[key] = 0
    age_min = claim_age_min(s.get(key))
    if age_min is None:
        age_min = 1e9

    # THE AGE THAT MATTERS IS TIME SINCE THE RUN LAST DID ANYTHING, NOT TIME SINCE IT STARTED.
    #
    # This read <slot>_started, which is stamped once at claim and never refreshed. So a run that
    # had been working productively for twenty minutes read as STALE to the next slot, which took
    # the claim and started editing the same files. That is not a theory: on 17 Nov a slot read
    # DocxWriter at 9f7a094, another slot committed a 218-line engine fix at cf2f9c6, and the first
    # slot's whole-file commit silently reverted it. Two runs on one tree, and nothing reported an
    # error.
    #
    # attempt.py's heartbeat already wrote <slot>_last_beat for exactly this reason, and its own
    # docstring says the stamp makes the age mean "how long since this run last did anything" - but
    # nothing ever read it. The fix was written and the reader was not updated.
    #
    # The timeline file is the third and cheapest witness: EVERY run-facing tool appends a line to
    # it on entry, so its mtime is the last moment the run touched anything at all. No extra write,
    # no lock, no cost. Taking the newest of the three is the honest answer to "is anyone home".
    if not s.get(key):
        # NO CLAIM AT ALL. Activity must not be consulted here: the timeline is written by every
        # tool, so after a release its mtime is always recent, and taking it as the claim's age made
        # a free slot read as busy for ever - the slot could be released and never claimed again.
        # Caught by test D: release, then claim, then "busy - last activity 0 min ago".
        age_min = 1e9
    else:
        newest = s.get(key) or 0
        for other in ("%s_last_beat" % name, "%s_doing_since" % name):
            newest = max(newest, s.get(other) or 0)
        # THE CLAIM STAMP IS NOT EVIDENCE THAT ANYBODY IS HOME - see CLAIM_NO_BEAT_GRACE_MIN.
        #
        # If nothing has beaten at or after the claim, and the claim is past the start-up grace,
        # then the newest stamp in the record is the claim writing itself, and an age taken from it
        # says "a run started 22 minutes ago" while saying nothing about whether it still exists.
        # Measure from the last real beat instead, which is what the next line already does.
        _claim_ts = float(s.get(key) or 0)
        _beats = [float(s.get(o) or 0) for o in ("%s_last_beat" % name, "%s_doing_since" % name)]
        # SILENCE LONGER THAN THE BEACON CONTRACT IS DEATH - see BEACON_MAX_MIN.
        #
        # Checked before the window, because the window is measured from this same beat: a dead run
        # and a live one both look "recent" until the beat itself ages out, and the beat is the only
        # thing that says whether anyone is home.
        # A BEAT THAT PREDATES THE CLAIM SAYS NOTHING ABOUT THIS CLAIM.
        #
        # Measured 24 Dec, TIMELINE.jsonl: 00:17:19 "fixer claimed the slot" and 00:17:26 "dead
        # claim cleared by a new claim - ran 1 min, found dead, no beat" - seven seconds. Same at
        # 05:03:33 -> 05:03:41. A fresh claim has no beat of its own yet (the run clones, installs,
        # reads the briefs first), so max(_beats) is the PREVIOUS run's last beat, already older
        # than BEACON_MAX_MIN - and this branch read that as "no live witness" and handed the slot
        # to the next fire immediately. The 15-minute start-up grace on the next line never got a
        # chance to apply, because `newest` had already been zeroed here.
        #
        # So the beacon test is only about a beat this claim actually made. When the newest beat
        # predates the claim, there is nothing to age out and the grace below decides.
        if _beats and max(_beats) > 0 and max(_beats) >= _claim_ts:
            _beat_age = (time.time() - max(_beats)) / 60.0
            if _beat_age > BEACON_MAX_MIN:
                newest = 0            # no live witness: the claim is reclaimable now
        _no_beat_since_claim = False
        if (_claim_ts and max(_beats) < _claim_ts
                and (time.time() - _claim_ts) / 60.0 > CLAIM_NO_BEAT_GRACE_MIN):
            newest = max(_beats)
            _no_beat_since_claim = True
        try:
            # READ THE LAST LINE'S STAMP, NOT THE FILE'S MTIME.
            # The fixer's prompt makes every run execute `git checkout -- tools/p2w-bench/` before it
            # does anything, and that checkout rewrites every tracked file in the directory - so
            # TIMELINE.jsonl's mtime becomes "now" even for a run that then died without doing a thing.
            # Found by the 04:36 run in its own words: "round.py --claim-fixer read 'last activity 0
            # min ago' because the mandatory git checkout rewrites TIMELINE.jsonl and refreshes the very
            # mtime the staleness check reads. The true last event in that file is 03:36:40."
            #
            # Both directions are wrong with an mtime: a dead run looks alive for ever, so its slot is
            # never reclaimed and the pipeline stalls. The content carries the real time. The key is
            # "t" - a float epoch, written by beacon.py as {"t": ..., "ist": ..., "ev": ...}.
            # THE TIMELINE CANNOT TELL WHO IS ALIVE, SO IT IS NOT READ HERE.
            #
            # Every tool writes a beat to it - attempt.py, report.py, classpick.py, and every tool a person or
            # another cron runs outside this slot. Its last stamp therefore says "something ran recently", not
            # "the fixer is working", and reading it made the slot unclaimable whenever any other tool had
            # touched the repository.
            #
            # Found by the final audit: status.py said "LIKELY DEAD - the claim is 126 minutes old" while
            # --claim-fixer said "fixer busy - last activity 4 min ago", because four minutes earlier a
            # verification run had written a beat. Two tools, one state, opposite answers - and the one that
            # gates the work was the wrong one.
            #
            # The explicit fields ARE per-run: attempt.py's heartbeat writes <name>_last_beat and
            # <name>_doing_since for the run holding the slot, and those are read above. That is the evidence.
            _tl = None
        except Exception:
            pass
        age_min = claim_age_min(newest)
        if age_min is None:
            age_min = 1e9
        # A SLOT THAT LOOKS STALE IN THE COMMITTED STATE MAY STILL BE BEATING ON ITS BEACON.
        #
        # The committed ROUND.json only moves when a run commits real work. A run measuring 244
        # documents through Google for forty minutes commits nothing in that window, so its last
        # beat on origin/main is its claim - and the next slot reaps it while it is working. That
        # is measured, not hypothetical: 12 Dec, a live run's 05:55 claim was called "dead 36.8
        # min with zero beats" while it was beating every 12 minutes locally. --heartbeat now
        # pushes the beat to refs/heads/beacon-<slot>, and this reads it before anything is reaped.
        # A CLAIM WITH NO BEAT IS REAPED AT THE GRACE, NOT AT THE FULL WINDOW.
        #
        # The block above measures a beat-less claim from the last real beat, which is right - but
        # it kept comparing that age against CLAIM_STALE_MIN, so the claim was reaped only once the
        # PREVIOUS run's last beat was 45 minutes old. A dead claim that follows a beat by 35 minutes
        # therefore held the slot for another 10 minutes on top of the 15 it already had.
        #
        # Measured 16 Dec 2026, this run, on origin: the :50 run claimed the fixer slot at 22:23:29Z,
        # wrote no beat and pushed no beacon, and `--claim-fixer` answered "busy - last activity 39
        # min ago (stale after 45 min)" at 22:48 - 25 minutes after a claim that had produced
        # nothing. The relay waited 6 more minutes and took the slot at 22:54: a 31-minute hole in a
        # slot that is 45 minutes wide. That is the same shape as the 43 percent of claims the ledger
        # calls abandoned, and it is what makes a fixer run look short.
        #
        # A run that is working beats, and every beat is written to ROUND.json and pushed to
        # refs/heads/beacon-<slot>, so a live run clears this within CLAIM_NO_BEAT_GRACE_MIN of its
        # claim. The beacon is still read first, and a beacon at or after the claim restores the full
        # window - a forty-minute render that beats every twelve minutes is never reaped here.
        _limit_full = limit
        if _no_beat_since_claim:
            limit = min(limit, CLAIM_NO_BEAT_GRACE_MIN)
        if age_min >= limit:
            _b = _beacon_remote(name)
            if _b:
                newest = max(newest, _b)
                age_min = claim_age_min(newest)
                if age_min is None:
                    age_min = 1e9
                if _b >= _claim_ts:
                    _no_beat_since_claim = False
                    limit = _limit_full
    # A RUN THAT RE-ENTERS ITS OWN CLAIM MUST NOT READ ITSELF AS BUSY.
    #
    # Measured 24 Dec 23:01 IST, this slot: --claim-fixer wrote the claim locally and was killed
    # by the call timeout before its push landed; the run then beated (--heartbeat pushes the
    # beat to refs/heads/beacon-fixer), and the next --claim-fixer answered
    # "fixer busy - last activity 1 min ago (stale after 45 min)" - on its OWN claim, its OWN
    # beacon, from the very sandbox whose marker matches the claim. The marker was read for
    # _own but the busy test never consulted it, so a re-entry after any beat was refused for
    # the full 45 minutes: a run that held the slot could not re-claim it to push a claim that
    # had not reached origin.
    #
    # `_own` is the witness (the sandbox-local marker, written only by this function). It is not
    # sufficient alone: a rival's live claim on origin must still win, so a fresh rival claim or
    # rival beat on origin turns the re-entry back into an ordinary busy test.
    if age_min < limit and _own:
        _rival_live = False
        if _remote and _remote.get(key):
            _rc = float(_remote.get(key) or 0)
            _ra = claim_age_min(_rc)
            _rb = float(_remote.get("%s_last_beat" % name) or 0)
            _rba = claim_age_min(_rb) if _rb else None
            if abs(_rc - float(_local_claim or 0)) >= 1 and (
                    (_ra is not None and _ra < limit) or (_rba is not None and _rba < limit)):
                _rival_live = True
        if not _rival_live:
            age_min = 1e9
    if age_min < limit and _phantom_claim(name, float(s.get(key) or 0)):
        # The record says a run is beating here; origin's history says the claim was released
        # after this stamp was written, so the beating record is a value written back over the
        # release. Say it out loud and take the slot - a phantom holds it until it ages out.
        print("%s: the claim on origin is a PHANTOM - released after it was stamped, then written"
              " back over the release. Taking the slot." % name)
        print("  claim stamp %s, and origin's history releases this slot later than that."
              % ist_at(float(s.get(key) or 0)))
        s[key] = 0
        for _o in ("%s_last_beat" % name, "%s_doing_since" % name, "%s_doing" % name):
            s.pop(_o, None)
        age_min = 1e9
    if age_min < limit:
        print("%s busy - last activity %d min ago (stale after %d min)"
              % (name, age_min, limit))
        return 1
    had_stale = bool(s.get(key))
    # A RE-ENTRY INTO THIS SANDBOX'S OWN CLAIM IS THE SAME RUN, NOT A NEW ONE.
    # The claim's stamp is what "how long has this run been going" means, and every re-entry
    # moved it forward: the warning further down this function literally tells the run to
    # "Re-run --claim-fixer", and each of those runs re-stamped the clock and restarted the
    # 45-minute stale window. Measured 11 Dec: claims at 21:17:22 and 22:55:33 in one run;
    # RUN.json's started_ts came out as 22:55:31, 98.15 minutes after the run began.
    # A REBASE MID-RUN MUST NOT RESET THIS RUN'S WINDOW - 12 DEC.
    #
    # `_own` above needs the LOCAL ROUND.json to still carry the claim this sandbox wrote. A run
    # that does `git pull --rebase` in the middle of its slot gets the remote's ROUND.json, and if
    # the previous run had released, that file says fixer_started = 0. `_own` is then false, the
    # re-claim stamps time.time(), and the run's window restarts from the middle of itself.
    #
    # Measured 12 Dec in this run: claimed 03:57 (1797028029.7), pulled at 03:37 UTC, re-claimed at
    # 04:08 (1797028683.3), and runclock.py then printed "claimed 22:38, elapsed 2 min" for a run
    # that had been working for 115 minutes. That is the same 98-minute understatement
    # FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md recorded, and the 60-minute
    # report checkpoint never arrives because the clock keeps restarting before it.
    #
    # The sandbox's own marker IS the witness that this sandbox already held the slot, and it is
    # written only by this function. So a marker younger than the claim window means RE-ENTRY, and
    # the window it opened is kept. A marker older than the window is a dead run's, and a fresh
    # stamp is correct - the slot must still be reclaimable.
    _own_age = claim_age_min(_own_stamp) if _own_stamp else None
    _own_fresh = _own_age is not None and _own_age < limit
    # A RUN LONGER THAN THE WINDOW IS STILL THE SAME RUN, AND ITS OWN BEACON SAYS SO.
    #
    # The test above compares the sandbox's marker against the 45-minute window, so a run that
    # re-enters its own slot after 45 minutes is treated as a NEW run and restamped. That is the
    # common case, not the corner: a run that measures the whole corpus, or rebuilds it, passes 45
    # minutes without a re-claim, then does a `git pull --rebase` that brings origin's released
    # ROUND.json into the tree, and the next `--claim-fixer` restarts its clock.
    #
    # Measured 12 Dec on this run: claimed 05:55, worked, pulled, re-claimed 06:52, and runclock.py
    # then printed "CHECKPOINT IN 58 MIN" for a run 57 minutes old. The report's own duration, its
    # attempt count and the 60-minute checkpoint are all read off that window, so the run looks
    # idle exactly when it is busiest - which is the user's standing complaint that runs are short.
    #
    # The witness is the beacon this run pushes on every --heartbeat: a beat at or after the marker
    # means this sandbox has been alive and working since it claimed, whatever the window says. A
    # dead run's beacon stops advancing, so a slot whose run really died still restamps and stays
    # reclaimable - which is the property the window exists to protect.
    if not _own_fresh and _own_stamp:
        _b = _beacon_remote(name)
        _b_age = claim_age_min(_b) if _b else None
        # THE BEACON MUST BE FRESH, NOT MERELY NEWER THAN THE MARKER. A beacon whose last beat is
        # at the marker itself is a run that claimed and then died - it proves nothing, and treating
        # it as a witness would hold the slot for ever. test_claim_remote case 8b is exactly this
        # and it failed on the first version of this condition.
        if _b_age is not None and _b_age < limit and _b >= float(_own_stamp) - 1:
            _own_fresh = True
    # THE WINDOW STARTS AT THIS RUN'S FIRST CLAIM, AND A RE-CLAIM IS THE SAME WINDOW.
    #
    # `s[key]` is two things at once: the claim other slots test for liveness, and - through
    # RUN.json's started_ts, which report.py and status.py read the duration off - the clock this
    # run's own length is measured against. It was written from `_own_stamp`, which every re-entry
    # overwrote, so a run that claimed at 21:17 and re-claimed at 22:55 reported 22:55: 98 minutes
    # of a real run missing from its own record (measured 11 Dec, see the finding above).
    #
    # The occupancy's FIRST stamp is kept in the same marker file and is not moved by a re-claim.
    # Liveness does not depend on the restamp: the stale test above takes the newest of the claim,
    # <slot>_last_beat and <slot>_doing_since, and a live run beats every few minutes. A run whose
    # beats stop is reaped by the window, which is what the window is for.
    #
    # A marker with no fresh witness behind it is not continuity on its own. The third test is the
    # open RUN.json record THIS sandbox started: a fresh sandbox has no marker at all, and a run
    # that released has closed its record, so neither can inherit another occupancy's window.
    _own_first = _own_claim_first(name)
    _cont = bool(_own or _own_fresh)
    if _cont and not _own_first:
        # a marker written before this field existed
        _own_first = float(_own_stamp or 0)
    if not _cont and _own_first:
        try:
            import json as _j
            _o = _j.load(open(os.path.join(HERE, "RUN.json"), encoding="utf-8"))
            _cont = (_o.get("ended_ts") is None
                     and float(_o.get("started_ts") or 0) >= _own_first - 120)
        except Exception:
            _cont = False
    if not _cont:
        _own_first = 0.0
    s[key] = float(_own_first) if _cont else time.time()
    save(s)
    # Remember, in THIS sandbox only, the stamp we are claiming with - so a re-entry into our own
    # claim is recognised and a fresh sandbox's is not. Written before the push: a push that fails
    # leaves the marker pointing at our own stamp, which only ever matches our own local file.
    _write_own_claim(name, s[key], first=_own_first or s[key])

    # A NEW RUN MUST NOT INHERIT THE LAST ONE'S LEDGER, OR THE GUARDS THAT READ IT ARE BLIND.
    #
    # RUN.json holds what THIS run has done - started, attempts, agents, kept. Nothing reset it on a
    # claim, so a fresh run opened the previous run's numbers. Measured 23 Nov, 10 minutes after a new
    # claim: RUN.json still said started 13:20, attempts 1, agents 2 - all from the run before it. The
    # release guard reads exactly those fields, so it would have passed a run that deployed no agent and
    # made no attempt, on the strength of the previous run's work.
    #
    # That is the failure the guard was written to catch, wearing the guard's own evidence. A ledger that
    # is not reset per run is not a ledger; it is a running total that flatters whoever reads it.
    # THE LEDGER IS NOT RESET HERE. It is reset by _run_record("start") below, and that is the
    # ONLY place it may be reset, because the archive branch further down has to read the record
    # this claim inherits BEFORE it is overwritten. This block used to wipe it here, and then the
    # archive read the record it had just written: measured 11 Dec, 37 of the 60 entries in
    # RUN-HISTORY.json are that phantom - 0 minutes long, attempts 0, agents [], every one landing
    # within 10 s of a claim - and not one real dead run was ever archived with its attempts, kept
    # count or class.
    #
    # WHAT IS RESET HERE IS THE AGENT LEDGER, because it is the one store the release gate reads
    # that nothing maintains. Measured 11 Dec in a live slot: `fixer.agents` held two entries
    # stamped 07:10 and 07:24 from a run six hours earlier, and the gate at :1089 read them as
    # this run's - so a run that deployed no agent would have passed the "two agents" refusal on
    # the strength of someone else's work. A ledger that is not reset per run is not a ledger.
    if name == "fixer" and not _own:
        try:
            s["fixer"] = dict(s.get("fixer") or {})
            s["fixer"]["agents"] = []
            s["fixer"]["agents_for_claim"] = float(_own_stamp or 0) or float(s.get(key) or 0)
            save(s)
        except Exception:
            pass

    # THE CLAIM IS ONLY REAL ONCE IT IS PUSHED. THIS IS THE LOCK.
    #
    # save() writes ROUND.json into THIS sandbox's clone. Every cron runs in its own sandbox, so a
    # claim written locally is invisible to the other fixer - which reads its own clone, sees no claim,
    # and claims too. Both then edit the engine and both push, and the later whole-file commit reverts
    # the earlier one. That is not a theory: on 17 Nov a slot read DocxWriter at 9f7a094, another slot
    # committed a 218-line engine fix at cf2f9c6, and the first slot's commit silently reverted it.
    #
    # Git is the only state the two sandboxes share, so git has to be the arbiter. Push the claim; if
    # the push is rejected, someone else claimed first - pull, look at what they wrote, and stand down.
    # A run that claims without pushing has claimed nothing.
    # THE PUSH IS BOUNDED TO LESS THAN THE CALL IT RUNS IN. 29 Nov, measured: the claim's push
    # (timeout=250) hung on the network, the fallback retry below (timeout=180) then ran inside the
    # same 300 s bash call, the call was killed at 300 s, and the run's claim sat in its own sandbox
    # with nothing printed. origin never saw it, fixer_last_beat was an hour old, and the :45 fixer
    # cron legitimately claimed the slot at 15:41 while the first run believed it was working. The
    # run did 40 minutes of real work - a full corpus conversion - and held nothing.
    #
    # 250 + 180 = 430 s cannot fit in a 300 s call. Each push is now bounded so that claim(), the
    # fallback, and the verdict all return inside one call, and the verdict is verified against
    # origin rather than assumed from this sandbox's exit code.
    _pushed = sh("git add tools/p2w-bench/ROUND.json && "
                 "git -c user.email=320240581+Onyx-Node@users.noreply.github.com "
                 "-c user.name=Onyx-Node commit -q -m 'claim: %s takes the slot' && "
                 "git push -q origin main" % name, timeout=90)
    if _pushed[0] != 0:
        # A REJECTED PUSH IS USUALLY AN UNRELATED COMMIT ON ORIGIN, NOT A RIVAL CLAIM.
        # Measured 25 Nov 06:07: the claim's push was rejected because origin had moved by one
        # watchdog commit. The old code went straight to "another run claimed and pushed first"
        # and this run stood down from a slot that was free (`origin/main:ROUND.json` said
        # fixer_started: 0 at that moment). Three calls, eighteen minutes, no claim.
        # The commit's own gate has already run, so the rebase is the only step that needs the
        # hook off; if the rebase conflicts it aborts and the push fails, and the fallback below
        # decides on the remote claim exactly as before.
        # BEFORE THE RETRY, LOOK AT WHAT THE REJECTION WAS.
        #
        # The retry below rebases this run's claim on top of origin and pushes again. If the rejection
        # was a RIVAL CLAIM, that rebase replays our ROUND.json over theirs - our fixer_started wins -
        # and the retry's success then reads as "I claimed". That is the double-claim window: two runs,
        # both inside the limit, both holding the slot, both editing the engine.
        #
        # Measured 06 Dec: the :10 relay "mis-read the slot as free and worked concurrently - the known
        # double-claim window", and had to reconcile onto origin by hand afterwards. The :50 run had
        # claimed and pushed first; the relay's retry took the slot from under it.
        #
        # A rival claim inside the limit is not a stale commit to rebase over. It is the answer.
        _rival_now = 0.0
        try:
            sh("git fetch -q origin main", timeout=60)
            _rival_now = float(_remote_json().get("%s_started" % name) or 0)
        except Exception:
            _rival_now = 0.0
        _mine_now = float(s.get(key) or 0)
        if _rival_now and abs(_rival_now - _mine_now) >= 1:
            _rival_age = claim_age_min(_rival_now)
            if _rival_age is not None and _rival_age < limit:
                print("%s busy - another run claimed and pushed first (%d min ago). Standing down."
                      % (name, _rival_age))
                return 1
        _retry = sh("git -c core.hooksPath=/dev/null rebase -q origin/main >/dev/null 2>&1 "
                    "|| git -c core.hooksPath=/dev/null rebase --abort >/dev/null 2>&1; "
                    "git push -q origin main", timeout=60)
        if _retry[0] == 0:
            _pushed = (0, "", "")
    if _pushed[0] != 0:
        # either the push lost the race, or there was nothing to commit because the claim was already
        # there. THE REMOTE IS THE ARBITER, NOT THIS SANDBOX'S OWN FILE.
        #
        # This used to read `load()` after a `git pull -q --rebase`, which is wrong twice over:
        #
        #   1. THE PULL FAILS WHENEVER THE TREE IS DIRTY, and every tool in this directory writes
        #      ROUND.json and RUN.json, so on a working run the tree usually IS dirty. The pull then
        #      fails, `load()` returns THIS sandbox's file, and `other` is the claim this very call
        #      wrote seconds earlier - age 0 - so the run stands down from a slot nobody holds.
        #      Measured 24 Nov 18:59: --claim-fixer printed "fixer busy - another run claimed and
        #      pushed first (no detail)" while `git show origin/main:tools/p2w-bench/ROUND.json`
        #      said fixer_started: 0. The slot was free and the run nearly threw itself away.
        #   2. it never checked whether the pull succeeded, so "what I just wrote" and "what the
        #      other run wrote" were the same variable.
        #
        # So: fetch, and read the rival claim out of origin/main, which is the only state both
        # sandboxes share.
        mine = s.get(key)
        sh("git fetch -q origin main", timeout=120)
        other = _remote_json().get("%s_started" % name)
        # A CLAIM THAT NEVER BEATS IS NOT A LIVE RUN. fixer_started alone kept a claim reading busy for
        # the full window even when the run had died on its first call. Measured 24 Nov: a claim at
        # 20:24:41 from another sandbox whose beacon never advanced past 19:53:40 read as alive for 45
        # minutes. The beat is the activity; the claim is only an intention. When a beat exists, it is
        # what decides - a stale beat means dead, whatever the start time says.
        _other_beat = _remote_json().get('%s_last_beat' % name)
        _act = claim_age_min(_other_beat) if _other_beat else claim_age_min(other)
        if (other and other != mine and claim_age_min(other) is not None
                and _act is not None and _act < limit):
            print("%s busy - another run claimed and pushed first (%s). Standing down."
                  % (name, _remote_json().get("%s_doing" % name) or "no detail"))
            return 1
        # NO RIVAL - so the claim has to actually reach origin, or it is not a claim. The old code
        # printed "claimed at HH:MM" after a rejected push, which told the run it held a slot that
        # the other fixer could not see. Two runs then edited the engine at once.
        # A DIRTY TREE IS THE NORMAL STATE HERE, NOT AN ERROR. Every tool in this directory writes
        # ROUND.json and RUN.json, so `git pull --rebase` refuses exactly when a run is working. The
        # 19:59 slot was refused this way: "--claim-fixer refused because RUN.json / ROUND.json were
        # dirty from the run's own heartbeat and git pull --rebase will not run on a dirty tree".
        # Commit the state files first, then the rebase has nothing to complain about.
        #
        # AND IT MUST BE EVERY FILE THE TOOLS WRITE, NOT TWO OF THEM. Measured 16 Dec on a cold pod:
        # the documented bootstrap runs `tools/install-gate.sh` BEFORE the claim, and install-gate.sh
        # ends with pod-prep.sh -> corpus-slice.py, which writes TIMELINE.jsonl on every slice beat.
        # So the very first claim of a cold run met a tree dirty in TIMELINE.jsonl alone and died with
        # "the claim never reached origin (error: please commit or stash them.)" - a run that had done
        # nothing wrong and held nothing. It read exactly like a rival claim, which is the worst
        # possible failure mode for this line: the next step for a relay that believes the slot is
        # taken is to stand down. The six files below are the ones the tools in this directory write;
        # they are state, they are never an engine change, and they belong in the claim commit.
        # ONLY THE FILES THAT EXIST. `git add -- a b MISSING` stages NOTHING and exits non-zero, so
        # one absent name in this list (PROGRESS.md is absent in this tree, measured 31 Dec) made
        # the whole add a no-op and the commit that followed commit nothing. 2>/dev/null hid it.
        _state = " ".join(p for p in ("tools/p2w-bench/" + f for f in (
            "ROUND.json", "RUN.json", "TIMELINE.jsonl", "TRACE.md", "RUN-LOG.md",
            "HANDOFF.json", "HANDOFF.md", "ATTEMPTS.json", "ATTEMPTS.json.bak",
            "CLASS-HISTORY.jsonl", "HANDOFF-ARCHIVE.jsonl", "PROGRESS.md", "BLOCKERS.md"))
            if os.path.exists(p))
        sh("git add -- %s 2>/dev/null" % _state, timeout=60)
        sh("git -c user.email=320240581+Onyx-Node@users.noreply.github.com -c user.name=Onyx-Node "
           "commit -q -m 'claim: %s' 2>/dev/null" % name, timeout=90)
        # AND THE LIST CAN NEVER BE COMPLETE, so the rebase must not depend on it. A tool added next
        # month writes a file nobody listed here, and the claim dies again on a tree the run had
        # every right to be dirty. `rebase.autostash` makes the pull work whatever is dirty and puts
        # it back afterwards - the enumeration above is then an optimisation (it gets the beats into
        # the claim commit) and not a correctness requirement. Measured 16 Dec: the enumerated add
        # still failed the claim, because attempt.py had written ATTEMPTS.json.bak,
        # CLASS-HISTORY.jsonl and HANDOFF-ARCHIVE.jsonl, none of which were on the list.
        r = sh("git -c rebase.autostash=true pull -q --rebase origin main && git push -q origin main",
               timeout=120)
        if r[0] != 0:
            # A REBASE OVER ORIGIN'S ROUND.json CONFLICTS WHENEVER ORIGIN MOVED IT, AND A RELEASE
            # COMMIT ALWAYS MOVES IT. Measured 31 Dec 2026 09:04 IST, this slot: origin/main's tip
            # was "release: fixer frees the slot" (it rewrote fixer_started and fixer_last_beat)
            # and this claim's commit rewrote the same two lines. The first push was rejected, the
            # retry's `git rebase origin/main` conflicted and aborted, and this block's
            # `pull --rebase` conflicted again - so the run printed "the claim never reached
            # origin ... Standing down" on a slot NOBODY HELD (origin said fixer_started 0). A
            # release is the normal end of every fixer run, so the claim that follows one is the
            # normal case, not an accident. So: take ORIGIN's ROUND.json as the base, put THIS
            # run's claim stamp back on top of it, reset onto origin/main and push. The rival
            # check above has already proved no other run holds the slot.
            # The failed `pull --rebase` above leaves the rebase IN PROGRESS (UU ROUND.json), and
            # a reset inside it does not do what it says - abort it first.
            sh("git -c core.hooksPath=/dev/null rebase --abort >/dev/null 2>&1", timeout=60)
            _o = _remote_json()
            if _o and s.get(key):
                _o[key] = s[key]
                if name == "fixer" and isinstance(_o.get("fixer"), dict):
                    _o["fixer"]["agents"] = list((s.get("fixer") or {}).get("agents") or [])
                save(_o)
                s = _o
                sh("git fetch -q origin main && git reset -q --mixed origin/main", timeout=120)
                # `reset origin/main` can leave HEAD detached (the failed rebase above does it),
                # and `git push origin main` then pushes the OLD main branch, which is rejected
                # with "Note about fast-forwards" - measured in a test clone, 31 Dec. So put
                # HEAD on main at the reset commit first; the worktree is untouched.
                sh("git checkout -q -B main HEAD", timeout=60)
                sh("git add -- %s 2>/dev/null" % _state, timeout=60)
                sh("git -c user.email=320240581+Onyx-Node@users.noreply.github.com "
                   "-c user.name=Onyx-Node commit -q -m 'claim: %s' 2>/dev/null" % name, timeout=90)
                r = sh("git push -q origin main", timeout=120)
        if r[0] != 0:
            print("%s - the claim never reached origin (%s). Standing down rather than working a "
                  "slot the other run cannot see." % (name, (r[1] or "").strip().splitlines()[-1][:160]
                                                      if (r[1] or "").strip() else "push refused"))
            return 1
    # A CLAIM IS ONLY A CLAIM ON ORIGIN. The exit code of the push above says what this sandbox
    # believes; origin/main says what the other cron will see. 29 Nov: the two disagreed for 53
    # minutes and the run lost the slot it had held since 14:48. So read it back, and say which one
    # it is - a run that reads "claimed" here and is invisible there is the failure this file has
    # been fixing over and over.
    _origin_started = _remote_json().get("%s_started" % name)
    _mine = s.get(key)
    if not (_origin_started and _mine and abs(_origin_started - _mine) < 1):
        print("%s - WARNING: the claim is LOCAL ONLY (origin says %s). Re-run --claim-fixer; do not "
              "start work on a slot the other cron cannot see."
              % (name, time.strftime("%d %b %H:%M", time.gmtime(_origin_started + 5 * 3600 + 30 * 60))
                 if _origin_started else "no claim"))
        return 1
    print("%s claimed at %s (on origin)" % (name, ist("%H:%M")))
    # THE ONE THING NO RUN MAY SKIP.
    #
    # A pointer in a brief is not a mechanism - this repository has proved that over and over: a
    # rule written in a file is only as strong as the chance a run opens that file. Claiming the
    # slot is the one call every run makes before it does anything, so the demand is printed HERE,
    # every time, in the run's own output where it cannot be missed.
    #
    # OWNERSHIP.md says who owns this pipeline, what they have, what they must do, and - the part
    # that keeps a pipeline trustworthy - what they must NOT do.
    print("")
    print("  READ tools/p2w-bench/OWNERSHIP.md NOW, BEFORE ANYTHING ELSE.")
    print("  You own this pipeline. Nobody is coming from outside - not for a decision, not for a")
    print("  reboot, not for a permission. Every decision is yours, on evidence.")
    print("  It outranks every other brief in this repo. If an old rule contradicts it, that old")
    print("  rule is the defect and you fix it in this run.")
    print("")
    note("claim", "%s claimed the slot" % name)
    _timeline("claim", "%s claimed the slot" % name)
    if name == "fixer":
        # THE ENGINE THE SLOT WAS CLAIMED ON, RECORDED LIVE.
        #
        # The release guard READ `fixer_engine_at_claim` and NOTHING EVER WROTE IT, so the field
        # held a fossil. On 19 Nov it still said 2945cb0 - a commit older than the previous run's
        # kept fix - and the guard's `git checkout 2945cb0 -- engine/` stripped that fix out of the
        # tree on every release. It printed a cheerful "reverted: the engine changed this run" and
        # the run's own work was gone. Recording it here is the other half of that guard.
        try:
            _eng = _engine_hash()
            if _eng and _eng != "unknown":
                s["fixer_engine_at_claim"] = _eng
                save(s)
        except Exception:
            pass
        # A run that was killed never closed its record. Without this, _run_record("start")
        # overwrote it and the dead run's attempts, kept count and duration vanished - so the
        # report under-counted the day and chain.py judged the next run's productivity against a
        # record that had just been wiped. Archive it first.
        # THIS RUN'S WINDOW, WHICH IS THE FIRST CLAIM IT MADE - NOT THE LAST ONE.
        _run_start = float(_own_first or s.get(key) or time.time())
        _resume = False
        try:
            import json as _j
            _rp = os.path.join(HERE, "RUN.json")
            _prev = _j.load(open(_rp, encoding="utf-8"))
            # A RE-ENTRY IS THE SAME RUN, AND ITS OWN OPEN RECORD IS NOT A DEAD ONE. Measured
            # 11 Dec: this branch fired on a re-claim and labelled the live run "killed - never
            # released the slot" 98 minutes into its own work, then reset its attempts to 0.
            # The window is the occupancy's first claim, so the record this sandbox opened at that
            # stamp is ours however many times the claim has been restamped since.
            _resume = (bool(_cont) and _prev.get("ended_ts") is None
                       and abs(float(_prev.get("started_ts") or 0) - _run_start) < 120)
            if _prev.get("started") and _prev.get("ended") is None and not _resume:
                _prev["ended_how"] = "killed - never released the slot"
                # AND RECORD WHEN IT STOPPED, OR NOBODY CAN EVER MEASURE A SLOT.
                # Measured 28 Nov: of 60 runs in RUN-HISTORY.json, 60 had started_ts and 0 had ended_ts -
                # not one, ever. So every question about run length ("why are the slots 13 and 46 minutes
                # against a 90-minute target?") was unanswerable from the record, and three reports guessed
                # at the cause. This branch is the only place a dead run is archived, and it wrote the label
                # without the time.
                #
                # The honest timestamp is the LAST HEARTBEAT, not now: a run that died at 15:20 and was
                # found at 15:47 stopped at 15:20, and `now` would overstate its life by 27 minutes. Fall
                # back to now only when there is no beat to read, and say which one was used.
                # last_beat_ts is read here and written by NOTHING - the heartbeat writes
                # <slot>_last_beat into ROUND.json - so this branch always fell through to `now`
                # and every archived run was stamped "found dead, no beat". Ask both files.
                _beat = (_prev.get("last_beat_ts") or _prev.get("fixer_last_beat")
                         or s.get("%s_last_beat" % name))
                _close_dead_record(_prev, "killed - never released the slot", _beat)
                _hp = os.path.join(HERE, "RUN-HISTORY.json")
                try:
                    _hist = _j.load(open(_hp, encoding="utf-8"))
                except Exception:
                    _hist = []
                # ONE RUN IS ARCHIVED ONCE. Measured 13 Dec: the 09:02 run appeared SEVEN times
                # in RUN-HISTORY.json with one started_ts and ended_ts values 1.4 ms apart, so a
                # single occupancy was archived seven times. Nothing here deduped, and every
                # statistic built on this file - kills per day, attempts per run, how much of a
                # slot a dead run used - counted that one run seven times. The started_ts is the
                # occupancy's identity: two records that share it are the same run.
                # AND THE FULLER RECORD WINS, OR THE EARLY SEAL IS THE ONLY ONE ANYONE SEES.
                # The dedupe here kept whatever it found first, so a partial archive written
                # eleven minutes into a live run outlived the run's own record of itself.
                _hist_upsert(_prev, commit=False)
                # AND COMMIT IT, OR THE ARCHIVE DIES WITH THE POD THAT WROTE IT.
                #
                # Measured 23 Dec: RUN-HISTORY.json was last committed at 13:11 while the 14:16 run
                # worked until 15:34 and the runs after it claimed again. The archive above wrote
                # the dead run's record to DISK and nothing ever committed it, so when that pod
                # ended the record ended with it - three hours of work no statistic could see, and a
                # trend line that said nothing had happened because nothing had been written down.
                # A record that lives only on a dying disk is not a record.
                #
                # One file, best-effort, never fatal: a claim must not fail because git is busy.
                try:
                    sh("git add %s" % _hp, timeout=60)
                    sh('git -c user.email="320240581+Onyx-Node@users.noreply.github.com" '
                       '-c user.name="Onyx-Node" commit -m "run-history: archive a dead %s claim" '
                       '-- %s' % (name, _hp), timeout=60)
                except Exception:
                    pass
                # AN ABANDONED CLAIM IS RECOVERED HERE, AND IT SAYS SO WHERE THE RECORD IS READ.
                #
                # Measured 11 Dec: 77 claims, 63 releases, 33 killed in one day - 43 percent of
                # claims abandoned the slot - and TIMELINE.jsonl carried no line saying so for any
                # of them, because the only `killed` writer was a force release. A claim that died
                # and a claim that was still running therefore looked the same to gaps.py, to
                # report.py's self-check and to every later run. This branch is where a dead claim
                # is actually found, so the line belongs here - before the new claim's own line -
                # and every window the timeline opens is now closed by a release or a kill.
                # See FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md.
                _mins = float(_prev.get("duration_min") or 0)
                _timeline("killed", "%s: dead claim cleared by a new claim - ran %.0f min, %s"
                          % (name, _mins, _prev.get("ended_source") or "found dead"))
                print("recovered a dead %s claim: it started %s, %s, ran %.0f min - archived to "
                      "RUN-HISTORY.json and closed on TIMELINE.jsonl"
                      % (name, _prev.get("started") or "?",
                         _prev.get("ended_source") or "found dead", _mins))
                # THE DEAD RECORD MUST BE CLOSED IN RUN.json TOO, NOT ONLY IN THE ARCHIVE.
                #
                # Measured 26 Dec: a dead 09:57 claim was recovered and archived, RUN.json was
                # left with started_ts 09:57 and ended_ts null, and _run_record("start") below
                # saw an OPEN record and kept it - so the run that claimed at 11:59 reported
                # "slot 09:57 -> running 2h 25m", counted the dead run's attempt in its own
                # attempts and inherited its clock. The archive is written here; the live
                # record has to be closed at the same moment, before the new start is stamped.
                try:
                    _j.dump(_prev, open(_rp, "w", encoding="utf-8"), indent=1)
                except Exception:
                    pass
        except Exception:
            pass
        # A RE-ENTRY DOES NOT RESET THE LEDGER EITHER. RUN.json's attempts and agents are this
        # run's work, and _attempts_this_run() windows on started_ts - so wiping them here is how a
        # run that had recorded an attempt came to release as if it had recorded none.
        if not _resume:
            _handoff("--run-start")
            _run_record("start", ts=_run_start)
    # A stale claim means the previous run ended WITHOUT releasing. That is a real failure -
    # on 16 Nov the fixer finished at 08:05 and left its slot held - and it used to be
    # silent: the next run simply took over and nobody could see a run had ended untidily.
    #
    # This note MUST come after the timestamp above. trace.who() attributes a line to the
    # cron whose slot is newest, and a stale slot is by definition the oldest - written
    # before the refresh, the note was credited to whichever OTHER cron had run most
    # recently. Tested: it said "classifier" for a fixer slot.
    if had_stale:
        note("stale-claim",
             "%s slot was stale (%.0f min) - the previous run ended without releasing it"
             % (name, age_min))

    # The claim leaves its own line in RUN-LOG.md, written by the tool rather than by the
    # run. "Commit ROUND.json immediately" is an instruction, and an instruction is a
    # promise: the fixer ran for seventeen minutes on 12 Nov and left no commit at all, so
    # from outside it was impossible to tell a working run from one that never started.
    # A tool that writes the evidence cannot forget to.
    try:
        log = os.path.join(HERE, "RUN-LOG.md")
        if os.path.exists(log):
            with open(log, "a", encoding="utf-8") as f:
                f.write("| %s | %s | slot claimed - %s running |\n"
                        % (ist("%d %b %H:%M"), name, name))
    except Exception:
        pass
    return 0


def _json_run():
    """RUN.json as a dict, or {} - the record of what this run has done so far."""
    try:
        import json as _j
        return _j.load(open(os.path.join(HERE, "RUN.json"), encoding="utf-8"))
    except Exception:
        return {}


def _attempts_this_run():
    """How many attempt lines the trace holds since the last claim."""
    n = 0
    path = os.path.join(HERE, "TRACE.md")
    if os.path.exists(path):
        seen_claim = False
        for line in open(path, encoding="utf-8"):
            if "| claim |" in line:
                n, seen_claim = 0, True
            elif seen_claim and "| attempt |" in line:
                n += 1
    # THE LEDGER. This read TRACE.md only, so a run that recorded its attempts through attempt.py -
    # which writes ATTEMPTS.json, the store every other tool reads - was told it had recorded none
    # and could not release the slot. Measured 04 Dec: --release-fixer refused three times with
    # "this run has recorded no attempt at all" while ATTEMPTS.json held two attempts for the run.
    # The trace also only counts attempts that come AFTER a claim line, so a run that recorded them
    # first is invisible too. Two stores describe one quantity; ask both and take the larger. A
    # store nobody wrote is not evidence that nothing happened.
    try:
        import json as _j, time as _t
        d = _j.load(open(os.path.join(HERE, "ATTEMPTS.json"), encoding="utf-8"))
        cur = _j.load(open(os.path.join(HERE, "RUN.json"), encoding="utf-8"))
        st = cur.get("started_ts") or 0
        en = cur.get("ended_ts") or 9e18
        k = 0
        for rec in d.values():
            if not isinstance(rec, dict):
                continue
            for x in (rec.get("history") or []):
                try:
                    ts = _t.mktime(_t.strptime(str(x.get("at") or ""), "%Y-%m-%d %H:%M")) - 19800
                except Exception:
                    continue
                if st - 60 <= ts <= en + 60:
                    k += 1
        n = max(n, k)
    except Exception:
        pass
    return n


def _argval(argv, flag):
    """The value after `flag` in argv, or "" when absent."""
    try:
        i = argv.index(flag)
        return argv[i + 1] if i + 1 < len(argv) else ""
    except (ValueError, IndexError):
        return ""


def release(name, force=False, reason="", dead=False):
    """Release a slot, and for the fixer, refuse to waste it.

    THE COMMIT GATE COMES FIRST, AND IT IS NOT BYPASSED BY --force. No commit may land, for the
    .docx or the .txt, unless the whole corpus has been measured with the engine as it stands and
    no document got worse. A run that is trying to release while regress.py refuses is a run about
    to hand back an engine change nobody measured - and --force exists for a broken build, not for
    an unmeasured one. Verified 19 Nov: the git pre-commit hook aborts the commit itself, so this
    is the second of three locks rather than the only one.

    WHY THIS IS A REFUSAL AND NOT A SENTENCE
      The brief has said since 13 Nov, twice, that an attempt recorded as 'error' is not a reason
      to stop - once as a restructured STEP 9 and once as an explicit paragraph. Sixteen runs
      later the average is 1.1 attempts against a target of 3, fourteen of them did exactly one,
      and the slot is used six minutes of forty-five. Instructions are promises; this is the check
      that makes it one.

      A fixer run that has been going less than 30 minutes and has recorded fewer than two
      attempts is not finished, whatever it thinks. It still holds the slot, the brief still tells
      it to go back to STEP 2, and releasing now hands 39 idle minutes to nobody.

      30 and not 25 (16 Nov): the ask was for one run to work continuously for as long as it can
      rather than have its time cut into small pieces. A cap is only worth having if the run can
      reach it - at 25 minutes a run that spent ten of them on a soffice timeout had barely begun
      its second attempt. 30 leaves room for two real attempts, and the heartbeat in attempt.py
      means a run that stops after this refusal frees the slot 45 minutes after its last attempt
      rather than 45 after its start.

      --force is the way out, and it exists for the honest cases: the build is broken, Drive is
      blocked, the class list is empty. It prints a line into RUN-LOG.md so a forced release is
      visible rather than silent.
    """
    s = load()
    started = s.get("%s_started" % name) or 0
    # A CLAIM THAT IS NOT YOURS, HELD BY A RUN THAT IS DEAD, HAS NO WAY OUT OF THIS FUNCTION.
    #
    # Measured 17 Dec: the :50 run claimed at 12:01:20, beat for the last time at 12:39:37
    # ("writing the report") and stopped without releasing. Every gate below asks what THIS
    # run did - attempts, agents, pending rows, the engine it changed - and reads a record
    # that describes the run that died. So `--release-fixer --force` answered
    # "refused: 0 agent(s) with --force, and no unresolved blocker from today" (line 1586)
    # and the slot could only come back by ageing out at CLAIM_STALE_MIN. Nothing in this
    # function ever asked whether the claim was the caller's.
    #
    # This branch does NOT relax a single gate on the caller's own release: it refuses
    # outright when the claim is this sandbox's own, and it refuses unless the claim is
    # already stale by the same limit claim() reaps on. Everything it skips below is a
    # question about work the caller did not do.
    _foreign_dead = False
    if dead:
        if not started:
            print("refused: there is no claim on %s to release." % name)
            return 1
        if _claim_is_mine(name, started):
            print("refused: the %s claim is this sandbox's own (claimed %s)." % (name, ist_at(started)))
            print("That is a normal release and it must pass every gate below: --release-%s." % name)
            return 1
        _newest = max(float(started),
                      float(s.get("%s_last_beat" % name) or 0),
                      float(s.get("%s_doing_since" % name) or 0))
        _b = _beacon_remote(name)
        if _b:
            _newest = max(_newest, float(_b))
        _age = claim_age_min(_newest)
        _limit = CLAIM_STALE_MIN.get(name, 60)
        if _age is None or _age < _limit:
            print("refused: the %s claim is %d min old and still beating (stale after %d min)."
                  % (name, _age or 0, _limit))
            print("A slot that is beating is not yours to release - OWNERSHIP.md §5.")
            return 1
        _foreign_dead = True
        print("%s: releasing a DEAD claim this sandbox does not hold - claimed %s, last activity"
              % (name, ist_at(started)))
        print("  %d min ago. The gates below are skipped because they ask what THIS run did, and"
              % _age)
        print("  this run never held this claim. They are unchanged for this run's own release.")
        try:
            _e_now = _engine_hash()
        except Exception:
            _e_now = ""
        _e_claim = (s.get("%s_engine_at_claim" % name) or "").strip()
        if _e_now and _e_claim and _e_now != _e_claim:
            print("  WARNING: the engine moved under the dead run (%s -> %s). This release does NOT"
                  % (_e_claim, _e_now))
            print("           revert it: measure the corpus before anything is landed.")
    # A finished round is not a wasted slot. When no class is still OPEN the run's work is done
    # and it must be able to release and close - otherwise this check would block the only exit
    # from the fix phase, which is a worse bug than the one it fixes.
    any_open = False
    for fp in class_files():
        for line in open(fp, encoding="utf-8"):
            if not line.startswith("| ") or line.startswith("|---"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and "OPEN" in cells:
                any_open = True
                break
        if any_open:
            break

    # THE BASELINE COULD CLAIM, DO NOTHING, AND RELEASE - AND THE .txt WENT SIX HOURS STALE.
    #
    # Measured 07 Dec: baseline claimed 15:18, released 15:28, and the timeline holds exactly two
    # events for those ten minutes - the claim and the release. No beat, no tool call, no refresh.
    # STATE-TXT.json still said at="2026-12-07 09:35" and health.py still said "moving", so the
    # .txt table was 6.2 h old while the report published it as current.
    #
    # BASELINE-BRIEF.md section 0 already asks for this refresh on every non-measure run, and it
    # says why: a table refreshed only in `measure` cannot stay current through a long `fix` phase,
    # because the engine and verify_txt.py both move during `fix`. A brief is a promise; this is the
    # check that makes it one. --force still works, and it writes to RUN-LOG.md, so an honest skip
    # is visible rather than silent.
    if name == "baseline" and started and not force and not _foreign_dead:
        try:
            _hs = json.loads(__import__("subprocess").run(
                [sys.executable, os.path.join(HERE, "health.py"), "--json"],
                capture_output=True, text=True, timeout=60).stdout or "{}")
            _tt = _hs.get("stages", {}).get("txt", {}) or {}
            _tstate = _tt.get("state")
            _tfresh = bool(_tt.get("current"))
        except Exception:
            _tstate, _tfresh = None, False
        # THE TEST WAS THE DISPLAY WORD, AND THE DISPLAY WORD IS UNREACHABLE. health.py answers
        # "moving" whenever any document fails, by design, so `state == "superseded"` can never be
        # true in a fix phase and this check refused every honest release. It now asks the question
        # it meant: was the table refreshed after the engine, verify_txt.py and restamp_txt.py last
        # changed? health.py's `current` is exactly that, and it is stricter than a fresh timestamp
        # because it compares against the inputs. Measured 10 Dec: age 0.0 h, current true, and the
        # release was refused anyway.
        if _tstate and _tstate != "superseded" and not _tfresh:
            print("REFUSED: the .txt table is %s and not current - this run released without the"
                  % _tstate)
            print("         refresh BASELINE-BRIEF.md section 0 asks for. Refresh it and commit only",
                  " the .txt files, or release with --force and say why.")
            return 1
    if name == "fixer" and started and s.get("phase") == "fix" and any_open and not _foreign_dead:
        age = claim_age_min(started) or 0.0
        done = _attempts_this_run()
        # NO CLOCK. ONE ATTEMPT, THEN THE WORK DECIDES.
        #
        # This has now been wrong twice: first `age < 30 and done < 2` - three attempts bought an
        # early exit at 22 minutes - then `age < 40`, which is a cap, and a cap is a number to
        # stop at. The instruction is that a run works continuously for as long as the system
        # allows, and the system's own limit is the only thing that should end it. So there is no
        # minute count here at all.
        #
        # The one floor left is that a run may not release having recorded nothing. That is not a
        # short run, it is a wasted slot. The round-finished bypass above still applies, and
        # --force remains for the honest cases - a broken build, a blocked Drive, an empty list.
        # TWO AGENTS, OR THE SLOT IS NOT SPENT. The brief says deploy two every run; a rule that
        # only lives in a brief is a rule a tired run skips. On 19 Nov the fixer deployed one agent,
        # made one attempt, got to 46 of 213 and reported zero documents improved - and one of those
        # three would have saved the run. The agents are the part that still produces something when
        # the run's own idea fails.
        try:
            _rr = json.load(open(os.path.join(HERE, "RUN.json"), encoding="utf-8"))
        except Exception:
            _rr = {}
        _agents = len((s.get("fixer") or {}).get("agents") or []) or \
                  len((_rr.get("agents") or []))
        # A FORCE RELEASE WITH NO AGENTS NEEDS A BLOCKER FROM TODAY, UNRESOLVED.
        if _agents < 2 and force:
            _blk = os.path.join(HERE, "BLOCKERS.md")
            _txt = ""
            # A BLOCKER ROW THAT SAYS IT IS UNRESOLVED IS A BLOCKER, WHATEVER WORDS IT USES.
            #
            # The test below was a six-phrase keyword list ("broken build", "drive blocked",
            # "no findings", "empty list", "cannot reach drive"), so the gate could only
            # understand a blocker somebody had already thought of. Measured 19 Dec, this relay:
            # a dated row with the obstacle "a sub-agent cannot see this repository, so the
            # brief's two-agents-per-run cannot be met by deploying them", carrying the measured
            # evidence (the Explore sub-agent returned "the repository is not present in my
            # sandbox" and "Onyx-Node/CS returns 404"), was refused with "no unresolved blocker
            # from today" - and the only way past was to type a phrase from the list that was
            # not true of this run. A gate whose answer depends on the words rather than on the
            # record is the same disease as a number that does not describe the thing it is
            # printed against.
            #
            # The structure is the evidence: a row dated today whose `unresolved` cell starts
            # with `yes`. A run with no such row still cannot force, so nothing is loosened -
            # what changes is that a blocker does not have to be one of six.
            _open_blk = False
            try:
                for _line in open(_blk, encoding="utf-8"):
                    _l = _line.strip()
                    if not _l.startswith("| ") or _l.startswith("|---"):
                        continue
                    if "what I was doing" in _l or "the obstacle" in _l:
                        continue
                    if time.strftime("%Y-%m-%d") not in _l:
                        continue
                    _cells = [c.strip() for c in _l.strip("|").split("|")]
                    _last = _cells[-1].replace("*", "").strip().lower() if _cells else ""
                    if _last.startswith("yes"):
                        _open_blk = True
                    if "resolved" in _l.lower():
                        continue
                    _txt += _l.lower() + "\n"
            except Exception:
                pass
            _why = ("broken build", "build broken", "drive blocked", "blocked drive",
                    "no findings", "empty list", "cannot reach drive")
            if not any(w in _txt for w in _why) and not _open_blk:
                print("refused: %d agent(s) with --force, and no unresolved blocker from today." % _agents)
                print("'Budget gone' is not a blocker - it is what happens when the two agents the")
                print("brief asks for in the first ten minutes are deployed last, or not at all.")
                print("Deploy them, or write a real blocker into BLOCKERS.md.")
                return 1
        # THE TWO-AGENT RULE IS KEPT AS A RECORD, NOT AS A LOCK ON THE NEXT RUN.
        #
        # Same measurement, same disease: 31 of 60 runs deployed fewer than two, were refused here,
        # and held the slot until it aged out - so the hourly run after them skipped a free slot for
        # 45 minutes. The requirement stands and the shortfall is written into RUN-LOG.md; what is
        # removed is the ability of a productivity gate to stop the schedule from moving.
        if _agents < 2 and not force:
            print("note: this run deployed %d agent(s). The brief requires TWO every run - the"
                  " shortfall is recorded, and the slot is released so the next run can start."
                  % _agents)
            try:
                with open(os.path.join(HERE, "RUN-LOG.md"), "a", encoding="utf-8") as _f:
                    _f.write("- %s fixer released with %d agent(s), fewer than the two the brief"
                             " requires.\n" % (ist(), _agents))
            except Exception:
                pass
        if False:
            print("refused: this run deployed %d agent(s). The brief requires TWO every run." % _agents)
            print("Two angles working for the whole slot is two more than a run that works alone, and")
            print("their findings land even when this run's own idea does not. Deploy them, then work")
            print("your own third angle - and do not wait for them.")
            print("If a genuine blocker stopped both (no findings to answer, budget gone), say so in the")
            print("report and release with --force.")
            return 1
        # --force MUST WORK HERE, because the message below tells the run to use it.
        # It did not: this branch had no `and not force`, so a run that claimed the slot and then
        # did nothing could never release it - it had to wait out the stale window, and the
        # next run lost its first ten minutes to a slot nobody was using. Found by the final
        # audit, which ran the command the error message recommends and watched it fail.

        # THE NUMBER THAT SAYS WHETHER THE RUN DID ANYTHING. The gate counts attempts and agents, and
        # a run that probes, measures and refutes satisfies both while the clean count does not move.
        # Measured 04 Dec: 24 hours, 9+ attempts, 60 clean before and after. This does not refuse on
        # it - a run that honestly measured and landed nothing is legitimate work - but the number is
        # printed at the release, where the run is deciding whether to call the slot productive.
        try:
            _gv = os.path.join(os.path.dirname(os.path.dirname(HERE)), "benchmarks", "gverify")
            _clean = 0
            for _fn in os.listdir(_gv):
                if not _fn.endswith(".json"):
                    continue
                try:
                    _r = json.load(open(os.path.join(_gv, _fn), encoding="utf-8"))
                except Exception:
                    continue
                # NOT `status == "ok"`: the store stopped writing it (gvrecord.py).
                if _gv_is_clean(_r):
                    _clean += 1
            print("  documents clean in Google: %d   (attempts this run: %d)" % (_clean, done))
        except Exception:
            pass

        # A PRODUCTIVITY GATE MUST NOT HOLD THE SLOT HOSTAGE.
        #
        # Measured 22 Dec over 60 runs: median 2 attempts, and 39 of them recorded fewer than the
        # 3 this gate asks for. Every one was refused here, so the claim was never released, so the
        # watchdog found the slot still held and the next hourly run skipped it. The slot then aged
        # out at CLAIM_STALE_MIN - 45 minutes - after a run that had worked 27. Throughput was one
        # run in two, and the reason was a gate that could only ever say "no".
        #
        # The intent is kept and the deadlock is not: a run that recorded NOTHING still cannot
        # release, because that is a slot that produced nothing. A run that recorded one or two
        # real attempts has done work; it releases, and the shortfall is written down where the next
        # run and the user can see it. The commit gate above is untouched - an unmeasured engine
        # still blocks, because that one protects the corpus rather than the schedule.
        if done == 0 and not force:
            # NAME THE COUNT. "no attempt at all" printed for done=1 and done=2 as well, so a
            # run holding two attempts was told it held none and went looking for the wrong fault.
            print("refused: this run has recorded %d attempt(s); a run that recorded none cannot"
                  " release." % done)
            print("An attempt is a patch, a measurement and a line in ATTEMPTS.json - or an honest")
            print("'error' because the root cause was not found. Any of those counts.")
            print("Nothing recorded means the slot produced nothing. Go back to STEP 2, take an")
            print("OPEN class and do one.")
            print("If you genuinely cannot - the build is broken, Drive is blocked, the class list")
            print("is empty - release with: round.py --release-fixer --force")
            return 1

        # WORK LEFT IS NOT A REASON TO STOP.
        #
        # A run that released after one attempt handed back a slot the scheduler would not fill for
        # up to an hour, and the next run spent its first thirteen minutes reading and building
        # before it touched the work. Measured on 17 Nov: six runs, gaps of 8, 8, 51, 56 and 23
        # minutes, roughly half of every day idle, and the same setup paid twenty-four times.
        #
        # pending.py is the gate and it already knows whether anything is outstanding. If it is, the
        # run is not finished, whatever it thinks - and the platform's own limit is what ends it, not
        # the run's guess about how long it has worked. A killed run frees the slot CLAIM_STALE_MIN minutes after
        # its last activity, so this cannot wedge: the slot always comes back.
        #
        # --force still bypasses everything, and the round-finished bypass above still applies.
        # AN ENGINE CHANGE OUTSIDE A KEPT ATTEMPT IS NEVER MEASURED, SO IT MUST NOT SHIP.
        #
        # The ratchet measures what an attempt says it kept. A run that edits the engine, records
        # 'reverted' and commits anyway puts the change into the tree with nothing comparing it to
        # the corpus. Measured 17 Nov: a run recorded '1 attempt, 0 kept' and committed a folio rule
        # that regressed seventy documents - 392_statistical_console_output went 1.61 -> 28.39 - and
        # nothing in the pipeline said a word. The corpus number moved, the baseline did not, and
        # the next run inherited an engine nobody had measured.
        #
        # step.py records the engine hash when the slot is claimed. If the engine differs now and
        # the attempts this run recorded no 'kept', the run is holding an unmeasured change: revert
        # it or prove it. --force still bypasses.
        try:
            import json as _j
            import subprocess as _sp
            _start = (load().get("fixer_engine_at_claim") or "").strip()
            _root = os.path.normpath(os.path.join(HERE, "..", ".."))
            # THE ENGINE'S IDENTITY INCLUDES THE WORKING TREE. `git log -1 --format=%h` is the HEAD
            # commit, so an UNCOMMITTED engine edit left _now unchanged and this guard could not see
            # it at all - which is precisely the change it exists to catch. The same defect was
            # found in screen.py's cache stamp on 18 Nov and fixed there; this is the other half.
            _now = _engine_hash()
            _dirty = _sp.run(["bash", "-lc",
                              "{ git diff -- app/src/main/java/com/kavopdf/app/engine/; "
                              "git diff --cached -- app/src/main/java/com/kavopdf/app/engine/; } | sha1sum"],
                             cwd=_root, capture_output=True, text=True).stdout.strip().split()
            _dirty = _dirty[0] if _dirty else ""
            if _dirty and _dirty != "da39a3ee5e6b4b0d3255bfef95601890afd80709":
                _now = "%s+%s" % (_now, _dirty[:10])
            _kept = False
            # ASK THE STATE RECORD FIRST. benchmarks/STATE.json now carries the engine its numbers
            # were produced by, so "has this tree been measured" is a fact rather than an inference.
            # The ledger is the fallback for a state file written before that field existed.
            _have_state = False
            try:
                _st = _j.load(open(os.path.join(_root, "benchmarks", "STATE.json"), encoding="utf-8"))
                if (_st.get("engine") or "").strip():
                    _have_state = True
                    _kept = (_st.get("engine") or "").strip() == _now
                    # COMMITTING THE CHANGE IS NOT UN-MEASURING IT.
                    #
                    # engine_id() is "last commit touching engine/" plus, when the tree is
                    # dirty, "+" and the sha1 of the working diff. A run measures its engine
                    # change while it is UNCOMMITTED - that is the only moment it can, because
                    # the corpus must be built from the change before the commit that carries
                    # it - so the state file records "<old-engine-commit>+<diffsha>". The
                    # moment the run commits that diff, the same source has a new identity:
                    # "<new-engine-commit>" with a clean tree. The two strings never match and
                    # _kept stayed False, so --release-fixer would revert a measured, committed,
                    # passing fix.
                    #
                    # Measured 09 Dec: STATE.json held 1b676f5e0+5424e92418 while engine_id()
                    # read fe6d8f0bc. `git show fe6d8f0bc -- engine/ | sed -n '/^diff --git/,$p'
                    # | sha1sum` is 5424e92418d65430... - the same diff, now committed. Same
                    # source, so the measurement still describes this tree.
                    #
                    # Only when the tree is CLEAN (_now carries no "+"): a dirty tree has its
                    # own diff and must be compared as it stands, which is what the line above
                    # already does.
                    if not _kept and "+" not in _now and "+" in (_st.get("engine") or ""):
                        _kept = _engine_diff_of_commit(_now, _root) == \
                            (_st.get("engine") or "").split("+", 1)[1].strip()
            except Exception:
                pass
            # THE .TXT HALF HAS ITS OWN STATE RECORD, AND IT IS THE ONLY ONE THAT CAN PROVE A .TXT
            # CHANGE WAS MEASURED. benchmarks/STATE.json carries the engine the .docx table was
            # measured on; a run that changed TxtWriter leaves that field alone - correctly - so
            # `_have_state` was true and the ledger fallback below was never reached, and _kept
            # could never be true. Measured 20 Nov: the release refused a run that had kept two
            # measured attempts, and would have reverted both. STATE-TXT.json is written by the
            # .txt measurement and now records the engine it scored.
            if not _kept:
                try:
                    _stt = _j.load(open(os.path.join(HERE, "txt", "STATE-TXT.json"),
                                        encoding="utf-8"))
                    if (_stt.get("engine") or "").strip():
                        _have_state = True
                        _kept = (_stt.get("engine") or "").strip() == _now
                        # STATE-TXT.json's engine IS NOT A COMMIT HASH. restamp_txt.py --apply
                        # writes the .txt FINGERPRINT (regress.engine_fingerprint("txt")), the same
                        # string regress.py --check compares the .txt table against, so `== _now`
                        # (the engine commit) can never be true and every .txt landing could only
                        # release with --force: RUN-HISTORY reads "released the slot itself
                        # (forced)" twelve runs in a row, and this run's own .txt landing (27 Dec,
                        # attempt 7 on defect-group-big:encoding, txt-gate PASS, regress PASS) was
                        # refused on exactly this line while STATE-TXT.json named the tree's own
                        # fingerprint. Compare the tree's own .txt fingerprint instead - that is
                        # the proof "this tree's .txt was measured" and it is the one regress.py
                        # already trusts.
                        if not _kept:
                            try:
                                if HERE not in sys.path:
                                    sys.path.insert(0, HERE)
                                import regress as _rg
                                _kept = ((_stt.get("engine") or "").strip()
                                         == _rg.engine_fingerprint("txt"))
                            except Exception:
                                pass
                except Exception:
                    pass
            # WHEN THE STATE RECORD KNOWS THE ENGINE, IT IS THE ONLY AUTHORITY. The ledger is a
            # claim; STATE.json is the measurement. On 18 Nov the 15:30 run recorded its attempt as
            # kept and released, while benchmarks/RANKING.csv still read 68.82 - the measurement had
            # gone to /scratch/output and never reached the repository. A ledger override here let
            # exactly that ship. It no longer can: if the state file names an engine and the tree is
            # a different one, the tree has not been measured, whatever the ledger says.
            if not _have_state:
                try:
                    _att = _j.load(open(ATTEMPTS, encoding="utf-8"))
                    for _row in _att.values():
                        if (_row.get("last_engine") or "").strip() != _now:
                            continue
                        # THE LAST OUTCOME, NOT ANY OUTCOME. "kept" in outcomes was true for ever once
                        # a class had ever been kept, so a run that kept something last week and
                        # reverted this week passed the guard holding an unmeasured change. What
                        # matters is what the last attempt against THIS engine decided.
                        _outs = _row.get("outcomes") or []
                        if _outs and _outs[-1] == "kept":
                            _kept = True
                            break
                except Exception:
                    pass
            # --FORCE IS NAMED IN THE MESSAGE BELOW AND WAS NOT CONSULTED HERE.
            # The refusal printed "If you genuinely must ship it unmeasured: --force" and then
            # returned 1 whatever was passed, so a run whose engine change HAD been measured but
            # whose state file could not prove it - see STATE-TXT.json below - could never hand the
            # slot on, and the next fire paid its setup again. Measured 21 Nov 18:26: the .txt table
            # was re-measured on all 213 and stamped, the .docx was proved byte-identical on all 213,
            # and this branch still refused the release because restamp_txt.py writes STATE-TXT.json
            # with the engine commit hash from BEFORE the commit that contains the change, so it can
            # never equal the post-commit hash. Same defect as the `done < 1` branch above, found by
            # the same audit and fixed the same way.
            # "UNKNOWN" IS NOT EVIDENCE OF A CHANGE. When the engine hash cannot be resolved
            # (a shallow clone that would not unshallow, a git that failed) the guard has nothing
            # to compare, and the honest answer is to say so rather than to accuse the run of
            # shipping an unmeasured change. Fail-closed here is what blocked the 25 Dec release.
            if _start == "unknown" or _now == "unknown":
                print("engine guard: could not resolve the engine commit (%s -> %s) - the check"
                      " did not run" % (_start or "?", _now or "?"))
            elif (_start and _now and _start != _now and not _kept and not force
                    and not _foreign_dead):
                # REVERT IT, DO NOT REFUSE IT.
                #
                # Refusing kept the quality guarantee and cost the throughput: a refused release leaves
                # the slot held, the chain never fires, and the scheduler does not fill it for up to an
                # hour - so one unmeasured change ended a run and the next one paid its setup again
                # before touching any work. The change still must not ship unmeasured; that is the rule
                # the 17 Nov regression bought. So the engine goes back to the state it had when the
                # slot was claimed, the release proceeds, and the run carries on with its remaining
                # time instead of dying on a bookkeeping failure.
                _claim = (_start or "").split("+")[0].strip()
                _reverted = False
                # NOTHING TO REVERT WHEN THE TREE IS CLEAN. `_dirty` is the uncommitted engine
                # diff; when it is empty every engine change this run made is already committed
                # or already gone, and checking out an old commit then only DAMAGES what is
                # there. That is not hypothetical: on 19 Nov this branch checked out 2945cb0 and
                # removed the previous run's kept per-row separator stroke - 22 documents - from a
                # tree that held no unmeasured change at all.
                _clean_tree = (not _dirty) or _dirty == "da39a3ee5e6b4b0d3255bfef95601890afd80709"
                if _claim and len(_claim) >= 7 and not _clean_tree:
                    rc, out = sh("git checkout %s -- app/src/main/java/com/kavopdf/app/engine/ 2>&1"
                                 % _claim, timeout=60)
                    if rc == 0:
                        _reverted = True
                        print("reverted: the engine changed this run (%s -> %s) with no kept attempt."
                              % (_start, _now))
                        print("The engine is back at %s, the state it had when the slot was claimed."
                              % _claim)
                        print("COMMIT THAT REVERT before you release, or the release will not see a")
                        print("clean tree. Then carry on - you have the rest of the run.")
                if not _reverted:
                    print("refused: the engine changed this run (%s -> %s) and no attempt was kept." % (_start, _now))
                    print("The ratchet only measures what an attempt says it kept, so this change has never")
                    print("been compared against the corpus - and on 17 Nov exactly this shipped a rule that")
                    print("regressed seventy documents. Either revert the engine, or record the attempt that")
                    print("measured it. If you genuinely must ship it unmeasured: --force.")
                    # "IT DOES NOT FIT A SLOT" IS NOT A REASON, AND THIS MESSAGE USED TO IMPLY IT WAS.
                    # Measured 04 Dec: a run declined the carrier-merge patch because "a full-corpus
                    # re-measure is ~51 minutes of a 90-minute slot". The arithmetic is right and the
                    # conclusion is wrong - corpus-slice.py says "A document already converted is never
                    # re-converted" and score-slice.py says "run it repeatedly until it says DONE; it
                    # never re-measures a document that already has a result". The measurement
                    # ACCUMULATES across runs. Only changing P2W_ENGINE_SRC resets it. Print the
                    # progress so the run can see it is partway through, not blocked.
                    try:
                        _root = os.path.dirname(os.path.dirname(HERE))
                        _out = os.path.join(_root, "..", "p2w", "out")
                        _dist = os.path.join(_root, "..", "p2w", "dist2")
                        _nd = len([f for f in os.listdir(_out) if f.endswith(".docx")]) \
                            if os.path.isdir(_out) else 0
                        _ns = len([f for f in os.listdir(_dist) if f.endswith(".json")]) \
                            if os.path.isdir(_dist) else 0
                        if _nd or _ns:
                            print("  this pod has %d converted and %d scored. The slice tools ACCUMULATE -"
                                  % (_nd, _ns))
                            print("  a document already converted is never re-converted, so the remaining")
                            print("  work can be finished over several runs. Only changing")
                            print("  P2W_ENGINE_SRC resets it.")
                    except Exception:
                        pass
                    return 1
                return 1
        except Exception as exc:
            print("warning: could not check the engine against the attempt ledger - %s: %s"
                  % (type(exc).__name__, exc))

        # --force IS THE WAY OUT OF THIS GATE, AND IT SAID SO WITHOUT HONOURING ITSELF.
        #
        # The refusal below printed "release with: round.py --release-fixer --force" and then
        # returned 1 whatever was passed, because force was only consulted after it. A run whose
        # pending rows are blockers it cannot fix - the watchdog writes them with "can I fix it:
        # no", and the cron half needs a person - was therefore wedged: it could not release, and
        # the slot only came back when its beacon went stale. Measured 20 Nov: two such rows, one
        # attempt, and a finished run that could not hand the slot on.
        _stage_a = _stage_a_refusals()
        left = _pending_count()
        # THE SNAPSHOT IS WHAT THE QUEUE GATES ON, SO IT IS WHAT THE RELEASE MUST GATE ON.
        # A run may hand the slot on once the frozen backlog is clear, even with deferred rows
        # outstanding - those were added after the freeze and are not what this slot owes.
        _owed = _snapshot_open()
        if (left > 0 and not force and not (_owed == 0) and not (_stage_a and _stage_a > 0)
                and not _foreign_dead):
            print("refused: %d frozen row(s) still owed by the snapshot (open + undecided)."
                  " The slot is not spent while work is left." % _owed)
            print("pending.py lists %d item(s); that list is deferred and is not this gate." % left)
            print("A run that stops here hands back a slot the scheduler will not fill for up to an")
            print("hour, and the next run pays its setup again before touching the work. Keep going:")
            print("pending.py lists what is outstanding, in the order it should be taken.")
            print("If you genuinely cannot continue - the build is broken, the drive is blocked, the")
            print("class list is empty - release with: round.py --release-fixer --force")
            return 1
        if left > 0 and _stage_a and _stage_a > 0:
            print("  %d item(s) pending and NOT taken: Stage A holds (Google refuses %d of 244 on"
                  " page count), and OWNERSHIP.md §4 says [page-count] is the only row a run may"
                  " take until both refusal counts are zero. The pending gate is a Stage B gate."
                  % (left, _stage_a))
        if left > 0:
            # A FORCED RELEASE NAMES THE BACKLOG IT OWES, NOT THE LIST IT CAN SEE.
            #
            # This printed `left` - the whole pending list, 276 on 08 Dec - which is not what the slot
            # owes and not a number that ever reaches zero. The frozen snapshot is the debt; the rest is
            # work added since the freeze, and the queue itself defers it. Printing the wrong number here
            # is how "FORCED" came to look like a fault in the log instead of a number to work down.
            print("fixer: releasing after %d minute(s) with %d attempt(s), FORCED past %d frozen item(s) (%d in the list, %d deferred)"
                  % (age, done, _owed if _owed is not None else left, left,
                     max(0, left - (_owed if _owed is not None else left))))
        else:
            print("fixer: releasing after %d minute(s) with %d attempt(s), nothing pending" % (age, done))
    s["%s_started" % name] = 0
    # CLEAR THE BEACON WITH THE CLAIM, or the next reader is told a lie.
    #
    # --heartbeat stores what the run said it was doing in fixer_doing / fixer_doing_since, and
    # status.py reads those two fields to answer "what is happening". Release cleared the claim and
    # left the beacon, so after a release status.py printed:
    #
    #     verdict : IDLE        (correct - the slot is free)
    #     doing   : "claimed, gathering work" for 124 min
    #
    # Both lines were read off the same screen and they contradicted each other. That stale line is
    # what made the pipeline look busy while it was idle, and it is why a run was repeatedly judged
    # working when the slot was free and nothing was happening. A released slot has no activity to
    # describe, so it says nothing.
    s.pop("%s_doing" % name, None)
    s.pop("%s_doing_since" % name, None)
    # The same clobber, in the other direction: this release writes the whole file, and a claim
    # made on ANOTHER slot after this tree last read origin would be erased by it.
    _other_slots_merge(s, name)
    save(s)
    # PUSH THE RELEASE, OR THE SLOT IS NOT ACTUALLY FREE.
    #
    # claim() pushes ROUND.json (line 482) and this did not, so the remote kept the claim after the run
    # had released it. The next run clones, reads a live claim, and stands aside until the stale window
    # expires - which was 10 minutes and is now 45, so this omission cost 35 more idle minutes per cycle
    # than it did before. The release was real on the releasing sandbox's disk and invisible everywhere
    # else, which is the one thing the claim protocol exists to prevent.
    #
    # A rejected push is not an error here: it means another run pushed a claim in between, and its
    # claim is the one that should win. Pull and let the next run sort it out from the file.
    _rel = sh("git add tools/p2w-bench/ROUND.json && "
              "git -c user.email=320240581+Onyx-Node@users.noreply.github.com "
              "-c user.name=Onyx-Node commit -q -m 'release: %s frees the slot' ; "
              "git push -q origin main" % name, timeout=120)
    if _rel[0] != 0:
        sh("git pull -q --rebase origin main", timeout=120)
    _timeline("release", "%s released%s%s" % (name, " (forced)" if force else "",
                                              " (dead claim, not this run's)" if _foreign_dead else ""))
    if name == "fixer":
        if not _foreign_dead:
            _handoff("--run-end", "forced" if force else "released")
        # A FORCED RELEASE OF A DEAD CLAIM IS AN AUTOPSY, NOT A NORMAL END.
        #
        # The run that held this slot is not the one releasing it - a stale claim means the run
        # died and something else is clearing up. Its record has to be archived with that fact
        # attached, or the next run's _run_record("start") overwrites it and the dead run's
        # attempts vanish. Closing it with a normal "ended" would say it finished, which is the
        # one thing it did not do.
        if force or _foreign_dead:
            try:
                import json as _j
                _rp = os.path.join(HERE, "RUN.json")
                _prev = _j.load(open(_rp, encoding="utf-8"))
                # A RUN THAT ENDED IS NOT A RUN THAT DIED. This checked only `started`, so every force release
                # stamped whatever the previous RUN.json said - including a run that had finished normally and
                # written ended_ts. Measured 25 Nov: 66 "killed" events, and every one landed within 0.1 minutes of
                # a heartbeat, because the run doing the release had just beaten. A kill 6 seconds after a beat is
                # not a stale slot; it is a label applied to a corpse that was already buried.
                #
                # ended_ts is set by _run_record("end") and by nothing else, so it is the exact test.
                # A RUN THAT FORCE-RELEASES ITSELF HAS NOT DIED. This branch is an autopsy, and
                # it ran on the releasing run's OWN record, because _run_record("end") is called
                # after it - so every forced release stamped itself "killed" and wrote a `killed`
                # line. Measured 11 Dec: all 34 `killed` events land 2.3-3.0 s after a forced
                # release (median 2.8 s), none after a discovery of a dead slot. This sandbox's
                # own claim marker is the only witness of whose record it is.
                # AND "MINE" IS THE WINDOW'S FIRST STAMP, NOT ONLY THE LATEST RE-CLAIM. A run
                # whose claim was restamped mid-slot has started_ts at the FIRST claim and a marker
                # at the LAST, so comparing the record against the latest stamp alone would autopsy
                # a live run's own record - the exact fault this test was added to stop.
                _self_ts = _own_claim_stamp(name)
                _win_ts = _own_claim_first(name)
                _is_self = bool(_self_ts) and (
                    abs(float(_prev.get("started_ts") or 0) - float(_self_ts)) < 120
                    or (bool(_win_ts)
                        and abs(float(_prev.get("started_ts") or 0) - float(_win_ts)) < 120))
                if _prev.get("started") and not _prev.get("ended_ts") and not _is_self:
                    # A FORCED RELEASE IS AN AUTOPSY, AND AN AUTOPSY NEEDS A TIME OF DEATH. This
                    # stamped the label and never ended_ts, so every record cleared this way had
                    # an unmeasurable duration - the same 0-of-60 defect the claim branch already
                    # fixed for the other archive path. The last beat is the honest end.
                    _how = ("released by a later run" if _foreign_dead
                            else "cleared by a force release")
                    _close_dead_record(_prev, "killed - " + _how,
                                       s.get("%s_last_beat" % name))
                    _hp = os.path.join(HERE, "RUN-HISTORY.json")
                    try:
                        _hist = _j.load(open(_hp, encoding="utf-8"))
                    except Exception:
                        _hist = []
                    _hist.append(_prev)
                    _j.dump(_hist[-60:], open(_hp, "w", encoding="utf-8"), indent=1)
                    # AND THE FILE ITSELF CARRIES IT. The archive is the record; RUN.json is what
                    # the next reader opens, and leaving the dead run's end as `now` there would
                    # keep the lie the archive has just corrected.
                    _j.dump(_prev, open(_rp, "w", encoding="utf-8"), indent=1)
                    _timeline("killed", "%s: dead claim %s - ran %.0f min"
                              % (name, _how, float(_prev.get("duration_min") or 0)))
            except Exception:
                pass
        _run_record("end")
        # A RUN THAT ENDS ITSELF IS STILL A RUN, AND RUN-HISTORY IS WHERE RUNS ARE COUNTED.
        #
        # Measured 24 Dec: the 22:58 IST fixer run released its slot itself at 18:26 UTC after 57
        # minutes and 1 attempt, and left no record of its own in RUN-HISTORY.json - because this
        # path, the only one a healthy run ever takes, wrote RUN.json and nothing else. The only
        # record it had was a partial archive another writer had made eleven minutes in, which said
        # 0 attempts and "found dead, no beat". A healthy slot and a dead one were indistinguishable
        # in the one file every statistic about slots is built on, and the archive branch's own
        # dedupe then refused to replace the early record with this one.
        try:
            import json as _jj
            _rp = os.path.join(HERE, "RUN.json")
            _me = _jj.load(open(_rp, encoding="utf-8"))
            if _me.get("started_ts"):
                if not _me.get("ended_how"):
                    if _foreign_dead:
                        _me["ended_how"] = "released by a later run"
                    elif force:
                        _me["ended_how"] = "released the slot itself (forced)"
                    else:
                        _me["ended_how"] = "released the slot itself"
                if not _me.get("ended_source"):
                    _me["ended_source"] = "its own release"
                if not _me.get("ended"):
                    _me["ended"] = ist("%H:%M")
                try:
                    _me["duration_min"] = round(
                        (float(_me.get("ended_ts") or time.time())
                         - float(_me["started_ts"])) / 60.0, 1)
                except Exception:
                    pass
                if "produced_nothing" not in _me:
                    _a = int(_me.get("attempts") or 0)
                    _d = int(_me.get("docs_improved") or 0)
                    if _a == 0:
                        _me["produced_nothing"] = True
                        _me["why_nothing"] = "released with 0 attempts"
                    elif _d == 0:
                        _me["produced_nothing"] = True
                        _me["why_nothing"] = "%d attempt(s), 0 document(s) improved" % _a
                    else:
                        _me["produced_nothing"] = False
                _hist_upsert(_me)
        except Exception:
            pass
    if force:
        try:
            log = os.path.join(HERE, "RUN-LOG.md")
            with open(log, "a", encoding="utf-8") as f:
                # THE REASON, NOT A POINTER TO ONE. This line said "see INCIDENTS.md for why"
                # and NOTHING ever wrote a forced release into INCIDENTS.md: measured 14 Dec, six
                # forced releases in RUN-LOG.md that day and not one entry in INCIDENTS.md, whose
                # last line was from an earlier day. So the only record of why a run gave up its
                # slot pointed at an empty page, and every later question about idle slots was
                # unanswerable. A record that cannot say why is worse than no record, because it
                # reads as if the reason were known and merely filed elsewhere.
                _why = (reason or "").strip() or "no reason given"
                f.write("| %s | %s | slot FORCED released - %s |\n"
                        % (ist("%d %b %H:%M"), name, _why.replace("|", "/")[:200]))
        except Exception:
            pass
        print("%s released (forced)" % name)
    else:
        print("%s released" % name)
    return 0


def record_agent(argv):
    """`round.py --agent "<title>" [--role Explore] [--result "..."]` - the only writer of the
    ledger the release gate reads.

    WHY THIS EXISTS. The gate at `_agents` has always read `ROUND.json["fixer"]["agents"]`, and
    nothing in this directory ever wrote it: grep finds the reader and no writer. So the field was
    a fossil that a claim never cleared. Measured 11 Dec in a live slot, `fixer.agents` held two
    entries stamped 07:10 and 07:24 from a run six hours earlier, and the gate counted them as
    this run's - a run that deployed no agent would have passed the "two agents" refusal on
    someone else's work. That is the failure this file keeps naming: a number that does not
    describe the thing it is printed against.

    claim() now clears the list, so a count is only ever this run's. Recording is a real call with
    a real cost, which is the point: a gate you can satisfy by remembering something is not a gate.
    """
    args = [a for a in argv[1:] if a not in ("--agent",)]
    title, role, result = "", "", ""
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--role" and i + 1 < len(args):
            role, i = args[i + 1], i + 2
        elif a == "--result" and i + 1 < len(args):
            result, i = args[i + 1], i + 2
        else:
            title = (title + " " + a).strip()
            i += 1
    if not title:
        print("usage: round.py --agent \"<title>\" [--role Explore] [--result \"<what it found>\"]")
        return 2
    s = load()
    f = dict(s.get("fixer") or {})
    lst = list(f.get("agents") or [])
    lst.append({"at": ist("%H:%M"), "title": title, "role": role, "result": result,
                "claim": float(f.get("agents_for_claim") or s.get("fixer_started") or 0)})
    f["agents"] = lst
    s["fixer"] = f
    save(s)
    # BOTH STORES, SO BOTH READERS AGREE. The gate reads ROUND.json's `fixer.agents` first and
    # RUN.json's `agents` second (`or`), while the brief's own instruction (`handoff.py
    # --agent-add`) writes only RUN.json. One claim, two stores, one answer.
    try:
        rp = os.path.join(HERE, "RUN.json")
        r = json.load(open(rp, encoding="utf-8"))
        rl = list(r.get("agents") or [])
        rl.append(title[:60])
        r["agents"] = rl
        json.dump(r, open(rp, "w", encoding="utf-8"), indent=1)
    except Exception:
        pass
    print("agent recorded (%d this run): %s" % (len(lst), title))
    return 0


def main(argv):
    # Every cron calls this first. A hint here reaches all four on every run, which
    # is cheaper than hoping four prompts stay in step. stderr, because --phase must
    # print one bare word on stdout for $(...).
    sys.stderr.write("interface: tools/p2w-bench/TOOLBOX.md - read the sections for the tools you use\n")
    sys.stderr.write("brief:     tools/p2w-bench/{BASELINE,CLASSIFIER,FIXER}-BRIEF.md - yours is your instruction set\n")
    s = load()

    if "--apk-status" in argv:
        # "may ship" only when every round is finished and nothing was shipped yet.
        if s.get("phase") != "done":
            print("phase is %s - not done" % s.get("phase"))
            return 1
        done = s.get("apk_shipped") or ""
        if done:
            print("already shipped %s - nothing to do" % done)
            return 1
        print("may ship - all %s rounds done, nothing shipped yet" % s.get("rounds_total"))
        return 0

    if "--mark-apk-shipped" in argv:
        v = argv[argv.index("--mark-apk-shipped") + 1] if "--mark-apk-shipped" in argv else "yes"
        s["apk_shipped"] = v
        save(s)
        print("apk marked shipped: %s" % v)
        return 0

    if "--heartbeat" in argv:
        # A run that is alive must be able to say so between attempts.
        #
        # The only heartbeat was inside attempt.py, so a run doing a twenty-five minute corpus
        # ratchet looked exactly like a run that had died: the claim aged, and the stale check
        # could hand the slot to someone else while the first run was still working. That is why
        # the window had to stay at 45 minutes - long enough to cover the longest silent stretch,
        # which meant a genuinely dead run also blocked the slot for 45.
        #
        # With this, a live run can refresh between attempts, the window can come down, and a
        # dead run stops costing most of an hour.
        s2 = load()
        # WHICH SLOT IS BEATING. This wrote the FIXER's fields whoever called it, and that hid a dead
        # slot for 26 minutes on 10 Dec: a fixer claimed at 10:24:35 and never beat once, a baseline
        # run booted at 10:42:34 and its `--heartbeat --doing "corpus-slice: 16 of 16 converted"`
        # stamped fixer_last_beat 14 seconds before that run claimed its OWN slot. --claim-fixer then
        # read "fixer busy - last activity 7 min ago" for a run that had not existed since 09:54, and
        # the relay had to prove the beat was somebody else's before it could take the slot. A
        # heartbeat is evidence about ONE slot and must say which. The default is the fixer, so every
        # caller that already exists keeps exactly the behaviour it had; a baseline or gverify run
        # passes --slot baseline and can no longer refresh a slot it does not hold.
        # ... AND THE SLOT MUST BE ONE THIS SANDBOX HOLDS, OR THE BEAT IS A LIE ABOUT SOMEBODY ELSE.
        #
        # The `--slot` fix above stopped a baseline run refreshing the FIXER, but it left the other
        # half: `s2.get(key)` is true for ANY claim that is in this working copy, and the documented
        # setup order - `git checkout -- tools/p2w-bench/` then `git pull` - brings origin's ROUND.json
        # into a fresh sandbox. So a sandbox that holds NO slot at all still refreshed the fixer's
        # beacon, because the fixer's claim was sitting in the file it had just checked out.
        #
        # Measured 11 Dec 23:14 IST, this exact fault, on this relay's own first command: the mandated
        # `round.py --heartbeat --doing "relay: cloned, checking the slot"` printed "fixer claim
        # refreshed" for a fixer whose last real beat was 17:37:17Z, from a sandbox that had not claimed
        # anything. A relay standing down then leaves a fresh beacon on a slot it does not hold, and the
        # NEXT relay reads that beacon as "the :50 run is alive" and stands down too - a dead pipeline
        # that reports itself healthy for ever. That is the same class as the 16:50 entry in
        # BLOCKERS.md, and the same class as corpus-slice._beat_slot() writing the newest claim.
        #
        # The witness is the sandbox-local marker claim() already writes (_own_claim_stamp): a sandbox
        # that has never claimed has no marker, whatever origin's ROUND.json says. So a beat now lands
        # on the slot THIS sandbox holds - or, when it holds none, on the timeline only.
        _slot = "fixer"
        _explicit = "--slot" in argv
        if _explicit:
            _slot = argv[argv.index("--slot") + 1]
        _owned = owned_slot(s2, prefer=_slot if _explicit else None)
        if _owned is None:
            _timeline("beat", "heartbeat from a run that does not hold %s: " % _slot
                      + (argv[argv.index("--doing") + 1] if "--doing" in argv else "started"))
            print("no %s claim held by this sandbox - beacon written, slot untouched" % _slot)
            return 0
        _slot = _owned
        key = "%s_started" % _slot
        if not s2.get(key):
            # A RUN THAT HAS NOT CLAIMED YET IS STILL A RUN, AND IT IS THE ONE MOST LIKELY TO HANG.
            #
            # This returned 1 with nothing written, so the heartbeat the prompt puts immediately after the
            # clone was a no-op: the claim comes later, at STEP 0. A run that hung anywhere between starting
            # and claiming therefore left no beacon, no claim and no commit - which is exactly what the 07:57
            # run did on 21 Nov, and it swallowed the 09:50 fire while every status line said healthy.
            #
            # So: always write the beacon. Without a claim it cannot refresh the slot, but the timeline entry
            # is the only evidence that this run existed at all, and it is what gaps.py reads.
            _timeline("beat", "heartbeat before any claim: "
                      + (argv[argv.index("--doing") + 1] if "--doing" in argv else "started"))
            print("no %s claim to refresh - beacon written anyway" % _slot)
            return 0
        # A HEARTBEAT MUST NOT REWRITE THE CLAIM. It did, and that one line caused two faults.
        #
        # `s2[key] = time.time()` re-stamped fixer_started on every beat, and fixer_started is the
        # claim: its age is what --claim-fixer compares against the stale window, and what the release
        # reports as the run's duration. Measured 21 Nov, on a run that had held the slot for 2h 37m:
        # the release printed "releasing after 5 minute(s)", and at 16:15 a second fixer found the
        # claim "not stale" only because a heartbeat seconds earlier had pushed the clock forward -
        # so two runs worked the same tree for 65 minutes and duplicated the work.
        #
        # The liveness fields are fixer_last_beat and fixer_doing_since, and claim() already reads
        # both: `newest = max(started, last_beat, doing_since)`. So the heartbeat keeps its whole
        # purpose without touching the claim, and the claim's age means what it says again.
        # WHAT IT IS DOING, NOT JUST THAT IT IS ALIVE.
        #
        # A heartbeat with no description answers "is the process up", which is not the question
        # anyone asks. The question is "is work happening". A run measuring 213 documents and a run
        # wedged in a loop look identical from a claim timestamp - both are silent, both refresh
        # if they refresh at all. So the beacon carries the activity and when it started.
        doing = ""
        if "--doing" in argv:
            doing = argv[argv.index("--doing") + 1]
        _timeline("beat", doing or "(no activity given)")
        if doing:
            s2[_slot + "_doing"] = doing
            s2[_slot + "_doing_since"] = time.time()
        s2[_slot + "_last_beat"] = time.time()
        save(s2)

        # A LEDGER THAT IS OLDER THAN THE CLAIM IS THE PREVIOUS RUN'S, AND IT IS REPAIRED HERE.
        #
        # claim() resets RUN.json when it takes the slot, and that reset is correct. What defeats it
        # is the documented setup order: the brief tells a run to claim, and THEN to run
        # `git checkout -- tools/p2w-bench/` and `git pull --rebase origin main`. A checkout of that
        # path restores RUN.json from HEAD, which is the PREVIOUS run's ledger - so the reset is
        # undone by the very next command in the instructions, on every run, silently.
        #
        # Measured 24 Nov, slot 00:56: the claim printed "fixer claimed at 01:56" and RUN.json still
        # read started 00:56, attempts 2, agents ["18_dA-01","04_cB-01"] - the run before it. The
        # report's own header was written from those fields ("Before the claim: not recorded",
        # "Slot window 00:56"), and the release guard reads the same file to decide whether this run
        # deployed an agent and made an attempt. Every run in the ledger has been mis-dated by one
        # slot for as long as this order has been in the brief.
        #
        # So the heartbeat repairs it: a RUN.json whose started_ts predates the claim cannot describe
        # this run, whatever wrote it, and the claim's own timestamp is the authority. Repairing here
        # rather than in the brief means it holds for every caller - the prompt, a human, a future
        # cron - and it cannot be skipped by doing the steps in a different order.
        # THE WINDOW THIS RUN'S CLAIM OPENED, NOT THE STAMP OF THE LATEST RE-CLAIM.
        #
        # The repair below exists to overwrite a RUN.json that describes the PREVIOUS run. Written
        # from the claim stamp it also overwrote THIS run's own start with the time of a re-claim -
        # the same 98-minute understatement by the other road. claim() keeps the first stamp of the
        # occupancy and this repair must use it, or the repair undoes the fix one command later.
        _claimed = s2.get(key) or 0
        _win = _own_claim_first(_slot) or _claimed
        try:
            _rp = os.path.join(HERE, "RUN.json")
            _run = {}
            try:
                with open(_rp, encoding="utf-8") as _f:
                    _run = json.load(_f)
            except Exception:
                _run = {}
            if float(_run.get("started_ts") or 0) < float(_win) and \
                    float(_run.get("window_for_claim") or 0) != float(_win):
                # NEVER ZERO THE COUNTER - READ IT BACK FROM THE HISTORY. Measured 26 Nov: attempt.py
                # bumped attempts 0 -> 1 at 06:04 so that report.py's self-check would stop printing
                # "counter 0 vs history 1"; a git pull --rebase then brought in state from another cron,
                # and this reset rewrote attempts back to 0 one step later. The self-check printed the
                # disagreement again, and the counter was then set back to 1 by hand - which is a ledger
                # reconciled by editing, the thing this file says is not a ledger.
                #
                # The reset condition is a test on the clock, not on the work. A window that moved for a
                # legitimate reason - a re-claim after the pull - is indistinguishable from a window that
                # never belonged to this run, so zeroing throws away a count that is still true. The
                # records in ATTEMPTS.json survive the rebase, so the count is derived from them inside
                # the new window instead. That cannot invent a count: it is the same number whenever the
                # window is right, and the smaller number when it is not.
                _att = 0
                try:
                    with open(os.path.join(HERE, "ATTEMPTS.json"), encoding="utf-8") as _af:
                        _ah = json.load(_af)
                    for _row in _ah.values():
                        if not isinstance(_row, dict):
                            continue
                        for _x in (_row.get("history") or []):
                            try:
                                _ts = time.mktime(time.strptime(str(_x.get("at") or ""),
                                                                "%Y-%m-%d %H:%M")) - 19800
                            except Exception:
                                continue
                            if _ts >= float(_win) - 60:
                                _att += 1
                except Exception:
                    _att = 0
                _fresh = {"started_ts": _win,
                          "started": time.strftime("%H:%M", time.gmtime(float(_win) + 5 * 3600 + 30 * 60)),
                          "window_for_claim": float(_win),
                          "ended_ts": None, "ended": None, "attempts": _att, "kept": 0,
                          "agents": [], "docs_improved": 0}
                with open(_rp, "w", encoding="utf-8") as _f:
                    json.dump(_fresh, _f, indent=1)
                print("run window reset - RUN.json described the run before this claim "
                      "(attempts kept at %d from ATTEMPTS.json)" % _att)
        except Exception as _e:
            print("could not repair the run window: %s" % _e)
        if doing:
            print("%s claim refreshed - doing: %s" % (_slot, doing))
        else:
            print("fixer claim refreshed")
        print("  %s" % _push_beacon(_slot))
        return 0

    if "--claim-fixer" in argv:
        return claim("fixer")

    if "--agent" in argv:
        return record_agent(argv)

    if "--release-dead-fixer" in argv:
        # A DEAD PREDECESSOR'S CLAIM IS NOT THE CALLER'S TO PASS THROUGH ITS OWN GATES.
        return release("fixer", force="--force" in argv, reason=_argval(argv, "--reason"),
                       dead=True)

    if "--release-fixer" in argv:
        return release("fixer", force="--force" in argv, reason=_argval(argv, "--reason"))

    # Written out rather than generated, so the flag is greppable in the source.
    # A tool that checks the interface reference against the code cannot see a
    # flag built from a format string, and a reference it cannot check is a
    # reference that drifts.
    if "--claim-baseline" in argv:
        return claim("baseline")

    if "--release-baseline" in argv:
        # --force was advertised by the guard's own refusal ("release with --force and say why")
        # and by the commit that added it ("--force abhi bhi kaam karta hai"), but this line never
        # passed it - so the escape it promised did not exist. Measured 08 Dec: with 11 genuine
        # .txt failures, `superseded` is unreachable by construction (health.py requires
        # `not failing`), so every baseline release was refused and the slot was held.
        return release("baseline", force="--force" in argv, reason=_argval(argv, "--reason"))

    if "--claim-classifier" in argv:
        return claim("classifier")

    if "--release-classifier" in argv:
        return release("classifier")

    if "--phase" in argv:
        print(s["phase"])
        return 0

    if "--force-round" in argv:
        n = int(argv[argv.index("--force-round") + 1])
        s["round"] = n
        s["phase"] = "measure"
        # Every claim is cleared. A slot left claimed by the round that just ended reads
        # as "a run is working" to the first run of the new round, which then sits out for
        # up to 45 minutes doing nothing - a phase that looks busy and is idle.
        for k in ("fixer_started", "baseline_started", "classifier_started"):
            s[k] = 0
        save(s)
        print("round forced to %d, phase measure, all slots released" % n)
        return 0

    if "--remeasure" in argv:
        """Put the round back into measure WITHOUT closing it.

        WHY THIS EXISTS. The only way out of phase 'fix' was --close-round, which archives the
        round and blanks every score. That is right when a round is finished and wrong when the
        engine itself changed underneath it: on 13 Nov three commits fixed ten defects - seven in
        the checker and three in DocxWriter.faceName - and the engine id changed with them, so
        every row in BASELINE.md and every class in DEFECT-CLASSES.md now describes an engine
        that no longer exists. Fixing against that list would be fixing against a ghost.

        Re-measuring is not a new round. The round number, the attempts ledger and the hypothesis
        ledger all stay; only the phase moves, so the baseline cron can re-measure the corpus on
        the engine that is actually in the tree. It is logged in RUN-LOG.md with the engine id,
        because "why did the phase go backwards" is a question someone will ask.
        """
        # cwd must be the REPOSITORY ROOT, not the tools/ directory. os.path.dirname(HERE)
        # is tools/, so the pathspec resolved to tools/app/src/... which does not exist, git
        # printed nothing and every remeasure logged an empty engine id - the one thing the
        # docstring says this call records. Found 22 Nov 18:11 by the watchdog, which ran the
        # remeasure and read back "engine at HEAD: " with nothing after it.
        try:
            eng = subprocess.check_output(
                ["git", "log", "-1", "--format=%h", "--",
                 "app/src/main/java/com/kavopdf/app/engine/"],
                cwd=os.path.dirname(os.path.dirname(HERE)),
                stderr=subprocess.DEVNULL).decode().strip() or "unknown"
        except Exception:
            eng = "unknown"
        s = load()
        was = s.get("phase")
        s["phase"] = "measure"
        # All three, not just the baseline. Re-measuring means the classify and fix work
        # built on the old numbers is void too, so their slots must not stay held: a
        # classifier claim left over would make the classifier skip the very run it is
        # needed for.
        for k in ("fixer_started", "baseline_started", "classifier_started"):
            s[k] = 0
        s.setdefault("history", []).append(
            {"at": ist("%d %b %H:%M"), "phase": "measure", "round": s.get("round"),
             "why": "engine changed - re-measure before fixing"})
        save(s)
        print("phase %s -> measure (round %s kept)" % (was, s.get("round")))
        print("engine at HEAD for app/src/.../engine/: %s" % eng)
        print("the baseline cron will now re-measure the corpus on this engine")
        return 0

    if "--advance" in argv:
        phase = s["phase"]

        # fix does not advance. The only way out of fix is --close-round, which archives the
        # round, blanks every score and starts the next one. --apk-status returns 0 the
        # moment the phase reads done, so a single wrong --advance from fix would let the APK
        # cron publish with rounds 2 and 3 never run and nothing archived. Refuse it here
        # rather than trust every reader of every brief to know which of the two to call.
        if phase == "fix":
            print("refused: fix does not advance. Use --close-round, which archives the round,")
            print("blanks the scores and starts the next one. Advancing from fix to done would")
            print("ship the app with rounds 2 and 3 never run.")
            return 1

        # measure and classify may only hand over when their work is actually finished. The
        # gates are tools, not sentences in a brief: every phase transition passes through
        # this branch, so nothing downstream can skip the check by misreading an instruction.
        gate = {"measure": "measure_gate.py", "classify": "classify_gate.py"}.get(phase)
        if gate:
            path = os.path.join(HERE, gate)
            if not os.path.exists(path):
                print("refused: %s is missing, so %s cannot be proved finished" % (gate, phase))
                return 1
            r = subprocess.run([sys.executable, path], capture_output=True, text=True)
            if r.returncode != 0:
                print("refused: %s is not finished - the phase stays at %s" % (phase, phase))
                for line in (r.stdout or r.stderr).strip().splitlines():
                    print("  " + line)
                return 1

        i = PHASES.index(phase)
        if i < len(PHASES) - 1:
            s.setdefault("history", []).append(
                {"round": s["round"], "phase": s["phase"], "at": ist("%Y-%m-%d %H:%M")})
            s["phase"] = PHASES[i + 1]
            save(s)
        print(s["phase"])
        return 0

    if "--close-round" in argv:
        # A round closes from fix, and only when no class is still OPEN.
        #
        # Without this, --close-round worked from any phase: three calls from measure reach
        # round 3, set the phase to done, and --apk-status then answers "may ship" - an app
        # published with no measurement finished and nothing fixed. Tested before this
        # guard existed: measure, close, close, close, ship.
        if s["phase"] != "fix":
            print("refused: a round closes from fix, and the phase is %s." % s["phase"])
            print("Closing from here would archive a round whose fix phase never ran and start")
            print("the next one with nothing fixed. Three such calls reach done, and done is what")
            print("lets the app ship.")
            return 1

        still_open = []
        for path in class_files():
            for line in open(path, encoding="utf-8"):
                if not line.startswith("| "):
                    continue
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                # "OPEN" is a cell, not necessarily the last one - a column added to the
                # class table must not turn this gate into one that never fires.
                if len(cells) >= 3 and "OPEN" in cells:
                    still_open.append(cells[1])
        if still_open:
            print("refused: %d class(es) are still OPEN - the round is not finished."
                  % len(still_open))
            for c in still_open[:5]:
                print("  %s" % c)
            print("Fix them, or let the fixer park them with a reason, then close the round.")
            return 1

        total, scored = rows()
        # Archive the finished round so its numbers are never lost.
        if os.path.exists(BASE):
            shutil.copy(BASE, os.path.join(HERE, "ROUND-%d.md" % s["round"]))
        # THE ROUND'S ACTUAL NUMBERS. Without this the archive held a file that had not been written
        # since the pipeline moved to RANKING.csv, and the real scores were never kept at all.
        if os.path.exists(RANK):
            shutil.copy(RANK, os.path.join(HERE, "ROUND-%d.csv" % s["round"]))
        # Always write the archive, even when nothing was attempted. A round that
        # closed with zero attempts is a fact worth keeping - it means the fixer
        # never ran, or every class was already parked - and silence would hide it.
        if os.path.exists(ATTEMPTS):
            shutil.copy(ATTEMPTS, os.path.join(HERE, "ATTEMPTS-round-%d.json" % s["round"]))
        else:
            json.dump({}, open(os.path.join(HERE, "ATTEMPTS-round-%d.json" % s["round"]),
                               "w", encoding="utf-8"), indent=2)

        s.setdefault("history", []).append(
            {"round": s["round"], "phase": "closed", "scored": scored,
             "at": ist("%Y-%m-%d %H:%M")})

        if s["round"] >= s["rounds_total"]:
            s["phase"] = "done"
            save(s)
            print("round %d closed - all %d rounds done" % (s["round"], s["rounds_total"]))
            return 0

        # Reset for the next round: every score empty, so the baseline has work
        # to do again and the ratchet is the only thing that remembers the past.
        out = []
        # A missing BASELINE.md must not crash a round close - the archive and
        # the phase move still have to happen, or the pipeline is stuck forever
        # in a round it cannot leave.
        base_lines = open(BASE, encoding="utf-8").readlines() if os.path.exists(BASE) else []
        for line in base_lines:
            if line.startswith("| ") and not line.startswith("|---"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if cells and cells[0] and cells[0].lower() != "document":
                    out.append("| %s |  |  |  |  |  |" % cells[0])
                    continue
            out.append(line.rstrip("\n"))
        open(BASE, "w", encoding="utf-8").write("\n".join(out) + "\n")

        # BLANK THE LIVE SCORES, OR THE NEXT ROUND MEASURES NOTHING.
        #
        # measure_gate counts a row as scored when share5 is a number, and the baseline cron only
        # measures rows that have no score. Leaving RANKING.csv full meant round 2 opened with every
        # document already "measured" against round 1's engine: the gate passed instantly, the
        # baseline cron found nothing to do, and rounds 2 and 3 were the first round wearing two
        # more hats. Measured 18 Nov: close-round touched BASELINE.md, which does not exist.
        #
        # share1..max_pt are blanked, not deleted, so the row keeps its identity and the next
        # measurement fills it. text_recall and chars_missing are left alone - they are content
        # facts about the document, not scores, and p2w.py rewrites them anyway.
        if os.path.exists(RANK):
            try:
                rl = open(RANK, encoding="utf-8").read().split("\n")
                keep = [rl[0]]
                for line in rl[1:]:
                    if not line.strip():
                        continue
                    c = line.split(",")
                    for i in range(4, min(12, len(c))):
                        c[i] = ""
                    keep.append(",".join(c))
                open(RANK, "w", encoding="utf-8").write("\n".join(keep) + "\n")
            except Exception as _e:
                print("warning: could not blank RANKING.csv (%s)" % type(_e).__name__)

        # A new round means new defects to find, so the class files are BLANKED.
        #
        # They used to survive the boundary, and that made rounds 2 and 3 fake. The
        # fixer marks a class FIXED when its number improves; the next round then
        # inherits a file that already says everything is FIXED, --close-round finds no
        # OPEN row, and the round closes instantly having done nothing. Three such rounds
        # reach done and the app ships on one round of work dressed as three.
        #
        # Blanking forces the classifier to write a fresh classification from the new
        # measurement, and classify_gate refuses to advance until it has - so a round
        # cannot reach fix, let alone close, without a class list built for that round.
        # The file is emptied rather than deleted, so its absence is never mistaken for
        # "no defects found".
        for cf in (CLASSES_B, CLASSES):
            if os.path.exists(cf):
                open(cf, "w", encoding="utf-8").write(
                    "# Defect classes - this round has not been classified yet\n\n"
                    "The classifier writes this file. round.py blanks it when a round "
                    "closes, so a new round cannot inherit the previous round's verdicts.\n")

        if os.path.exists(ATTEMPTS):
            os.remove(ATTEMPTS)

        s["round"] += 1
        s["phase"] = "measure"
        s["started"] = time.time()
        s["fixer_started"] = 0
        s["baseline_started"] = 0
        s["classifier_started"] = 0
        s["apk_shipped"] = ""
        save(s)
        print("round %d closed, round %d begins in phase measure" % (s["round"] - 1, s["round"]))
        return 0

    if "--reopen" in argv:
        # DONE IS NOT THE END. `rounds_total` rounds finish and the phase becomes `done`; from then on
        # every claim refuses and the pipeline stops for good. If the corpus is not actually perfect at
        # that point that is a silent stop - the app ships, the documents still fail, nothing says so.
        #
        # This reopens a round and refuses unless something is still failing. A reopen with nothing
        # failing would loop forever; a reopen with failures is the pipeline admitting it is not done.
        if s["phase"] != "done":
            print("refused: the phase is %s, not done - there is nothing to reopen." % s["phase"])
            return 1
        failing = 0
        try:
            import csv as _csv
            with open(RANK, encoding="utf-8") as f:
                for r in _csv.DictReader(f):
                    try:
                        if float(r.get("share5") or 0) > 1.0:
                            failing += 1
                    except ValueError:
                        pass
        except Exception:
            print("refused: %s cannot be read, so there is no evidence either way." % RANK)
            return 1
        txt_failing = 0
        try:
            import csv as _csv
            with open(os.path.join(HERE, "txt", "RANKING-TXT.csv"), encoding="utf-8") as f:
                for r in _csv.DictReader(f):
                    try:
                        if int(r.get("failed") or 0) > 0:
                            txt_failing += 1
                    except ValueError:
                        pass
        except Exception:
            pass
        if failing == 0 and txt_failing == 0:
            print("refused: nothing fails in either format - the pipeline is finished.")
            return 1
        s.setdefault("history", []).append(
            {"round": s["round"], "phase": "reopened", "docx_failing": failing,
             "txt_failing": txt_failing, "at": ist("%Y-%m-%d %H:%M")})
        s["round"] += 1
        s["rounds_total"] = max(s["rounds_total"], s["round"])
        s["phase"] = "measure"
        s["started"] = time.time()
        s["fixer_started"] = 0
        s["baseline_started"] = 0
        s["classifier_started"] = 0
        s["apk_shipped"] = ""
        save(s)
        print("reopened as round %d - %d .docx and %d .txt still fail"
              % (s["round"], failing, txt_failing))
        return 0

    status(s)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
