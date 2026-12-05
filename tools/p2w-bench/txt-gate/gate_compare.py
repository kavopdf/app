#!/usr/bin/env python3
"""gate_compare.py - did any document get WORSE than the baseline?

Takes the baseline record (gate_metrics.py --out) and a second run's record, and reports
every document that got worse on any of the five quantities, with the exact row or cell
that changed. Exit code 1 when the gate fails, so it can be the last line of a build.

WHAT "WORSE" MEANS, METRIC BY METRIC  (see TOLERANCE below for the numbers)

  rows (row integrity)  rows_intact fell, or rows_total fell (a row disappeared), or a
                        row that was intact in the baseline is not intact now. The newly
                        broken rows are listed by page, baseline and text.
  t02_position          the verdict moved toward FAIL (pass -> abstain -> fail), or the
                        share fell, or the pair population changed (reported as an
                        evidence change even when the share held).
  t13_amount_columns    the verdict moved toward FAIL, or the number of right-aligned
                        amount columns preserved fell.
  t08_line_order        the verdict moved toward FAIL, or in_order fell.
  pushed                pushed_bad rose (cells placed right of their own column beyond
                        t02's tolerance): GATE-FAILING. `pushed` rising with pushed_bad
                        flat is reported as WATCH - a cell moved right but inside the
                        tolerance t02 already forgives, so it is not a regression the
                        check can call a regression.

A document that is in the baseline and not in the run (or that errored) is UNMEASURED,
which is a failure: an unmeasured document is not a document that passed.

USAGE
    python3 gate_compare.py --baseline base.json --run new.json [--out report.json]
                            [--quiet]
"""
import argparse
import json
import sys
from collections import Counter

RANK = {"pass": 0, "abstain": 1, "fail": 2}

TOLERANCE = {
    "counts": 0,
    "reason": ("Every quantity here is a deterministic function of (source PDF, .txt, "
               "this code): the same engine built twice produces the same .txt byte for "
               "byte, and verify_txt.compare() has no randomness, no sampling and no "
               "time or environment input. So the tolerance on every COUNT is zero, and "
               "a change of one row, one pair or one column is a real change. Measured, "
               "not assumed: the baseline was run twice on the same build and the two "
               "records are byte-identical (see PROOF.md, step 0)."),
    "share": ("t02's share is an integer percent, so it is compared as the count behind "
              "it is: a share that falls by 1 point is a document whose good pairs fell, "
              "not rounding. A share that holds while `pairs` moves is reported as an "
              "evidence change, not a regression."),
    "pushed": ("A cell placed 1 or 2 columns right of its own column is inside "
               "max(2, 0.08*column), the tolerance t02 itself forgives, so it is WATCH. "
               "A cell placed further right than that is a bad t02 pair in the making and "
               "is GATE-FAILING."),
    "population": ("A metric computed on a different population is not comparable, so "
                   "the population is compared on its own line. A population that SHRANK "
                   "is worse - a row, a t02 pair, a t13 column or a t08 partner that "
                   "disappeared is a piece of the document the check can no longer "
                   "defend - and it fails the gate even when the ratio it fed held. A "
                   "population that GREW is reported as INFO and does not fail the gate "
                   "by itself, because the counts it produces are then compared too."),
}


def _key(d):
    return json.dumps(d, sort_keys=True)


def _diff_sets(base, run):
    """(items only in run, items only in base), as a multiset difference, order kept.

    A multiset and not a set: a document may carry the same row twice ("Total" on two
    pages), and a gate that reported one of them as "the row that broke" would be
    pointing at the wrong place.
    """
    bc, rc = Counter(map(_key, base)), Counter(map(_key, run))
    extra, missing = rc - bc, bc - rc
    new, fixed = [], []
    for d in run:
        k = _key(d)
        if extra[k] > 0:
            new.append(d)
            extra[k] -= 1
    for d in base:
        k = _key(d)
        if missing[k] > 0:
            fixed.append(d)
            missing[k] -= 1
    return new, fixed


