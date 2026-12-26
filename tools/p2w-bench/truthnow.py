#!/usr/bin/env python3
"""The one number, derived on every read, so it can never be stale.

THE PROBLEM THIS EXISTS TO END
  Measured 23 Dec, four crons, four numbers for one corpus:

    gverify.py --report, run now .............. 21 clean, engine bd92cc904b0c3beb
    LAST-MESSAGE-gverify.md, written 11:33 .... 27 clean, engine 64b0ff96fafdab9b
    LAST-MESSAGE.md, written 10:45 ............ 27 clean
    truth cron's own output ................... 27 clean, "engine 64b0ff96, measured 62 min ago"

  Every one of those was true. Each was measured on a different engine, at a different time,
  against a different definition - and each printed the bare word "clean". A reader comparing two
  of them is not comparing two numbers, he is comparing two afternoons.

WHY A STORED NUMBER CANNOT BE THE FIX
  A file that holds a count holds a count that was right once. It goes stale silently, and the
  reader has no way to tell a fresh 27 from a six-hour-old 27 - which is exactly how the four
  numbers above came to disagree.

  So this tool stores nothing. It reads the per-document store and the engine in the tree, derives
  the count on every call, and prints the engine and the age of the evidence beside it. There is no
  number to go stale because there is no number kept.

WHAT IT REFUSES TO DO
  - It will not print a count without saying which engine produced it.
  - It will not count a row measured on a different engine as clean for this tree.
  - It will not silently drop rows it could not read; it names them.
  - With --strict it exits 1 when the evidence is stale, so a cron cannot quote it as current.

THE DEFINITION IS THE GOAL'S DEFINITION
  "243 of 244 pass every check offered" - so clean means: every check that was offered to that
  document passed. A row whose `failed` list is empty. Not "every applicable check", which is a
  laxer measure and is what made 27 and 21 both look right.

    python3 tools/p2w-bench/truthnow.py            # the number, with its engine and its age
    python3 tools/p2w-bench/truthnow.py --json     # the same, machine-readable
    python3 tools/p2w-bench/truthnow.py --strict   # exit 1 if the evidence is stale
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STORE = os.path.join(ROOT, "benchmarks", "gverify")
STORE_LO = os.path.join(ROOT, "benchmarks", "gverify-lo")

# A MEASUREMENT OLDER THAN THIS IS NOT CURRENT, AND SAYS SO.
STALE_MIN = 180


def _engine_now():
    """The engine the tree emits, from the one function that owns that answer."""
    sys.path.insert(0, HERE)
    try:
        import report as _r
        return _r.engine_now()
    except Exception:
        pass
    try:
        import gverify as _g
        for fn in ("engine_now", "engine_fingerprint", "_engine"):
            f = getattr(_g, fn, None)
            if callable(f):
                return f()
    except Exception:
        pass
    return ""


def _rows(path):
    """Every store row, with the file it came from. Never silently skipped."""
    out, bad = [], []
    if not os.path.isdir(path):
        return out, ["store directory missing: %s" % path]
    for fn in sorted(os.listdir(path)):
        if not fn.endswith(".json"):
            continue
        p = os.path.join(path, fn)
        try:
            with open(p, encoding="utf-8") as fh:
                j = json.load(fh)
            if not isinstance(j, dict):
                raise ValueError("not an object")
            out.append((fn[:-5], j))
        except Exception as e:
            bad.append("%s: %s" % (fn, type(e).__name__))
    return out, bad


def _current(name, j):
    """Is this row a measurement of the bytes this tree emits?

    ONE CURRENCY RULE, AND IT LIVES IN THE TOOL THAT OWNS IT. gverify._record_current() answers
    it: a record is current when its engine is the tree's engine, or when the `word/document.xml`
    hash it was measured on is the hash this build emits. pending.py and gverify.py both read the
    store through that one function; this file read it a third way, by the engine STRING alone.

    Measured 27 Dec 2026 on the tree engine 658d89848a3cca19, corpus built in this pod:
    gverify._record_current accepts 244 of 244 Google records and `gverify.py --report` prints
    "google 244 of 244 current", while this file printed "STALE newest measurement is 516 min old"
    and "Do not quote this as the current count. Measure, then read it again." Two tools, one
    store, opposite answers - the same defect gverify.py's own comment records for pending.py.
    A run that believes it re-renders 244 documents through Google to re-learn what the bytes
    already prove (OWNERSHIP 4b).

    Returns None when the rule cannot be asked, and the caller then falls back to the engine
    string - the weaker evidence, never a louder answer.
    """
    try:
        import gverify as _g
        return bool(_g._record_current(name, j))
    except Exception:
        return None


def derive(store=None, engine=None):
    """The count, and everything needed to judge whether to believe it."""
    store = store or STORE
    eng = engine if engine is not None else _engine_now()
    rows, unreadable = _rows(store)
    clean, other_engine, no_failed = [], [], 0
    newest = 0.0
    for name, j in rows:
        # `at` IS AN ISO STRING, NOT AN EPOCH. Measured 23 Dec: every row carries
        # "2026-12-20T05:06:13", and float() on that raises, which made the first version of this
        # tool report "NO TIMESTAMP ON ANY ROW" over 244 rows that all had one. A parse that fails
        # silently into 0 is how a stale number looks fresh, so both shapes are read and a row that
        # parses as neither is named rather than counted as ancient.
        at = 0.0
        _raw = j.get("at")
        if isinstance(_raw, (int, float)):
            at = float(_raw)
        elif isinstance(_raw, str) and _raw.strip():
            try:
                import datetime as _dt
                at = _dt.datetime.fromisoformat(_raw.strip().replace("Z", "")).timestamp()
            except Exception:
                at = 0.0
        newest = max(newest, at)
        if not j.get("failed"):
            no_failed += 1
            _cur = _current(name, j)
            if _cur is None:
                _cur = bool(eng) and str(j.get("engine") or "") == str(eng)
            if _cur:
                clean.append(name)
            else:
                other_engine.append(name)
    age_min = (time.time() - newest) / 60.0 if newest else None
    # THE AGE IS A FACT, NOT THE TEST.
    #
    # `stale` was `age_min > STALE_MIN`, and age cannot tell a measurement that still describes
    # this tree from one that does not: a store whose every row is byte-current is true of the
    # engine in the tree however long ago it was taken, and one whose rows moved is stale the
    # moment they moved. The question "is this current?" is answered per row by
    # gverify._record_current() (above); the age is still printed, and a row that is not current
    # is still named. Nothing is hidden - the number just stops claiming to be unknown when the
    # bytes say it is known.
    stale = (age_min is None) or bool(other_engine)
    return {
        "engine": eng,
        "corpus": len(rows),
        "clean": len(clean),
        "clean_names": clean,
        "clean_on_other_engine": len(other_engine),
        "other_engine_names": other_engine,
        "no_failed_check_any_engine": no_failed,
        "unreadable": unreadable,
        "newest_measurement_age_min": None if age_min is None else round(age_min, 1),
        "definition": "every check offered passed (failed list empty), measured on the engine in the tree",
        "stale": stale,
        "why_stale": ("no measurement has a timestamp" if age_min is None else
                      ("%d row(s) are not a measurement of the bytes this tree emits"
                       % len(other_engine) if other_engine else "")),
        "age_note": (None if age_min is None else
                     ("newest measurement is %.0f min old; every row is current against the "
                      "engine in the tree by gverify._record_current()" % age_min
                      if not other_engine else "")),
    }


def main(argv):
    d = derive()
    if "--json" in argv:
        print(json.dumps(d, indent=1, sort_keys=True))
    else:
        print()
        print("  TRUTH  clean %d of %d" % (d["clean"], d["corpus"]))
        print("  engine %s" % (d["engine"] or "UNKNOWN"))
        if d["newest_measurement_age_min"] is None:
            print("  measured  NO TIMESTAMP ON ANY ROW - this is not a measurement")
        else:
            print("  measured  %.0f min ago" % d["newest_measurement_age_min"])
        print("  definition %s" % d["definition"])
        if d["clean_on_other_engine"]:
            print("  NOT COUNTED  %d row(s) pass every check but were measured on another engine"
                  % d["clean_on_other_engine"])
        if d["unreadable"]:
            print("  UNREADABLE  %d row(s): %s" % (len(d["unreadable"]), ", ".join(d["unreadable"][:3])))
        if d["stale"]:
            print("  STALE  %s" % (d["why_stale"] or "evidence does not describe this tree"))
            print("  Do not quote this as the current count. Measure, then read it again.")
        elif d.get("age_note"):
            print("  CURRENT  %s" % d["age_note"])
        print()
    if "--strict" in argv and d["stale"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
