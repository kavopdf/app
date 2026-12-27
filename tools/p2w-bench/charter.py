#!/usr/bin/env python3
"""charter.py - keep the numbers in FIXER-BRIEF's CHARTER measured, not remembered.

WHY THIS EXISTS

The charter at the top of FIXER-BRIEF.md is the goal every fixer run is aimed at. Its three
lines carried literal numbers:

    corpus      213 PDFs
    today       6 clean of 192 scored in Google;  186 clean of 213 in txt
    the gap     186 documents, and they are the reason this exists

Nothing in this repository writes those numbers, and nothing checks them. They were true on
about 20 Nov and they were still being printed on 28 Nov, eight days and two engines later.
Measured on 28 Nov 2026, from the committed stores:

    charter said   6 clean of 192 scored in Google  ->  real 49 clean of 206 scored
    charter said 186 clean of 213 in txt            ->  real 209 clean of 214
    charter said 213 PDFs                           ->  real 214

So the document that tells a run what it is for understated the Google half by 43 documents
and the txt half by 23, in the direction that makes the work look hopeless. A run that reads
"6 clean of 192" plans differently from one that reads "49 of 206" - and the second number is
the one the stores hold. This is the same failure the .txt half already had a rule about:
a number that cannot move cannot show progress, and a number nobody recomputes cannot move.

WHAT IT DOES

Reads the two committed stores - benchmarks/gverify/*.json (the Google half) and
tools/p2w-bench/txt/RANKING-TXT.csv (the .txt half) - and rewrites the three charter lines in
place. Both stores are committed, so this runs on a cold pod with no corpus and no renderer.

    python3 tools/p2w-bench/charter.py            # print what it would write, change nothing
    python3 tools/p2w-bench/charter.py --write    # rewrite the charter lines
    python3 tools/p2w-bench/charter.py --check    # exit 1 if the charter disagrees with the stores

The definitions are the ones the rest of the bench already uses, not new ones:
  * a Google document is SCORED when its record's status is "ok" - a page_count_refused record
    has not been compared line by line and is not a pass (report.py: "Not scored - page count
    did not match").
  * a Google document is CLEAN when every check that applied to it passed, i.e. its `failed`
    list is empty. That is the same rule report.py's "Fixed - Google, every applicable check"
    row counts, so the two agree by construction and a disagreement is a bug in one of them.
  * a .txt document is CLEAN when `failed` is 0 in RANKING-TXT.csv, which is what step_txt.py
    prints ("214 scored, 5 failing, 209 clean").

--check is the half that stops this from going stale again: wire it into any run and a charter
that has drifted from the stores becomes a refused step rather than a paragraph nobody reads.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BRIEF = os.path.join(HERE, "FIXER-BRIEF.md")
GV = os.path.join(ROOT, "benchmarks", "gverify")
TXT = os.path.join(HERE, "txt", "RANKING-TXT.csv")

# The three lines are rewritten as a block. The anchor is the `corpus` line's leading
# whitespace and word, which is unique in the file; everything between it and `the gap` is
# replaced, so a run that edits the prose around them does not break this.
BLOCK = re.compile(
    r"(?m)^(?P<ind>[ \t]*)corpus[ \t]+[^\n]*\n"
    r"(?P=ind)today[ \t]+[^\n]*\n"
    r"(?P=ind)the gap[ \t]+[^\n]*$"
)


def google():
    """(clean, scored, refused, total) from the committed Google store."""
    # A GOOGLE COUNT IS ONLY THIS ENGINE'S IF THE RECORD WAS WRITTEN ON THIS ENGINE.
    #
    # This counted every record whatever engine wrote it, so the charter read "0 clean of 54
    # scored in Google" on 08 Dec while the tree engine was cf218caa and 0 of the 244 records
    # carried it. The 54 were measured on code the tree no longer contains, and a charter that
    # says 54 scored plans differently from one that says 0.
    try:
        import sys as _sys
        _sys.path.insert(0, HERE)
        import regress as _rg
        _now = _rg.engine_fingerprint("docx")
    except Exception:
        _now = ""
    scored = clean = refused = 0
    names = set()
    for f in glob.glob(os.path.join(GV, "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        names.add(d.get("name") or d.get("document") or os.path.basename(f)[:-5])
        # TWO RECORD SCHEMAS, ONE STORE. 49 of the 244 records key the document as "document" and
        # carry "ok": true/false with no "status" key at all; this test read them as REFUSED and
        # dropped them from both halves of the line every run reads first. Measured 04 Dec: the
        # charter said 57 clean of 187 scored while the store held 71 clean of 236 scored - 14
        # documents that pass every check they were offered, reported as missing data. Same defect,
        # same fix, as report.py's _scored().
        if d.get("status") == "page_count_refused":
            refused += 1
            continue
        if not isinstance(d.get("failed"), list):
            refused += 1
            continue
        # A VERDICT ON THE SAME BYTES IS CURRENT ON THIS ENGINE - the rule gverify.py:380
        # (`_record_current`) already applies to --report, and this line did not.
        #
        # Measured 27 Dec 2026, this run: the font attempt 6 moved word/document.xml on 6 of 244
        # documents (the six eq-*), and this test dropped the other 238 records because their
        # `engine` field names the engine that measured them - so `charter.py --write` put
        # "today 0 clean of 6 scored in Google" at the top of FIXER-BRIEF, the first line every
        # run reads, while gverify.py --report on the same tree said "28 clean of 244, 244 of 244
        # current". The 238 records describe bytes this build still emits, which is a measurement
        # of this engine's output, not an older engine's opinion.
        #
        # One rule, one owner: ask gverify's own currency test and fall back to the engine test
        # only if it cannot be imported.
        _nm = d.get("name") or d.get("document") or os.path.basename(f)[:-5]
        _cur = None
        try:
            import sys as _sys2
            _sys2.path.insert(0, HERE)
            import gverify as _gv
            _cur = bool(_gv._record_current(_nm, d))
        except Exception:
            _cur = None
        if _cur is None:
            _e = str(d.get("engine") or "")
            _cur = not (_now and _e and _e != _now and not (_now.startswith(_e) or _e.startswith(_now)))
        if not _cur:
            continue          # a verdict on bytes this build does not emit is not this engine's
        scored += 1
        if not d.get("failed"):
            clean += 1
    return clean, scored, refused, len(names)


def txt():
    """(clean, total) from the committed .txt ranking."""
    if not os.path.exists(TXT):
        return None
    # A ROW WHOSE CHECKS NEVER RAN IS NOT A CLEAN ROW.
    #
    # This counted every row with failed == 0, and RANKING-TXT.csv marks the eight image-only scans
    # `applicable = 0` - they have no text layer, so no .txt check applies and their failed column is 0
    # because nothing ran. Measured 03 Dec: 244 rows, 236 applicable, 220 clean among them, 8 not
    # applicable - and the charter printed "228 clean of 244", which is 220 + 8. Same lie as health.py's,
    # in the direction that makes the work look done, and this is the line every run reads first.
    #
    # Now clean and the denominator are both counted over the applicable rows, so the charter and the
    # stores agree by construction - which is what this file's own docstring promises.
    clean = total = 0
    for r in csv.DictReader(open(TXT, encoding="utf-8")):
        if (r.get("applicable") or "").strip() in ("0", "false", "False", ""):
            continue
        total += 1
        try:
            if int(r.get("failed") or 0) == 0:
                clean += 1
        except ValueError:
            continue
    return clean, total


def numbers():
    gc, gs, gr, gt = google()
    t = txt()
    # The corpus is the union of what either half knows about: the Google store can refuse a
    # document on page count and the txt table can miss one, so neither alone is the corpus.
    corpus = gt
    if t and t[1] > corpus:
        corpus = t[1]
    return {"corpus": corpus, "g_clean": gc, "g_scored": gs, "g_refused": gr,
            "t_clean": (t[0] if t else 0), "t_total": (t[1] if t else 0)}


def render(n):
    gap = n["corpus"] - n["g_clean"]
    return ("corpus      {c} PDFs\n"
            "today       {gc} clean of {gs} scored in Google;  {tc} clean of {tt} in txt\n"
            "the gap     {gap} documents, and they are the reason this exists").format(
        c=n["corpus"], gc=n["g_clean"], gs=n["g_scored"],
        tc=n["t_clean"], tt=n["t_total"], gap=gap)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="rewrite the charter lines")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when the charter disagrees with the stores")
    a = ap.parse_args()

    n = numbers()
    body = open(BRIEF, encoding="utf-8").read()
    m = BLOCK.search(body)
    if not m:
        print("refused: FIXER-BRIEF.md has no 'corpus / today / the gap' charter block. "
              "Nothing written - this tool rewrites a block it can find, never one it guesses.")
        return 2

    ind = m.group("ind")
    want = "\n".join(ind + line for line in render(n).splitlines())
    have = m.group(0)

    if a.check:
        if have == want:
            print("charter agrees with the stores: %d PDFs, %d clean of %d in Google, "
                  "%d clean of %d in txt" % (n["corpus"], n["g_clean"], n["g_scored"],
                                             n["t_clean"], n["t_total"]))
            return 0
        print("charter DISAGREES with the stores. It says:\n")
        print(have)
        print("\nthe stores say:\n")
        print(want)
        print("\nfix with: python3 tools/p2w-bench/charter.py --write")
        return 1

    if have == want:
        print("charter already current - nothing to write.")
        return 0

    print("before:\n%s\n\nafter:\n%s\n" % (have, want))
    if not a.write:
        print("(dry run - pass --write to apply)")
        return 0
    open(BRIEF, "w", encoding="utf-8").write(body[:m.start()] + want + body[m.end():])
    print("written to FIXER-BRIEF.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
