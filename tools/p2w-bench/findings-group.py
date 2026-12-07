#!/usr/bin/env python3
"""findings-group.py - collapse the FINDINGS backlog into the work it actually is.

WHY THIS EXISTS. Measured 07 Dec: the two FINDINGS trees hold 1137 files - 998 .md and 95 .patch -
and 789 of them reached the queue as individual rows. A fixer that opens them one at a time spends
three attempts each, which is 2,367 attempts, and its own prompt forbids taking a new class until the
list is empty. So the backlog stopped all work instead of feeding it.

THE BACKLOG IS NOT 789 JOBS. It is a few dozen defects that were each attacked from several angles
over several weeks, and the filenames say so once you strip the bookkeeping.

THREE RULES, EACH ONE EARNED BY A MEASUREMENT:

  1. STRIP THE BOOKKEEPING - the date, the clock, the short hash, the author role, the status word
     that was true on the day it was written, a trailing number. What is left is the defect.

  2. KEEP THE CLASS - 18_anything is 18_displacement, 04_anything is 04_chars_missing. A number is
     the class, not a prefix. Normalising the whole name instead gave 882 groups from 1092 files -
     fragmentation wearing the word grouping.

  3. FOLD ONLY WHAT HAS NO NAME OF ITS OWN. Coarsening alone gave 484 groups and 385 of them held one
     file, so a fold was added - but the first fold took ANYTHING small into its area, and "txt_header"
     went into "txt" and "02dec_t12" into "02dec". That is the failure this file exists to prevent,
     one level up: a bucket is not a defect. A key is folded ONLY when its second token carries no
     meaning - "txt_b", "txt_c", "02dec_arm" - and never when it names a defect - "txt_header",
     "txt_column", "18_displacement".

    python3 tools/p2w-bench/findings-group.py              # the groups, ranked
    python3 tools/p2w-bench/findings-group.py --json       # the same, for pending.py
    python3 tools/p2w-bench/findings-group.py --key <k>    # every file in one group
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FINDINGS = os.path.join(HERE, "FINDINGS")

_DATE = re.compile(r"[-_]\d{2}(?:NOV|DEC|JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT)\b", re.I)
_CLOCK = re.compile(r"[-_]\d{4}(?:\b|$)")
_HASH = re.compile(r"[-_][0-9a-f]{4,8}(?:\b|$)", re.I)
_ROLE = re.compile(r"[-_](?:fixer|agent|relay|subagent|f1x|worker)\b", re.I)
_NUMTAIL = re.compile(r"[-_]\d{2,3}(?:\b|$)")
_STATUS = re.compile(
    r"[-_](?:NOT[-_]LANDED|NOT[-_]LANDABLE|LANDED|FIXED|REFUTED|REVERTED|REGRESSES|"
    r"MEASURED|PARTIAL|ONLY|DONE|CLOSED|PARKED|SKIPPED|BLOCKED)\b", re.I)

_LAND_WORDS = ("land this", "apply this", "git apply", "apply the patch", "land the",
               "must land", "needs landing", "patch is ready", "patch verified")
_REFUTE_WORDS = ("refut", "not landable", "cannot land", "does not fire", "no discriminator")

_NUMBER_ALIAS = {
    "18": "18_displacement", "60": "60_text_column_right_edge", "32": "32_stroke_lines",
    "47": "47_margins", "59": "59_shape_anchor", "04": "04_chars_missing",
    "45": "45_char_accuracy", "13": "13_text_colours",
}

# RULE 3, WRITTEN DOWN: A SECOND TOKEN IS A NAME UNLESS IT IS ONE OF THESE.
#
# A one- or two-letter token, a bare number, a date fragment or a run id names nothing - "txt_b" and
# "02dec_arm" are the same investigation filed twice. Everything else names something and keeps its
# own group, because folding it would put two defects under one label.
_NO_NAME = re.compile(r"^(?:[a-z]{1,3}|\d{2,4}|t\d{2}|arm[abc]?|joint|revert|run\d*)$", re.I)


def _files():
    """Every finding file in both trees, as (dir, name). The same pair _findings() returns."""
    out = []
    for d in (FINDINGS, os.path.join(ROOT, "FINDINGS")):
        try:
            for f in os.listdir(d):
                if f.endswith((".md", ".patch")) and f != "README.md":
                    out.append((os.path.abspath(d), f))
        except Exception:
            pass
    return out


def normalise(name):
    """One defect's canonical key from any of the names it was written under."""
    s = name
    for ext in (".md", ".patch"):
        if s.endswith(ext):
            s = s[:-len(ext)]
    s = _DATE.sub("", s)
    s = _CLOCK.sub("", s)
    s = _HASH.sub("", s)
    s = _ROLE.sub("", s)
    s = _STATUS.sub("", s)
    s = _NUMTAIL.sub("", s)
    s = s.strip("-_ ")
    s = re.sub(r"[-_\s]+", "_", s).strip("_").lower()

    if s.isdigit():
        return _NUMBER_ALIAS.get(s, s)
    m = re.match(r"^(\d{2})_([a-z][a-z0-9]*)", s)
    if m:
        return _NUMBER_ALIAS.get(m.group(1), "%s_%s" % (m.group(1), m.group(2)))
    m = re.match(r"^txt_([a-z][a-z0-9]*)", s)
    if m:
        return "txt_%s" % m.group(1)
    parts = [x for x in s.split("_") if x]
    if not parts:
        return "unfiled"
    return "_".join(parts[:2])


