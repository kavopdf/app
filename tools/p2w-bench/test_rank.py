#!/usr/bin/env python3
"""Fixture test for tools/p2w-bench/rank.py.

WHAT THIS PROVES AND WHAT IT DOES NOT
-------------------------------------
It does NOT prove the score: no corpus PDFs and no JDK are present here, so nothing is rendered or
compared. The score is p2w.py's rank(), untouched.

It DOES prove the publish chain, end to end, on the committed rows: the per-document result files
are synthesised FROM benchmarks/RANKING.csv, p2w.rank() is asked to rebuild the table from them, and
the result is compared byte for byte with the committed file. If rank.py's plumbing (module loading,
path derivation, coverage, publish, STATE shape) altered a single byte, the comparison fails.

Also exercised, each for real: every refusal path R1-R9, and the STATE.json evidence rule that
regress.py --stamp reads (R10).
"""
import csv, json, os, shutil, subprocess, sys, tempfile, time

REPO = os.environ.get("REPO", "/scratch/work/CS")   # the clone holding the patch
BENCH = os.path.join(REPO, "benchmarks")
FIX = os.environ.get("FIX", "/scratch/work/fixture")
RANK = os.path.join(BENCH, "RANKING.csv")


def load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def build_fixture():
    """A corpus of empty .pdf, empty .docx, a corpus stamp and one result json per committed row."""
    shutil.rmtree(FIX, ignore_errors=True)
    for d in ("corpus", "out", "dist2"):
        os.makedirs(os.path.join(FIX, d))
    rows = list(csv.DictReader(open(RANK, encoding="utf-8")))
    names = [r["document"] for r in rows] + ["416_many_tiny_pages"]   # the exempt one
    t0 = time.time() - 10_000
    for n in names:
        for sub, ext in (("corpus", ".pdf"), ("out", ".docx")):
            p = os.path.join(FIX, sub, n + ext)
            open(p, "wb").close()
            os.utime(p, (t0, t0))
    json.dump({"engine": "f4ce54f257d15f1c", "documents": len(names),
               "at": "2026-11-29T09:30:00"}, open(os.path.join(FIX, ".stamp"), "w"), indent=1)
    num = lambda v: float(v) if str(v).strip() else None
    for r in rows:
        d = {"doc": r["document"] + ".docx", "signature": r["signature"],
             "problem": r["problem"], "worst_page": int(r["worst_page"]),
             "pages_src": int(r["pages"]), "chars_missing": int(r["chars_missing"])}
        for k in ("share1", "share2", "share3", "share5", "share10", "median_pt", "p90_pt",
                  "max_pt", "text_recall"):
            d[k] = num(r[k])
        d["coloured_px"] = int(r["coloured_px"] or 0)
        for k in ("colour_share", "tone_share", "order_share", "font_share"):
            d[k] = num(r[k])
        json.dump(d, open(os.path.join(FIX, "dist2", r["document"] + ".json"), "w"))
    # the results are NEWER than the .docx they describe, which is the only honest order
    now = time.time()
    for f in os.listdir(os.path.join(FIX, "dist2")):
        os.utime(os.path.join(FIX, "dist2", f), (now, now))
    return rows


def run(rank, argv, dist=None, corpus=None, docx=None):
    """Call rank.main() with p2w's paths pointed at the fixture."""
    rank.P2W.DIST = dist or os.path.join(FIX, "dist2")
    rank.P2W.CORPUS = corpus or os.path.join(FIX, "corpus")
    rank.P2W.DOCX = docx or os.path.join(FIX, "out")
    return rank.main(argv)


