#!/usr/bin/env python3
"""Which .docx did the last engine change actually touch?

WHY THIS EXISTS. An attempt costs a 54-minute Google restamp of all 213 documents, so a fixer slot
affords one attempt. Measured in FINDINGS/, an engine change touches a fraction of the corpus, not
all of it: 2 of 213 documents on one patch, 8 of 72 on another, 18 of 19 on a third. Re-measuring the
ones the bytes did not change cannot produce a different verdict - the source PDF is the same, the
.docx is the same, the instrument is the same, only the clock moved.

So the expensive half is spent on documents whose answer is already known, and that is the mechanical
reason 218 attempts produced 0 kept changes: each one could afford a single try.

  --record   after a corpus build: hash every .docx, diff against the previous manifest, write the
             changed list, and rotate the manifest forward. Cheap - a stat and a sha256 per file.
  --list     print the documents whose bytes changed since the last --record, one per line. A
             never-measured document is always included: no verdict is not "unchanged".
  --status   what the manifest holds and how stale it is.

The manifest is a fact about bytes, not a policy. A patch that changes 213 documents reports 213 and
nothing is skipped; a patch that changes 2 reports 2.
"""
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.environ.get("P2W_OUT") or "/scratch/work/p2w/out"
MANIFEST = os.path.join(ROOT, "benchmarks", "DOCX-HASHES.json")
CHANGED = os.path.join(ROOT, "benchmarks", "DOCX-CHANGED.json")
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")


def _sha(path):
    """sha256 of word/document.xml, NOT of the .docx file.

    A .docx IS NOT DETERMINISTIC AS A FILE. Measured 24 Nov: two conversions of the same PDF by the
    same engine produced different file hashes, and every part inside them was byte-identical - the
    difference is zip local-header timestamps. Hashing the whole file therefore reported all 213
    documents as changed after every rebuild, which is exactly what this tool exists to avoid.

    document.xml is the part the engine actually writes, and it is stable. That is what gets hashed.
    """
    import zipfile
    try:
        with zipfile.ZipFile(path) as z:
            data = z.read('word/document.xml')
    except Exception:
        return ''
    return hashlib.sha256(data).hexdigest()

def _now():
    out = {}
    try:
        names = sorted(os.listdir(CACHE))
    except OSError:
        return out
    for n in names:
        if n.endswith(".docx"):
            out[n[:-5]] = _sha(os.path.join(CACHE, n))
    return out


