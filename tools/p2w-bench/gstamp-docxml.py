#!/usr/bin/env python3
"""gstamp-docxml.py - write the `word/document.xml` hash into store records that provably carry it.

WHY THIS EXISTS
  `gverify.py` decides whether a stored verdict is current by comparing the record's engine stamp
  with the engine in the tree. That is a coarse key: it moves when ANY engine file changes, while a
  Google verdict is a fact about the bytes that were uploaded and nothing else. So a nine-document
  engine fix discarded 235 verdicts that could not have changed, and the restamp it then asked for
  was 244 Drive renders - which no run can afford, which is why every run since 10 Dec has ended
  "measured, not landed".

  `_record_current` in gverify.py now also accepts a record whose stored `docxml` hash equals the
  hash of the document this build emits. New records carry it (`gverify._write`, `gvbatch.score`).
  This tool writes it into the records that already exist, and only where it is a fact rather than
  an assumption.

WHEN IT IS A FACT, AND WHEN IT IS NOT
  A record is stamped only when its `engine` equals the engine in the tree. On that record the
  engine sources are the same sources this build compiled, and `word/document.xml` is deterministic
  for a given engine (corpus-changed.py:34; re-measured 16 Dec on three documents across two full
  conversions - identical sha256 on all three). So the .docx this build emits for that name is
  byte-for-byte the .docx the verdict was taken on, and the hash is the verdict's own identity.

  A record whose engine is NOT the engine in the tree is left untouched. Nobody can say what bytes
  it measured, so it stays stale - which is the honest answer, and the same answer it gave before.

  A record is never overwritten: a record that already carries `docxml` keeps it.

  Nothing is deleted, no verdict is changed, no `engine` field is touched. The only field written is
  `docxml`, and only on records whose engine already says they describe this build.

    python3 tools/p2w-bench/gstamp-docxml.py --status     # what would be stamped, writes nothing
    python3 tools/p2w-bench/gstamp-docxml.py              # stamp
    python3 tools/p2w-bench/gstamp-docxml.py --store lo   # the LibreOffice half instead
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gverify as gv  # noqa: E402


def _stores():
    return {
        "google": gv.RES,
        "lo": os.path.join(gv.ROOT, "benchmarks", "gverify-lo"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", choices=["google", "lo", "both"], default="google")
    ap.add_argument("--status", action="store_true", help="report, write nothing")
    a = ap.parse_args()

    eng = gv._engine_now()
    stores = _stores()
    want = ["google", "lo"] if a.store == "both" else [a.store]
    print("engine in tree : %s" % (eng or "unknown"))
    rc = 0
    for sname in want:
        d = stores[sname]
        if not os.path.isdir(d):
            print("%-7s: no store at %s" % (sname, d))
            continue
        files = sorted(f for f in os.listdir(d) if f.endswith(".json"))
        on_eng = stamped = no_engine = no_build = already = bad = 0
        for f in files:
            name = f[:-5]
            p = os.path.join(d, f)
            try:
                rec = json.load(open(p, encoding="utf-8"))
            except Exception:
                bad += 1
                continue
            if not isinstance(rec, dict):
                bad += 1
                continue
            if rec.get("docxml"):
                already += 1
                continue
            if (rec.get("engine") or "") != eng:
                no_engine += 1
                continue
            on_eng += 1
            h = gv._docxml_sha(name)
            if not h:
                no_build += 1
                continue
            stamped += 1
            if not a.status:
                rec["docxml"] = h
                with open(p, "w", encoding="utf-8") as fh:
                    json.dump(rec, fh, indent=1)
        print("%-7s: %d record(s)" % (sname, len(files)))
        print("        already carry docxml      : %d" % already)
        print("        on the engine in the tree : %d" % on_eng)
        print("        %s           : %d"
              % ("stamped now              " if not a.status else "would be stamped         ",
                 stamped))
        print("        no .docx in this build    : %d  (left alone, not a fact here)" % no_build)
        print("        on another engine         : %d  (left alone - nobody can say what they"
              " measured)" % no_engine)
        if bad:
            print("        unreadable                : %d" % bad)
        if no_build and not a.status:
            rc = 0
    return rc


if __name__ == "__main__":
    sys.exit(main())
