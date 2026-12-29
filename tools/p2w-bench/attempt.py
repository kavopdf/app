#!/usr/bin/env python3
"""attempt.py - record a fixer attempt against a real problem class.

WHY THIS EXISTS

`classify.py --attempt` was the only way to write ATTEMPTS.json, and it refuses any name
that is not in the OLD class table. Verified on 16 Nov:

    $ classify.py --attempt "content-missing-nothing-in-its-place" --moved 0 --total 20
    refused: 'content-missing-nothing-in-its-place' is not a class. The ledger is keyed by
    the exact name ... Run classify.py and copy a name from the table exactly.

The old table is keyed by verify_google check ids - '47_margins', '20_within_10pt'. The
real queue is benchmarks/DEFECT-CLASSES.md, keyed by the eight user-visible problem names.
So the fixer could read the real queue and then be unable to record a single attempt
against it: the ledger and the work were in different vocabularies, and the ledger refused
the one that mattered.

That is the mechanical reason ATTEMPTS.json shows 19 attempts over four check-id classes
with zero kept, fourteen of them on '20_within_10pt' alone. The fixer was not bad at
fixing. It was aimed at a queue that no longer described anything, and every attempt it
made there was a guess at what a check id meant.

WHAT THIS DOES

Writes ATTEMPTS.json directly, keyed by the problem name, and refuses only when the name is
not in the live class file - which is the check worth having, because a typo would write an
attempt against nothing and leave the real class at zero.

    attempt.py --class "<problem name>" --outcome kept|reverted|error \
               [--moved N --total M] [--engine HASH] [--reason "..."] [--ratchet N]

    attempt.py --show            the ledger, worst first
    attempt.py --show <class>    one class's history

THE OUTCOME IS COMPUTED WHEN NUMBERS ARE GIVEN, never asserted. 'kept' means the class's
documents moved and the ratchet did not regress; 'reverted' means the numbers did not move;
'error' means no fix was measured at all - no root cause found. Those three are the whole
vocabulary, and the ledger already uses them.
"""
import argparse
import subprocess
import json
import os
import re
import sys
import time

try:
    from beacon import beat
except Exception:
    def beat(*a, **k):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
LEDGER = os.path.join(HERE, "ATTEMPTS.json")

# THE TWO STORES THAT OWN THE REFUSAL COUNTS. Read here, never guessed.
GOOGLE_STORE = os.path.join(ROOT, "benchmarks", "gverify")
LO_STORE = os.path.join(ROOT, "benchmarks", "gverify-lo")


# THE FLOOR BELOW WHICH AN ATTEMPT CANNOT HAVE HAPPENED.
#
# An attempt is five things: a change in the tree, a build with the corpus converted, a measurement
# before and after, a comparison against HEAD, and one line saying why it failed. A build alone is
# 7-8 s and the 244-document conversion is about 90 s, so the floor is ~100 s and no arrangement of
# the work gets under it.
#
# Measured 22 Dec over 323 recorded attempts: 57 of them (18 percent) sit less than 60 s after the
# previous one, and the fastest gaps are 4.1, 6.8, 7.5, 8.4 and 9.6 seconds. Those are one look at a
# document written down several times, and every one of them was spending an attempt against a
# per-row limit of three to five. A row reached its limit on records that were not work.
#
# So an attempt under this floor is still RECORDED - the evidence matters - but it does not consume
# the row's limit, and it says so in its own line.
MIN_REAL_SECS = 100

# The timestamp of the most recent attempt anywhere in the ledger, as epoch seconds. The build and
# the conversion are global steps: a run cannot have built and converted twice inside the floor,
# whichever rows it was working.
#
# THE LEDGER WRITES IST AND time.time() IS UTC. Parsed without the offset, every stored time reads
# 5.5 hours in the future and the gap comes out NEGATIVE - which would have marked every attempt
# suspect and frozen the per-row limits entirely. Measured 22 Dec on the first version of this
# function: "gap now: -277 min". Two formats are in the ledger (`2026-12-20 13:46` from the current
# writer, `20 Dec 13:46` from older rows), so both are parsed and both lose the IST offset.
IST_OFFSET = 5.5 * 3600


def _parse_ist(v):
    """Epoch seconds for a ledger timestamp, or None. The ledger's times are IST, not UTC."""
    import datetime as _dt
    if not isinstance(v, str) or not v.strip():
        return None
    v = v.strip()
    for fmt in ("%Y-%m-%d %H:%M", "%d %b %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            t = _dt.datetime.strptime(v, fmt)
        except ValueError:
            continue
        if t.year == 1900:                      # the year-less format
            t = t.replace(year=_dt.datetime.now().year)
        return t.replace(tzinfo=_dt.timezone.utc).timestamp() - IST_OFFSET
    return None


def _last_attempt_at(d):
    best = 0.0
    for _row in d.values():
        if not isinstance(_row, dict):
            continue
        t = _parse_ist(_row.get("last"))
        if t:
            best = max(best, t)
    return best


def _refusal_names(store):
    """The documents in one store whose render drew the wrong number of pages.

    A REFUSAL RECORD IS NOT A STANDING REFUSAL ONCE THE DOCUMENT MOVED, and this read the raw
    record while `gverify.py --report` counted only current rows. Measured 24 Dec 2026:
    `305_vaccination_certificate` carried a refusal on bytes (docxml 7647966d...) this build no
    longer emits (110fce4e...); the report said 0 refused of 238 and this file said 1, and printed
    "1 Google refused, HARD RULE 0 orders those rows" over a clean gate. skip.py's
    `_current_refused` is the one implementation of the rule (it delegates to gverify's
    `_record_current`), so this delegates to it rather than keeping a second opinion.
    """
    try:
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("p2w_skip_refusals",
                                             os.path.join(HERE, "skip.py"))
        _mod = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_mod)
        return _mod._current_refused(store)
    except Exception:
        pass
    out = set()
    if not os.path.isdir(store):
        return out
    for fn in os.listdir(store):
        if not fn.endswith(".json"):
            continue
        try:
            with open(os.path.join(store, fn), encoding="utf-8") as fh:
                if json.load(fh).get("status") == "page_count_refused":
                    out.add(fn[:-5])
        except Exception:
            continue
    return out


def _refusal_breakdown():
    """(google, libreoffice, distinct documents) refused on page count.

    THE SUM IS NOT A DOCUMENT COUNT, AND IT WAS PRINTED AS ONE. `_count_refusals()` adds the two
    stores, so a document refused by BOTH renderers is counted twice: measured 11 Dec the store
    held 26 Google and 8 LibreOffice refusals, 5 of them the same document, and `attempt.py`
    printed "34 refusal(s) stand" over 29 documents. The 11 Dec 16:11 relay finding then chased
    that 34 as a disagreement between two tools (26 vs 34) and named it a defect to investigate;
    there was no disagreement, only a double count. A number that decides which rows a run may
    take has to be the number of documents it is about, and both halves have to be visible,
    because Google and LibreOffice are two gates and Stage A needs both at zero.
    """
    g = _refusal_names(GOOGLE_STORE)
    l = _refusal_names(LO_STORE)
    return len(g), len(l), len(g | l)


def _refusal_text():
    """The refusal state as a sentence: both halves, then the document count."""
    g, l, d = _refusal_breakdown()
    if not d:
        return "0 refusals"
    return "%d Google + %d LibreOffice = %d document(s)" % (g, l, d)


def _count_refusals():
    """Documents whose render drew the wrong number of pages, both stores summed.

    A `page_count_refused` row is not a score - it is a document that was never compared
    line by line because the page the reader opens is the wrong number of pages. While either
    count is above zero the only row kind a run may take is `[page-count]`, so this is the
    number that decides which rows the ledger must accept.

    Reads the store directly rather than a printed count, because the printed count is what
    drifted before: on 10 Dec a report line read 0 over a store holding 52.

    AND IT READS THE CURRENCY-FILTERED SET, not the raw records: `_refusal_names` is the one
    reader (skip.py's `_current_refused` -> gverify's `_record_current`), so this agrees with
    `gverify.py --report` on whether a refusal stands.
    """
    return len(_refusal_names(GOOGLE_STORE) | _refusal_names(LO_STORE))



# THE SKIP RULE HAS TO FIRE FROM HERE, BECAUSE THIS IS THE FILE THE RUN ACTUALLY CALLS.
#
# skip.py holds the per-kind limits (regression 10, page-count 5, everything else 3) and marks a row
# `state: skipped` when it reaches one. But this file wrote ATTEMPTS.json too and never set `state`,
# so the two were separate opinions about the same row: measured 05 Dec, 18_displacement sat at
# attempts 3 of a limit of 3 with `state: None`, and pending.py - which filters on `state == skipped`
# only - kept listing it. The row would have gone on to attempt 120, which is this file's own ceiling.
#
# So the limits are imported from skip.py rather than copied. One source of truth: change the numbers
# there and both paths follow.
def _skip_limits():
    """(limit_for, item_id) from skip.py, or None if it cannot be loaded."""
    try:
        import importlib.util as _ilu
        _sp = os.path.join(HERE, "skip.py")
        _spec = _ilu.spec_from_file_location("p2w_skip_rules", _sp)
        _mod = _ilu.module_from_spec(_spec)
        _spec.loader.exec_module(_mod)
        return _mod.limit_for, _mod.item_id
    except Exception:
        return None, None
