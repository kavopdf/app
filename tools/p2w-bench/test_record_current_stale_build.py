#!/usr/bin/env python3
"""test_record_current_stale_build.py - a partial build on the pod must not hold the gate shut.

Measured 27 Dec 2026, on this clone at boot: /scratch/work/p2w/out held 155 .docx built by an
older engine and no stamp. `gverify._docxml_sha` therefore answered a REAL hash for the rest -
the stale one - and `_record_current` returned False for every record whose `docxml` is the hash
the tree's build emits. snapshot.py read 5 frozen rows open + 1 undecided and classpick.py
refused on 5; the same commit on a built pod (and on a fresh clone, which takes the manifest
path) read 4 open and 0 undecided. The gate was a property of the pod again.

The rule pinned here: the local .docx decide only when the build stamp certifies the cache as a
whole build of the engine in the tree; otherwise the committed manifest is the evidence, and when
there is no manifest the answer stays the old one (engine rule / False) - fail closed.

    python3 tools/p2w-bench/test_record_current_stale_build.py
    exit 0 all cases pass, exit 1 at least one did not
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("gvmod", os.path.join(HERE, "gverify.py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules["gvmod"] = m
    spec.loader.exec_module(m)
    return m


def main():
    gv = load()
    real_certified = gv._local_build_certified
    fails = []

    def check(name, cond, detail=""):
        print(("  PASS  " if cond else "  FAIL  ") + name + ("   " + detail if detail else ""))
        if not cond:
            fails.append(name)

    TREE = "aaaa000000000001"
    REC = {"docxml": "hash_this_tree_emits", "engine": TREE}
    STALE = "hash_of_an_older_build"

    def run(now, manifest, certified, engine_now=TREE):
        gv._docxml_sha = lambda name, path=None: now
        gv._manifest_docxml = lambda name: manifest
        gv._local_build_certified = lambda: certified
        gv._engine_now = lambda: engine_now
        return gv._record_current("some_doc", dict(REC))

    print("== 1. certified build that matches the record is current ==")
    check("certified + now == was", run("hash_this_tree_emits", None, True) is True)

    print("== 2. certified build that disagrees is stale (unchanged behaviour) ==")
    check("certified + now != was -> False", run(STALE, "hash_this_tree_emits", True) is False)

    print("== 3. an UNCERTIFIED (partial/stale) build defers to the committed manifest ==")
    check("uncertified + manifest == was -> True",
          run(STALE, "hash_this_tree_emits", False) is True)
    check("uncertified + manifest != was -> False",
          run(STALE, "hash_of_something_else", False) is False)

    print("== 4. uncertified with NO manifest fails closed ==")
    check("uncertified + no manifest + now != was -> False",
          run(STALE, None, False) is False)

    print("== 5. no local bytes: manifest decides, then the engine rule ==")
    check("no docx + manifest == was -> True", run(None, "hash_this_tree_emits", False) is True)
    check("no docx + no manifest + same engine -> True",
          run(None, None, False, engine_now=TREE) is True)
    check("no docx + no manifest + other engine -> False",
          run(None, None, False, engine_now="bbbb000000000002") is False)

    print("== 6. a record with no docxml keeps the engine rule ==")
    gv._docxml_sha = lambda name, path=None: STALE
    gv._manifest_docxml = lambda name: "hash_this_tree_emits"
    gv._local_build_certified = lambda: False
    gv._engine_now = lambda: TREE
    check("no docxml + same engine -> True",
          gv._record_current("some_doc", {"engine": TREE}) is True)

    print("== 7. the stamp reader itself ==")
    gv._local_build_certified = real_certified
    gv._engine_now = lambda: TREE
    gv._STAMP_PATH = "/nonexistent/.stamp"
    check("missing stamp is not a certificate", gv._local_build_certified() is False)
    import json
    import tempfile
    fd, p = tempfile.mkstemp()
    try:
        with os.fdopen(fd, "w") as f:
            json.dump({"engine": TREE, "documents": 244}, f)
        gv._STAMP_PATH = p
        check("stamp of this engine, 244 docs -> certified", gv._local_build_certified() is True)
        with open(p, "w") as f:
            json.dump({"engine": TREE, "documents": 155}, f)
        check("stamp of a partial build -> not certified", gv._local_build_certified() is False)
        with open(p, "w") as f:
            json.dump({"engine": "other", "documents": 244}, f)
        check("stamp of another engine -> not certified", gv._local_build_certified() is False)
    finally:
        try:
            os.unlink(p)
        except Exception:
            pass

    print()
    if fails:
        print("FAILED: %d case(s): %s" % (len(fails), ", ".join(fails)))
        return 1
    print("all cases pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
