#!/usr/bin/env python3
"""pagecount-fix.py - correct a Google page count in the store FROM A NAMED RENDER, with its
provenance written beside it.

WHY THIS EXISTS. `benchmarks/gverify/<doc>.json` carries `pages` (what Google rendered) and
`want` (the source's page count). `gverify.py --plan` will not re-measure a refusal while its
record's engine is the engine in the tree, so a refusal's page count is frozen the moment it is
written - including when the number written was not the tree's.

Measured 13 Dec, on engine `a8562a56bb5e7cb3`. Three of the sixteen Google refusals carried a
page count that a fresh unique-name render contradicts, and all three were OVERSTATED:

    document                                  source   store   fresh (gpage.py, unique names)
    041122-Account_Opening_Form                    9      14      12
    Account_Opening_Form_Fillable_filled           9      14      12
    Prakashan_Print_Fidelity_Handbook             10      19      13

The other thirteen agreed exactly, which is what makes the three a defect and not an instrument
disagreement. 14/14/19 are the numbers the *box-charge variant* renders (the arm reverted on
13 Dec); 12/12/13 are HEAD's. The three rows were written by a run that measured a variant build
under a stem the staging folder already held, which is the `fs[0]` defect `gpage.py` was written
to remove.

WHY A TOOL AND NOT A HAND EDIT. A page count written by hand is a number nobody can reproduce.
This refuses to write anything unless it is handed a render, names the instrument in the record,
and keeps every other field byte-for-byte. It cannot turn a refusal into a pass: a corrected
count that would equal `want` is REFUSED here, because a document that now fits has to go through
`gverify.py --collect` and be scored on all 42 checks, not have one number patched.

USAGE
    python3 tools/p2w-bench/pagecount-fix.py --render g_head.json --instrument "gpage.py --tag
        p2w-relay-hd-13dec --suffix relayhd1" [--dry-run]

    --render      a {stem: pages} JSON, as gpage.py --json writes it
    --instrument  the exact command that produced it; stored in the record
    --measured-at YYYY-MM-DD
                  the day the render was taken; default today
    --dry-run     print what would change, write nothing

Exit 0 wrote (or would write) at least one correction | 1 nothing to do | 2 refused
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
STORE = os.path.join(REPO, "benchmarks", "gverify")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--render", required=True)
    ap.add_argument("--instrument", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--measured-at", default=None,
                    help="YYYY-MM-DD the render was actually taken (default: today)")
    a = ap.parse_args(argv)

    try:
        with open(a.render, encoding="utf-8") as f:
            render = json.load(f)
    except Exception as e:
        print("cannot read %s: %s" % (a.render, e))
        return 2
    if not isinstance(render, dict) or not render:
        print("%s is not a {stem: pages} map" % a.render)
        return 2

    changed = 0
    for name, pages in sorted(render.items()):
        path = os.path.join(STORE, name + ".json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            rec = json.load(f)
        if rec.get("status") != "page_count_refused":
            continue
        old = rec.get("pages")
        want = rec.get("want")
        try:
            pages = int(pages)
        except (TypeError, ValueError):
            print("%-45s REFUSED - render value %r is not a page count" % (name, pages))
            continue
        if pages == old:
            continue
        if want is not None and pages == int(want):
            # A DOCUMENT THAT NOW FITS IS NOT A CORRECTED NUMBER, IT IS A NEW VERDICT.
            print("%-45s REFUSED - render says %d = source %s, so this document is not refused "
                  "any more; re-measure it with gverify.py, do not patch the count"
                  % (name, pages, want))
            continue
        print("%-45s pages %s -> %d   (source %s, %s)"
              % (name, old, pages, want, "would write" if a.dry_run else "corrected"))
        if not a.dry_run:
            rec["pages"] = pages
            rec["pages_previous"] = old
            rec["pages_measured_by"] = a.instrument
            # THE DATE IS THE DAY THE RENDER WAS TAKEN, NOT THE DAY THIS TOOL WAS WRITTEN.
            #
            # This was the literal "2026-12-13" - the date of the run that wrote the tool - so a
            # correction made on any later day carried a false measurement date, and the record
            # that exists to say when a number was verified said the wrong day. Measured 15 Dec:
            # the store's three Account/Prakashan rows were re-measured twice on the tree engine
            # 574f5e4b1eddaf85 and would have been stamped 13 Dec.
            #
            # --measured-at lets the caller name the render's own date (the run may be correcting a
            # render it took earlier in the same slot); the default is today, because a correction
            # written now was measured now unless the caller says otherwise.
            rec["pages_measured_at"] = a.measured_at or time.strftime("%Y-%m-%d")
            with open(path, "w", encoding="utf-8") as f:
                json.dump(rec, f, indent=1, sort_keys=True)
        changed += 1

    if not changed:
        print("nothing to correct - every refused row in the store agrees with this render")
        return 1
    print("%d row(s) %s" % (changed, "would be corrected" if a.dry_run else "corrected"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