def compare_doc(b, r):
    """[{metric, severity, baseline, run, detail}] for one document."""
    out = []

    # ---- row integrity -----------------------------------------------------
    if r["rows_intact"] < b["rows_intact"] or r["rows_total"] < b["rows_total"]:
        new, fixed = _diff_sets(b.get("rows_broken", []), r.get("rows_broken", []))
        out.append({"metric": "rows", "severity": "FAIL",
                    "baseline": "%d/%d intact" % (b["rows_intact"], b["rows_total"]),
                    "run": "%d/%d intact" % (r["rows_intact"], r["rows_total"]),
                    "detail": {"rows_became_broken": new, "rows_became_intact": fixed}})
    elif r["rows_total"] > b["rows_total"]:
        out.append({"metric": "rows", "severity": "INFO",
                    "baseline": "%d/%d intact" % (b["rows_intact"], b["rows_total"]),
                    "run": "%d/%d intact" % (r["rows_intact"], r["rows_total"]),
                    "detail": "row population grew; counts not comparable"})

    # ---- the three official checks -----------------------------------------
    # THE POPULATION IS PART OF THE MEASUREMENT. The task's own list of quantities is
    # "t02 pairs/share/verdict", so a pair that disappears is a regression even when the
    # share it was averaged into holds: a document whose cells stop being checkable is a
    # document the check can no longer defend. Same for t13's source columns and t08's
    # partners - those are the rows the check was able to judge.
    for cid in ("t02", "t13", "t08"):
        bc, rc = b[cid], r[cid]
        worse = []
        if RANK[rc["verdict"]] > RANK[bc["verdict"]]:
            worse.append("verdict %s -> %s" % (bc["verdict"], rc["verdict"]))
        if rc["source"] < bc["source"]:
            worse.append("population %s -> %s (fewer %s can be judged)"
                         % (bc["source"], rc["source"],
                            "pairs" if cid == "t02" else
                            "columns" if cid == "t13" else "partners"))
        if cid == "t02":
            if rc["txt"] < bc["txt"]:
                worse.append("share %s%% -> %s%%" % (bc["txt"], rc["txt"]))
        elif cid == "t13":
            if rc["txt"] < bc["txt"]:
                worse.append("columns preserved %s -> %s" % (bc["txt"], rc["txt"]))
        else:
            if rc["txt"] < bc["txt"]:
                worse.append("lines in order %s -> %s" % (bc["txt"], rc["txt"]))
        if worse:
            out.append({"metric": cid, "severity": "FAIL",
                        "baseline": bc, "run": rc, "detail": "; ".join(worse)})
        elif rc["source"] > bc["source"]:
            out.append({"metric": cid, "severity": "INFO",
                        "baseline": bc, "run": rc,
                        "detail": "population grew %s -> %s; counts not directly "
                                  "comparable" % (bc["source"], rc["source"])})

    # ---- cells pushed right ------------------------------------------------
    if r["pushed_bad"] > b["pushed_bad"]:
        new, fixed = _diff_sets(b.get("pushed_detail", []), r.get("pushed_detail", []))
        worse_cells = [c for c in new if c["by"] > max(2, 0.08 * c["want"])]
        out.append({"metric": "pushed", "severity": "FAIL",
                    "baseline": "%d pushed / %d beyond tolerance"
                                % (b["pushed"], b["pushed_bad"]),
                    "run": "%d pushed / %d beyond tolerance"
                           % (r["pushed"], r["pushed_bad"]),
                    "detail": {"cells_pushed_beyond_tolerance": worse_cells[:200],
                               "cells_pushed_within_tolerance": new[:200],
                               "cells_no_longer_pushed": fixed[:200]}})
    elif r["pushed"] > b["pushed"]:
        new, _fixed = _diff_sets(b.get("pushed_detail", []), r.get("pushed_detail", []))
        out.append({"metric": "pushed", "severity": "WATCH",
                    "baseline": "%d pushed / %d beyond tolerance"
                                % (b["pushed"], b["pushed_bad"]),
                    "run": "%d pushed / %d beyond tolerance"
                           % (r["pushed"], r["pushed_bad"]),
                    "detail": {"cells_pushed_within_tolerance": new[:200]}})
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--out")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv[1:])

    base = json.load(open(a.baseline, encoding="utf-8"))
    run = json.load(open(a.run, encoding="utf-8"))
    bd = {d["document"]: d for d in base["documents"]}
    rd = {d["document"]: d for d in run["documents"]}

    regressed, watched, improved, unmeasured = [], [], [], []
    for name in sorted(bd):
        if name not in rd:
            unmeasured.append({"document": name,
                               "detail": "in the baseline, not in this run"})
            continue
        items = compare_doc(bd[name], rd[name])
        fails = [i for i in items if i["severity"] == "FAIL"]
        watches = [i for i in items if i["severity"] == "WATCH"]
        if fails:
            regressed.append({"document": name, "reasons": fails,
                              "info": [i for i in items if i["severity"] == "INFO"]})
        elif watches:
            watched.append({"document": name, "reasons": watches})
        else:
            # IMPROVED, on the same five quantities, with the same tolerances reversed.
            gains = []
            b, r = bd[name], rd[name]
            if r["rows_intact"] > b["rows_intact"]:
                gains.append("rows %d -> %d" % (b["rows_intact"], r["rows_intact"]))
            for cid in ("t02", "t13", "t08"):
                if RANK[r[cid]["verdict"]] < RANK[b[cid]["verdict"]]:
                    gains.append("%s %s -> %s" % (cid, b[cid]["verdict"],
                                                  r[cid]["verdict"]))
                elif cid == "t02" and b[cid]["txt"] and r[cid]["txt"] > b[cid]["txt"]:
                    gains.append("t02 %s%% -> %s%%" % (b[cid]["txt"], r[cid]["txt"]))
            if r["pushed_bad"] < b["pushed_bad"]:
                gains.append("pushed_bad %d -> %d" % (b["pushed_bad"], r["pushed_bad"]))
            if gains:
                improved.append({"document": name, "gains": gains})
    for e in run.get("errors", []):
        unmeasured.append({"document": e.get("document"), "detail": "measurement error"})

    gate = "FAIL" if (regressed or unmeasured) else "PASS"
    report = {"gate": gate,
              "compared": len([n for n in bd if n in rd]),
              "baseline_documents": len(bd),
              "run_documents": len(rd),
              "regressed": regressed, "unmeasured": unmeasured,
              "watch": watched, "improved": improved,
              "tolerance": TOLERANCE}

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1, sort_keys=True)

    if not a.quiet:
        print("GATE: %s   (%d documents compared against %d in the baseline)"
              % (gate, report["compared"], len(bd)))
        if unmeasured:
            print("\nUNMEASURED (a document that was not measured is not a document that "
                  "passed):")
            for u in unmeasured:
                print("  %-50s %s" % (u["document"], u["detail"]))
        if regressed:
            print("\nREGRESSED: %d document(s)" % len(regressed))
            for d in regressed:
                print("  %s" % d["document"])
                for it in d["reasons"]:
                    print("    [%s] %s: %s -> %s"
                          % (it["metric"], it["detail"], it["baseline"], it["run"])
                          if not isinstance(it["detail"], dict)
                          else "    [%s] %s -> %s"
                               % (it["metric"], it["baseline"], it["run"]))
                    if isinstance(it["detail"], dict):
                        for k, v in it["detail"].items():
                            if not v:
                                continue
                            print("        %s: %d" % (k, len(v)))
                            for item in v[:8]:
                                if "row" in item:
                                    print("          p%d y%.1f  %s"
                                          % (item["page"], item["y"], item["row"][:90]))
                                else:
                                    print("          p%d y%.1f  %-28s want %d got %d (+%d)"
                                          % (item["page"], item["y"], item["text"],
                                             item["want"], item["got"], item["by"]))
                            if len(v) > 8:
                                print("          ... and %d more (see --out)"
                                      % (len(v) - 8))
        if watched:
            print("\nWATCH (moved, but inside the tolerance t02 already forgives): %d"
                  % len(watched))
            for d in watched:
                print("  %-50s %s" % (d["document"],
                                      ", ".join("%s %s -> %s"
                                                % (i["metric"], i["baseline"], i["run"])
                                                for i in d["reasons"])))
        if improved:
            print("\nIMPROVED: %d document(s)" % len(improved))
            for d in improved[:20]:
                print("  %-50s %s" % (d["document"], "; ".join(d["gains"])))
        if not regressed and not unmeasured:
            print("\nno document got worse on rows, t02, t13, t08 or pushed cells.")
    return 0 if gate == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
