#!/usr/bin/env python3
"""The one number, and the proof it is true.

    python3 tools/p2w-bench/truth.py            # the answer, or a refusal with the reason
    python3 tools/p2w-bench/truth.py --json     # the same, machine-readable

WHY THIS EXISTS. On 04 Dec this project carried three different clean counts at once:
PROGRESS.md said 60, the gverify report said 67, and the store read 53 - and a reader comparing
two of them concluded "zero documents were fixed" when seven had been. Every one of those numbers
was true when it was written. The fault was that nothing said WHICH MOMENT a number described, and
nothing refused to answer while the store was half-written.

So this tool reads exactly one source - benchmarks/gverify/*.json, the Google measurements - and it
reads nothing else. Not PROGRESS.md, not RANKING.csv, not any report, not any table. Those are
derived and can lag; the store is the measurement.

THREE RULES, AND EACH ONE IS A REFUSAL RATHER THAN A GUESS:

1. A HALF-WRITTEN STORE IS NOT A SMALLER STORE. gverify writes each record as it finishes, so a
   run in progress leaves records with no `at` and no `status`. Counting those as "not clean" is
   what produced the false "53" on 04 Dec while the true figure was 67. If any record is blank,
   this tool refuses and says so. It does not print a number that is about to change.

2. A NUMBER WITHOUT ITS TIME IS NOT A NUMBER. Every answer carries the measurement window - the
   oldest and newest `at` in the store - and the age of the newest one. "67 clean" means nothing;
   "67 clean, measured 07:17 UTC, 45 min ago" means something.

3. A VERDICT FROM ANOTHER ENGINE IS NOT A VERDICT. Each record names the engine it measured. The
   answer counts only records on the modal engine, and says how many it set aside. A record left
   behind by a different build is not evidence about this one.

Exit codes: 0 the answer is trustworthy; 3 refused (store mid-write, empty, or unreadable).
"""

import collections
import glob
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")


def _epoch(at):
    """Seconds since epoch for an `at` stamp, or None when it cannot be read."""
    if not at:
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return time.mktime(time.strptime(at[:19], fmt))
        except Exception:
            continue
    return None


def read_store():
    """Every gverify record. Returns (rows, problems). problems is non-empty when unreadable."""
    files = sorted(glob.glob(os.path.join(GVERIFY, "*.json")))
    if not files:
        return [], ["no records at all in benchmarks/gverify"]
    rows, unreadable = [], []
    for f in files:
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            unreadable.append(os.path.basename(f))
            continue
        if isinstance(d, dict):
            d["_file"] = os.path.basename(f)
            rows.append(d)
    problems = []
    if unreadable:
        problems.append("%d record file(s) could not be parsed, e.g. %s"
                        % (len(unreadable), ", ".join(unreadable[:3])))
    return rows, problems


