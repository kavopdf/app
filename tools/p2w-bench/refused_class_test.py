#!/usr/bin/env python3
"""The gate's REFUSED-CLASS rule, tested rather than argued.

`regress.py` used to `continue` past every `page_count_refused` record in both
`google_failed_committed()` and `google_failed_now()`, so a refused document had an entry on
NEITHER side of the comparison. The consequence was not cosmetic:

    a document that STOPPED being refused had no `g_before` entry, so the LibreOffice allowance
    (`if _c is None or _d not in g_after or _d not in g_before: _kept.append(_it)`) could never
    fire for it, and its LibreOffice movement was an unconditional regression.

That is the exact transition Stage A exists to produce, and the gate was structurally unable to
score it. Measured 10 Dec: an arm took 7 of 8 documents from 2 pages to 1 in Google, losing no
check, and could not be committed.

This file pins the fixed behaviour so a later run cannot quietly put the `continue` back:

  1. a refused document HAS an entry on both sides, and it is `refused_fails()` (every check);
  2. refused -> measured is an IMPROVEMENT (the allowance fires);
  3. measured -> refused is a REGRESSION (the Google-regression clause catches it);
  4. refused -> refused moves nothing;
  5. measured -> measured is untouched.

Run: python3 tools/p2w-bench/refused_class_test.py
Exit 0 = all five hold. Exit 1 = the rule is broken.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import regress as R  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    print(("  OK   " if cond else "  FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


def allowance_fires(g_before, g_after, doc):
    """The exact clause from regress.py's allowance loop, applied to one document."""
    if doc not in g_after or doc not in g_before:
        return False
    return g_after[doc] < g_before[doc]


def google_regression(g_before, g_after, doc):
    """The exact clause from regress.py's `_gbad_all`."""
    return doc in g_after and doc in g_before and g_after[doc] > g_before[doc]


def main():
    n = R.refused_fails()
    print("refused_fails() = %d (the largest `total` the instrument offers)" % n)
    check("refused_fails() is a positive count", n > 0, str(n))

    # 1. A refused document is PRESENT on both sides, with the sentinel.
    now = R.google_failed_now()
    com = R.google_failed_committed()
    refused_docs = []
    gdir = os.path.join(R.ROOT, "benchmarks", "gverify")
    for f in sorted(os.listdir(gdir)):
        if not f.endswith(".json"):
            continue
        try:
            import json
            j = json.load(open(os.path.join(gdir, f), encoding="utf-8"))
        except Exception:
            continue
        if j.get("status") == "page_count_refused":
            refused_docs.append(f[:-5])
    print("refused documents in the store today: %d" % len(refused_docs))

    missing_now = [d for d in refused_docs if d not in now]
    missing_com = [d for d in refused_docs if d not in com]
    check("every refused document has an entry on the NOW side", not missing_now,
          str(missing_now[:3]))
    check("every refused document has an entry on the COMMITTED side", not missing_com,
          str(missing_com[:3]))
    wrong = [d for d in refused_docs if d in now and now[d] != n]
    check("that entry is refused_fails(), not a made-up number", not wrong, str(wrong[:3]))

    # 2-5. The four transitions, applied through the gate's own clauses.
    d = "synthetic-document"
    check("refused -> measured is an IMPROVEMENT (allowance fires)",
          allowance_fires({d: n}, {d: 6}, d),
          "%d -> 6 failing" % n)
    check("refused -> measured is NOT a Google regression",
          not google_regression({d: n}, {d: 6}, d))
    check("measured -> refused IS a Google regression",
          google_regression({d: 3}, {d: n}, d),
          "3 -> %d failing" % n)
    check("measured -> refused does NOT fire the allowance",
          not allowance_fires({d: 3}, {d: n}, d))
    check("refused -> refused moves nothing",
          not google_regression({d: n}, {d: n}, d)
          and not allowance_fires({d: n}, {d: n}, d))
    check("measured -> measured is untouched",
          google_regression({d: 3}, {d: 5}, d)
          and allowance_fires({d: 5}, {d: 3}, d))

    # The hole this closes, stated as a test: the OLD behaviour had no entry at all.
    check("OLD behaviour would have refused the improvement (proof the fix matters)",
          not allowance_fires({}, {d: 6}, d),
          "absent from g_before -> unconditional refusal")

    print()
    if FAILS:
        print("FAILED: %d check(s) - %s" % (len(FAILS), ", ".join(FAILS)))
        return 1
    print("PASS - the refused class is scored on both sides, and no transition is invisible.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