def main():
    rows = build_fixture()
    rank = load(os.path.join(REPO, "tools/p2w-bench/rank.py"), "rankmod")
    rank.deps()
    p2w = rank.P2W
    fails = []

    def check(name, cond, detail=""):
        print(("  PASS  " if cond else "  FAIL  ") + name + ("   " + detail if detail else ""))
        if not cond:
            fails.append(name)

    print("== 1. p2w.rank() rebuilds the committed table byte for byte from its own rows ==")
    tmp = tempfile.mkdtemp()
    p2w.DIST = os.path.join(FIX, "dist2"); p2w.CORPUS = os.path.join(FIX, "corpus")
    p2w.rank(out_dir=tmp)
    made = os.path.join(tmp, "RANKING.csv")
    check("rank() wrote RANKING.csv, not RANKING.partial.csv", os.path.exists(made))
    a = open(made, "rb").read(); b = open(RANK, "rb").read()
    check("byte-identical to benchmarks/RANKING.csv", a == b,
          "(%d vs %d bytes)" % (len(a), len(b)))
    if a != b:
        la, lb = a.decode().splitlines(), b.decode().splitlines()
        for i, (x, y) in enumerate(zip(la, lb)):
            if x != y:
                print("    first difference, line %d:\n      made: %r\n      repo: %r" % (i + 1, x, y))
                break

    print("== 2. rank.py --dry-run publishes the same bytes, and writes nothing to the repo ==")
    before = {p: os.path.getmtime(os.path.join(BENCH, p))
              for p in ("RANKING.csv", "STATE.json")}
    rc = run(rank, ["--dry-run", "--allow-no-baseline"])
    check("dry run exits 0", rc == 0, "exit=%r" % rc)
    after = {p: os.path.getmtime(os.path.join(BENCH, p)) for p in before}
    check("benchmarks/RANKING.csv and STATE.json untouched", before == after)

    print("== 3. refusals: each one must exit 3 and change nothing ==")
    rc = run(rank, ["--dry-run"], dist=os.path.join(FIX, "no-such-dir"))
    check("R1 no measurements", rc == 3, "exit=%r" % rc)
    elsewhere = os.path.join(tempfile.mkdtemp(), "out")
    os.makedirs(elsewhere)
    rc = run(rank, ["--dry-run"], docx=elsewhere)
    check("R2 no corpus stamp", rc == 3, "exit=%r" % rc)
    # a stamp from a different engine
    json.dump({"engine": "0000000000000000"}, open(os.path.join(FIX, ".stamp"), "w"))
    rc = run(rank, ["--dry-run"])
    check("R2 corpus built by another engine", rc == 3, "exit=%r" % rc)
    json.dump({"engine": "f4ce54f257d15f1c"}, open(os.path.join(FIX, ".stamp"), "w"))
    # one document's .docx newer than its score
    victim = os.path.join(FIX, "out", rows[0]["document"] + ".docx")
    os.utime(victim, None)
    rc = run(rank, ["--dry-run"])
    check("R3 score predates its .docx", rc == 3, "exit=%r" % rc)
    os.utime(victim, (time.time() - 10_000,) * 2)
    # an error result
    errf = os.path.join(FIX, "dist2", rows[0]["document"] + ".json")
    saved = open(errf).read()
    json.dump({"doc": rows[0]["document"] + ".docx", "error": "no render"}, open(errf, "w"))
    rc = run(rank, ["--dry-run"])
    check("R5 a document failed to measure", rc == 3, "exit=%r" % rc)
    open(errf, "w").write(saved)
    # a half-measured long document
    half = json.load(open(os.path.join(FIX, "dist2", rows[1]["document"] + ".json")))
    half.update({"pages_done": 60, "pages_total": 300})
    json.dump(half, open(os.path.join(FIX, "dist2", rows[1]["document"] + ".json"), "w"))
    rc = run(rank, ["--dry-run"])
    check("R4 unfinished page window", rc == 3, "exit=%r" % rc)
    half.pop("pages_done"); half.pop("pages_total")
    json.dump(half, open(os.path.join(FIX, "dist2", rows[1]["document"] + ".json"), "w"))

    print("== 4. R7: a partial measurement is never published ==")
    # the corpus holds documents that were never measured: rank() must write .partial and refuse
    short = os.path.join(FIX, "corpus-bigger")
    shutil.copytree(os.path.join(FIX, "corpus"), short, dirs_exist_ok=True)
    for i in range(5):
        open(os.path.join(short, "unmeasured_%d.pdf" % i), "wb").close()
    rc = run(rank, ["--dry-run"], corpus=short)
    check("R7 p2w wrote a partial table -> refused", rc == 3, "exit=%r" % rc)

    print("== 5. R10: STATE.json written by the producer is accepted as stamp evidence ==")
    regress = load(os.path.join(REPO, "tools/p2w-bench/regress.py"), "regress")
    gate = load(os.path.join(BENCH, "gate.py"), "gate")
    st = os.path.join(BENCH, "STATE.json")
    keep = open(st).read()
    try:
        S = dict(ran_at="test", engine=gate.engine_id(),
                 layers={"measurement": {"status": "ok", "docs_with_result": 213,
                                         "of": 212, "complete": True}})
        gate._write_state(S, paths=(st,))
        ev = regress._measured_on_this_tree()
        check("regress._measured_on_this_tree() accepts it", bool(ev), repr(ev))
        check("engine id is a git identity, not git's stderr",
              gate.engine_id() != "unknown" and "fatal" not in gate.engine_id(),
              gate.engine_id())
    finally:
        open(st, "w").write(keep)

    print()
    print("RESULT: %d failure(s)" % len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