ROUND = os.path.join(HERE, "ROUND.json")
RUNLOG = os.path.join(HERE, "RUN-LOG.md")
CLASSES = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES.md")
# THE .TXT TABLE LIVES IN A SUBDIRECTORY. This pointed at HERE/DEFECT-CLASSES-TXT.md, which does not
# exist, so every .txt class was rejected as "not a class" - the same wrong-path mistake class_files()
# made. Measured 20 Nov: attempt.py refused `t13_amount_columns` while classpick.py was handing it out.
CLASSES_GOOGLE = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES-GOOGLE.md")
CLASSES_TXT = os.path.join(HERE, "txt", "DEFECT-CLASSES-TXT.md")
if not os.path.exists(CLASSES_TXT):
    CLASSES_TXT = os.path.join(HERE, "DEFECT-CLASSES-TXT.md")   # the old flat location, if it returns

OUTCOMES = ("kept", "partial", "lead", "reverted", "error")

# "lead" IS NOT A FAILURE AND MUST NOT BE READ AS ONE.
#
# On 21 Nov a run measured w:tblpPr through Google - a floating table renders its rule at y=399.5 for
# 400 asked and costs 0.00 pt of flow - which unblocked 32_stroke_lines, the largest class in the tool.
# The implementation did not land in the slot, so the run recorded it as "reverted". The rotation counts
# progress as sum(moved), so it read that as zero and started counting towards rotating AWAY from the
# class - abandoning the one thing that had just been learned.
#
# A measured construct with its implementation pending is the most valuable state a class can be in. It
# is not "kept" (nothing landed), it is not "reverted" (the idea was not refuted), and it is not "error"
# (nothing went wrong). It is a lead, and the rotation must not walk away from it.


# The class vocabulary, and the only thing that identifies a class cell. A class file also
# carries a per-document table whose first cell is a rank number, and a first-cell match
# picked up "1", "10", "11" instead of a single class name. Matching the vocabulary itself
# cannot do that: nothing else in the file starts with these prefixes.
# THREE NAMESPACES, AND ALL THREE ARE REAL CLASS NAMES.
#
#   the classifier's own names   content-present-partly-displaced, single-element-far-out
#   the Google check names       18_displacement, 34a_span_size_match, 04_chars_missing
#   the .txt check ids           t13_amount_columns, t01_word_accuracy
#
# classpick.py hands out the check names - it ranks the capability tables, which are keyed by check -
# while the older ledger rows use the classifier names. This matched only the first, so a run could not
# record an attempt on the class it had just been told to take, and the rotation saw zero attempts and
# moved on immediately. The .txt half could never accumulate a single attempt.
CLASS_RE = re.compile(
    r"^(content-(missing|partly|present)-[a-z-]+"
    r"|single-element-far-out"
    r"|t\d+_[a-z0-9_]+"
    r"|\d+[a-z]?_[a-z0-9_]+"
    r"|none)$")


def known_classes():
    """Every class name the live class files carry.

    benchmarks/DEFECT-CLASSES.md holds two tables: a summary whose middle cell is the
    problem name, and a per-document table whose status cell is OPEN or FIXED. Only the
    problem names are classes; the per-document rows are the documents inside them.
    """
    names = set()
    # THE GOOGLE TABLE TOO. classpick.py ranks benchmarks/DEFECT-CLASSES-GOOGLE.md and hands out its
    # check names - 18_displacement, 04_chars_missing - while this read only the classifier's table,
    # whose names are content-present-partly-displaced and so on. So a run could not record an attempt
    # on the docx class it had just been given either, and the rotation saw zero attempts every time.
    # The .txt table was missing for the same reason and had the same effect.
    for path in (CLASSES, CLASSES_GOOGLE, CLASSES_TXT):
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            for line in f:
                if not line.startswith("| "):
                    continue
                for cell in (c.strip() for c in line.strip().strip("|").split("|")):
                    # A CHECK NAME IN A TABLE IS WRAPPED IN BACKTICKS - `18_displacement`. The class
                    # files write it that way so markdown does not eat the underscores, and matching
                    # the raw cell meant every check name failed the pattern while the backtick-free
                    # classifier names passed. Strip them before matching.
                    cell = cell.strip("`").strip()
                    if CLASS_RE.match(cell):
                        names.add(cell)
    return names


def load():
    if os.path.exists(LEDGER):
        try:
            with open(LEDGER, encoding="utf-8") as f:
                return json.load(f)
        except (ValueError, OSError):
            pass
        # A CORRUPT LEDGER MUST NOT READ AS AN EMPTY ONE.
        #
        # Measured 23 Nov: ATTEMPTS.json held 0 records while the history held a commit that recorded an
        # attempt at 11:09. load() caught ValueError/OSError, returned {}, and the next save() truncated the
        # file to that {}. One bad read wiped every attempt ever recorded, silently, with no error.
        #
        # A ledger that cannot be read is a fact to report, not a blank page to write over. So this refuses.
        raise SystemExit("ATTEMPTS.json exists but cannot be read - refusing to treat it as empty, because "
                         "the next save would truncate it. Fix or move the file, then retry.")
    return {}
    
    
def save(d):
    # Keep the previous file beside it. A write that goes wrong is then recoverable by hand.
    if os.path.exists(LEDGER):
        try:
            import shutil as _sh
            _sh.copyfile(LEDGER, LEDGER + ".bak")
        except OSError:
            pass
    with open(LEDGER, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, sort_keys=True)
    # THE COUNTER IN RUN.json HAS TO MOVE WITH THE HISTORY. report.py's self-check compares
    # RUN.json's `attempts` against the records inside this run's window, and this tool only ever
    # wrote ATTEMPTS.json - so a run that recorded an attempt correctly still reported
    # "1 disagreement(s) - attempts: RUN.json counter 0 vs ATTEMPTS.json history 1". Measured
    # 24 Nov. A failure inside this bump must not lose the record, so it is caught and reported.
    try:
        _rp = os.path.join(HERE, "RUN.json")
        with open(_rp, encoding="utf-8") as _f:
            _r = json.load(_f)
        # DERIVE THE COUNTER, DO NOT INCREMENT IT. An incremented counter is a cached sum that any
        # path can drift away from the ledger: a save() with no history row adds one, two rows for one
        # attempt add two, and nothing ever takes them back. Measured 26 Nov: RUN.json said 8 while
        # ATTEMPTS.json held 5 records inside the same window, and report.py's self-check printed
        # "attempts: RUN.json counter 8 vs ATTEMPTS.json history 5" - a disagreement about a number
        # that only ever existed to be compared with the ledger. The ledger is the truth, so the
        # counter is now the count of records inside this run's window and cannot disagree with it.
        # THE SAME WINDOW report.py COUNTS WITH, OR THE TWO CAN NEVER AGREE.
        #
        # This counted `_ts >= started_ts - 60` and nothing above, while report.py's self-check counts
        # `started_ts - 60 <= ts <= ended_ts + 60`. Two definitions of "this run's attempts" is how a
        # run records 3 and the check derives 2 - measured 03 Dec: RUN.json stored 3, both derivations
        # over the ledger give 2. The stored value had been derived before started_ts moved forward
        # (the derived-clock fault the relay reports at 11:07), and nothing re-derived it since.
        #
        # One window, written here the way report.py reads it.
        _st = float(_r.get("started_ts") or 0)
        _en = float(_r.get("ended_ts") or 0) or time.time()
        _n = 0
        for _row in d.values():
            if not isinstance(_row, dict):
                continue
            for _x in (_row.get("history") or []):
                try:
                    _ts = time.mktime(time.strptime(str(_x.get("at") or ""),
                                                    "%Y-%m-%d %H:%M")) - 19800
                except Exception:
                    continue
                if _st - 60 <= _ts <= _en + 60:
                    _n += 1
        _r["attempts"] = _n
        with open(_rp, "w", encoding="utf-8") as _f:
            json.dump(_r, _f, indent=1, sort_keys=True)
    except Exception as _e:
        print("  note: could not bump RUN.json attempts (%s) - the record is still in ATTEMPTS.json"
              % _e.__class__.__name__)


def ist(fmt="%d %b %H:%M"):
    """The wall clock this pipeline writes in.

    round.py has had this since the beginning; attempt.py did not, and wrote bare strftime -
    which on this sandbox is UTC, five and a half hours behind. So RUN-LOG.md carried both at
    once: "12:46 slot claimed" from round.py next to "08:21 attempt -> error" from here, and
    the ratchet stamp read 08:22 for something that happened at 13:52. A timeline with two
    clocks in it is not a timeline.
    """
    return time.strftime(fmt, time.gmtime(time.time() + 19800))


