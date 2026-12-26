#!/usr/bin/env python3
"""health.py - is the pipeline moving, or has it stopped and nobody noticed.

WHY THIS EXISTS. The system is meant to run for months without a person looking at it. Five crons each
report what they did, and a run that says "measured 20 documents" sounds like progress whether or not
the number has moved for a fortnight. Nothing in the pipeline could answer the only question that
matters over that timescale: **is the thing that was supposed to happen this hour actually happening.**

So this reads the evidence - committed results, file timestamps, the attempt ledger - and says, for each
stage, whether it is done, moving, or stopped. It never trusts a report.

    python3 tools/p2w-bench/health.py             # the whole picture
    python3 tools/p2w-bench/health.py --json      # for a cron to parse
    python3 tools/p2w-bench/health.py --stalled   # exit 1 if anything is stopped, for a watchdog

WHAT "STOPPED" MEANS. Not "slow". A stage is stopped when its own output has not changed in longer than
that stage needs to produce one unit of it. The thresholds below are per-stage and derived from how long
that stage actually takes, not from a round number:

    measure-google   one run measures up to 20 documents, hourly     -> 4 hours without a new result
    matrix           the LibreOffice half, same cadence              -> 4 hours
    classify         regenerated after new results                   -> 6 hours
    fix              the fixer runs hourly and must record an attempt -> 3 hours with none
    txt              measured by the baseline; the txt table is the evidence -> 12 hours

A threshold that is too tight turns the watchdog into noise, and a watchdog that cries wolf is ignored
exactly when it matters. These are deliberately loose.
"""
import argparse, calendar, csv, glob, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")
LORES = os.path.join(ROOT, "benchmarks", "gverify-lo")
TXT = os.path.join(HERE, "txt", "RANKING-TXT.csv")
RANK = os.path.join(ROOT, "benchmarks", "RANKING.csv")
CLASSES = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES.md")
# THE TABLE THE FIXER ACTUALLY RANKS IS THE GOOGLE ONE, AND THIS WATCHED THE OTHER.
#
# classpick.py ranks benchmarks/DEFECT-CLASSES-GOOGLE.md, which classify_google.py regenerates on the
# classifier cron. health.py measured only benchmarks/DEFECT-CLASSES.md - the LibreOffice-derived table
# that attempt.py writes but no run picks a class from. Measured 21 Nov 21:35 UTC: the classifier
# regenerated the GOOGLE table at 19:51 (1.7 h old, current against the 18:19 results), while this
# row read `stopped` at 13.3 h because the .md had not been touched since 08:14. A watchdog that
# reports a stall on a file nobody ranks is the false alarm that makes a watchdog ignorable, so the
# row is current when EITHER table is current, and the age shown is the younger of the two.
CLASSES_GOOGLE = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES-GOOGLE.md")
# THE .TXT ROW HAD THE SAME FALSE ALARM THE `classify` ROW WAS REPAIRED FOR, AND IT RAN RED FOR 16 HOURS.
#
# RANKING-TXT.csv is a function of three things and nothing else: the engine sources, verify_txt.py and
# restamp_txt.py. When none of those has moved since the table was committed, re-scoring the corpus
# reproduces the table byte for byte - there is no work for any run to do, and an age past twelve hours
# is the age of an unchanged engine, not of a stalled stage. Measured 22 Nov 15:09 IST: the table was
# committed 21 Nov 17:08 UTC; verify_txt.py in that same commit; restamp_txt.py 20 Nov 06:33; the engine
# 21 Nov 11:30. The table was newer than every input, ENGINE-STAMP.json's txt fingerprint
# (ae5b3129bfa31f15) matched regress.py's fingerprint of the live engine, and STATE-TXT.json recorded
# 462353f - the engine as it stands. The row still read `stopped` at 16.5 h, and would have read it
# every three hours until an engine patch landed. A watchdog that reports a stall on a table nothing
# can change is the false alarm that makes a watchdog ignorable.
#
# This adds a STATE, not a threshold: the age is still printed and still compared with the same twelve
# hours. The moment the engine or either script is committed, the table is older than its inputs again
# and the row goes back to moving/stopped by itself. See BLOCKERS.md 2026-11-22 15:09.
VERIFY_TXT = os.path.join(HERE, "verify_txt.py")
RESTAMP_TXT = os.path.join(HERE, "restamp_txt.py")
ENGINE_DIR = os.path.join(ROOT, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")
ATTEMPTS = os.path.join(HERE, "ATTEMPTS.json")
BLOCKERS = os.path.join(HERE, "BLOCKERS.md")

HOUR = 3600.0
# Every timestamp this pipeline writes is IST; this pod runs UTC. See _attempts_recent().
IST_OFFSET = 5 * 3600 + 30 * 60
# IN HOURS, because that is what every age in this file is. `_age()` returns hours and the state
# lines compare `_age(...) < THRESHOLD[...]`; these were written in SECONDS (4 * HOUR = 14400), so
# the comparison was `0.5 < 14400` and `stopped` could never be printed for measure-google, matrix,
# classify or txt. A check that cannot fail is decoration - the exact bug this watchdog exists to
# catch in other people's instruments.
#
# Measured 21 Nov 12:47 on the live tree: `txt` read **moving** at an age of 13.2 h against a 12 h
# intent. After this line it reads `stopped`. The thresholds themselves are unchanged in meaning -
# 4, 4, 6, 3 and 12 hours - only their unit was wrong. A watchdog must not move its own thresholds;
# it may repair a unit, and this is the repair. (BLOCKERS.md row 5, 20 Nov, asked for exactly this.)
THRESHOLD = {
    "measure-google": 4.0,
    "matrix": 4.0,
    "classify": 6.0,
    "fix": 3.0,
    "txt": 12.0,
}


def _commit_time(path):
    """When the last commit touched a path, in epoch seconds - or None if git cannot say.

    THIS IS THE PIPELINE'S OWN CLOCK AND mtime IS NOT. Every cron starts from a FRESH CLONE
    (COORDINATION.md), so `os.path.getmtime` on any file in the tree is the time the clone was
    made, not the time the file changed. Measured on 20 Nov: `health.py` reported `0.0 h` for
    all five stages while the newest gverify result was hours old - every age was the age of the
    clone. A watchdog reading those numbers can never turn red, which is the one thing it exists
    to do. `git log -1 --format=%ct` survives a clone because the commit carries its own date.
    """
    try:
        out = subprocess.run(
            ["git", "-C", ROOT, "log", "-1", "--format=%ct", "--", path],
            capture_output=True, text=True, timeout=20)
        v = (out.stdout or "").strip()
        return float(v) if v else None
    except Exception:
        return None


def _age(path):
    """Hours since a path last changed. A missing path is infinitely old, not zero.

    The commit date is used when git knows one; mtime is the fallback for a file that has never
    been committed. Taking the NEWER of the two would put the clone's own timestamp back in
    front and restore the bug, so the commit wins whenever it exists.
    """
    if not os.path.exists(path):
        return 1e9
    c = _commit_time(os.path.relpath(path, ROOT))
    if c is not None:
        return max(0.0, (time.time() - c) / HOUR)
    try:
        return (time.time() - os.path.getmtime(path)) / HOUR
    except OSError:
        return 1e9


def _newest(d):
    if not os.path.isdir(d):
        return 1e9
    files = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".json")]
    if not files:
        return 1e9
    return min(_age(p) for p in files)


