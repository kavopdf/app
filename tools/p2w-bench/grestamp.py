#!/usr/bin/env python3
"""grestamp.py - carry a Google/LibreOffice verdict onto the engine in the tree, on a byte proof.

WHY THIS EXISTS. `benchmarks/gverify/` stamps every row with the engine that produced the .docx it
rendered, and `gverify.py --report` counts only rows carrying the engine in the tree. So the moment
any engine commit lands, the whole store goes blind: measured 13 Dec 05:00, the tree held 244 rows on
`30b5fab92ee3657c` and the report read "0 of them measured on the engine in the tree", which
OWNERSHIP 4b says means no number about the corpus is true and re-measuring is the only work.

But a verdict is a statement about a DOCUMENT'S BYTES, not about a source file. If this engine
produces the same .docx - every zip entry, by content, not by zip metadata - then the render that
was measured is the render this engine makes, and the verdict is true of this engine. The 13 Dec
band-gap arm moved 5 of 244 documents; re-rendering the other 239 in Google would cost ~1000 Drive
calls to re-learn what is already known, and the runs that did not know it spent whole slots blind.

WHAT IT WILL NOT DO.
  * It never changes a verdict - not `status`, not `passed`, not `total`, not `failed`.
  * It refuses any document whose .docx is NOT proven identical, naming it.
  * It refuses when the row's own engine is the tree's already (nothing to do) or when the proof
    does not cover the row.
  * It leaves a trail in the row: `restamped_from`, `restamp_proof`, `restamp_at`. A row that was
    restamped says so, so nobody reads it as a fresh render.

USAGE
    # 1. prove the bytes: build HEAD and the tree, convert both, write the unchanged list
    python3 tools/p2w-bench/grestamp.py --prove /scratch/work/out_head /scratch/work/p2w/out \
            --from 30b5fab92ee3657c
    # 2. carry the verdicts over (--write; without it this only reports)
    python3 tools/p2w-bench/grestamp.py --stamp --from 30b5fab92ee3657c --write

EXIT 0 stamped or nothing to do | 1 refused | 2 bad input
"""
import argparse
import hashlib
import json
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STORE = os.path.join(ROOT, "benchmarks", "gverify")
PROOF = os.path.join(HERE, "RESTAMP-PROOF.json")

sys.path.insert(0, HERE)


def tree_engine():
    """The engine the tree would build, by the same definition every other tool uses."""
    try:
        import regress
        return regress.engine_fingerprint("docx")
    except Exception as ex:
        print("cannot compute the tree engine fingerprint: %s" % ex, file=sys.stderr)
        return None


def parts(path):
    """{entry name: sha256 of its bytes}. Zip METADATA IS EXCLUDED ON PURPOSE.

    Measured 13 Dec: all 244 .docx differ as whole files between two builds of the same engine
    sources, and 239 of them are identical entry for entry - the zip carries a timestamp per entry.
    A whole-file hash would have refused every document and the proof would have said nothing.
    """
    with zipfile.ZipFile(path) as z:
        return {n: hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist()}


def cmd_prove(a):
    old, new = a.prove
    if not (os.path.isdir(old) and os.path.isdir(new)):
        print("--prove needs two conversion directories", file=sys.stderr)
        return 2
    tree = tree_engine()
    if not tree:
        return 2
    same, differ, missing = [], [], []
    for f in sorted(os.listdir(old)):
        if not f.endswith(".docx"):
            continue
        p_new = os.path.join(new, f)
        if not os.path.exists(p_new):
            missing.append(f)
            continue
        try:
            if parts(os.path.join(old, f)) == parts(p_new):
                same.append(f[:-5])
            else:
                differ.append(f[:-5])
        except Exception:
            differ.append(f[:-5])
    proof = {
        "from_engine": a.from_engine,
        "to_engine": tree,
        "proof": "every zip entry of the .docx, by content, identical between the two builds",
        "unchanged": sorted(same),
        "changed": sorted(differ),
        "missing": sorted(missing),
        "at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc)
                .strftime("%Y-%m-%dT%H:%MZ"),
    }
    # THE PROOF MUST ALSO SAY WHAT THE NEW BUILD'S document.xml IS, PER DOCUMENT.
    #
    # The name-in-`unchanged` test answers "the two engines agree with each other". It does NOT
    # answer "the row's verdict was taken on these bytes": a row whose render predates BOTH engines
    # sits in `unchanged` and gets carried as if it were the from_engine's. Measured 20 Dec:
    # `table-across-page-break-repeated-header` carried docxml 20c50434 while BOTH 76ea28c and
    # a252139c emit d677f6a8, so the row was restamped on a proof that said nothing about the bytes
    # its verdict described. Record the build's own hash so --stamp can hold the row to it.
    proof["docxml"] = {}
    for f in sorted(os.listdir(new)):
        if not f.endswith(".docx"):
            continue
        try:
            proof["docxml"][f[:-5]] = hashlib.sha256(
                zipfile.ZipFile(os.path.join(new, f)).read("word/document.xml")).hexdigest()
        except Exception:
            pass
    json.dump(proof, open(PROOF, "w"), indent=1, sort_keys=True)
    print("proof written to %s" % PROOF)
    print("  from %s -> to %s" % (proof["from_engine"], proof["to_engine"]))
    print("  unchanged %d, changed %d, missing %d" % (len(same), len(differ), len(missing)))
    for d in sorted(differ):
        print("  CHANGED  %s" % d)
    return 0


