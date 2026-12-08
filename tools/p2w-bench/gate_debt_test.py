#!/usr/bin/env python3
"""Falsification test for the debt-freeze in regress.py docx_regressions().

Four cases, each a table built by hand. The gate must say REFUSE where a document
got worse, and pass where the only movement is a debt document improving.

  A  clean at HEAD (at its baseline)      B  already in debt at HEAD      C  clean, baseline 0.00

WHAT CHANGED 08 DEC, AND WHY THIS TEST HAD TO CHANGE WITH IT. `B` used to be in the debt because
`B > its baseline in HEAD's table`. That is the hole: a commit that lands a worse table re-derives
the debt from its own numbers, so the next run compares the table with itself and passes - 72
documents joined the debt, 63 -> 135, and `regress.py --check` printed PASS after the commit
landed. Membership now comes from DEBT-SNAPSHOT.json, so this test has to state the freeze
explicitly instead of letting the HEAD table imply it. The cases below are unchanged in what they
demand; only where the debt is read from is different.

The second half tests the hole itself, at the level it lives: debt_problems().
"""
import csv, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import regress  # noqa: E402

BASE = {"A": 1.00, "B": 5.00, "C": 0.00}      # 15 Nov baseline
HEAD = {"A": 1.00, "B": 6.00, "C": 0.00}      # what the last commit measured: B is in debt
FREEZE = {"B": 6.00}                          # DEBT-SNAPSHOT.json: the debt level, frozen


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "document", "share5"])
        for i, (d, v) in enumerate(sorted(rows.items()), 1):
            w.writerow([i, d, "%.2f" % v])


def _json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f)


def run(cur, freeze=None, justify=None, base=None):
    tmp = tempfile.mkdtemp()
    p = os.path.join(tmp, "cur.csv")
    write(p, cur)
    regress.RANK = p
    regress.RANK_BASE = os.path.join(tmp, "base.csv")
    write(regress.RANK_BASE, base or BASE)
    regress.DEBT = os.path.join(tmp, "debt.json")
    _json(regress.DEBT, {"documents": FREEZE if freeze is None else freeze})
    regress.JUSTIFY = os.path.join(tmp, "just.json")
    _json(regress.JUSTIFY, justify or {})
    # git is not involved in a unit test: the freeze at the base ref is the one written above,
    # and the freeze in the tree is the one on disk.
    regress.load_debt_snapshot = lambda ref=None: (True, dict(FREEZE if freeze is None else freeze))
    regress.load_justifications = lambda ref=None: dict(justify or {})
    regress.previous_table = lambda path: dict(HEAD)
    regress.google_failed_committed = lambda: {}
    regress.google_failed_now = lambda: {}
    regress.exempt_docx = lambda: set()
    os.environ.pop("P2W_ACCEPT_WORSE", None)
    bad, err = regress.docx_regressions()
    return [b[0] for b in bad], err, regress._DEBT_N


CASES = [
    ("clean document moves up",      {"A": 2.00, "B": 6.00, "C": 0.00}, ["A"]),
    ("debt document moves up",       {"A": 1.00, "B": 7.00, "C": 0.00}, ["B"]),
    ("debt document improves",       {"A": 1.00, "B": 5.50, "C": 0.00}, []),
    ("table unchanged from HEAD",    {"A": 1.00, "B": 6.00, "C": 0.00}, []),
    ("clean doc at baseline, 0.00 -> 0.01", {"A": 1.00, "B": 6.00, "C": 0.01}, ["C"]),
    ("debt paid off completely",     {"A": 1.00, "B": 5.00, "C": 0.00}, []),
    # the debt set is the freeze, not HEAD: a document that is in debt at HEAD and NOT frozen is
    # a document the freeze never authorised, and it may not move at all.
    ("in debt at HEAD but not frozen, moves up", {"A": 1.00, "B": 7.00, "C": 0.00}, ["B"], {}),
    ("in debt at HEAD but not frozen, improves", {"A": 1.00, "B": 5.50, "C": 0.00}, [], {}),
]

fail = 0
for case in CASES:
    name, cur, want = case[0], case[1], case[2]
    freeze = case[3] if len(case) > 3 else None
    got, err, debt = run(cur, freeze=freeze)
    ok = sorted(got) == sorted(want)
    fail += 0 if ok else 1
    print("%-40s %s  got %s want %s  (debt frozen %d) %s"
          % (name, "PASS" if ok else "FAIL", got or "-", want or "-", debt, err or ""))

# ---------------------------------------------------------------------------------------------
# THE HOLE ITSELF. A table that lands worse moves the base every later run compares against, so
# the comparison above cannot see it. debt_problems() compares the table with the FROZEN level
# instead, and refuses unless the commit names the document and the reason.
# ---------------------------------------------------------------------------------------------
BASE2 = {"A": 1.00, "B": 5.00, "C": 0.00, "D": 1.00}
FROZEN = {"B": 6.00}

HOLE = [
    # name, table, frozen-before, frozen-now, justifications, want (kind, allowed)
    ("a worse table lands, freeze untouched",
     {"A": 1.00, "B": 6.00, "C": 0.00, "D": 9.00}, FROZEN, FROZEN, {}, ("JOINED", False)),
    ("the same table, D justified in this commit",
     {"A": 1.00, "B": 6.00, "C": 0.00, "D": 9.00}, FROZEN, FROZEN, {"D": "queued"}, ("JOINED", True)),
    ("the frozen level is raised by hand",
     {"A": 1.00, "B": 7.00, "C": 0.00, "D": 1.00}, FROZEN, {"B": 7.00}, {}, ("RAISED", False)),
    ("a frozen document is quietly unfrozen",
     {"A": 1.00, "B": 7.00, "C": 0.00, "D": 1.00}, FROZEN, {}, {}, ("UNFROZEN", False)),
    ("a frozen document deepens, justified",
     {"A": 1.00, "B": 8.00, "C": 0.00, "D": 1.00}, FROZEN, FROZEN, {"B": "queued"}, ("DEEPENED", True)),
]

for name, cur, frozen_before, frozen_now, justify, want in HOLE:
    tmp = tempfile.mkdtemp()
    p = os.path.join(tmp, "cur.csv")
    write(p, cur)
    regress.RANK = p
    regress.RANK_BASE = os.path.join(tmp, "base.csv")
    write(regress.RANK_BASE, BASE2)
    regress.DEBT = os.path.join(tmp, "debt.json")
    _json(regress.DEBT, {"documents": frozen_now})
    regress.JUSTIFY = os.path.join(tmp, "just.json")
    _json(regress.JUSTIFY, justify)
    regress.load_debt_snapshot = lambda ref=None, _b=frozen_before, _n=frozen_now: (
        True, dict(_b if ref else _n))
    regress.load_justifications = lambda ref=None, _j=justify: (dict(_j) if not ref else {})
    probs, seeded = regress.debt_problems("HEAD")
    hit = [(k, j) for _d, _b, _c, k, j in probs]
    ok = want in hit and not seeded
    fail += 0 if ok else 1
    print("%-40s %s  got %s want %s" % (name, "PASS" if ok else "FAIL", hit or "-", want))

print()
print("debt-freeze falsification: %d of %d" % (len(CASES) + len(HOLE) - fail, len(CASES) + len(HOLE)))
sys.exit(1 if fail else 0)