def _absorb(tgt, src):
    """Move src's evidence into tgt. Nothing is dropped: files, patches and flags all travel."""
    tgt["items"] += src["items"]
    tgt["patches"] += src["patches"]
    tgt["landable"] = tgt["landable"] or src["landable"]
    tgt["refuted"] = tgt["refuted"] and src["refuted"]
    tgt["docs"] = set(tgt["docs"]) | set(src["docs"])
    tgt["files"].extend(src["files"])


def _foldable(key):
    """True when the key has no name of its own and may be folded into its area."""
    parts = key.split("_")
    if len(parts) < 2:
        return False
    return bool(_NO_NAME.match(parts[1]))


def build():
    """{key: {...}} - one entry per defect, with everything its files carry."""
    groups = {}
    for d, name in _files():
        key = normalise(name)
        try:
            body = open(os.path.join(d, name), encoding="utf-8", errors="replace").read()
        except Exception:
            body = ""
        low = body.lower()
        g = groups.setdefault(key, {"key": key, "items": 0, "patches": 0, "landable": False,
                                    "refuted": False, "docs": set(), "files": []})
        g["items"] += 1
        if name.endswith(".patch"):
            g["patches"] += 1
        if any(w in low for w in _LAND_WORDS):
            g["landable"] = True
        if any(w in low for w in _REFUTE_WORDS):
            g["refuted"] = True
        g["files"].append(name)
        for m in re.finditer(r"\b(\d{3}_[a-z0-9_]{3,60}|[a-z][a-z0-9]*(?:-[a-z0-9]+){2,})", body):
            g["docs"].add(m.group(1))

    # RULE 3 - FOLD ONLY WHAT HAS NO NAME OF ITS OWN.
    for key in list(groups):
        g = groups[key]
        if not _foldable(key):
            continue
        area = key.split("_")[0]
        if not area or area == key:
            continue
        tgt = groups.get(area)
        if tgt is None:
            groups[area] = {"key": area, "items": 0, "patches": 0, "landable": False,
                            "refuted": True, "docs": set(), "files": []}
            tgt = groups[area]
        _absorb(tgt, g)
        del groups[key]

    for g in groups.values():
        g["docs"] = sorted(g["docs"])[:12]
        g["files"] = sorted(g["files"])[:12]
        g["closed"] = g["refuted"] and not g["landable"]
    return groups


def ranked(groups):
    """Landable first, then size, then documents. A closed group sinks but is never dropped."""
    def k(g):
        return (0 if g["closed"] else 1,
                1 if g["landable"] else 0,
                g["patches"],
                g["items"],
                len(g["docs"]))
    return sorted(groups.values(), key=k, reverse=True)


def main(argv):
    groups = build()
    order = ranked(groups)

    if "--json" in argv:
        print(json.dumps({"total_groups": len(order),
                          "total_items": sum(g["items"] for g in order),
                          "groups": [{k: v for k, v in g.items() if k != "files"} for g in order]},
                         indent=1))
        return 0

    if "--key" in argv:
        want = argv[argv.index("--key") + 1]
        g = groups.get(want)
        if not g:
            print("no such group: %s" % want)
            return 1
        print("%s - %d items, %d patches, landable=%s, closed=%s"
              % (g["key"], g["items"], g["patches"], g["landable"], g["closed"]))
        for f in g["files"]:
            print("  %s" % f)
        return 0

    print("%d groups from %d files - the queue is this, not the file count"
          % (len(order), sum(g["items"] for g in order)))
    print("")
    for g in order[:40]:
        tag = "CLOSED " if g["closed"] else ("LAND   " if g["landable"] else "WORK   ")
        print("%s %-46s %3d items  %2d patch  %2d docs"
              % (tag, g["key"][:46], g["items"], g["patches"], len(g["docs"])))
    if len(order) > 40:
        print("... %d more groups" % (len(order) - 40))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