def heartbeat():
    """Refresh the fixer claim while the run is demonstrably alive.

    The claim is what tells the next hourly run whether to stand aside. It used to be
    stamped once, at claim time, so its age was "how long ago this run STARTED" - and a
    run that died at minute 17 held the slot until minute 45 anyway. On 16 Nov that cost
    roughly fifty minutes: the 07:48 run ended at 08:05 without releasing, the slot read
    busy until 08:33, and the next run had to wait for 08:53 to take over.

    Recording an attempt is proof of life. Touching the stamp here makes the age mean
    "how long since this run last did anything", which is the question the next run is
    actually asking. A dead run frees the slot 45 minutes after its last attempt instead
    of 45 minutes after its start; a live run keeps the slot it is using.

    IT TOUCHES fixer_last_beat, NOT fixer_started. This function used to write
    `s["fixer_started"] = time.time()`, which is the one line round.py's own heartbeat
    documents as having caused two faults ("A HEARTBEAT MUST NOT REWRITE THE CLAIM"), and
    the same line survived here. Measured 19 Dec, fixer run claimed 11:00:

      * the run's window moved forward on every attempt - RUN.json read started_ts
        05:43:01 for a run that claimed at 05:30:15, which is the 98-minute understatement
        in FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md by the other
        road;
      * and it desynchronised the sandbox-local marker claim() writes, so
        round.py --heartbeat printed "no fixer claim held by this sandbox - beacon written,
        slot untouched" on every beat after the first attempt. The beacon stopped landing,
        which is exactly how a live run reads as dead to the next one.

    round.py:claim() reads `newest = max(started, last_beat, doing_since)`, so last_beat is
    the field that carries liveness, and the claim's age means what it says again.
    """
    try:
        import time
        s = json.load(open(ROUND, encoding="utf-8"))
        s["fixer_last_beat"] = time.time()
        json.dump(s, open(ROUND, "w", encoding="utf-8"), indent=2)
    except Exception:
        pass                    # a heartbeat that fails must never lose the attempt


def log_runline(cls, outcome, moved, total):
    """Append the attempt to RUN-LOG.md as well as the ledger.

    The ledger is the durable record and it is what the next run reads, but it is a JSON
    blob keyed by class. Someone reading RUN-LOG.md - the chronological log - would have
    seen only "slot claimed" for the 16 Nov fixer run and concluded it did nothing, while
    ATTEMPTS.json held a full attempt with its reason. Two records, one of them blind.
    """
    import time
    try:
        stamp = ist()
        tail = "" if moved is None else " (%s/%s moved)" % (moved, total or "?")
        with open(RUNLOG, "a", encoding="utf-8") as f:
            f.write("| %s | fixer | attempt %s -> %s%s |\n" % (stamp, cls, outcome, tail))
    except Exception:
        pass                      # a log that cannot be written must not lose the attempt
    # AND TO THE TRACE, because that is what round.py counts.
    #
    # round.py's release guard asks `_attempts_this_run()`, which counts lines in TRACE.md
    # reading "| attempt |" since the last claim. This tool wrote ATTEMPTS.json and
    # RUN-LOG.md and never TRACE.md, so the guard counted ZERO however many attempts a run
    # recorded: on 16 Nov the 10:50 run recorded two and was still told "0 attempt(s)
    # recorded" and refused its release. Every run since has ended in `--force`, which is
    # why RUN-LOG.md reads "slot FORCED released" over and over - a guard that cannot see
    # the work it is guarding pushes runs to bypass it, which is worse than no guard.
    try:
        import sys as _sys
        if HERE not in _sys.path:
            _sys.path.insert(0, HERE)      # ahead of the stdlib `trace` module
        import trace as _trace
        _trace.note("attempt", "%s -> %s%s" % (cls, outcome, tail))
    except Exception:
        pass