def answer(rows):
    """The answer, or a refusal. Returns (ok, payload) where payload carries why when ok is False."""
    # RULE 1 - a half-written store is not a smaller store.
    # name the FILE, not the record: a mid-write record has no name field either, and
    # "(unnamed)" five times told the reader nothing about which measurement was in flight.
    blank = [r.get("_file") or r.get("name") or "(unnamed)" for r in rows
             if not r.get("at") or not r.get("status")]
    if blank:
        return False, {
            "refused": "the store is being written right now - %d record(s) have no timestamp or "
                       "no status yet" % len(blank),
            "why": "a record with no status has not been measured, not failed. Counting it as "
                   "not-clean is what produced a false '53' on 04 Dec while the true figure was 67.",
            "examples": sorted(blank)[:5],
            "what_to_do": "wait for the gverify run to finish, then ask again. This tool will not "
                          "print a number that is about to change.",
        }

    scored = [r for r in rows if r.get("status") == "ok"]
    refused = [r for r in rows if r.get("status") != "ok"]
    if not scored:
        return False, {"refused": "no record carries a scored verdict yet",
                       "why": "nothing has been measured on any engine",
                       "what_to_do": "run gverify.py, then ask again"}

    # RULE 3 - a verdict from another engine is not a verdict about this one.
    stamps = collections.Counter((r.get("engine") or "").strip() for r in scored)
    stamps.pop("", None)
    if not stamps:
        return False, {"refused": "no scored record names the engine it measured",
                       "why": "without an engine stamp the verdict cannot be tied to a build",
                       "what_to_do": "re-measure with gverify.py, which stamps every record"}
    engine = max(stamps, key=lambda k: stamps[k])
    current = [r for r in scored if (r.get("engine") or "").strip() == engine]
    other = len(scored) - len(current)

    clean = [r for r in current if not (r.get("failed") or [])]
    failing = [r for r in current if (r.get("failed") or [])]

    # the measurement window - RULE 2, a number without its time is not a number
    times = [t for t in (_epoch(r.get("at")) for r in current) if t]
    newest = max(times) if times else None
    oldest = min(times) if times else None
    age_min = (time.time() - newest) / 60.0 if newest else None

    # the tree's own fingerprint, so a store left behind by an older build is visible
    tree = ""
    try:
        import regress
        tree = regress.engine_fingerprint("docx") or ""
    except Exception:
        tree = ""

    # checks that fail most, on this engine only
    per_check = collections.Counter()
    for r in failing:
        for c in (r.get("failed") or []):
            per_check[c] += 1

    full_set = [r for r in clean if (r.get("total") or 0) >= 47]
    dist = collections.Counter(len(r.get("failed") or []) for r in failing)

    return True, {
        "engine": engine,
        "tree_engine": tree,
        "engine_matches_tree": (engine == tree) if tree else None,
        "measured_newest": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(newest)) if newest else "",
        "measured_oldest": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(oldest)) if oldest else "",
        "age_minutes": round(age_min, 1) if age_min is not None else None,
        "records": len(rows),
        "scored": len(current),
        "clean": len(clean),
        "failing": len(failing),
        "refused_page_count": len(refused),
        "set_aside_other_engine": other,
        "clean_full_set": len(full_set),
        "distance_to_clean": dict(sorted(dist.items())),
        "top_failing_checks": per_check.most_common(10),
        "source": "benchmarks/gverify/*.json only",
    }


def render(p):
    """The human answer. Every line names what it is about, so nothing has to be inferred."""
    L = []
    L.append("CLEAN IN GOOGLE: %d of %d scored" % (p["clean"], p["scored"]))
    L.append("")
    L.append("  measured   %s   (%s min ago)"
             % (p["measured_newest"], ("%.0f" % p["age_minutes"]) if p["age_minutes"] is not None else "?"))
    L.append("  window     %s -> %s" % (p["measured_oldest"], p["measured_newest"]))
    L.append("  engine     %s" % p["engine"])
    if p.get("engine_matches_tree") is False:
        L.append("  WARNING    the tree builds %s - this store is from an older engine"
                 % p["tree_engine"])
    elif p.get("engine_matches_tree") is True:
        L.append("  tree       matches - these verdicts are about the engine in the tree")
    L.append("")
    L.append("  records    %d" % p["records"])
    L.append("  scored     %d" % p["scored"])
    L.append("  failing    %d" % p["failing"])
    L.append("  refused    %d   (page count differed - a defect, not a pass)"
             % p["refused_page_count"])
    if p["set_aside_other_engine"]:
        L.append("  set aside  %d   (measured on another engine, not counted here)"
                 % p["set_aside_other_engine"])
    L.append("  full set   %d of the clean ones were scored on all 47 checks" % p["clean_full_set"])
    L.append("")
    if p["distance_to_clean"]:
        L.append("  checks left, and how many documents sit there:")
        for n, c in p["distance_to_clean"].items():
            L.append("    %2d left : %d" % (int(n), c))
        L.append("")
    if p["top_failing_checks"]:
        L.append("  checks that fail most:")
        for c, n in p["top_failing_checks"]:
            L.append("    %-32s %d" % (c, n))
        L.append("")
    L.append("  source     %s" % p["source"])
    return "\n".join(L)


def main(argv):
    rows, problems = read_store()
    if problems:
        print("REFUSED - the store cannot be read:", file=sys.stderr)
        for p in problems:
            print("  %s" % p, file=sys.stderr)
        return 3
    ok, payload = answer(rows)
    if not ok:
        if "--json" in argv:
            print(json.dumps({"ok": False, **payload}, indent=1))
        else:
            print("REFUSED - no number printed, and here is why:")
            print("")
            print("  %s" % payload["refused"])
            print("  %s" % payload.get("why", ""))
            for e in payload.get("examples", []):
                print("    - %s" % e)
            print("")
            print("  %s" % payload.get("what_to_do", ""))
        return 3
    if "--json" in argv:
        print(json.dumps({"ok": True, **payload}, indent=1))
    else:
        print(render(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
