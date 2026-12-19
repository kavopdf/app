#!/usr/bin/env python3
"""gpagecarry.py - carry a MEASURED Google page count onto the engine in the tree, on a byte proof.

WHY THIS EXISTS. `benchmarks/GOOGLE-PAGES.json` holds a real Google Docs page count for all 244
corpus documents, measured on engine `cc26032089ec6e51` on 17 Dec, and each row carries the
`docx_content_sha256` of the .docx Google was given. The store in `benchmarks/gverify/` holds a
verdict per document but, until 19 Dec, no page number for any document that PASSED the page count
- only a refusal recorded one. So `gverify.py --report` printed

    0 of 244 row(s) carry a page number at all

and then, correctly, refused to call that zero a result:

    GOOGLE PAGE COUNT IS NOT ZERO, IT IS UNKNOWN: 244 of 244 Google row(s) carry no page number

That is the same disease OWNERSHIP 4b names: a number that cannot describe the engine in the tree.
The fix is not to re-render 244 documents in Google (~1000 Drive calls, several runs) when the
bytes that were measured are still the bytes this engine emits.

WHAT IT PROVES. `gpage.content_sha256` is sha256 over the sorted list of (entry name, sha256 of the
entry's bytes) - every zip entry, no entry excluded, zip metadata deliberately excluded because a
zip stores an mtime per entry. Identical hash therefore means identical decompressed content in
every entry, including word/document.xml and styles.xml. The render that was measured is the render
this engine makes, so the page count is true of this engine.

WHAT IT WILL NOT DO.
  * It never changes a verdict - not `status`, not `passed`, not `total`, not `failed`.
  * It refuses a document whose .docx is not proven identical, and names it as needing measurement.
  * It refuses a row whose hash is null on either side: a null hash matching a null hash is not a
    proof, it is two absences.
  * It refuses to carry a REFUSAL onto a row the store calls `ok`. A refusal carried in would
    change a verdict, and a document whose bytes are identical but whose recorded verdicts disagree
    is a conflict for a measurement to settle, not for this tool to overwrite.
  * It leaves a trail in the row: `page_from`, `page_proof`, `page_at`, so a carried page count can
    never be read as a fresh render.

USAGE
    python3 tools/p2w-bench/gpagecarry.py                    # report only
    python3 tools/p2w-bench/gpagecarry.py --write            # carry the proven rows
    python3 tools/p2w-bench/gpagecarry.py --out DIR --store DIR

EXIT 0 carried or nothing to do | 2 bad input
"""
import argparse
import glob
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", default=os.path.join(ROOT, "benchmarks", "GOOGLE-PAGES.json"))
    ap.add_argument("--out", default="/scratch/work/p2w/out",
                    help="directory holding the .docx this tree builds")
    ap.add_argument("--store", default=os.path.join(ROOT, "benchmarks", "gverify"))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    if not os.path.exists(a.pages):
        print("no page table at %s" % a.pages, file=sys.stderr)
        return 2
    if not os.path.isdir(a.out):
        print("no conversion directory at %s" % a.out, file=sys.stderr)
        return 2

    try:
        import gpage
    except Exception as ex:
        print("cannot import gpage (the owner of content_sha256): %s" % ex, file=sys.stderr)
        return 2

    table = json.load(open(a.pages, encoding="utf-8"))
    rows = table.get("rows") or {}
    from_engine = table.get("engine")
    print("page table : %s" % a.pages)
    print("  measured on engine %s at %s, %d row(s), release %s"
          % (from_engine, table.get("measured_at"), len(rows), table.get("release")))

    carried, already, moved, conflict, nullhash, norec = [], [], [], [], [], []
    for name in sorted(rows):
        rec_pages = rows[name]
        store_p = os.path.join(a.store, name + ".json")
        if not os.path.exists(store_p):
            norec.append(name)
            continue
        try:
            store = json.load(open(store_p, encoding="utf-8"))
        except Exception:
            norec.append(name)
            continue

        # ALREADY HAS A PAGE NUMBER - from a refusal or from a fresh render. Nothing to carry.
        if store.get("pages") is not None and store.get("want") is not None:
            already.append(name)
            continue
        # A ROW THE STORE CALLS REFUSED KEEPS ITS OWN NUMBERS.
        if store.get("status") == "page_count_refused":
            already.append(name)
            continue

        docx = os.path.join(a.out, name + ".docx")
        if not os.path.exists(docx):
            moved.append(name)
            continue
        try:
            now_sha = gpage.content_sha256(open(docx, "rb").read())
        except Exception:
            moved.append(name)
            continue
        was_sha = rec_pages.get("docx_content_sha256")
        if not now_sha or not was_sha:
            nullhash.append(name)
            continue
        if now_sha != was_sha:
            moved.append(name)
            continue

        want = rec_pages.get("source")
        got = rec_pages.get("google")
        if not isinstance(want, int) or not isinstance(got, int):
            nullhash.append(name)
            continue
        if rec_pages.get("refused"):
            # Identical bytes, but the measurement refused. The store says `ok`. A verdict may not
            # be changed here - name it and let a measurement settle it.
            conflict.append(name)
            continue

        store["want"] = want
        store["pages"] = got
        store["page_from"] = from_engine
        store["page_proof"] = ("gpagecarry.py: content_sha256 of this document's .docx is identical "
                               "to the bytes Google rendered on %s, so the page count %d of %d is "
                               "true of this engine" % (from_engine, got, want))
        store["page_at"] = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())
        if a.write:
            tmp = store_p + ".tmp"
            json.dump(store, open(tmp, "w", encoding="utf-8"), indent=1, sort_keys=True)
            os.replace(tmp, store_p)
        carried.append(name)

    print("  carried (page count proven on identical entry content) : %d" % len(carried))
    print("  already had a page number                             : %d" % len(already))
    print("  NOT carried - .docx changed, needs a Google measurement: %d" % len(moved))
    print("  NOT carried - null hash on one side                   : %d" % len(nullhash))
    print("  NOT carried - refusal on identical bytes (CONFLICT)    : %d" % len(conflict))
    print("  NOT carried - no store row                            : %d" % len(norec))
    for label, names in (("CONFLICT", conflict), ("NULLHASH", nullhash),
                         ("NEEDS-MEASUREMENT", moved), ("NO-STORE-ROW", norec)):
        if names:
            print("  %s: %s" % (label, ", ".join(names)))
    if not a.write:
        print("report only - pass --write to carry the %d proven page count(s)" % len(carried))
    return 0


if __name__ == "__main__":
    sys.exit(main())
