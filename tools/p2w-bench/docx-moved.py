#!/usr/bin/env python3
"""docx-moved.py - which .docx does THIS build emit differently from the committed HEAD manifest.

WHY THIS EXISTS.

`corpus-changed.py --record` answers a similar question, but it answers it by REWRITING
`benchmarks/DOCX-HASHES.json`. That makes the record true for the build that wrote it and destroys
the baseline for the build before it, so a run that records first and measures second has nothing
left to compare against. Measured 21 Dec: a run took a filesystem snapshot of `/scratch/work/p2w/out`
as its "HEAD" baseline after the candidate had already been converted into it, compared candidate
against candidate, and read **7 documents moved** where the truth was **46**. The number described
nothing.

This tool never writes anything. It reads the manifest that is committed, hashes the corpus that is
on disk, and prints the difference. Run it before `measure-moved.py`, and pass its output to
`measure-moved.py --from-json`.

USAGE

    python3 tools/p2w-bench/docx-moved.py                      # list the moved documents
    python3 tools/p2w-bench/docx-moved.py --json out.json      # write the list for measure-moved.py
    python3 tools/p2w-bench/docx-moved.py --manifest <path>    # against another manifest
    python3 tools/p2w-bench/docx-moved.py --docx <dir>         # against another corpus directory

WHAT IT COMPARES, AND WHY IT IS THE ZIP ENTRY AND NOT THE FILE.

`word/document.xml`, by content. The `.docx` file as a whole carries zip timestamps, so two builds of
the same document differ in bytes without differing in content - the same distinction `grestamp.py`
draws. A document whose `word/document.xml` is identical is the same document, whatever its zip
metadata says, and its stored verdicts stay true.

EXIT 0 always when it could run: "nothing moved" is an answer, not a failure.
EXIT 1 the manifest or the corpus directory is missing.
"""
import argparse
import hashlib
import json
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MANIFEST = os.path.join(ROOT, "benchmarks", "DOCX-HASHES.json")
DOCX = "/scratch/work/p2w/out"


def body_hash(path):
    """sha256 of word/document.xml, or None if the file is not a readable .docx."""
    try:
        with zipfile.ZipFile(path) as z:
            return hashlib.sha256(z.read("word/document.xml")).hexdigest()
    except Exception:
        return None


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=MANIFEST)
    ap.add_argument("--docx", default=DOCX)
    ap.add_argument("--json", default="")
    ap.add_argument("-q", "--quiet", action="store_true")
    a = ap.parse_args(argv)

    if not os.path.exists(a.manifest):
        print("no manifest at %s" % a.manifest, file=sys.stderr)
        return 1
    if not os.path.isdir(a.docx):
        print("no .docx directory at %s" % a.docx, file=sys.stderr)
        return 1

    with open(a.manifest, encoding="utf-8") as f:
        man = json.load(f).get("docx", {})

    moved, same, missing, unreadable = [], 0, [], []
    for name, want in man.items():
        p = os.path.join(a.docx, name + ".docx")
        if not os.path.exists(p):
            missing.append(name)
            continue
        got = body_hash(p)
        if got is None:
            unreadable.append(name)
        elif got != want:
            moved.append(name)
        else:
            same += 1

    moved.sort()
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(moved, f, indent=0)
    if not a.quiet:
        print("manifest %s" % a.manifest)
        print("corpus   %s" % a.docx)
        print("  in manifest : %d" % len(man))
        print("  same        : %d" % same)
        print("  MOVED       : %d" % len(moved))
        if missing:
            print("  MISSING     : %d  %s" % (len(missing), ", ".join(missing[:6])))
        if unreadable:
            print("  UNREADABLE  : %d  %s" % (len(unreadable), ", ".join(unreadable[:6])))
        for n in moved:
            print("    %s" % n)
        if a.json:
            print("  written to %s" % a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