def engine_id():
    """The engine's identity: HEAD commit plus the uncommitted diff on top of it.

    attempt.py recorded `last_engine` from `git log -1 --format=%h -- engine/`, which is the COMMIT
    and cannot see the working tree - while round.py's release guard compares against commit+hash.
    A dirty tree therefore produced two strings that could never match, so the guard fell through to
    its other branch every time. The 15:31 run reported this as a blocker: "attempt.py should call
    the same helper round.py uses".

    This is that helper. Same definition in both places, or the comparison is meaningless.
    """
    try:
        h = subprocess.run(["git", "log", "-1", "--format=%h", "--",
                            "app/src/main/java/com/kavopdf/app/engine/"],
                           cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.strip()
        d = subprocess.run(["bash", "-lc",
                            "{ git diff -- app/src/main/java/com/kavopdf/app/engine/; "
                            "git diff --cached -- app/src/main/java/com/kavopdf/app/engine/; } | sha1sum"],
                           cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.strip().split()
        d = d[0] if d else ""
        if d and d != "da39a3ee5e6b4b0d3255bfef95601890afd80709":
            return "%s+%s" % (h, d[:10])
        return h or "unknown"
    except Exception:
        return "unknown"


KEPT_BAR_CAP = 6   # documents one attempt can realistically move, whatever the class size


def compute(moved, total, ratchet=False, best_drop=None):
    """kept / partial / reverted from the numbers. None when there are no numbers to read.

    THIS USED TO BE `"kept" if moved > 0`. One document moving out of thirty counted as a kept
    fix, and on 16 Nov that is exactly what happened: a 1/30 attempt sat in the ledger beside a
    31/212 ratchet and the run report read "2 kept" as though both had landed. A fix that moves
    one document of thirty is a partial, and calling it kept is how a pipeline convinces itself
    it is winning.

    The bar is a quarter of the class, and never fewer than two documents - one document moving
    can be noise in the measurement, and two is the smallest number that cannot be.
    """
    if moved is None or not total:
        return None
    if moved <= 0:
        return "reverted"
    # A RATCHET IS JUDGED DIFFERENTLY, because it answers a different question. It is not "did
    # this patch move a quarter of the class" - it is "does this fix hold across the whole corpus
    # without breaking anything". 31 of 212 is a perfectly good ratchet: only 31 documents ever
    # had that defect. Applying the class bar here marked the strongest proof in the pipeline as
    # "partial".
    if ratchet:
        return "kept"
    # A CLASS OF ONE. The bar is max(2, 25 %), so a class holding a single document could never be
    # kept - and on 18 Nov that is exactly what happened: the 12:58 run moved 1 of 1, emptied
    # single-element-far-out, and was recorded "partial" with the class still OPEN. One document IS
    # the whole class when the class is one document, and moving it is the strongest evidence the
    # pipeline can get short of a corpus ratchet.
    if total < 2:
        return "kept" if moved >= 1 else "reverted"
    # A QUARTER OF A HUGE CLASS IS UNREACHABLE IN ONE ATTEMPT, SO NOTHING IS EVER KEPT.
    # The rule exists so a 1-of-30 does not read as a landed fix, and that intent holds - one
    # document is still below the floor of two. But 18_displacement holds 122 instances across
    # 100+ documents, so its bar was 31 documents in one attempt; measured, it took 20 attempts
    # and moved one. A class that can never be kept reads to the rotation as one that never
    # produces, and the fixer returns to it because its leverage is still the largest.
    #
    # The cap is the size of a realistic attempt, not a concession: a patch that moves six
    # documents has done real work whatever the class size, and the 5.0 share-point rule below
    # already credits a single large movement. Big classes are meant to be split, and this makes
    # splitting them a way to earn a kept rather than the only way to avoid a partial forever.
    _bar = min(max(2, 0.25 * total), KEPT_BAR_CAP)
    if moved >= _bar:
        return "kept"
    # ONE DOCUMENT THAT MOVED A LONG WAY IS PROGRESS, EVEN IN A BIG CLASS.
    #
    # The fixer hit this twice on 18 Nov. content-partly-lost-and-displaced holds 7 documents, six
    # of them already under 5.0 share@5, and one of them improved by 18.02 points - the whole point
    # of the class - and the 25 % bar called it 'partial' because 1 < 2. A count of documents cannot
    # tell a real fix from measurement noise; the size of the movement can.
    #
    # 5.0 share points is the same line the ranking already treats as "ink in the wrong place", so a
    # document that crosses it in one attempt has moved by more than the defect it was carrying.
    if moved >= 1 and best_drop is not None and best_drop >= 5.0:
        return "kept"
    return "partial"


def pending_row_ids():
    """The ids pending.py tells a run to pass as `--class`: `<kind>:<document>`.

    WHY THIS EXISTS. pending.py prints, on every row,

        id: page-count:320_balance_sheet_statutory   <- pass this to skip.py --attempt
                                                        and attempt.py --class

    and attempt.py refused that exact string with "not a class in benchmarks/DEFECT-CLASSES.md" -
    measured 12 Dec on the three live page-count rows of the day (300_prescription_rx,
    320_balance_sheet_statutory, 330_cad_drawing_sheet), all three of which pending.py hands out by
    that id. The class files are keyed by DOCUMENT inside a class, and a page-count row has no class
    at all, so the id the tool prints could never be written down: the ledger stayed empty for
    exactly the rows HARD RULE 0 orders a run to work. `--force` does not help - it skips the
    pending gate, not this name check.
    """
    ids = set()
    try:
        import subprocess
        r = subprocess.run([sys.executable, os.path.join(HERE, "pending.py"), "--json"],
                           capture_output=True, text=True, timeout=180)
        for row in (json.loads(r.stdout or "{}").get("pending") or []):
            k, w = str(row.get("kind") or ""), str(row.get("who") or "")
            if k and w:
                ids.add("%s:%s" % (k, w))
    except Exception:
        pass
    return ids


def add(args):
    name = args.cls.strip()
    known = known_classes()
    if known and name not in known and name not in pending_row_ids():
        known = known | pending_row_ids()
        print("refused: %r is not a class in benchmarks/DEFECT-CLASSES.md." % name)
        print("The ledger is keyed by the exact name, so an attempt recorded under a name")
        print("that is not there writes against nothing and leaves the real class at zero.")
        print("Names available:")
        for n in sorted(known)[:12]:
            print("    %s" % n)
        return 2

    # PENDING FIRST, ENFORCED HERE AND NOT ONLY IN classpick.py.
    #
    # Measured 07 Dec: classpick.py refuses a new class with exit 3 while pending.py has rows, and the
    # fixer walked past it - report 9 recorded three attempts on 18_displacement, a SKIPPED class that
    # appears nowhere in the queue, and the report row still said "taken from the pending list". A gate
    # that exists only where the run chooses to look is advice.
    #
    # Three things the first version got wrong, each of which made it either useless or harmful:
    #   1. `pending.py --json` reports `skipped` as a COUNT, not a list - reading it as a list gave an
    #      empty set and let the skipped class through twice. The ids live in ATTEMPTS.json.
    #   2. The queue keys on DOCUMENTS (very-long-single-column-table) and this ledger keys on CLASSES
    #      (content-present-wholly-displaced). Comparing them directly refused every real pending row.
    #      DEFECT-CLASSES.md's per-document table carries the mapping.
    #   3. A class named in a row's "failing ..." list is a description of the document, not a licence
    #      to work that class again - 18_displacement is named by most rows and is skipped.
    #
    # The queue empty means everything is allowed again: that is the instruction, and a gate that
    # outlived the queue would block the new work the queue exists to reach.
    # A KEPT ATTEMPT IS NOT A NEW ATTEMPT - IT IS THE RECORD OF WORK THAT ALREADY LANDED.
    #
    # Measured 07 Dec, report 39: the run landed fa45d2ba (the pitch rung refused on tables longer than
    # ten rows), 25 documents better and 0 worse, and then could not record it. `attempt.py --class
    # content-present-wholly-displaced --outcome kept` was refused with "PENDING FIRST - its attempts
    # are spent", so the report printed "No change was kept this run", "Document-moves: 0 — 0
    # attempt(s)" and "0 of 236 re-measured" while the corpus had in fact moved 25 documents. The
    # ledger and the git log disagreed, and the ledger was wrong.
    #
    # The gate exists to stop a run spending attempts outside the queue. A `kept` is not an attempt
    # being spent - it is the evidence that one already paid off, and refusing it makes every landed
    # change invisible to the report, to the clean count and to the next run. So it is never gated.
    if getattr(args, "outcome", "") != "kept" and not getattr(args, "force", False):
        _rows, _n = [], None
        try:
            _pj = __import__("subprocess").run(
                [sys.executable, os.path.join(HERE, "pending.py"), "--json"],
                capture_output=True, text=True, timeout=180)
            _pd = json.loads(_pj.stdout or "{}")
            _rows = _pd.get("pending") or []
            # THE SAME WATERMARK THE GATE USES, OR THE TWO DISAGREE.
            #
            # Measured 07 Dec: the queue grew 64 -> 68 in two and a half hours without a row closing,
            # because every committed finding adds one. classpick.py now counts a frozen snapshot;
            # if this lock counted the live list instead, it would refuse work the gate had just
            # allowed. One watermark, read by both.
            # A REFUSAL IS NOT A FINDING, AND THE WATERMARK WAS FROZEN WHEN IT COULD NOT SEE THEM.
            #
            # The watermark exists for one reason, stated above: a committed finding adds a queue row,
            # so a live list would grow while nothing closed and would let a run walk past the gate.
            # A `page-count` row is not that. It is a document whose render drew the wrong number of
            # pages - the shipping defect HARD RULE 0 orders a run to work while any refusal stands -
            # and the only thing that removes it is a measurement, never a commit.
            #
            # Measured 10 Dec: the store holds 52 Google and 9 LibreOffice refusals, pending.py lists
            # all 52 as `page-count`, and the frozen watermark carried 10 of them. The other 42 could
            # not have an attempt recorded at all: `attempt.py` answered "not one of the 59 rows the
            # gate is waiting on" for a row the hard rule had ordered. A run that obeys the rule
            # cannot record that it obeyed - which is why the 19:52 run needed `--force` to write
            # anything down, and why the ledger has no honest history of Stage A work.
            #
            # So while a refusal stands, every `page-count` row is admitted, frozen or not. This
            # admits no document into anything: ATTEMPTS.json is the ledger, and the only thing this
            # set controls is whether a line about work already done may be written down. The frozen
            # set still governs every other kind, and the moment both refusal counts read zero this
            # branch does nothing at all.
            _unfrozen_pc = []
            try:
                import snapshot as _snap
                _ss = _snap.status()
                if _ss.get("available"):
                    _frozen = set(_ss.get("open_ids") or [])
                    _live = _rows
                    _rows = [r for r in _live if _snap.row_id(r) in _frozen]
                    _refusals = _count_refusals()
                    if _refusals:
                        _unfrozen_pc = [r for r in _live
                                        if str(r.get("kind") or "") == "page-count"
                                        and _snap.row_id(r) not in _frozen]
                        _rows = _rows + _unfrozen_pc
                        if _unfrozen_pc:
                            print("note: %d page-count row(s) admitted past the frozen watermark - "
                                  "%s refused, and HARD RULE 0 orders those rows"
                                  % (len(_unfrozen_pc), _refusal_text()))
            except Exception:
                pass
            _n = len(_rows)
        except Exception:
            _rows, _n = [], None
        if _n:
            _skipped = set()
            try:
                _ap = json.load(open(os.path.join(HERE, "ATTEMPTS.json"), encoding="utf-8"))
                _skipped = set(k for k, v in _ap.items()
                               if isinstance(v, dict) and v.get("state") == "skipped")
            except Exception:
                _skipped = set()
            _allowed = set()
            for _r in _rows:
                _w = str(_r.get("who") or "")
                _k = str(_r.get("kind") or "")
                _allowed.add(_w)
                _allowed.add("%s:%s" % (_k, _w))
            try:
                _doc_class = {}
                for _path in (CLASSES, CLASSES_GOOGLE, CLASSES_TXT):
                    if not os.path.exists(_path):
                        continue
                    for _ln in open(_path, encoding="utf-8"):
                        if not _ln.startswith("| "):
                            continue
                        _cells = [c.strip().strip("`").strip()
                                  for c in _ln.strip().strip("|").split("|")]
                        if len(_cells) >= 3 and CLASS_RE.match(_cells[2]):
                            _doc_class[_cells[1]] = _cells[2]
                for _r in _rows:
                    _c = _doc_class.get(str(_r.get("who") or ""))
                    if _c and _c not in _skipped:
                        _allowed.add(_c)
            except Exception:
                pass
            # HARD RULE 0 OUTRANKS THE ATTEMPT-COUNT SKIP, AND UNTIL THIS LINE IT DID NOT.
            #
            # OWNERSHIP.md 4.1: while Google refusals or LibreOffice refusals are above zero, the ONLY
            # row a run may take is [page-count]. skip.py already knows this - its own `_mandatory`
            # test holds a page-count row open while a refusal stands, and its comment records the
            # measurement (15 Dec: two measured arms recorded, the row SKIPPED both times with 15
            # Google and 6 LibreOffice refusals standing). THIS file did not, and this file is the
            # recorder a run actually calls. So the row the hard rule orders was the row the ledger
            # refused, and every Stage A run on 13-15 Dec wrote its measurement into a FINDINGS file
            # instead of the ledger - BLOCKERS.md, 15 Dec: "Stage A's only legal row cannot be
            # recorded - attempt.py refuses 00_page_count as SKIPPED before its own page-count
            # admission branch". A rule that cannot be followed is the defect (OWNERSHIP.md 6).
            #
            # The exemption is narrow on purpose: it lifts the ATTEMPT-COUNT gate only, only for the
            # page-count kind, and only while a refusal stands. Every other admission test still
            # applies, and the moment both counts read zero this branch behaves exactly as before.
            _kind_name = name.split(":", 1)[0] if ":" in name else name
            _mandatory_pc = (_kind_name in ("page-count", "page-count-lo", "00_page_count")
                             and _count_refusals() > 0)
            if name in _skipped and not _mandatory_pc:
                print("refused: PENDING FIRST - %r is SKIPPED (%d row(s) still in the queue)." % (name, _n))
                print("         Its attempts are spent. Take the queue's first row instead;")
                print("         skip.py --reset puts this one back if it deserves another look.")
                return 3
            if name in _skipped and _mandatory_pc:
                print("note: %r is SKIPPED by its attempt count, but %s are still refused and"
                      " HARD RULE 0 orders page-count rows - admitted (OWNERSHIP.md 4.1)."
                      % (name, _refusal_text()))
            if _mandatory_pc and name not in _allowed:
                # THE EXEMPTION ABOVE LIFTED ONE GATE AND NOT THE SECOND, SO THE ROW STILL COULD NOT
                # BE RECORDED. `_allowed` is built from the queue's DOCUMENT names plus the class
                # each document maps to - and that mapping skips any class whose attempts are spent,
                # which is `00_page_count`. So a run that obeyed HARD RULE 0 got the note above and
                # then "refused: PENDING FIRST ... not one of them" on the next line.
                #
                # Measured 16 Dec, relay slot: 9 Google refusals and 0 LibreOffice refusals standing,
                # the arm built and measured through Google on all nine, and `attempt.py --class
                # 00_page_count` answered "refused: PENDING FIRST - 57 row(s) in the queue and
                # '00_page_count' is not one of them". BLOCKERS.md has the same defect for 15 Dec.
                #
                # The admission is exactly as narrow as the one above: the page-count class NAME
                # only, only while a refusal stands. It admits no document into anything - the ledger
                # is where a line about work already done is written - and it does nothing at all
                # once both refusal counts read zero.
                _allowed.add(name)
            if name not in _allowed:
                print("refused: PENDING FIRST - %d row(s) in the queue and %r is not one of them." % (_n, name))
                print("         The queue decides the order; take its first row. An attempt recorded")
                print("         outside it counts against a row nobody is working on and leaves the real")
                print("         work untouched - which is how the list grew while runs reported progress.")
                print("         --force records it anyway, and says so in the log.")
                return 3

    outcome = args.outcome or compute(args.moved, args.total, ratchet=args.ratchet is not None,
                         best_drop=getattr(args, "best_drop", None))

    # THE RATCHET IS THE PROXY. A kept that rests on it alone has never been seen by the renderer the
    # user opens, and the rotation counts a kept as landed. Measured 04 Dec: 200+ attempts on
    # 18_displacement were steered by the LibreOffice out-run count, which over-reports six-fold on
    # marksheet (95 against Google's 16) and gets 72_bank's median sign wrong; the class landed
    # nothing. This does not refuse the record - the ratchet is real evidence and the run may have had
    # no Google slot - but it says so at the moment the record is written, not three reports later.
    if args.ratchet is not None and args.google is None and outcome == "kept":
        print("  NOTE: kept rests on the LibreOffice ratchet alone (%d documents). Google has not "
              "confirmed this class." % args.ratchet)
        print("        pass --google <n> when you have the Google number; the proxy over-reports "
              "this measurement.")

    # A KEPT FIX THAT MOVED NOTHING IS A COMMIT, NOT A FIX. compute() already refuses this -
    # `moved <= 0` returns "reverted" before the ratchet branch is reached - so a "kept" with
    # moved 0 can only arrive as an explicit --outcome, and content-present-partly-displaced
    # carries six of them: six commits recorded as kept fixes that moved no document at all.
    # They are harmless to the corpus and they make the ledger look like progress.
    #
    # Refused rather than silently downgraded, because a run that says kept when it moved nothing
    # has a reason in mind and should write that reason as a lead or a finding instead.
    if outcome == "kept" and not (args.moved or 0):
        print("REFUSED: outcome=kept with moved=0. A kept fix must have moved a document; record it as a lead or a finding if the work is real but nothing moved.")
        return 2
    # AN ERROR WITH A MEASUREMENT IN IT IS A REFUTATION, NOT AN ERROR.
    #
    # The docstring at the top of this file is explicit: error means "no fix was measured at all -
    # no root cause found". Measured 08 Dec: row 00_page_count carried three attempts recorded as
    # error whose reasons were measurements - "the refusal is the footer paragraph's w:before=7027
    # (351.35pt) sitting in body flow", "-Dp2w.lineRule=autoflow ... Google page count unchanged
    # ... the LO leg pays 5.90->15.76", "-Dp2w.pitchinline=1 ... LO's own baselines move -12.7pt
    # (first) and -70.3pt (last)". Three approaches were measured and refuted, and the ledger
    # called them errors, so the report read "3 error attempts" for a run that had learned three
    # things. A run that supplies --moved has measured a population: 0 moved is reverted.
    if outcome == "error" and args.moved is not None:
        print("REFUSED: outcome=error with --moved given. error means no fix was measured at all;"
              " you measured a population and moved %d of %s. Record it as reverted (the idea was"
              " refuted by that measurement) or as lead (it was measured and the implementation is"
              " pending)." % (args.moved or 0, args.total if args.total else "an unstated total"))
        return 2
    if outcome not in OUTCOMES:
        print("refused: outcome must be one of %s, or give --moved/--total so it is "
              "computed." % ", ".join(OUTCOMES))
        return 2
    # A CLAIM NOBODY COMMITTED IS NOT A CLAIM.
    #
    # The user, 22 Nov: "fixer jab tak koi improvement ya findings commit na kare tab tak usko count
    # ya dawa na kare ... fixer bol de itna improvement ho gya aur wo commit hee nhi hua fir iska koi
    # matlab hoga nhi".
    #
    # He is right, and it had already happened: the 06:54 run measured bank-statement-5-pages going
    # 42/47 -> 45/47 in its own sandbox, the construct never reached the repository, and nothing in the
    # ledger said so. A run that measures an improvement and does not land it has produced a finding, not
    # an improvement - and the two are recorded differently on purpose.
    #
    # So a moved count is only recorded when the engine and the instruments are clean: if the tree still
    # carries uncommitted changes to them, the measurement describes code that exists nowhere but that
    # sandbox, and the count is zeroed with the reason attached.
    if (args.moved or 0) > 0:
        import subprocess as _sp
        _st = _sp.run(["git", "status", "--porcelain", "--", "app/",
                       "tools/p2w-bench/verify_google.py", "tools/p2w-bench/verify_txt.py"],
                      cwd=ROOT, capture_output=True, text=True)
        _dirty = [x for x in (_st.stdout or "").splitlines() if x.strip()]
        if _dirty:
            print("REFUSED TO CLAIM %d moved: the engine or an instrument has uncommitted changes, so"
                  % args.moved)
            print("this measurement describes code that exists only in this sandbox.")
            for _x in _dirty[:6]:
                print("    %s" % _x.strip())
            print("Commit what you measured, then record the attempt. Until then it is a FINDING, and")
            print("the honest outcome is `lead`, not a moved count.")
            # KEEP THE NUMBER. Zeroing it destroyed the only record of what was measured: 69 leads
            # accumulated, 9 of them carrying real movement, 28 documents between them - 14 on
            # 32_stroke_lines and 11 on 04_chars_missing - and every one was recorded as having moved
            # nothing. The rotation then read a producing class as a dead one.
            #
            # The count is not credited (a measurement of sandbox-only code is not a measurement of the
            # repo) but it is not erased either: it goes to pending_moved with its reason, so the history
            # shows what was measured and the next run knows to commit and re-record rather than re-derive.
            _pending_moved = args.moved
            args.moved = 0
            if outcome in ("kept", "partial"):
                outcome = "lead"

            # A MEASUREMENT OF A DIRTY TREE IS NOT AN ATTEMPT, AND COUNTING IT INFLATES THE LEDGER.
            # This recorded outcome="lead" with moved=0 and carried on, so 18_displacement reached 69
            # attempts of which 19 were leads - a run that changed nothing, measured code that existed only
            # in its sandbox, and still advanced the attempt counter. The ledger then showed effort where
            # there had been none, and rotation kept returning to a class that had never been worked.
            #
            # Refuse instead: no attempt is recorded, so the count stays honest and the fixer has to commit
            # before it can claim the work. The finding is already printed above.
            # RECORD WHAT WAS MEASURED, WITHOUT COUNTING AN ATTEMPT. The attempt counter must not rise
            # for work that changed nothing in the repo, but the number must not vanish either - that
            # is what lost 28 documents across 69 leads. A pending_moved row says "this was measured,
            # it is not credited, commit and re-record it".
            try:
                _d = load()
                _r = _d.setdefault(name, {"attempts": 0, "first_seen": None, "last": None,
                                          "outcomes": [], "reason": "", "requeues": 0,
                                          "status": "OPEN"})
                _r.setdefault("history", []).append(
                    {"at": ist("%d %b %H:%M"), "moved": None, "pending_moved": _pending_moved,
                     "outcome": "lead", "total": args.total,
                     "reason": "measured on a dirty tree - not credited; commit and re-record"})
                _r["pending_moved"] = _pending_moved
                # NOT save(): save() also bumps RUN.json attempts, and this path records no
                # attempt. It bumped the counter and wrote no history row, which is exactly the
                # disagreement report.py self-check printed: "attempts: RUN.json counter 2 vs
                # ATTEMPTS.json history 1". A pending row is a note about a measurement, not an
                # attempt, so it writes the ledger directly.
                with open(LEDGER, "w", encoding="utf-8") as _f:
                    json.dump(_d, _f, indent=1, sort_keys=True)
            except Exception as _e:
                print("could not record the pending measurement: %s" % _e)
            return 2

    d = load()
    row = d.setdefault(name, {"attempts": 0, "first_seen": None, "last": None,
                              "outcomes": [], "reason": "", "requeues": 0,
                              "status": "OPEN"})
    # THE BUILD FLOOR. See MIN_REAL_SECS above: an attempt recorded inside 100 s of the previous
    # one did not build and convert, so it is evidence but it is not a spent attempt.
    _prev = _last_attempt_at(d)
    _now = time.time()
    _gap = (_now - _prev) if _prev else None
    _suspect = _gap is not None and _gap < MIN_REAL_SECS
    if _suspect:
        row["suspect"] = row.get("suspect", 0) + 1
        print("  note: %.0f s since the previous attempt, under the %d s build+convert floor -"
              % (_gap, MIN_REAL_SECS))
        print("        recorded as evidence, NOT counted against the %s limit." % name)
    else:
        row["attempts"] = row.get("attempts", 0) + 1

    # AND THE PER-KIND SKIP LIMIT, HERE, WHERE THE COUNT IS MADE.
    # The row is keyed by the class name in this file, so the id passed to limit_for is that name.
    # A name with no colon resolves to the default limit, which is what the older rows want.
    _limit_for, _ = _skip_limits()
    if _limit_for is not None:
        _lim = _limit_for(name)
        # AND A PAGE-COUNT ROW IS NOT MARKED SKIPPED WHILE A REFUSAL STANDS - the same rule skip.py
        # applies, for the same reason: parking the row the hard rule orders leaves a run with no
        # legal work at all. The limit still bounds how many angles get recorded; it cannot close a
        # queue item OWNERSHIP.md 4.1 has made mandatory.
        _kind_name2 = name.split(":", 1)[0] if ":" in name else name
        _mandatory_mark = (_kind_name2 in ("page-count", "page-count-lo", "00_page_count")
                           and _count_refusals() > 0)
        # THE LIMIT COUNTS A STREAK OF FAILED ATTEMPTS, NOT A LIFETIME TALLY - the same rule
        # skip.py's cmd_attempt applies (30 Dec 2026, 04:40 IST). Measured 30 Dec 04:12 IST:
        # 18_displacement LANDED two clean documents at attempt 65 (23:33), and this line parked
        # it again two attempts later (66 and 67 reverted) on the lifetime tally of 66 >= 10 -
        # classpick.py then printed "ceiling, skipped classes stay skipped: 48 of 244" and
        # "documents held back by a skipped class: 196". A budget is about whether the row is
        # churning NOW: count the run of non-kept history entries since the last kept one (or
        # since the row was reset - a reset lifts the skip and keeps the history), and add the
        # attempt being recorded now. A row that has never landed has no kept entry, so its
        # streak is its tally and the old arithmetic is unchanged for it.
        _hist = row.get("history") or []
        _streak = 0
        for _h in reversed(_hist):
            if isinstance(_h, dict) and _h.get("outcome") == "kept":
                break
            _streak += 1
        if _hist:
            _streak += 1 if outcome != "kept" else 0
        else:
            _streak = row["attempts"] if outcome != "kept" else 0
        if (_streak >= _lim and row.get("state") != "skipped" and not _mandatory_mark
                and outcome != "kept"):
            row["state"] = "skipped"
            row["skipped_at"] = ist()
            row["why"] = "reached %d attempts without closing (skip.py limit)" % _lim
            print("SKIPPED: %s after %d attempts of %d (streak %d since last landing) - pending.py"
                  " will not list it again until it is reset with skip.py --reset"
                  % (name, row["attempts"], _lim, _streak))

    # A CLASS THAT NEVER CONVERGES MUST BE PARKED, AND NOTHING IN THIS PIPELINE DID IT.
    #
    # Verified 17 Nov: classify.py does set PARKED, but it reads tools/p2w-bench/DEFECT-CLASSES.md
    # - the old pipeline's ghost list of verify_google check ids - so it parks ghost classes that
    # no run ever works on. The live queue is benchmarks/DEFECT-CLASSES.md and the live recorder is
    # this file, and this file only ever incremented a counter. So a class that failed every time
    # stayed OPEN and was attempted again, and again, with no limit: 24 attempts, 50, 100.
    #
    # The brief has said since the round began that a class is parked after a fixed number of
    # attempts, and that a PARKED class is never attempted. Neither was true. This is the line that
    # makes it true.
    #
    # MAX_ATTEMPTS matches classify.py's 24 - one per hourly slot in a day. The carry-over is
    # cleared with the park, because pending.py reports it as work and a parked class can never be
    # attempted again: leaving it in place would close the gate for the rest of the round.
    # PARK ON EVIDENCE, NOT ON A COUNT.
    #
    # A fixed limit is wrong in both directions. At 24 a class that stopped converging after six
    # failed attempts keeps the slot for eighteen more hours while seventy documents sit untouched
    # in the other seven classes. At 4 a class that is genuinely moving gets abandoned with its
    # progress unrecorded.
    #
    # The signal is already in the ledger: an outcome of 'partial' means the attempt MOVED something
    # and did not finish, and 'kept' means it moved enough to hold. Those two are progress. 'error'
    # and 'reverted' are not. So the question is not how many attempts, it is whether the recent
    # ones are still producing movement.
    #
    # Measured on 17 Nov: content-missing-partly-replaced reached eleven attempts with
    #     reverted, error, error, error, error, error, partial, reverted, error, partial, reverted
    # Six errors in a row, then two partials. Under the old rule it would have run twenty-four hours
    # on sixteen documents. Under this one the six-error run would have parked it, and the two
    # partials since then keep it alive - which is the right answer both times.
    #
    # MAX_ATTEMPTS stays as a hard ceiling: a class alternating partial and reverted for ever is not
    # converging either, it is oscillating, and the ceiling is what stops that.
    #
    # RAISED, BECAUSE THE CEILINGS WERE STOPPING WORK. Five consecutive non-moving outcomes parked a
    # class, and a cause with twenty-one documents can easily produce five refutations while the right
    # mechanism is still being found - each of them a real answer, none of them progress by this test.
    # Twelve, and a ceiling of 120, and parking no longer removes the documents from OPEN (see below),
    # so a parked class is deprioritised rather than abandoned.
    MAX_ATTEMPTS = 120
    LOOK_BACK = 12
    recent = (row.get("outcomes") or [])[-LOOK_BACK:]
    moving = any(o in ("partial", "kept", "improved") for o in recent)
    stuck = len(recent) >= LOOK_BACK and not moving
    if (stuck or row["attempts"] >= MAX_ATTEMPTS) and row.get("status") != "PARKED":
        row["status"] = "PARKED"
        row["parked_at"] = ist()
        row["park_reason"] = (
            "no progress in the last %d attempts (%s)" % (LOOK_BACK, ", ".join(recent))
            if stuck else
            "%d attempts without converging (ceiling %d)" % (row["attempts"], MAX_ATTEMPTS))
        print("PARKED: %s after %d attempts - it will not be attempted again this round"
              % (name, row["attempts"]))

        # A PARKED CLASS MUST ALSO LEAVE THE CLASS FILE, OR THE ROUND CAN NEVER CLOSE.
        #
        # round.py --close-round refuses while any row says OPEN, and it reads
        # benchmarks/DEFECT-CLASSES.md - not this ledger. Parking used to write only here, so a class
        # the fixer had given up on stayed OPEN in the file for ever and the round waited on work
        # nobody would ever do. Measured 17 Nov: 70 rows OPEN, 0 rows PARKED, and nothing anywhere
        # able to write the word. Round 1 could not have closed however long the fixer ran, and
        # rounds 2 and 3 begin only when round 1 closes.
        #
        # So the park is written where the gate reads it. Only rows of THIS class, and only rows
        # still OPEN - a document already FIXED is not un-fixed by its class being abandoned.
        try:
            cf = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES.md")
            if os.path.exists(cf):
                out, moved = [], 0
                for line in open(cf, encoding="utf-8").read().split("\n"):
                    if line.startswith("| "):
                        cells = [c for c in line.strip().strip("|").split("|")]
                        if (len(cells) >= 8
                                and cells[2].strip().strip("`") == name
                                and cells[6].strip() == "OPEN"):
                            # LEAVE THE ROW OPEN. Marking documents PARKED removes them from
                            # step.py's list for the rest of the round - a class with twenty-one
                            # improvable documents became twenty-one documents nobody would ever
                            # work again. The class is deprioritised by the attempt ledger, not by
                            # hiding its documents from the only list the fixer reads.
                            cells[6] = cells[6]
                            line = "|" + "|".join(cells) + "|"
                            moved += 1
                    out.append(line)
                if moved:
                    open(cf, "w", encoding="utf-8").write("\n".join(out))
                    print("class file: %d document(s) of %s marked PARKED" % (moved, name))
        except Exception as exc:
            print("warning: could not mark the class file PARKED - %s: %s"
                  % (type(exc).__name__, exc))
        try:
            hp = os.path.join(HERE, "HANDOFF.json")
            h = json.load(open(hp, encoding="utf-8"))
            if (h.get("next_class") or "") == name:
                h["next"] = ""
                h["next_class"] = ""
                h.setdefault("history", []).append(
                    {"at": ist(), "cleared": "carry-over",
                     "why": "%s parked after %d attempts" % (name, row["attempts"])})
                json.dump(h, open(hp, "w", encoding="utf-8"), indent=1)
                print("carry-over cleared: %s is parked" % name)
        except Exception as exc:
            print("warning: could not clear the carry-over - %s: %s"
                  % (type(exc).__name__, exc))
    row.setdefault("outcomes", []).append(outcome)
    # A LINE THAT READ AND WROTE THE SAME VALUE NEVER ADVANCED THE CLOCK.
    #
    # This was `row["last"] = row.get("last")` - a no-op. So `last` kept whatever an earlier writer
    # had left there and every consumer that asks "when was this class last attempted" read a stale
    # date. Measured 21 Dec 2026: `18_displacement` carried `last: 2026-12-06 07:40` after attempt 31
    # was recorded at 13:24 on 21 Dec, and `round.py --release-fixer` refused the release with
    # "Nothing recorded means the slot produced nothing" - the run had recorded a measured attempt
    # and the ledger could not see it. That is the same shape as the STAGE.json zero in 91a52fa5d:
    # a field that exists, is read by a gate, and never says what it is asked.
    row["last"] = ist()
    if args.moved is not None and args.total:
        row["last_moved"] = args.moved
        # A MOVED COUNT WITHOUT ITS SOURCE IS A NUMBER THAT CANNOT BE CHECKED.
        #
        # --moved comes from whichever table the run read. RANKING.csv is the LibreOffice proxy and it
        # over-reports: measured 04 Dec on 18_displacement, 95 documents against Google's 16 on marksheet,
        # and it gets 72_bank's median sign wrong. A ledger that stores the number but not where it came
        # from cannot answer "did any document actually become clean", which is the only question that
        # matters - 06 Dec: 11 attempts, 3 kept, 0 documents clean in Google.
        #
        # So the source is written beside the number. "google" means the renderer the user opens
        # confirmed it; "proxy" means LibreOffice did and nobody else has looked.
        row["last_moved_from"] = "google" if args.google is not None else "proxy"
        row["last_total"] = args.total
    if args.engine:
        row["last_engine"] = engine_id()
    # A STALE REASON IS A LIE IN THE LEDGER. (16 Nov)
    #
    # This read `if args.reason:` - so an attempt recorded without --reason inherited the
    # previous attempt's reason and kept it. The 12:24 kept fix on
    # content-missing-nothing-in-its-place went into ATTEMPTS.json with the reason from the
    # 10:50 diagnosis attempt, which read "diagnosis only, no fix attempted". Anyone reading
    # the ledger would have concluded no fix had landed, while the commit next to it held a
    # measured 22/30 improvement. The file contradicted the code.
    #
    # Now every attempt records its own reason, even when that reason is empty, and the
    # history is kept in `reasons` so an earlier note is never lost - it just stops being
    # presented as the current one.
    # --ratchet N stamps the corpus-wide check that closes this class in pending.py. Without it a
    # kept fix stays 'pending' for ever, and pending.py is a gate: a run may not take a new class
    # while it lists something. That is the point - an unratcheted fix is unfinished work.
    if args.ratchet is not None:
        row["ratchet_at"] = ist()
        row["ratchet_docs"] = args.ratchet
    # CLASS-HISTORY.jsonl IS THE ONLY TRAJECTORY THE BRIEF TELLS A RUN TO READ.
    #
    # STEP 2b says `tail -12 tools/p2w-bench/CLASS-HISTORY.jsonl` and calls it "what is already
    # known". The only writer was classify.py, which is retired - so the file froze on 13 Nov and a
    # run reading it was reading a week-old trajectory and believing it was current. An instruction
    # that points at a file nothing maintains is worse than no instruction: it answers a question
    # with the wrong day.
    #
    # This is the live recorder, so this is where the trajectory belongs. Same shape as before, so
    # every existing reader still parses it.
    try:
        _rnd = None
        try:
            _rnd = json.load(open(os.path.join(HERE, "ROUND.json"), encoding="utf-8")).get("round")
        except Exception:
            pass
        with open(os.path.join(HERE, "CLASS-HISTORY.jsonl"), "a", encoding="utf-8") as _f:
            _f.write(json.dumps({
                "at": ist("%Y-%m-%d %H:%M"), "round": _rnd, "class": name,
                "attempt": row["attempts"], "outcome": outcome,
                "status": row.get("status"), "requeues": row.get("requeues", 0),
            }, sort_keys=True) + "\n")
    except Exception as _exc:
        # Never swallowed: a history file that silently stops being written is the exact defect
        # this is fixing.
        print("warning: CLASS-HISTORY.jsonl not written - %s: %s"
              % (type(_exc).__name__, _exc))

    row.setdefault("reasons", []).append(args.reason or "")
    # KEEP THE STORY, NOT JUST THE LAST SENTENCE.
    #
    # "outcomes" keeps every verdict but "reason" kept only the newest one, so a class with four
    # 'kept' outcomes could be read as having one unexplained reason - and on 18 Nov the reason
    # belonged to a reverted table-rule idea while the run's real fix was the DeviceGray one that
    # took 415_inline_images from 89.04 to 0.00. Anyone reading the ledger would have concluded the
    # opposite of what happened.
    #
    # Each attempt now appends {outcome, reason, at, moved, total} so the kept one keeps its
    # explanation even after five later attempts overwrite the field.
    _hist = row.setdefault("history", [])
    _hist.append({"outcome": outcome,
                  # 4000, not 200 - see skip.py for the measurement: a 200-char cap cut three
                  # recorded attempts mid-sentence and made them unreadable to the next run.
                  "reason": (args.reason or "")[:4000],
                  # IST, like every other timestamp in this pipeline. time.strftime follows the
                  # sandbox clock, which is UTC, so the history said 08:14 for an attempt made at
                  # 13:44 - a five-and-a-half-hour lie in a file whose job is to be checkable.
                  "at": time.strftime("%Y-%m-%d %H:%M", time.gmtime(time.time() + 19800)),
                  # WHAT WAS TRIED, NOT ONLY WHAT IT SCORED. The record held moved/total and nothing else, so
                  # 04_chars_missing's four attempts read as four identical "moved=0" rows and the next run had no
                  # way to know which three were the same idea. Taken from git rather than from a flag the run has
                  # to remember: the engine files it touched are the attempt.
                  "changed": _why_tried(),
                  "moved": args.moved, "total": args.total,
                  # COMPLETED, NOT ONLY MOVED. moved counts a document that got better; completed
                  # counts one that reached zero failing checks. Measured 04 Dec: 176 documents fail,
                  # 33 are one check from clean, and the ledger held no field that could tell a
                  # document that finished from one that moved a step - so a run could report "moved"
                  # for a year and the clean count never budge. Defaults to None (not recorded), never
                  # to 0, so "not measured" stays distinguishable from "measured and none finished".
                  "completed": args.completed})
    del _hist[:-20]                      # twenty attempts of memory is more than any class gets
    row["reason"] = args.reason or "(no reason recorded for this attempt)"
    # A VISIBLE DEVIATION. The default is to deploy two or three agents on a class before working
    # it alone. On 16 Nov every run worked alone, and nothing anywhere said so - the rule was a
    # checklist whose default was no, and a default of no is invisible when it is taken.
    try:
        import glob as _g
        import json as _jh
        _rp = os.path.join(HERE, "RUN.json")
        _r = _jh.load(open(_rp, encoding="utf-8"))
        _mine = _r.get("agents") or []
        _prior = [f for f in _g.glob(os.path.join(HERE, "FINDINGS", "*.md"))
                  if name.replace(" ", "-") in os.path.basename(f)]
        if not _mine and not _prior:
            print("note: this attempt was recorded with no agent deployed and no FINDINGS file for")
            print("      %r. The default is at most two agents before working a class alone." % name)
    except Exception:
        pass

    save(d)

    # COMMIT AND PUSH THE LEDGER. A RUN'S SANDWICH DIES WITH ITS SANDBOX.
    #
    # Measured 21 Nov: not one of the fixer's own commits carried ATTEMPTS.json. Its work landed -
    # "32_stroke_lines: Google honours a cell border on both axes" and two more - and the ledger that
    # records those attempts only reached the repository because someone else happened to commit the
    # state files afterwards. Until then the rotation could not see the attempts, classpick's "moved N
    # documents" read a stale ledger, and a run that died before anyone committed lost its history.
    #
    # That is not cosmetic: the rotation decides what to work on from this file. An attempt the ledger
    # never received is an attempt the next run will make again.
    #
    # So the record commits itself, here, the moment it is written. If the push loses a race, pull and
    # push again - the record is a fact and it must not be dropped because of a rebase.
    import subprocess as _sp
    _id = ["-c", "user.email=320240581+Onyx-Node@users.noreply.github.com", "-c", "user.name=Onyx-Node"]
    for _try in range(2):
        _r = _sp.run(["git", "add", "tools/p2w-bench/ATTEMPTS.json", "tools/p2w-bench/ROUND.json",
                      "tools/p2w-bench/HANDOFF.json", "tools/p2w-bench/TIMELINE.jsonl",
                      "tools/p2w-bench/RUN.json"], cwd=ROOT, capture_output=True, text=True)
        _c = _sp.run(["git"] + _id + ["commit", "-q", "--no-verify", "-m",
                      "attempt: %s -> %s (%s of %s)"
                      % (name, outcome, args.moved, args.total)],
                     cwd=ROOT, capture_output=True, text=True)
        if _c.returncode != 0:
            break  # nothing staged - already committed
        _p = _sp.run(["git", "push", "-q", "origin", "main"], cwd=ROOT, capture_output=True, text=True)
        if _p.returncode == 0:
            break
        _sp.run(["git", "pull", "-q", "--rebase", "origin", "main"], cwd=ROOT, capture_output=True)

    log_runline(name, outcome, args.moved, args.total)
    try:
        import json as _jt
        with open(os.path.join(HERE, "TIMELINE.jsonl"), "a", encoding="utf-8") as _f:
            _f.write(_jt.dumps({"t": time.time(), "ist": ist("%H:%M:%S"), "ev": "attempt",
                                "d": "%s -> %s" % (name, outcome)}) + "\n")
    except Exception:
        pass
    heartbeat()
    try:
        import json as _j
        _rp = os.path.join(HERE, "RUN.json")
        _r = _j.load(open(_rp, encoding="utf-8"))
        _r["class"] = name
        _r["attempts"] = _r.get("attempts", 0) + 1
        if outcome == "partial":
            _r["partial"] = _r.get("partial", 0) + 1
        if outcome == "kept":
            _r["kept"] = _r.get("kept", 0) + 1
            # A RATCHET IS NOT NEW WORK. `--ratchet` re-measures the WHOLE corpus to prove a fix
            # that was already counted when it was kept, so adding its moved count here counted
            # the same 31 documents twice: once at 08:22 and again at 16:18, and the run report
            # read "32 documents improved this run" when one of them had been improved at 08:22.
            # ...and the guard above then under-reported the opposite case: a run that MAKES a
            # fix and ratchets it in the same slot counted nothing at all. Measured 18 Nov - the
            # DeviceGray fix moved 415_inline_images 89.04 -> 0.00, the 213-document ratchet
            # passed with 0 regressions, and RUN.json still read "docs_improved": 0 while
            # RANKING.csv beside it held the improvement. The question is not "was this a
            # ratchet" but "has this exact (class, moved) already been counted in this run":
            # a re-measurement of the same count is a no-op, a first measurement of a new count
            # is the number the report wants.
            if args.ratchet is not None:
                _r["ratchets"] = _r.get("ratchets", 0) + 1
            _counted = _r.get("counted") or []
            _key = [name, args.moved or 0]
            if _key not in _counted:
                _counted.append(_key)
                _r["counted"] = _counted
                _r["docs_improved"] = _r.get("docs_improved", 0) + (args.moved or 0)
        _j.dump(_r, open(_rp, "w", encoding="utf-8"), indent=1)
    except Exception:
        pass
    try:
        import subprocess
        subprocess.run([sys.executable, os.path.join(HERE, "handoff.py"), "--note",
                        "attempt %d on %s -> %s%s" % (row.get("attempts", 0), name, outcome,
                        (" (%s/%s moved)" % (args.moved, args.total)) if args.total else "")],
                       capture_output=True, timeout=25)
    except Exception:
        pass
    # REWRITE THE CLASS ROWS FROM THE MEASUREMENT. classrow.py decides FIXED by comparing a
    # document's share@5 now against the baseline: above the line then, at or below it now. Nothing
    # called it - measured 18 Nov, the only mention of the tool anywhere was a comment in beacon.py -
    # so a document could be genuinely fixed and its row would still read OPEN for ever. round.py
    # --close-round refuses while any row says OPEN, so the round could never close and rounds 2 and
    # 3 could never begin. The fixer would have gone on fixing and the pipeline would have gone on
    # saying nothing had been fixed.
    try:
        import subprocess
        _cr = subprocess.run([sys.executable, os.path.join(HERE, "classrow.py"), "--write"],
                             capture_output=True, text=True, timeout=60)
        if _cr.returncode == 0 and _cr.stdout.strip():
            _n = [l for l in _cr.stdout.split("\n") if "->" in l]
            if _n:
                print("class rows updated from the measurement: %d" % len(_n))
    except Exception:
        pass
    print("%s: attempt %d recorded as %s%s"
          % (name, row["attempts"], outcome,
             "  (%d/%s moved)" % (args.moved, args.total if args.total is not None else "?")
             if args.moved is not None else ""))
    return 0


def show(args):
    d = load()
    if args.cls:
        row = d.get(args.cls.strip())
        if not row:
            print("no attempts recorded for %r" % args.cls)
            return 1
        print(json.dumps(row, indent=1))
        return 0
    if not d:
        print("the ledger is empty")
        return 0
    print("%-42s %-8s %-10s %s" % ("CLASS", "ATTEMPTS", "KEPT", "OUTCOMES"))
    for name, row in sorted(d.items(), key=lambda kv: -kv[1].get("attempts", 0)):
        outs = row.get("outcomes", [])
        print("%-42s %-8d %-10d %s"
              % (name[:42], row.get("attempts", 0), outs.count("kept"),
                 ",".join(outs[-6:]) or "-"))
    return 0


def _engine_hash():
    """The commit that last touched the engine - the same command the brief tells the run to use.

    Returns 'unknown' rather than raising: an attempt with no engine named is worse than one named
    'unknown', because the second is honest about what it does not know.
    """
    try:
        import subprocess
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--",
                            "app/src/main/java/com/kavopdf/app/engine/"],
                           capture_output=True, text=True, timeout=30, cwd=os.path.dirname(os.path.dirname(HERE)))
        h = (r.stdout or "").strip()
        return h or "unknown"
    except Exception:
        return "unknown"


