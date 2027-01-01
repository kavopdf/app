#!/usr/bin/env python3
"""status.py - is the fixer actually working, or has it wedged?

THE QUESTION THIS ANSWERS. A claim timestamp tells you when a run started, and a stale window
tells you when to give up on it. Neither tells you whether work is happening. On 16 Nov a run sat
for 32 minutes with zero attempts and nothing anywhere could say whether it was measuring 213
documents or stuck in a loop - the two look identical from outside.

So there are two new signals and this command reads them:

  * round.py --heartbeat --doing "<what I am doing>"   a beacon that carries the activity, not
    just the fact of being alive. A run that starts a long measurement says so BEFORE it starts,
    so silence afterwards means something.

  * the elapsed-versus-progress ratio. A run ninety minutes in with two attempts is not slow, it
    is not doing attempts. Two numbers that should move together, and don't.

    python3 tools/p2w-bench/status.py
    python3 tools/p2w-bench/status.py --json
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ROUND = os.path.join(HERE, "ROUND.json")
RUN = os.path.join(HERE, "RUN.json")

WORKING_MIN = 8      # a beacon younger than this means work is being reported
# ONE SOURCE OF TRUTH. This was a second hard-coded copy of the window round.py enforces, so the two
# drifted: round.py reaped a fixer at 10 minutes while this reported at 20, and a run could be
# described as "LIKELY DEAD, past the 20-min window" while the reaper had already killed it at 10.
# Read the value the reaper actually uses.
def _slow_min(what="fixer"):
    try:
        import importlib.util as _iu
        _s = _iu.spec_from_file_location("round", os.path.join(os.path.dirname(__file__), "round.py"))
        _m = _iu.module_from_spec(_s)
        _s.loader.exec_module(_m)
        return int(_m.CLAIM_STALE_MIN.get(what, 45))
    except Exception:
        return 45


SLOW_MIN = _slow_min()


def _beacon_branch_beat(name="fixer"):
    """Newest beat on origin's beacon-<slot> branch, or 0.0.

    THE COMMITTED ROUND.json ONLY MOVES WHEN A RUN COMMITS WORK. round.py --heartbeat pushes the
    beat to refs/heads/beacon-<slot> and nowhere else, so a run inside one long step - a corpus
    slice, a measurement - leaves this tree's ROUND.json ageing past CLAIM_STALE_MIN while the run
    is alive. round.py's claim() already reads that branch before it reaps a claim ("A SLOT THAT
    LOOKS STALE IN THE COMMITTED STATE MAY STILL BE BEATING ON ITS BEACON"); status.py did not, so
    a live run read LIKELY DEAD and health.py printed "fix stopped" for it. Measured 02 Jan 2027
    00:10 IST: committed fixer_last_beat 22:32 IST (before the 23:00 claim), beacon-fixer beat
    23:49 IST "corpus-slice: 9 of 9 converted" - 21 min old, inside the 45-min window, run alive.
    Returns 0.0 when the fetch fails (no origin, offline): the committed state then decides.
    """
    try:
        subprocess.run(["git", "fetch", "-q", "origin",
                        "refs/heads/beacon-%s:refs/remotes/origin/beacon-%s" % (name, name)],
                       cwd=ROOT, capture_output=True, timeout=60)
        r = subprocess.run(["git", "show",
                            "refs/remotes/origin/beacon-%s:tools/p2w-bench/ROUND.json" % name],
                           cwd=ROOT, capture_output=True, text=True, timeout=30)
        if r.returncode != 0 or not (r.stdout or "").strip():
            return 0.0
        j = json.loads(r.stdout)
        return max(float(j.get("%s_last_beat" % name) or 0),
                   float(j.get("%s_doing_since" % name) or 0))
    except Exception:
        return 0.0


def _j(p, d):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def mins(ts):
    return None if not ts else (time.time() - ts) / 60.0


def collect():
    r = _j(ROUND, {})
    run = _j(RUN, {})
    started = r.get("fixer_started") or 0
    beat = r.get("fixer_last_beat") or started
    doing = r.get("fixer_doing") or ""
    doing_since = r.get("fixer_doing_since")

    # THE CLAIM'S AGE IS THE AGE round.py GATES ON - time since the run last spoke for itself, NOT time
    # since it claimed. round.py's heartbeat deliberately does NOT rewrite fixer_started (rewriting it
    # let two runs work one tree for 65 minutes, measured 21 Nov), and claim() takes the newest of
    # fixer_started, fixer_last_beat and fixer_doing_since. Reading only fixer_started here therefore
    # declared a still-beating run dead while round.py would still have refused every newcomer its slot.
    # Measured 1 Dec 09:11 IST: this printed claim_age 54 min, "LIKELY DEAD ... the next run will take it
    # over", against round.py's own reading of 31 min of silence - "fixer busy" for another 14. Two tools,
    # one state, opposite answers, and the watchdog line was the one a reader acts on.
    claim_age = mins(max(started or 0,
                         r.get("fixer_last_beat") or 0,
                         r.get("fixer_doing_since") or 0))
    # CLAIMING IS SPEAKING. This read fixer_last_beat only, so a run that claimed two minutes ago
    # inherited the PREVIOUS run's last beacon and read as silent for that whole age. Measured
    # 22 Nov 07:56: the :50 run claimed at 07:50, the previous run's last beat was 62 min old, and
    # status.py reported "SILENT - no beacon for 62 min ... or it has wedged" about a run that was
    # six minutes old and still cloning. A watchdog reading that would force-release a healthy run.
    #
    # The silence clock starts when the run claims, not before it existed.
    _beat_or_claim = max(beat or 0, started or 0)
    silent = mins(_beat_or_claim)
    # A CLAIM THAT LOOKS STALE IN THE COMMITTED STATE MAY STILL BE BEATING ON ITS BEACON BRANCH.
    # Only when the committed state would already call it dead - the fast path does no fetch - and
    # only a beat at or after this claim counts (a previous run's beat says nothing about this one).
    if started and claim_age is not None and claim_age >= SLOW_MIN:
        _b = _beacon_branch_beat("fixer")
        if _b and _b >= started:
            claim_age = min(claim_age, mins(_b))
            silent = mins(max(beat or 0, started or 0, _b))
    elapsed = mins(run.get("started_ts"))
    attempts = run.get("attempts", 0) or 0

    # THE VERDICT IS THE CLAIM, AND THE CLAIM'S AGE IS TIME SINCE THE RUN LAST SPOKE. This paragraph used
    # to say "round.py --heartbeat refreshes the claim as well as the beacon, so on a live run the two
    # agree". It does not: round.py's heartbeat stopped rewriting fixer_started on purpose, and its own
    # comment says why. claim_age above now takes the same newest-of-three that claim() gates on, so this
    # verdict and round.py cannot disagree about whether the slot is takeable.
    if not started:
        verdict, why = "IDLE", "no fixer claim - the slot is free"
    elif claim_age is not None and claim_age >= SLOW_MIN:
        # THE CLAIM IS THE AUTHORITY. It is refreshed only by the run itself - round.py --heartbeat
        # and attempt.py - so its age is "how long since the run last spoke for itself". Beacons
        # from a reading tool are not the run speaking, and judging liveness by them let an
        # observer's own calls make a blocked run look alive.
        verdict, why = "LIKELY DEAD", ("the run has not refreshed its claim for %.0f min, past the "
                                       "%d-min stale window - the next run will take it over"
                                       % (claim_age, SLOW_MIN))
    elif silent is not None and silent >= WORKING_MIN:
        verdict, why = "SILENT", ("no beacon for %.0f min. Either it is inside one long step it "
                                  "did not announce, or it has wedged" % silent)
    else:
        verdict, why = "WORKING", "beacon %.0f min ago" % (silent or 0)

    rate = (attempts / (elapsed / 60.0)) if elapsed and elapsed > 1 else None
    return {"claim_age_min": round(claim_age, 1) if claim_age is not None else None,
            "silent_min": round(silent, 1) if silent is not None else None,
            "doing": doing, "doing_for_min": round(mins(doing_since), 1) if doing_since else None,
            "run_started": run.get("started"), "elapsed_min": round(elapsed, 0) if elapsed else None,
            "attempts": attempts, "kept": run.get("kept", 0), "partial": run.get("partial", 0),
            "attempts_per_hour": round(rate, 1) if rate is not None else None,
            "verdict": verdict, "why": why}


def main(argv):
    d = collect()
    if "--json" in argv:
        print(json.dumps(d, indent=1))
        return 0

    L = ["=== FIXER STATUS ===", ""]
    L.append("verdict      : %s" % d["verdict"])
    L.append("why          : %s" % d["why"])
    L.append("")
    if d["claim_age_min"] is not None:
        L.append("claim        : %.0f min old" % d["claim_age_min"])
        L.append("last beacon  : %.0f min ago" % (d["silent_min"] or 0))
    if d["doing"]:
        L.append("doing        : \"%s\"%s" % (d["doing"],
                 (" for %.0f min" % d["doing_for_min"]) if d["doing_for_min"] is not None else ""))
    else:
        L.append("doing        : (not reported - the run has not said)")
    L.append("")
    if d["run_started"]:
        L.append("this run     : started %s, %.0f min elapsed"
                 % (d["run_started"], d["elapsed_min"] or 0))
        L.append("progress     : %d attempt(s) - %d kept, %d partial"
                 % (d["attempts"], d["kept"], d["partial"]))
        if d["attempts_per_hour"] is not None:
            L.append("rate         : %.1f attempts/hour" % d["attempts_per_hour"])
            if d["elapsed_min"] and d["elapsed_min"] > 40 and d["attempts_per_hour"] < 1.5:
                L.append("")
                L.append("               An attempt costs about seven minutes. Under 1.5 an hour over")
                L.append("               forty minutes is not a slow run, it is a run not making")
                L.append("               attempts - which is the thing to look at, not the clock.")
    else:
        L.append("this run     : no record")
    print("\n".join(L))
    return 0 if d["verdict"] in ("WORKING", "IDLE") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
