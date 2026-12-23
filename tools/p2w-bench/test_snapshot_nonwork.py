#!/usr/bin/env python3
"""test_snapshot_nonwork.py - a frozen row that was never work must not hold the gate shut.

WHY THIS FILE EXISTS.

The gate (`classpick.py`, and Stage C behind it) counts the rows frozen in GATE-SNAPSHOT.json. On
07 Dec that snapshot was taken from `pending.py`'s live queue, and the queue carried more than
documents and defect classes: it also carried SUBAGENT ASSIGNMENT rows keyed `agent:<id>` from
HANDOFF.json, and one row keyed with a prose title (`measure:the docx table`).

Measured 23 Dec: four `agent:` ids and that prose id sat among the 68 frozen rows, none of them was
in the live queue, and nothing could ever decide them - a subagent's name is not a document and not
a defect, so there is no patch to land, no measurement to take and no skip limit to spend. The gate
read `28 frozen row(s) carry no attempt record` for ever, and five of those 28 were empty by
construction.

`snapshot.py` now separates them with POSITIVE evidence and prints them. This test pins that
behaviour, and pins the direction it fails in: when the document list or the group list cannot be
read, every id stays WORK. A reader that cannot tell must not accuse a real row of being nothing.

    python3 tools/p2w-bench/test_snapshot_nonwork.py
    exit 0 all cases pass, exit 1 at least one did not
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("snapmod", os.path.join(HERE, "snapshot.py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules["snapmod"] = m
    spec.loader.exec_module(m)
    return m


def main():
    snap = load()
    fails = []

    def check(name, cond, detail=""):
        print(("  PASS  " if cond else "  FAIL  ") + name + ("   " + detail if detail else ""))
        if not cond:
            fails.append(name)

    docs = {"401_trifold_brochure", "eq-inline-01", "332_bom_on_drawing", "60_page_border"}
    groups = {"annotation", "table", "txt-structure"}

    print("== 1. an id that names a document is work, whatever its kind ==")
    for i in ("open:401_trifold_brochure", "regression:332_bom_on_drawing",
              "page-count:60_page_border", "txt:eq-inline-01"):
        check(i, snap._is_work(i, docs, groups) is True)

    print("== 2. an id that names a finding group is work ==")
    for i in ("defect-group-big:annotation", "defect-group:table",
              "defect-group:txt-structure", "defect-group-closed:line-order"):
        # `line-order` is not in the synthetic group set, and the kind alone carries it
        check(i, snap._is_work(i, docs, groups) is True)

    print("== 3. a subagent assignment is not work, and is listed rather than dropped ==")
    frozen = ["agent:pendB-01", "agent:regrA-01", "agent:stagA-01", "agent:stagA-02",
              "measure:the docx table",
              "defect-group-big:annotation", "open:401_trifold_brochure"]
    work, nonwork = snap._split_nonwork(frozen)
    check("the five non-work ids are named", nonwork == ["agent:pendB-01", "agent:regrA-01",
                                                        "agent:stagA-01", "agent:stagA-02",
                                                        "measure:the docx table"],
          str(nonwork))
    check("the real rows are all still work", work == ["defect-group-big:annotation",
                                                       "open:401_trifold_brochure"], str(work))
    check("nothing vanishes: work + nonwork is the frozen list",
          sorted(work + nonwork) == sorted(frozen))

    print("== 4. the failure direction: unreadable inputs accuse nobody ==")
    for i in ("agent:pendB-01", "measure:the docx table"):
        check("%s stays work when the doc list is missing" % i,
              snap._is_work(i, None, groups) is True)
        check("%s stays work when the group list is missing" % i,
              snap._is_work(i, docs, None) is True)

    print("== 5. the live files this runs against ==")
    real_docs = snap._corpus_docs()
    real_groups = snap._group_keys()
    check("benchmarks/RANKING.csv is readable", bool(real_docs),
          "%d document(s)" % (len(real_docs or [])))
    check("findings-group.py loads", bool(real_groups), "%d group(s)" % (len(real_groups or [])))

    print()
    print("RESULT: %d failure(s)" % len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
