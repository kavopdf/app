#!/usr/bin/env python3
"""Make the .txt corpus CURRENT on this tree's engine, then measure it. One command.

WHY THIS EXISTS. The corpus cache keys on two fingerprints - the docx one (which excludes
TxtWriter.java, because a .txt edit cannot move a .docx byte) and the whole-engine one. `ensure()`
already compares both. What was missing is a single entry point that (a) forces the reconversion when
the .txt engine has moved, (b) re-measures the result, and (c) leaves a stamp saying which engine the
numbers describe. Without it, "the .txt is up to date" was an assumption each run made separately, and
two runs in a row measured .txt files written by the engine before them.

WHAT IT DOES, in order, and it refuses to skip a step:

  1. compare the tree's .txt engine against the stamp on disk
  2. if they differ, or --force is given, empty the output directory and convert all 244
  3. run verify_txt.py across the corpus and write RANKING-TXT.csv
  4. measure row integrity (the one thing the 12 checks cannot see)
  5. write tools/p2w-bench/txt/FRESH.json: engine, counts, every number, and when

EXIT 0  the corpus is current on this engine and measured
EXIT 1  the conversion or the measurement failed - the stamp is NOT written, so the next run retries

USAGE
  python3 tools/p2w-bench/txt-fresh.py              # bring it current, then measure
  python3 tools/p2w-bench/txt-fresh.py --check      # say whether it is current, change nothing
  python3 tools/p2w-bench/txt-fresh.py --force      # reconvert even when the stamp matches
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = "/scratch/work/p2w/out"
STAMP = os.path.join(HERE, "txt", "FRESH.json")
JAVA_HOME = "/scratch/work/.p2w-jdk/jdk"


def _run(cmd, timeout=290, env=None):
    e = dict(os.environ)
    if os.path.isdir(JAVA_HOME):
        e["JAVA_HOME"] = JAVA_HOME
        e["PATH"] = os.path.join(JAVA_HOME, "bin") + os.pathsep + e.get("PATH", "")
    if env:
        e.update(env)
    return subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, timeout=timeout, env=e)


def txt_engine():
    sys.path.insert(0, HERE)
    try:
        import regress
        return regress.engine_fingerprint("txt") or ""
    except Exception:
        return ""


def read_stamp():
    try:
        return json.load(open(STAMP, encoding="utf-8"))
    except Exception:
        return {}


def main(argv):
    eng = txt_engine()
    st = read_stamp()
    force = "--force" in argv
    check_only = "--check" in argv

    if not eng:
        print("  cannot fingerprint the .txt engine - is this a git clone with app/src present?")
        return 1

    fresh = (st.get("txt_engine") == eng and st.get("documents"))
    if fresh and not force:
        print("  .txt corpus is current on engine %s - %s documents, measured %s"
              % (eng[:8], st.get("documents"), st.get("at", "?")))
        if check_only:
            return 0
    else:
        if check_only:
            print("  .txt corpus is STALE: the tree builds %s, the stamp says %s"
                  % (eng[:8], (st.get("txt_engine") or "unstamped")[:8]))
            return 1
        # A STALE CACHE MUST BE EMPTIED, NOT TRUSTED. `ensure` decides per document whether to
        # convert, and a preserved mtime makes a regenerated file look older than it is - which is
        # exactly how 213 files read as "25 November" while being this engine's output. Emptying the
        # directory removes the question.
        print("  converting the corpus on engine %s (this takes about 3 minutes)" % eng[:8])
        if os.path.isdir(OUT):
            import shutil
            for f in os.listdir(OUT):
                if f.endswith(".docx") or f.endswith(".txt"):
                    try:
                        os.remove(os.path.join(OUT, f))
                    except Exception:
                        pass
        r = _run(["python3", os.path.join(HERE, "corpus-convert.py"), "--ensure", "-j", "6"])
        tail = (r.stdout or "").strip().splitlines()[-1:] or ["(no output)"]
        print("  convert: %s" % tail[0][:110])
        have = len([f for f in os.listdir(OUT) if f.endswith(".txt")]) if os.path.isdir(OUT) else 0
        if have < 200:
            print("  REFUSING to measure: only %d .txt files exist - the conversion did not finish" % have)
            return 1

    # 3. the checks
    print("  scoring the corpus against the 12 checks")
    r = _run(["python3", os.path.join(HERE, "restamp_txt.py"), "--apply"], timeout=290)
    if r.returncode not in (0, 2):
        print("  restamp exited %d: %s" % (r.returncode, (r.stdout or r.stderr).strip()[-160:]))
        return 1

    # 4. row integrity - the defect none of the 12 checks asks about
    print("  measuring row integrity")
    r = _run(["python3", os.path.join(HERE, "txt-rows.py")], timeout=290)
    row_line = ""
    for ln in (r.stdout or "").splitlines():
        if ln.startswith("TXT ROW INTEGRITY"):
            row_line = ln.strip()
            break
    if not row_line:
        print("  row measurement produced no number - not writing a stamp")
        return 1
    print("  %s" % row_line)

    payload = {"txt_engine": eng,
               "documents": len([f for f in os.listdir(OUT) if f.endswith(".txt")]),
               "row_integrity": row_line,
               "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    os.makedirs(os.path.dirname(STAMP), exist_ok=True)
    json.dump(payload, open(STAMP, "w", encoding="utf-8"), indent=1)
    print("  stamp written: %s" % os.path.relpath(STAMP, REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