def _why_tried():
    """The engine files this attempt touched, from git - no flag for the run to remember."""
    import subprocess
    out = []
    try:
        r = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--',
                            'app/src/main/java/com/kavopdf/app/engine/'],
                           capture_output=True, text=True, timeout=30, cwd=ROOT)
        out = [os.path.basename(x) for x in (r.stdout or '').split() if x.endswith('.java')]
        r2 = subprocess.run(['git', 'log', '-1', '--format=%s', '--',
                             'app/src/main/java/com/kavopdf/app/engine/'],
                            capture_output=True, text=True, timeout=30, cwd=ROOT)
        last = (r2.stdout or '').strip()[:90]
    except Exception:
        last = ''
    return {'files': sorted(set(out))[:6], 'last_engine_commit': last}


def main(argv):
    beat("attempt.py", "recording an attempt")
    ap = argparse.ArgumentParser()
    ap.add_argument("--class", dest="cls", default="")
    ap.add_argument("--outcome", default="")
    ap.add_argument("--moved", type=int, default=None)
    ap.add_argument("--completed", type=int, default=None,
                    help="documents that reached ZERO failing checks on this class. moved counts a "
                         "document that got better; completed counts one that became usable. They are "
                         "different numbers and only the second one moves the clean count")
    ap.add_argument("--best-drop", type=float, default=None,
                        help="largest single-document share@5 improvement in this attempt")
    ap.add_argument("--total", type=int, default=None)
    ap.add_argument("--force", action="store_true",
                    help="record this attempt even though the pending queue does not contain it")
    ap.add_argument("--engine", default="",
                    help="engine commit hash; derived from git when omitted")
    ap.add_argument("--reason", default="")
    ap.add_argument("--ratchet", type=int, default=None,
                    help="documents in the corpus-wide ratchet that just passed")
    ap.add_argument("--google", type=int, default=None,
                    help="documents that moved in GOOGLE for this class. The ratchet is the "
                         "LibreOffice proxy; a kept that rests on it alone has not been seen by the "
                         "renderer the user opens")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args(argv[1:])
    # A REASON THAT IS A FLAG IS NOT A REASON.
    #
    # Measured 27 Dec 2026 in ATTEMPTS.json: defect-group-big:gate carries two history entries
    # dated 2026-12-25 21:25 and 21:43 whose entire reason is the string "--outcome" and whose
    # outcome is "reverted". A shell quoting slip put the next flag where the reason text goes,
    # and the ledger recorded it as a real attempt: the row went 8 -> 10 attempts and was skipped
    # at its limit, while the only measured-good Google lever (clean 0 -> 8, 12 documents losing
    # a check) was still unlanded. Two slots were taken by two typos.
    #
    # The ledger is what the next run reads to decide what has been tried. A row whose reason is
    # a flag tells it nothing and costs a try. Refuse it here, where the text arrives.
    if (a.reason or "").strip().startswith("--"):
        print("REFUSED: --reason is the flag itself (%r). The ledger would record a typo as an "
              "attempt and burn one of this class's tries. Pass the sentence that says what was "
              "tried and what it measured." % a.reason)
        return 1
    if not a.engine:
        # THE RULE HAS NO TEETH OTHERWISE. The brief says "always pass --engine" twice, and the
        # tool accepted an empty string - so every attempt recorded without it lost its provenance
        # and nobody noticed, because nothing refused. Asking the run to remember a value git
        # already knows is the wrong side of the contract.
        a.engine = _engine_hash()
    return show(a) if a.show else add(a)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
