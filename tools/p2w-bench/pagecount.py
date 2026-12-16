#!/usr/bin/env python3
"""pagecount.py - the page-delta table for every refused document. THE INSTRUMENT STAGE A LACKED.

WHY THIS EXISTS. STAGE A is "Google refusals zero AND LibreOffice refusals zero", and the only row
a run may take while either is above zero is `[page-count]`. Until this file there was no command
that printed the thing that work needs: which documents are refused, by how many pages, on which
renderer, and what sits on the surplus page. Every run re-derived it by hand from
`benchmarks/gverify/*.json` with an ad-hoc `python3 - <<EOF`, which means every run's table was
slightly different and none of them was reproducible. Found on 11 Dec: `gverify.py --report` prints
only the aggregate ("23 refused (page count)"), and `skip.py`, `progress.py`, `cronreport.py` and
`regress.py` all SKIP a refused document rather than print it.

WHAT IT READS. Nothing is measured here and nothing is written. It reads the two stores the
measurement already wrote:

    benchmarks/gverify/<doc>.json      the Google leg  (status page_count_refused, pages, want)
    benchmarks/gverify-lo/<doc>.json   the LibreOffice leg (checks.01_page_count render/want)

A row whose store says it was measured on an engine other than the one in the tree is marked
`stale`, because a refusal on an engine nobody is running is not a refusal - the same rule
`pending.py` applies.

USAGE
    python3 tools/p2w-bench/pagecount.py                # both renderers, refused documents only
    python3 tools/p2w-bench/pagecount.py --all          # every document with a page count
    python3 tools/p2w-bench/pagecount.py --json out.json
    python3 tools/p2w-bench/pagecount.py --google-only  # just the 19 that LO renders correctly
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
G = os.path.join(REPO, "benchmarks", "gverify")
L = os.path.join(REPO, "benchmarks", "gverify-lo")


def tree_engine():
    """The engine the corpus would be built with right now - THE SAME QUANTITY THE STORE IS
    STAMPED WITH.

    Not `git log -1 --format=%h -- engine/`. The store is stamped with
    `regress.engine_fingerprint("docx")` - a sha256 of every engine .java the .docx pipeline
    reads - and a commit abbreviation matches none of them, so a first draft of this tool marked
    all 26 refused rows `stale` against an engine that was in fact current. Same defect
    gverify.py:_engine_now() documents at length.
    """
    try:
        sys.path.insert(0, HERE)
        import regress
        return regress.engine_fingerprint("docx") or ""
    except Exception:
        return ""


def body_matches(name, docxml):
    """Is this record's word/document.xml the hash the corpus in the cache emits for it?

    The corpus stamp records one body hash per document. A record carrying that hash describes
    the same .docx this build writes, whatever engine stamp it also carries - and a page count
    belongs to the .docx. Missing stamp or missing hash answers False, so the caller keeps the
    old, stricter verdict rather than inventing a current one.
    """
    if not docxml:
        return False
    try:
        with open("/scratch/work/p2w/.stamp", encoding="utf-8") as f:
            bodies = (json.load(f) or {}).get("bodies") or {}
    except Exception:
        return False
    want = bodies.get(name)
    return bool(want) and str(want) == str(docxml)


def load(d, name):
    try:
        with open(os.path.join(d, name + ".json"), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def google_pages(rec):
    """(rendered, source, refused) for the Google leg."""
    if not rec:
        return None, None, False
    if rec.get("status") == "page_count_refused":
        return rec.get("pages"), rec.get("want"), True
    chk = rec.get("checks")
    chk = (chk or {}).get("01_page_count") if isinstance(chk, dict) else None
    if chk:
        return chk.get("render"), chk.get("source"), False
    return rec.get("pages"), rec.get("want"), False


def lo_pages(rec):
    """(rendered, source, refused) for the LibreOffice leg."""
    if not rec:
        return None, None, False
    if rec.get("status") == "page_count_refused":
        return rec.get("pages"), rec.get("want"), True
    chk = rec.get("checks")
    chk = (chk or {}).get("01_page_count") if isinstance(chk, dict) else None
    if chk:
        return chk.get("render"), chk.get("source"), False
    return rec.get("pages"), rec.get("want"), False


def census(rec):
    """What sits on the surplus page, if the Google leg recorded a census."""
    ex = (rec or {}).get("extra_pages")
    if not ex:
        return ""
    if isinstance(ex, list):
        bits = []
        for p in ex:
            if isinstance(p, dict):
                bits.append("p%s:%sw/%sdraw/%simg" % (p.get("page") or p.get("n") or "?",
                                                      p.get("words", "?"), p.get("drawings", "?"),
                                                      p.get("images", "?")))
            else:
                bits.append(str(p))
        return " ".join(bits)
    return str(ex)


def main(argv):
    show_all = "--all" in argv
    only_g = "--google-only" in argv
    eng = tree_engine()
    names = set()
    for d in (G, L):
        if os.path.isdir(d):
            names.update(n[:-5] for n in os.listdir(d) if n.endswith(".json"))
    rows = []
    for n in sorted(names):
        gr, lr = load(G, n), load(L, n)
        gp, gs, gref = google_pages(gr)
        lp, ls, lref = lo_pages(lr)
        if not show_all and not (gref or lref):
            continue
        if only_g and not (gref and not lref):
            continue
        stale = ""
        for rec in (gr, lr):
            e = (rec or {}).get("engine")
            if e and eng and str(e)[:12] != str(eng)[:12]:
                # A record whose word/document.xml is the hash THIS build emits describes the
                # same document, and a page count is a property of the document, not of the
                # source that produced it. gverify.py --report has said so since 11 Dec ("the
                # rest are current because their word/document.xml is the hash this build
                # emits"); this table was contradicting it.
                #
                # Measured 16 Dec: all nine refusals carry engine 7cef7b3b4a2da27c and docxml
                # a553f8f6e3cd... on 300_prescription_rx, and the tree build of that document
                # hashes to a553f8f6e3cd... - byte-identical. This table called all nine STALE,
                # which tells a run to re-measure documents it has already measured.
                if not body_matches(n, (rec or {}).get("docxml")):
                    stale = "stale"
        rows.append({"document": n, "source": gs if gs is not None else ls,
                     "google": gp, "google_refused": gref,
                     "lo": lp, "lo_refused": lref,
                     "surplus": census(gr), "stale": stale})
    if "--json" in argv:
        out = argv[argv.index("--json") + 1]
        with open(out, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=1)
        print("wrote %s (%d rows)" % (out, len(rows)))
    g_ref = sum(1 for r in rows if r["google_refused"])
    l_ref = sum(1 for r in rows if r["lo_refused"])
    both = sum(1 for r in rows if r["google_refused"] and r["lo_refused"])
    print("engine in the tree: %s" % (eng or "unknown"))
    print("%-42s %6s %6s %6s %6s %s" % ("document", "src", "google", "lo", "delta", "surplus page"))
    print("-" * 110)
    for r in rows:
        g = r["google"]
        d = "" if (g is None or r["source"] is None) else "%+d" % (g - r["source"])
        flags = []
        if r["google_refused"]:
            flags.append("G-REFUSED")
        if r["lo_refused"]:
            flags.append("LO-REFUSED")
        if r["stale"]:
            flags.append("STALE")
        print("%-42s %6s %6s %6s %6s %s %s"
              % (r["document"], r["source"], g, r["lo"], d, r["surplus"], " ".join(flags)))
    print("-" * 110)
    print("Google refused %d, LibreOffice refused %d, refused by both %d, Google-only %d"
          % (g_ref, l_ref, both, g_ref - both))
    print("STAGE A ends when both of the first two numbers are 0.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