def _load(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return {}


def _measured(name):
    return os.path.exists(os.path.join(GVERIFY, name + ".json"))


def _verdict_engine(name):
    """Which engine the verdict on disk was measured with - None if there is no verdict.

    'Has a verdict' is not 'has a verdict on THIS engine'. Every document in the corpus has had a
    verdict since November, so a predicate that asks only whether the file exists is True for all
    214 documents no matter what the engine in the tree is, and a guard built on it never fires.
    """
    try:
        return json.load(open(os.path.join(GVERIFY, name + ".json"), encoding="utf-8")).get("engine")
    except Exception:
        return None


def _verdict_current(name, cur):
    """Is there a verdict on disk that describes the bytes this build emits?

    THE ENGINE STAMP IS A COARSE KEY FOR THIS QUESTION. A verdict is a fact about the `.docx` that
    was uploaded and about the source PDF, so an engine change that leaves a document's
    `word/document.xml` byte-identical cannot invalidate it - and `record()` below hashes exactly
    that quantity, so it already knows which documents moved. The stamp moves when ANY engine file
    changes, which is a different question, and answering it instead refused to record a manifest
    on 16 Dec for 9 documents whose verdicts were taken on the same bytes the build emits now.

    Same rule, same reason, same field as `gverify._record_current`: the engine stamp, or the
    `docxml` hash the verdict carries. A verdict with neither stays unknown.
    """
    if cur is not None and _verdict_engine(name) == cur:
        return True
    try:
        d = json.load(open(os.path.join(GVERIFY, name + ".json"), encoding="utf-8"))
    except Exception:
        return False
    was = d.get("docxml")
    if not was:
        return False
    now = _sha(os.path.join(CACHE, name + ".docx"))
    return bool(now) and now == was


def _current_engine():
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import regress
        return regress.engine_fingerprint("docx")
    except Exception:
        return None


def record(quiet=False, force=False):
    now = _now()
    if not now:
        print("  no .docx in %s - nothing to record" % CACHE)
        return 3
    # REFUSE TO ROTATE PAST A CHANGED LIST NOBODY HAS MEASURED. --record diffs the build against
    # the manifest and then rotates that manifest forward. If the changed list it just wrote has
    # not been scored yet, a second --record compares the new bytes WITH THEMSELVES and reports
    # "0 changed - the engine did not move a single document" for an engine that did move them.
    # Measured 30 Nov: 51 documents reported changed, then 0 on the very next call, one command
    # later. The consumer (p2w.py CHANGED_ONLY) reads CHANGED.json, so rotating it away before it
    # is scored turns the shortcut into a way to publish old numbers under a new engine id.
    prev_changed = _load(CHANGED)
    cur = _current_engine()
    pending = [n for n in (prev_changed.get("todo") or [])
               if cur is None or not _verdict_current(n, cur)]
    if pending and not force:
        print("  REFUSED to record: %d document(s) are listed as changed and have no verdict on"
              % len(pending))
        print("  engine %s - their verdict, if any, is from an older engine." % cur)
        print("  Recording now rotates the manifest past them; the next --record would compare the")
        print("  new bytes with themselves and report '0 changed' for an engine that moved them.")
        print("  Score them first (score-slice.py), then --record. --force records anyway.")
        return 4
    before = _load(MANIFEST)
    prev = before.get("docx") or {}
    changed = [n for n, h in now.items() if prev.get(n) != h]
    # A document with no verdict is work even when its bytes did not move: it has never been asked.
    unmeasured = [n for n in now if not _measured(n)]
    todo = sorted(set(changed) | set(unmeasured))
    json.dump({"docx": now, "at": time.strftime("%Y-%m-%dT%H:%M:%S")},
              open(MANIFEST, "w", encoding="utf-8"), indent=0)
    json.dump({"changed": sorted(changed), "unmeasured": sorted(unmeasured),
               "todo": todo, "of": len(now), "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
               # THE STAMP OF THE BUILD THIS LIST DESCRIBES, WRITTEN WITH THE LIST.
               # `regress.unchanged_bytes_set()` refuses a list that carries none ("it cannot say
               # which build it describes"), so a list written by this tool was unusable by the
               # gate that exists to consume it - measured 16 Dec: --record wrote a manifest, the
               # gate answered "carries no engine stamp" and ran every table clause, and the four
               # instrument-drift rows it was built to excuse were refused again. The gate's own
               # field, written by the tool that produces the list.
               "engine": cur or ""},
              open(CHANGED, "w", encoding="utf-8"), indent=0)
    if not quiet:
        print("  %d .docx recorded: %d changed since the last record, %d never measured, %d to measure"
              % (len(now), len(changed), len(unmeasured), len(todo)))
        if prev and not changed:
            print("  the engine did not move a single document - nothing needs re-measuring")
    return 0


def listing():
    d = _load(CHANGED)
    if not d:
        print("  no changed list - run --record after a corpus build", file=sys.stderr)
        return 3
    for n in d.get("todo") or []:
        print(n)
    return 0


def status():
    m, c = _load(MANIFEST), _load(CHANGED)
    print("  manifest     : %d documents, recorded %s" % (len(m.get("docx") or {}), m.get("at") or "never"))
    print("  changed list : %d of %d, at %s" % (len(c.get("todo") or []), c.get("of") or 0, c.get("at") or "never"))
    # `changed` IS A COUNT, NOT A LIST. record() writes it as an int, so len() on it raised
    # TypeError: object of type 'int' has no len() - measured 18 Dec, `--status` died on every
    # call and printed two of its four lines before the traceback. A status command that crashes
    # is worse than no status command: the reader sees the manifest line, assumes the rest is
    # empty, and never learns how many documents actually moved.
    _ch = c.get("changed")
    _ch = _ch if isinstance(_ch, int) else len(_ch or [])
    _un = c.get("unmeasured")
    _un = _un if isinstance(_un, int) else len(_un or [])
    print("  changed      : %d" % _ch)
    print("  never measured: %d" % _un)
    return 0


def main(argv):
    if "--record" in argv:
        return record("-q" in argv, force="--force" in argv)
    if "--list" in argv:
        return listing()
    if "--status" in argv:
        return status()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