def _newest_epoch(d):
    """The commit time of the most recent file in a directory, in epoch seconds - or None.

    `_newest` answers "how old is the freshest thing here"; this answers "when was the freshest
    thing here written", which is the only way to ask whether a TABLE is newer than the RESULTS it
    summarises. A table that is newer than its inputs is not late - it is current, and a stage
    reading `stopped` for it is a false alarm. See compute()'s `superseded` state.
    """
    if not os.path.isdir(d):
        return None
    best = None
    for f in os.listdir(d):
        if not f.endswith(".json"):
            continue
        c = _commit_time(os.path.relpath(os.path.join(d, f), ROOT))
        if c is not None and (best is None or c > best):
            best = c
    return best


def _is_current(table, results_dir):
    """True when the table was committed at or after the newest result it summarises."""
    t = _commit_time(os.path.relpath(table, ROOT))
    r = _newest_epoch(results_dir)
    if t is None or r is None:
        return False
    return t >= r


def _classify_rows_current():
    """True when a fresh regeneration of the Google class table writes the rows already committed.

    WHY THIS EXISTS. classify's `current` test compared the table's commit date with the newest
    result it summarises, and a regeneration that finds nothing to change leaves the commit date
    alone - so a table the classifier has just confirmed is current could never read current, and
    classify read `stopped` while the classifier cron was running every two hours and reporting
    `up to date`. Measured 26 Dec 06:0x IST: classify stopped at 8.3 h (table committed 25 Dec
    16:14 UTC), the newest result a fixer gcheck at 20:40 UTC, the classifier's last stand-down
    commit at 23:16 UTC, and classify_google.py --check printing `up to date - 36 rows`.

    The proof is the generator's own: render the table from the store as it stands now and compare
    the `| ` rows with the file. Identical rows mean the table is what a regeneration would write,
    whatever its commit date says. A changed store changes the rows and this test fails - that is
    the direction that must keep working.
    """
    try:
        import importlib.util
        p = os.path.join(HERE, "classify_google.py")
        spec = importlib.util.spec_from_file_location("_classify_google_for_health", p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        body = m.render()
        if not body:
            return False
        old = open(m.OUT, encoding="utf-8").read()
        rows = lambda t: [x for x in t.split("\n") if x.startswith("| `")]
        a = rows(old)
        return bool(a) and a == rows(body)
    except Exception:
        return False


def _count(d):
    if not os.path.isdir(d):
        return 0
    return len([f for f in os.listdir(d) if f.endswith(".json")])


def _corpus_total():
    """Every document that exists - NOT every row of RANKING.csv.

    The ranking has 212 rows because 416_many_tiny_pages is exempt from the round-one baseline and so
    is absent from it, while still being a document. Counting rows printed "corpus: 212 documents" and
    then "measure-google done 213 of 212" - a stage that measured more documents than the corpus was
    said to contain. The watchdog reported that impossible line, and lastmessage.py passed it because
    213 and 212 both appear in the tool output.

    The corpus is what gverify saw: scored + page-count-refused. The ranking row count is the fallback
    for when gverify has not run. Same rule as report.py's corpus().
    """
    try:
        import glob as _g
        scored = refused = 0
        for f in _g.glob(os.path.join(HERE, "..", "..", "benchmarks", "gverify", "*.json")):
            try:
                j = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            if j.get("status") == "page_count_refused":
                refused += 1
            else:
                scored += 1
        if scored + refused:
            return scored + refused
    except Exception:
        pass
    try:
        with open(RANK, encoding="utf-8") as f:
            return len([r for r in csv.DictReader(f) if r.get("document")])
    except Exception:
        return 0


STATE_TXT = os.path.join(HERE, "txt", "STATE-TXT.json")


def _txt_stamp(inputs):
    """True when the committed .txt stamp names the engine THIS tree contains.

    WHY THIS EXISTS. `current` compared RANKING-TXT.csv's commit date with its inputs' dates, and a
    re-score that reproduces the table byte for byte does not touch that date - so an unchanged
    table could never read current, and `round.py --release-baseline` refused every honest
    release. Measured 11 Dec: p2w.py rebuilt the corpus from the corpus-v1 zips (244/244 converted,
    243/243 measured), restamp_txt.py re-scored all 244 .txt rows against txt fingerprint
    d4a98ed8996f9fa1 - which is `regress.engine_fingerprint("txt")` on this tree - and --apply
    wrote 244 rows with 0 newly clean, 0 newly failing and 244 unchanged. git recorded no change to
    the CSV, and the row still read moving / current=False. The stamp is the evidence the CSV cannot
    carry: it names the engine the scores were taken on, and --apply rewrites it every time.

    It is accepted only when BOTH hold: the stamp names the engine this tree contains, and the stamp
    was committed at or after its inputs last moved. A stamp from an older engine, or one committed
    before the engine moved, changes nothing.
    """
    try:
        st = json.load(open(STATE_TXT, encoding="utf-8"))
    except Exception:
        return False
    if not isinstance(st, dict) or not st.get("engine"):
        return False
    try:
        import regress
        live = regress.engine_fingerprint("txt")
    except Exception:
        return False
    if st.get("engine") != live:
        return False
    return (_commit_time(STATE_TXT) or 0.0) >= inputs


def _txt_state():
    """The .txt half. The user asked for both formats to be perfect, so it gets its own row."""
    try:
        rows = list(csv.DictReader(open(TXT, encoding="utf-8")))
    except Exception:
        return {"measured": 0, "clean": 0, "failing": 0, "age_h": 1e9}
    # A DOCUMENT THAT WAS NEVER CHECKED IS NOT A CLEAN ONE.
    #
    # This counted every row with failed == 0, and RANKING-TXT.csv marks the eight image-only scans
    # `applicable = 0` - they have no text layer, so no .txt check applies to them. Their `failed`
    # column is 0 because nothing ran, and this read that as a pass. Measured 03 Dec: 244 rows, 236
    # applicable, 220 clean among them, 8 not applicable - and health.py printed "228 clean", which
    # is 220 + 8. The same lie in the direction that makes the work look done.
    #
    # Now: clean is counted over the applicable rows only, and the not-applicable count is carried
    # separately so a reader can see the denominator is 236 and not 244.
    _app = [r for r in rows if (r.get("applicable") or "").strip() not in ("0", "false", "False", "")]
    clean = len([r for r in _app if int(r.get("failed") or 0) == 0])
    _na = len(rows) - len(_app)
    # The age of the newest thing that can change a .txt score. The table is current when it is
    # younger than all of them; `_age` is hours since the path last changed, so the newest input is
    # the SMALLEST of the three.
    # COMPARED AS COMMIT EPOCHS, NOT AS HOURS. The table and verify_txt.py were written by the SAME
    # commit (bd1c2e52), so their ages are identical to the second and a strict `age <` comparison
    # reads the tie as "stale" - which is the bug this repair exists to remove. A table committed at
    # or after its newest input is current.
    inputs = max(_commit_time(p) or 0.0 for p in (ENGINE_DIR, VERIFY_TXT, RESTAMP_TXT))
    table = _commit_time(TXT) or 0.0
    _stamp = _txt_stamp(inputs)
    _measured_at = max(table, (_commit_time(STATE_TXT) or 0.0) if _stamp else 0.0)
    return {"measured": len(_app), "clean": clean, "failing": len(_app) - clean,
            "not_applicable": _na, "rows": len(rows),
            "inputs_age_h": round(max(0.0, (time.time() - inputs) / HOUR), 1),
            # A RE-SCORE THAT REPRODUCES THE TABLE LEAVES THE CSV'S COMMIT DATE ALONE, so the
            # commit-epoch test alone can never read current on an unchanged table - see
            # _txt_stamp(). Either proof is enough: the CSV committed after its inputs, or a stamp
            # naming the live engine committed after them.
            "current": (bool(table) and table >= inputs) or _stamp,
            # THE AGE IS THE AGE OF THE LAST MEASUREMENT, NOT OF THE LAST BYTE THAT CHANGED.
            #
            # Measured 14 Dec: restamp_txt.py --apply re-scored all 244 rows on engine
            # d4a98ed8996f9fa1 at 04:35 UTC and wrote STATE-TXT.json at 05:03 UTC; no verdict
            # changed, so RANKING-TXT.csv kept its 13 Dec commit and this row read 40.7 h and
            # `stopped` while the corpus had been fully re-scored thirteen hours earlier. Three
            # watchdog passes then re-diagnosed that phantom as a feeder fault, a picker fault and
            # a queue fault, because the age column said nothing had been measured for two days.
            #
            # _txt_stamp() already proves a re-score happened on the engine in this tree and
            # refuses a stamp from an older engine or one committed before the engine moved, so
            # its commit time is the last measurement's time whenever it holds. The CSV still
            # governs when it does not: an engine that has moved since the re-score makes the
            # stamp worthless and the table as old as its own commit again.
            "age_h": round(max(0.0, (time.time() - _measured_at) / HOUR), 1) if _measured_at else 1e9}


def _attempts_recent(hours=3.0):
    """Attempts the fixer recorded inside the window. The ledger is the only honest source."""
    try:
        d = json.load(open(ATTEMPTS, encoding="utf-8"))
    except Exception:
        return 0
    n = 0
    cutoff = time.time() - hours * HOUR
    for cls, rec in (d or {}).items():
        if not isinstance(rec, dict):
            continue
        for h in rec.get("history") or []:
            at = h.get("at") or ""
            try:
                # THE LEDGER WRITES IST AND THIS POD RUNS UTC. attempt.py stamps `at` with
                # `time.gmtime(time.time() + 19800)` - IST wall time, deliberately, so every
                # timestamp in the pipeline agrees. `time.mktime` then read that wall time as
                # LOCAL, and local here is UTC, so every attempt was placed 5.5 hours in the
                # FUTURE and counted as "in the last 3 hours" for ever. Measured on 20 Nov: the
                # watchdog read `6 attempt(s) in 3 h` when the ledger held fewer. calendar.timegm
                # reads the struct as UTC (so the pod's own TZ cannot move it) and the offset
                # takes it back to the real epoch.
                t = calendar.timegm(time.strptime(at, "%Y-%m-%d %H:%M")) - IST_OFFSET
            except Exception:
                continue
            if t >= cutoff:
                n += 1
    return n


def compute():
    total = _corpus_total()
    # A FILE ON DISK IS NOT A MEASUREMENT. This counted every .json in benchmarks/gverify/, so the
    # stage read `done 213 of 213` while only 82 results carried the engine on HEAD - the watchdog was
    # told the measurement stage was finished, so a stale table could never be reported as late.
    # `gverify._done()` is the engine-aware count `--plan` has used since 21 Nov; two answers to one
    # question is how the 22 Nov "0 verified" report happened. Falls back to the file count if the
    # import fails, so health.py still runs if gverify.py moves.
    try:
        import gverify as _g
        g = len(_g._done())
    except Exception:
        g = _count(GVERIFY)
    lo = _count(LORES)
    txt = _txt_state()
    out = {"corpus": total, "stages": {}}

    # A COLD POD CANNOT READ THE GOOGLE STORE, AND THIS ROW CALLED THAT "stopped". `g` is
    # gverify._done(), which counts a row only when it carries the engine in the tree or its
    # word/document.xml hash matches the .docx this build emits - and a pod with no out/ has no .docx,
    # so byte-current rows read as unmeasured. Measured 16 Dec 17:06 IST on a fresh pod: this row said
    # `stopped 8 of 244` over a store that held 244 verdicts, 235 of them scored, 13 clean, while
    # gverify's own report printed `8 verified` and `NOT BUILT HERE: 236 of 244` over the same files.
    # A watchdog that acts on that number pauses or deletes a cron that is working. So when the store
    # holds verdicts this pod cannot compare, the row says it cannot be read here - a fact about the
    # pod - instead of inventing a stop.
    _unbuilt = 0
    _store = 0
    try:
        import gverify as _gu
        _fp = _gu._engine_now()
        for _f in os.listdir(GVERIFY):
            if not _f.endswith(".json"):
                continue
            _store += 1
            try:
                _d = json.load(open(os.path.join(GVERIFY, _f), encoding="utf-8"))
            except Exception:
                continue
            if not isinstance(_d, dict) or _gu._same_engine(_d.get("engine"), _fp):
                continue
            if _d.get("docxml") and _gu._docxml_sha(_f[:-5]) is None:
                _unbuilt += 1
    except Exception:
        _unbuilt = 0
    _mg = {"done": g, "of": total, "age_h": round(_newest(GVERIFY), 1)}
    if total and g >= total:
        _mg["state"] = "done"
    elif _unbuilt:
        _mg["state"] = "unreadable"
        _mg["unbuilt"] = _unbuilt
        _mg["why"] = ("%d of %d verdict(s) carry a word/document.xml hash whose .docx is not on this "
                      "pod, so they cannot be compared to the engine in the tree. That is a corpus "
                      "that is not built here, not a stage that stopped - build it with "
                      "corpus-convert.py --ensure and this row answers over all %d"
                      % (_unbuilt, _store, total))
    else:
        _mg["state"] = ("moving" if _newest(GVERIFY) < THRESHOLD["measure-google"] else "stopped")
    out["stages"]["measure-google"] = _mg

    # `of` WAS `g`, THE GOOGLE COUNT. Once the Google count became engine-aware (82 of 213) the matrix
    # line printed "done 213 of 82" - a fraction greater than one, which is the same class of nonsense
    # as the "213 of 212" this file already warns about at the top. The matrix is a LibreOffice render
    # of every document in the corpus; the corpus is what it can have, so the corpus is what it is
    # measured against.
    # A FILE ON DISK IS NOT A MEASUREMENT - THE SAME RULE, FOR THE OTHER HALF. The count above is
    # files, and on 27 Nov it read `213 of 214` while only 37 of those results carried the engine in
    # the tree: the LibreOffice half is refreshed by `gverify.py --lo-stale`, and nothing in this file
    # could see that 176 results were an engine old. `done` stays coverage (it is what the corpus can
    # have); the engine-stamped count is reported beside it, because that is the pair the fixer's
    # capability table depends on and the only number that says whether the pair is one engine.
    _lo_on = None
    try:
        import gverify as _gl
        _now = _gl._engine_now()
        _on = 0
        for _f in os.listdir(LORES):
            if not _f.endswith(".json"):
                continue
            try:
                _d = json.load(open(os.path.join(LORES, _f), encoding="utf-8"))
            except Exception:
                continue
            if _gl._same_engine(_d.get("engine"), _now):
                _on += 1
        _lo_on = _on
    except Exception:
        _lo_on = None
    out["stages"]["matrix"] = {
        "done": lo, "of": total, "age_h": round(_newest(LORES), 1),
        "state": "done" if total and lo >= total else
                 ("moving" if _newest(LORES) < THRESHOLD["matrix"] else "stopped")}
    if _lo_on is not None:
        out["stages"]["matrix"]["on_engine"] = _lo_on
        if _lo_on < lo:
            out["stages"]["matrix"]["why"] = (
                # THE STORE HAS TO BE NAMED. This read "only 160 of 244 results carry the engine in
                # the tree" and the reader takes it for the Google store, which on 08 Dec held 88 on
                # that engine while this number is the LibreOffice store's 160. Two stores, two
                # numbers, one sentence that did not say which - so it now says which.
                "only %d of %d LIBREOFFICE results (benchmarks/gverify-lo) carry the engine in the "
                "tree - the Google store is counted separately and the rest here are re-measured by "
                "gverify.py --lo-stale" % (_lo_on, lo))

    # A TABLE NEWER THAN ITS RESULTS IS CURRENT, NOT LATE. The class table is regenerated AFTER new
    # results land; when it is newer than the newest result, no run is behind and an age past six
    # hours is the age of the inputs, not of the work. Reading `stopped` there is the false alarm
    # that makes a watchdog ignorable - BLOCKERS.md 20 Nov 18:10 asked for exactly this state.
    # Both tables are read: the GOOGLE one is the queue the fixer ranks (classpick.py), the .md is the
    # ledger attempt.py records into. Either being newer than the results means no classify run is
    # behind. See the CLASSES_GOOGLE note above for the 21 Nov false alarm this repairs.
    _class_age = min(_age(CLASSES), _age(CLASSES_GOOGLE))
    # THREE PROOFS, ANY ONE OF THEM. Committed after the newest result; or a fresh regeneration of
    # the Google table reproducing the committed rows exactly (see _classify_rows_current - an
    # unchanged table never gets a new commit date, the same shape as the .txt stamp fix).
    _class_current = (_is_current(CLASSES, GVERIFY) or _is_current(CLASSES_GOOGLE, GVERIFY)
                      or _classify_rows_current())
    out["stages"]["classify"] = {
        "age_h": round(_class_age, 1),
        "state": ("superseded" if _class_current else
                  ("moving" if _class_age < THRESHOLD["classify"] else "stopped"))
                 if g >= total and total else "waiting"}

    recent = _attempts_recent(3.0)
    # A RUN THAT IS STILL "RUNNING" AND HAS STOPPED BEACONING IS THE FAILURE THIS WATCHDOG EXISTS FOR.
    #
    # Attempts in the last three hours said "moving" for a run that had been hung for 39 minutes with
    # zero attempts - it had recorded two earlier, so the window was satisfied and the stall was
    # invisible. Measured 19 Nov: a fixer run started 18:52, released its slot, and sat with no beacon
    # while the cron platform still called it running and so did not schedule the next one.
    #
    # The beacon is the honest signal. status.py already computes it; this reads the same file.
    hung = None
    # THE COMPANION FLAG MUST EXIST ON EVERY PATH. `alive` was set only inside the branch that had a
    # beacon age, so a verdict of IDLE - or a status.py that answered without one - reached the state
    # expression with the name unbound and killed the whole run: measured 08 Dec, health.py died with
    # UnboundLocalError on line 419, which is the watchdog's only source of stage state.
    alive = False
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, "status.py"), "--json"],
                           capture_output=True, text=True, timeout=90)
        st = json.loads(r.stdout) if r.stdout.strip().startswith("{") else {}
        # A FREE SLOT CANNOT BE HUNG, AND status.py's VERDICT IS THE AUTHORITY ON WHETHER IT IS FREE.
        #
        # This read claim_age_min without reading the verdict beside it. round.py release() clears
        # fixer_started but deliberately leaves fixer_last_beat (the autopsy in that function reads it
        # to stamp the dead run's ended_ts), so claim_age_min keeps ageing after a release while
        # status.py correctly prints IDLE - "no fixer claim - the slot is free". Measured 3 Dec 15:06:
        # this watchdog force-released a claim, and two minutes later health.py printed "fix stopped -
        # a run is still marked running but has not beaconed for 32 min" against the same state
        # status.py was calling IDLE. Forced releases are routine on this pipeline, so the phantom
        # stall was reported after most of them.
        #
        # IDLE means fixer_started is 0, so no run holds the slot and no later run can be blocked by
        # it - which is the only thing this check exists to catch. SILENT and LIKELY DEAD both mean a
        # claim is held and are still read as hung. If status.py cannot be read at all, st is empty and
        # mins is None, so this stays as silent as it was before.
        #
        # AND THE SILENCE HAS TO BE LONGER THAN THE WINDOW THE PIPELINE ITSELF WAITS FOR. This was a
        # flat 20 minutes. Measured 3 Dec: a live fixer run went from 14:34:55 to 15:02:57 with no
        # beacon - 28 minutes inside one step it did not announce - then recorded its attempt at 15:03
        # and released at 15:05. At 20 minutes this row read `stopped` about a run that was working,
        # and this watchdog acted on it and force-released a live claim 13 minutes before round.py's
        # own window would have freed it. round.py refuses newcomers for CLAIM_STALE_MIN after a run
        # last spoke, so until that window expires the slot is not wedged and no later run is blocked:
        # it is the pipeline working. The limit is READ from round.py, not copied, exactly as the
        # message below already does it.
        _limit = 45
        try:
            # Loaded by path, not by `import round`: a module called `round` on sys.path is one
            # bad day from shadowing the builtin this file calls on almost every line.
            import importlib.util as _ilu
            _spec = _ilu.spec_from_file_location("_roundmod", os.path.join(HERE, "round.py"))
            _mod = _ilu.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
            _limit = int(_mod.CLAIM_STALE_MIN.get("fixer", 45))
        except Exception:
            pass
        if st.get("verdict") != "IDLE":
            mins = st.get("beacon_age_min") or st.get("claim_age_min")
            if isinstance(mins, (int, float)):
                if mins > _limit:
                    hung = round(mins)
                else:
                    # A RUN INSIDE THE WINDOW IS WORKING, AND THIS ROW MUST NOT CALL IT STOPPED.
                    # `state` was "stopped" whenever no attempt had been recorded in three hours, and a
                    # run doing a corpus pass records no attempt for a long stretch: it is converting and
                    # measuring, not attempting. Measured 08 Dec 07:10 IST - fixer_started 58.8 min old,
                    # fixer_last_beat 19.7 min old, TIMELINE carrying "corpus-slice: 114 of 114" - and this
                    # row printed "stopped 0 attempt(s) in 3 h". round.py documents the same trap: a run
                    # doing a twenty-five minute ratchet looked exactly like one that had died. A live
                    # beacon inside CLAIM_STALE_MIN is the evidence that it is working; attempts are not.
                    alive = True
    except Exception:
        pass
    out["stages"]["fix"] = {
        "attempts_3h": recent, "age_h": round(_age(ATTEMPTS), 1),
        "state": "stopped" if hung else ("moving" if (recent or alive) else "stopped")}
    if hung:
        # THE SLOT IS NOT "FREE" BECAUSE A RUN STOPPED SPEAKING - THAT IS A SECOND FACT, NOT THIS ONE.
        #
        # This line read "the slot is free, so the next scheduled run takes over". Measured 25 Nov
        # 00:43 IST: the fixer had claimed at 23:45 and its claim was 24 min old, inside round.py's
        # CLAIM_STALE_MIN["fixer"] of 45, so --claim-fixer refused every run for another 21 min. The
        # slot was held. That sentence has been quoted as evidence in BLOCKERS.md more than once
        # (22 Nov 18:11 read it as "the slot is free" while ROUND.json still carried fixer_started).
        # A watchdog line that asserts a state it never read is the instrument lying in the one place
        # a reader looks first, so it now prints the two facts it has: the beacon age, and the age at
        # which round.py releases the claim. No threshold moves - CLAIM_STALE_MIN is read, not copied.
        _limit = 45
        try:
            # Loaded by path, not by `import round`: a module called `round` on sys.path is one
            # bad day from shadowing the builtin this file calls on almost every line.
            import importlib.util as _ilu
            _spec = _ilu.spec_from_file_location("_roundmod", os.path.join(HERE, "round.py"))
            _mod = _ilu.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
            _limit = int(_mod.CLAIM_STALE_MIN.get("fixer", 45))
        except Exception:
            pass
        out["stages"]["fix"]["why"] = (
            "a run is still marked running but has not beaconed for %d min - round.py frees a fixer "
            "claim %d min after the run last did anything, so a run before then stands down and one "
            "after it takes over; if the platform keeps the old one running it never will" % (hung, _limit))

    # A TABLE NEWER THAN EVERYTHING THAT CAN CHANGE IT IS CURRENT, NOT LATE - the same rule the
    # `classify` row uses, applied to the inputs a .txt score actually has.
    _txt_current = bool(txt["measured"]) and txt.get("current", False)
    # ...BUT A FRESH SCORE IS NOT A FINISHED JOB. The .txt row read "superseded - 199 clean, 14
    # failing" for days while nothing touched the 14, because every reader of this state treats it as
    # "no work here". A current measurement of 14 failures is a current measurement OF 14 FAILURES.
    _txt_current = _txt_current and not txt["failing"]
    out["stages"]["txt"] = {
        "measured": txt["measured"], "clean": txt["clean"], "failing": txt["failing"],
        "age_h": txt["age_h"], "inputs_age_h": txt["inputs_age_h"],
        # THE FACT, NOT ONLY THE DISPLAY WORD. `state` below reads "moving" whenever ANY document
        # fails, because a current measurement of 11 failures is a current measurement OF 11
        # failures - that is deliberate and stays. But "the table was refreshed after everything
        # that can change it" is a different fact, and round.py --release-baseline needs THAT one:
        # it read `state != "superseded"` and so refused every honest release while any document
        # failed, which is the whole of a fix phase. Measured 10 Dec: the baseline refreshed and
        # committed the .txt table (age 0.0 h, newer than its inputs) and was still told it had not.
        "current": bool(txt.get("current", False)),
        "state": ("superseded" if _txt_current else
                  ("moving" if txt["age_h"] < THRESHOLD["txt"] else "stopped"))
                 if txt["measured"] else "never measured"}
    if _txt_current:
        out["stages"]["txt"]["why"] = ("the table was committed after the engine, verify_txt.py and "
                                        "restamp_txt.py last changed - re-scoring reproduces it")

    out["blockers"] = []
    try:
        for line in open(BLOCKERS, encoding="utf-8"):
            if line.startswith("| 19 Nov") or line.startswith("| 20 Nov"):
                out["blockers"].append(line.strip()[:160])
    except Exception:
        pass
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stalled", action="store_true")
    a = ap.parse_args(argv)

    # THE UNIT GUARD. The thresholds were in seconds and every age in this file is in hours, so
    # four of five stages could not read `stopped` and this tool printed green over a 13-hour-old
    # table. Repairing the numbers is not enough - a future edit can put the seconds back and the
    # failure is silent, which is exactly how this one survived a day of watchdog passes.
    # No stage in this pipeline is meant to be given more than two days of silence.
    _worst = max(THRESHOLD.items(), key=lambda kv: kv[1])
    if _worst[1] > 48:
        print("  REFUSED - THRESHOLD[%r] = %s, but every age in this file is in HOURS. "
              "A threshold over 48 cannot be hours; it is seconds, and it can never fire."
              % (_worst[0], _worst[1]), file=sys.stderr)
        return 3
    d = compute()

    if a.json:
        print(json.dumps(d, indent=1))
    else:
        print("  corpus: %d documents\n" % d["corpus"])
        print("  %-16s %-10s %-22s %s" % ("stage", "state", "progress", "age"))
        for name, s in d["stages"].items():
            prog = ""
            if "of" in s:
                prog = "%d of %d" % (s["done"], s["of"])
            elif name == "txt":
                prog = "%d clean, %d failing" % (s["clean"], s["failing"])
            elif name == "fix":
                prog = "%d attempt(s) in 3 h" % s["attempts_3h"]
            print("  %-16s %-10s %-22s %.1f h" % (name, s["state"], prog, s["age_h"]))
            if s.get("why"):
                print("      %s" % s["why"])
        # A TABLE THAT IS NOT REBUILT IS A TABLE THAT IS WRONG, and a wrong table is worse than no
        # table because it is believed. DOCS-RANKING-GOOGLE.md says which documents are one check
        # from clean - the cheapest work on the board - and it is only worth reading while it matches
        # the store. This runs its own --check every pass, so staleness shows up in the same place
        # every other stale artefact does instead of waiting for someone to remember it exists.
        try:
            import subprocess as _sp
            _dr = _sp.run([sys.executable, os.path.join(HERE, "docs-rank.py"), "--check"],
                          capture_output=True, text=True, timeout=120)
            if _dr.returncode != 0:
                print("\n  documents table: STALE - run docs-rank.py to rebuild it")
                print("      %s" % ((_dr.stdout or "").strip() or "no output"))
            else:
                print("\n  documents table: up to date")
        except Exception as _e:
            print("\n  documents table: could not check (%s)" % _e.__class__.__name__)

        if d["blockers"]:
            print("\n  blockers recorded:")
            for b in d["blockers"][-5:]:
                print("   ", b)

    stalled = [n for n, s in d["stages"].items() if s["state"] == "stopped"]
    if a.stalled:
        if stalled:
            print("\nSTOPPED: %s" % ", ".join(stalled))
            return 1
        print("\nnothing is stopped")
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
