#!/usr/bin/env python3
"""docx-content-changed.py - the changed list P2W_CHANGED_ONLY needs, hashed by CONTENT.

WHY THE BYTES ARE THE WRONG HASH. `corpus-changed.py` compares raw `.docx` bytes, and those bytes
carry the zip wall clock on every entry (`FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md`), so an unchanged
tree reports every document moved, and a restamp of a 31-document patch costs the whole corpus.

WHAT ACTUALLY DECIDES A SCORE. The score is a function of the source PDF, the `.docx` and the
instrument. Same PDF, same zip entries, same instrument -> same number, whatever the timestamps say.
So this hashes every zip entry's name and bytes, sorted, and nothing else.

    python3 tools/p2w-bench/docx-content-changed.py --record   # snapshot the current build
    python3 tools/p2w-bench/docx-content-changed.py --list     # what moved since that snapshot
    python3 tools/p2w-bench/docx-content-changed.py --write    # write benchmarks/DOCX-CHANGED.json

The snapshot is kept in /scratch/work/docx-content-pre.json, which is NOT in the repo: it describes
one pod's build, and a committed copy would claim a measurement nobody can reproduce.

MEASURED 30 Nov 2026 on the guarded row-pitch patch: 31 of 214 changed (raw-byte tooling had said
129), and the 31 scored in 9 minutes instead of 43.
"""
import argparse, glob, hashlib, json, os, sys, time, zipfile

OUT = os.environ.get("P2W_OUT") or "/scratch/work/p2w/out"
SNAP = "/scratch/work/docx-content-pre.json"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIST = os.path.join(ROOT, "benchmarks", "DOCX-CHANGED.json")


def content_hash(path):
    z = zipfile.ZipFile(path)
    m = hashlib.sha256()
    for n in sorted(z.namelist()):
        m.update(n.encode())
        m.update(z.read(n))
    return m.hexdigest()


def hashes():
    h = {}
    for f in sorted(glob.glob(os.path.join(OUT, "*.docx"))):
        h[os.path.basename(f)[:-5]] = content_hash(f)
    if not h:
        sys.exit("no .docx under %s - is the corpus converted?" % OUT)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    h = hashes()
    if a.record:
        json.dump(h, open(SNAP, "w"))
        print("recorded %d documents" % len(h))
        return 0
    if not os.path.exists(SNAP):
        sys.exit("no snapshot at %s - run --record on the PREVIOUS build first" % SNAP)
    pre = json.load(open(SNAP))
    moved = sorted(k for k in h if pre.get(k) != h[k])
    if a.write:
        # THE LIST MUST SAY WHICH ENGINE MADE THE BUILD IT DESCRIBES, OR IT CANNOT BE TRUSTED.
        #
        # `regress.py` will use this file for one purpose: to excuse a document whose `.docx` bytes
        # this commit did not change from a table regression. That excuse is only sound for a build
        # made by the engine in the tree - a list left over from an older engine names a different
        # set of documents, and excusing a real regression is exactly the hole this file exists to
        # close rather than open. So the stamp is written with the list and the gate refuses the
        # excuse when the two do not match. `at` is what makes a stale list visible to a reader.
        # THE STAMP MUST BE THE ENGINE THAT MADE THESE BYTES, NOT THE ONE IN THE TREE.
        #
        # `/scratch/work/p2w/.stamp` is written by the conversion and says which engine produced
        # `out/`. Reading the tree's fingerprint instead would stamp a STALE build with the NEW
        # engine's hash, and the gate would then trust a changed-list that describes the wrong
        # build - which is the one way this artefact could excuse a real regression.
        try:
            _eng = (json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8"))
                    .get("engine") or "")[:16]
        except Exception:
            _eng = ""
        try:
            import sys as _s
            _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from regress import engine_fingerprint as _fp
            _tree = _fp("docx")
        except Exception:
            _tree = ""
        if not _eng:
            sys.exit("no /scratch/work/p2w/.stamp - the build does not say which engine made it,"
                     " so a changed-list now would be a claim about nothing")
        if _tree and _eng != _tree:
            sys.exit("the build is engine %s, the tree is %s - rebuild the corpus before writing"
                     " a changed-list, or it describes documents this engine never wrote"
                     % (_eng, _tree))
        # AN ALL-UNCHANGED LIST IS NOT A RESULT, IT IS THE ABSENCE OF ONE.
        #
        # `--record` must capture the PREVIOUS build. A run that records and then writes on the
        # same build gets `pre == h`, every document reads unchanged, and the gate would excuse the
        # whole corpus from the table clauses - the largest hole this artefact could open. There is
        # nothing to excuse when nothing moved, so the tool refuses to write that list rather than
        # write one the gate must be trusted not to believe.
        if not moved:
            sys.exit("every document is unchanged since the snapshot - --record captured THIS"
                     " build, not the previous one, so a changed-list now would excuse the whole"
                     " corpus. Nothing moved, so nothing needs excusing.")
        json.dump({"changed": len(moved), "of": len(h), "todo": moved,
                   "engine": _eng,
                   "at": __import__("time").strftime("%Y-%m-%dT%H:%M:%S")},
                  open(LIST, "w"), indent=1)
        print("wrote %s: %d of %d moved (engine %s)" % (LIST, len(moved), len(h), _eng or "?"))
    if a.list or not a.write:
        print("%d of %d documents moved" % (len(moved), len(h)))
        for k in moved:
            print("  " + k)
    return 0


if __name__ == "__main__":
    sys.exit(main())
