#!/usr/bin/env python3
"""gpage-record.py - write a measured Google page count into the verdict store.

WHY THIS EXISTS. `gpage-all.py` measures the Google page count of a whole corpus leg and writes it
to a JSONL. Nothing consumed that JSONL. So the measurement existed and the store never heard about
it, and `gverify.py --report` went on printing

    0 of 244 row(s) carry a page number at all

over a run that had just measured all 244. Measured 19 Dec 2026: the store held a verdict for every
document and a page number for none, GOOGLE-PAGES.json held a page number for every document and no
consumer, and the two files described the same corpus while telling a reader two different things.
That gap is the mechanical reason the Google half is permanently behind: the leg runs, the number
lands in a file nobody reads.

WHAT IT WRITES. `want` (the source PDF's page count) and `pages` (what Google rendered), plus the
provenance that makes the pair attributable: `page_engine`, `page_at`, `page_sha` (the
`docx_content_sha256` of the .docx that was uploaded).

WHAT IT WILL NOT DO.
  * It never changes `passed`, `total` or `failed`. Those are the 42 checks and this tool knows
    nothing about them.
  * It refuses a row whose recorded `docx_content_sha256` does not match the .docx this tree builds.
    A page count attached to bytes that no longer exist is the exact defect `grestamp.py` exists to
    prevent, and this tool must not recreate it.
  * It refuses a row the store calls `page_count_refused` unless the fresh render agrees with the
    source, and it refuses a row with no store record - a page count is not a document verdict.
  * On a genuine refusal it does what `gverify.py` does and no more: `status` becomes
    `page_count_refused`, the old score is kept under `superseded`, and the numbers are recorded.

USAGE
    python3 tools/p2w-bench/gpage-record.py --jsonl /scratch/work/pc33-pages.jsonl \
            --engine 76ea28c21e01ef34 --corpus /scratch/work/p2w/corpus --out /scratch/work/p2w/out
    python3 tools/p2w-bench/gpage-record.py --jsonl F --write

EXIT 0 recorded or nothing to do | 2 bad input
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jsonl", required=True, help="a gpage-all.py / gpage.py leg output")
    ap.add_argument("--corpus", default="/scratch/work/p2w/corpus")
    ap.add_argument("--out", default="/scratch/work/p2w/out")
    ap.add_argument("--store", default=os.path.join(ROOT, "benchmarks", "gverify"))
    ap.add_argument("--engine", default=None,
                    help="the engine the .docx were built by; defaults to the tree's")
    ap.add_argument("--asset-dir", default=None,
                    help="a directory holding the release assets the leg uploaded. Required when "
                         "the leg recorded a null docx_content_sha256, which happens when the "
                         "measurement pod cannot GET github.com to hash the asset itself while "
                         "Drive can still fetch it server-side. The asset's bytes are then hashed "
                         "from the download, and must still equal the .docx this tree builds.")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    if not os.path.exists(a.jsonl):
        print("no leg output at %s" % a.jsonl, file=sys.stderr)
        return 2
    try:
        import gpage
        import pymupdf
    except Exception as ex:
        print("missing library: %s" % ex, file=sys.stderr)
        return 2

    engine = a.engine
    if not engine:
        try:
            import regress
            engine = regress.engine_fingerprint("docx")
        except Exception as ex:
            print("cannot compute the tree engine (pass --engine): %s" % ex, file=sys.stderr)
            return 2

    # ONE ROW PER STEM, LAST MEASUREMENT WINS - a leg appends, and a retry is a better answer.
    got = {}
    for line in open(a.jsonl, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("stem") and d.get("pages"):
            got[d["stem"]] = d

    recorded, clean, refused, mismatch, nostore, nosrc = [], [], [], [], [], []
    for stem in sorted(got):
        d = got[stem]
        store_p = os.path.join(a.store, stem + ".json")
        if not os.path.exists(store_p):
            nostore.append(stem)
            continue
        try:
            store = json.load(open(store_p, encoding="utf-8"))
        except Exception:
            nostore.append(stem)
            continue

        # PROVENANCE: the page count must describe the .docx this tree builds.
        docx = os.path.join(a.out, stem + ".docx")
        if not os.path.exists(docx):
            mismatch.append(stem)
            continue
        try:
            now_sha = gpage.content_sha256(open(docx, "rb").read())
        except Exception:
            mismatch.append(stem)
            continue
        # THE INPUT'S OWN HASH, WHICH THE LEG COULD NOT ALWAYS TAKE. gpage.py hashes the asset by
        # GETting it; when the pod's proxy refuses that GET while Drive still fetches the same URL
        # server-side, the leg records `docx_content_sha256: null` and still measures a real page
        # count. A null is not a proof and must never be compared to a null - so the asset is hashed
        # from a local download of the release instead, and that hash must still equal the .docx
        # this tree builds. If the leg DID record a hash, the two must agree.
        leg_sha = d.get("docx_content_sha256")
        asset_sha = None
        if a.asset_dir:
            asset = os.path.join(a.asset_dir, stem + ".docx")
            if os.path.exists(asset):
                try:
                    asset_sha = gpage.content_sha256(open(asset, "rb").read())
                except Exception:
                    asset_sha = None
        if leg_sha and asset_sha and leg_sha != asset_sha:
            mismatch.append(stem + " (leg hash != asset hash)")
            continue
        input_sha = leg_sha or asset_sha
        if not now_sha or not input_sha or now_sha != input_sha:
            mismatch.append(stem)
            continue

        src = os.path.join(a.corpus, stem + ".pdf")
        if not os.path.exists(src):
            nosrc.append(stem)
            continue
        doc = pymupdf.open(src)
        want = doc.page_count
        doc.close()
        pages = d["pages"]

        store["want"] = want
        store["pages"] = pages
        store["page_engine"] = engine
        store["page_at"] = time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())
        store["page_sha"] = input_sha
        if pages == want:
            clean.append(stem)
        else:
            refused.append("%s (%d -> %d)" % (stem, want, pages))
            # A REFUSAL MUST NOT DESTROY A SCORE - the same rule gverify.py learned on 07 Dec.
            if store.get("status") != "page_count_refused" and isinstance(store.get("failed"), list):
                store["superseded"] = {k: store.get(k) for k in
                                       ("status", "passed", "total", "failed", "at")}
            store["status"] = "page_count_refused"

        if a.write:
            tmp = store_p + ".tmp"
            json.dump(store, open(tmp, "w", encoding="utf-8"), indent=1, sort_keys=True)
            os.replace(tmp, store_p)
        recorded.append(stem)

    print("leg          : %s (%d measured stem(s))" % (a.jsonl, len(got)))
    print("engine       : %s" % engine)
    print("  recorded      : %d" % len(recorded))
    print("  page count ok : %d" % len(clean))
    print("  REFUSED       : %d" % len(refused))
    print("  .docx moved since the leg (not recorded): %d" % len(mismatch))
    print("  no store row  : %d" % len(nostore))
    print("  no source pdf : %d" % len(nosrc))
    for label, names in (("REFUSED", refused), ("DOCX-MOVED", mismatch),
                         ("NO-STORE-ROW", nostore), ("NO-SOURCE", nosrc)):
        if names:
            print("  %s: %s" % (label, ", ".join(names)))
    if not a.write:
        print("report only - pass --write to record %d page count(s)" % len(recorded))
    return 0


if __name__ == "__main__":
    sys.exit(main())