def cmd_stamp(a):
    if not os.path.exists(PROOF):
        print("no proof at %s - run --prove first" % PROOF, file=sys.stderr)
        return 2
    proof = json.load(open(PROOF))
    tree = tree_engine()
    if not tree:
        return 2
    if proof.get("to_engine") != tree:
        print("the proof describes %s, the tree is %s - re-prove, do not guess"
              % (proof.get("to_engine"), tree), file=sys.stderr)
        return 1
    if a.from_engine and proof.get("from_engine") != a.from_engine:
        print("the proof was made from %s, not %s" % (proof.get("from_engine"), a.from_engine),
              file=sys.stderr)
        return 1
    unchanged = set(proof["unchanged"])
    changed = set(proof["changed"])
    store = getattr(a, "store", "") or STORE
    try:
        names = [f for f in os.listdir(store) if f.endswith(".json")]
    except Exception as ex:
        print("cannot read the store: %s" % ex, file=sys.stderr)
        return 2
    done, skipped, refused = [], [], []
    for f in sorted(names):
        p = os.path.join(store, f)
        try:
            r = json.load(open(p, encoding="utf-8"))
        except Exception:
            refused.append((f[:-5], "unreadable row"))
            continue
        name = r.get("name") or r.get("document") or f[:-5]
        eng = r.get("engine") or ""
        # THE PAGE COUNT IS A VERDICT TOO, AND THIS TOOL LEFT IT BEHIND.
        #
        # A row carries TWO engine stamps: `engine` (the 42 checks on the exported PDF) and
        # `page_engine` (the page count). This tool moved only the first. Measured 20 Dec: 181 rows
        # were restamped onto a252139c and 27 of them still read `page_engine: 76ea28c`, so
        # gverify.py --report counted 233 of 244 rows current while the stamp itself said 244 - the
        # carry-forward had run and the number still could not be true. The byte proof is about the
        # .docx, and the page count is a statement about the same .docx: if every zip entry is
        # identical then the pages Google laid out are the pages this engine's document produces.
        # So the page verdict carries on the same proof, or the proof covers neither.
        peng = r.get("page_engine") or ""
        if eng == tree and peng in ("", tree):
            skipped.append((name, "already on the tree engine"))
            continue
        if name in changed:
            refused.append((name, "the .docx CHANGED between the two builds - needs a real render"))
            continue
        if name not in unchanged:
            refused.append((name, "not covered by the byte proof"))
            continue
        # THE ROW'S OWN BYTES, HELD TO THE PROOF. gverify.py --record_current counts a row current
        # only when the row's docxml is the hash this build emits; this tool must use the same test
        # or it carries a verdict about bytes nobody has. A row with no docxml is an old row and is
        # left to the name test above.
        _want = (proof.get("docxml") or {}).get(name)
        _have = r.get("docxml")
        if _want and _have and _have != _want:
            refused.append((name, "the row's verdict was taken on document.xml %s, this build emits "
                                   "%s - the proof does not cover it" % (_have[:8], _want[:8])))
            continue
        if eng and eng != tree and a.from_engine and eng != a.from_engine:
            refused.append((name, "row is on %s, the proof is from %s" % (eng, a.from_engine)))
            continue
        # THE PAGE STAMP IS HELD TO THE SAME STANDARD. A page count taken on a THIRD engine is not
        # covered by this proof, so it stays stale and the row stays out of the count - the honest
        # label - rather than being carried on a proof that says nothing about it.
        if peng and peng != tree and a.from_engine and peng != a.from_engine:
            refused.append((name, "page count is on %s, the proof is from %s"
                            % (peng, a.from_engine)))
            continue
        if not a.write:
            done.append(name)
            continue
        if eng != tree:
            r["restamped_from"] = eng
            r["restamp_proof"] = ("grestamp.py: every zip entry of this document's .docx is identical "
                                  "between %s and %s, so the render this verdict was taken on is the "
                                  "render the tree makes" % (eng or "an unstamped build", tree))
            r["restamp_at"] = proof.get("at")
            r["engine"] = tree
        if peng and peng != tree:
            r["page_restamped_from"] = peng
            r["page_engine"] = tree
        json.dump(r, open(p, "w", encoding="utf-8"), indent=1, sort_keys=True)
        done.append(name)
    verb = "stamped" if a.write else "would stamp"
    print("%s %d row(s) onto %s" % (verb, len(done), tree))
    print("  already there      : %d" % len(skipped))
    print("  refused            : %d" % len(refused))
    for n, why in refused:
        print("    REFUSED %-44s %s" % (n[:44], why))
    return 0 if not refused else 1


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--prove", nargs=2, metavar=("OLD_OUT", "NEW_OUT"))
    ap.add_argument("--from", dest="from_engine", default="")
    ap.add_argument("--stamp", action="store_true")
    ap.add_argument("--write", action="store_true")
    # THE OTHER HALF OF THE STORE WENT BLIND THE SAME WAY AND THIS TOOL DID NOT KNOW IT EXISTED.
    # gverify.py --report prints "google N of M, libreoffice K of L" and counts the LibreOffice
    # half out of benchmarks/gverify-lo/, which --stamp never touched - so a run that restamped
    # its 243 Google verdicts onto a new engine still read "libreoffice 0 of 244" and the report
    # told it the two halves were not on one engine. The byte proof is about the .docx and is the
    # same proof for both halves; only the directory differs.
    ap.add_argument("--store", default="",
                    help="store to stamp (default benchmarks/gverify; pass benchmarks/gverify-lo "
                         "for the LibreOffice half)")
    a = ap.parse_args(argv)
    if a.prove:
        return cmd_prove(a)
    if a.stamp:
        return cmd_stamp(a)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
