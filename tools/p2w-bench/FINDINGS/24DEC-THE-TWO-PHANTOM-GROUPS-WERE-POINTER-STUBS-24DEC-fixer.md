# Two frozen rows were groups built from a `# Moved` pointer stub, and nothing else

**24 Dec 2026 · fixer slot 07:50 IST · engine `f909929be1cbc03c` · Stage B · 2 frozen rows closed**

## What the two rows were

`snapshot.py` (taken 07 Dec 17:06) still owed 23 frozen rows, and two of them were:

    defect-group:instrument_failure_retirement              attempts 1/6
    defect-group:p2w_general_purpose_01_instrument_failur   attempts 1/6

`findings-group.py` builds one group per topic out of every `.md` in the two FINDINGS trees.
Each of those two groups held exactly **one** file, and that file is a pointer stub:

    FINDINGS/INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md   -> "# Moved" ... written up in full as ...
    FINDINGS/p2w-general-purpose-01-INSTRUMENT-FAILURE-...  -> "# Moved" ... written up in full as ...

The finding they point at is `FINDINGS/p2wA-01-INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md`, and its
change is committed as `7059f34c` (benchmarks/p2w.py: `_reusable()`/`_failed()` retry-then-retire).
So the work was landed; the group had no defect, no check and no document, and the row could only
ever leave the queue by spending six attempts on a file that says `# Moved`.

The stub exists for one reason, stated in its own body: so the agent id stays in a filename and
`report.py`'s subagent check can find it. It is a redirect, not a measurement.

## The change

`tools/p2w-bench/findings-group.py`: `build()` skips a file whose first non-blank line is `# Moved`
(new `_is_pointer_stub`). The file itself is untouched - nothing is deleted.

## Measured, before and after, same tree

| | before | after |
|:--|--:|--:|
| `findings-group.py` header | 25 topics from 1767 files | 23 topics from 1765 files |
| `snapshot.py` open frozen rows | **23** | **21** |
| `pending.py` rows | 159 | 157 |
| `snapshot.py` undecided | 3 | 3 (unchanged) |

`regress.py --check` PASS (no document got worse; debt ratchet unchanged).
`tools/p2w-bench/txt-gate/regress-txt-gate.sh` PASS (244 documents compared against 244).
No engine or corpus byte changed - the diff is one tools file.

Committed: `b22cc5a6b`.

## What remains

21 open frozen rows and the same 3 undecided (`defect-group:audit`, `defect-group:colour`,
`defect-group:header-footer`). `skip.py --attempt` refuses both closed ids now ("not one of the 21
rows the gate is waiting on"), so the closure is recorded by the commit and by this file rather than
by an attempt row.

The 3 undecided rows were read on 24 Dec by two sub-agents: none of the three has a landable engine
change (`colour` and `header-footer` hold no unapplied unrefuted patch; `audit` holds none at all and
is INFRA). `defect-group:audit`'s `landable=True` is still a false positive from the words "git
apply" in `t08-audit-01-...md`, an audit of the 28 Nov `305-placement-fix.patch` whose hunks are
already in `TxtWriter.java:732-784` (`hoistLastPara`/`pageOrderByColumn` present in the tree).
