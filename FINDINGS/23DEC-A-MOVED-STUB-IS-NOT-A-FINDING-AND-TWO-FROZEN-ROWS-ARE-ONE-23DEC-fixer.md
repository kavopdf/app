# A `# Moved` stub is not a finding, and two of the gate's frozen rows are one

23 Dec 2026, fixer. Measured, not argued.

## What the gate was owing

`snapshot.py` on this run, before any change:

    snapshot taken 2026-12-07 17:06: 68 frozen, 23 still open, 135 deferred (added since)
    verdict NOT CLEAR: 20 undecided, 23 open
    reason  20 frozen row(s) carry no attempt record

Two of those twenty are `defect-group:instrument_failure_retirement` and
`defect-group:p2w_general_purpose_01_instrument_failur`. Neither is a document, neither names a
check, and nothing in the tree can be attempted against either.

## What they actually are

`findings-group.py` groups by FILENAME. Three files carry the same finding:

| file | body |
|---|---|
| `FINDINGS/INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md` | `# Moved` + pointer to the next |
| `FINDINGS/p2w-general-purpose-01-INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md` | `# Moved` + pointer to the next |
| `FINDINGS/p2wA-01-INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md` | the finding itself |

The two stubs exist for one reason, stated in the first stub's own text: "so that the agent id it
came from is in the filename and `report.py`'s subagent check can find it." They are filename
aliases. `build()` in `findings-group.py` gives each one its own group, and each group is

    instrument_failure_retirement                      1 items  0 patch  0 docs
    p2w_general_purpose_01_instrument_failur           1 items  0 patch  0 docs

`pending.py` lists every group it is handed, so both became queue rows; the snapshot froze both on
07 Dec; and `classpick.py` refuses a new class while any frozen row is undecided. Two jobs with
nothing inside them have been holding the gate shut.

## The work they name is landed, and that is measured

`FINDINGS/p2wA-01-INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md` describes a fix committed as
`7059f34c` in `benchmarks/p2w.py`. That hash is not in this clone's history, so the hash proves
nothing here. The CODE does, and it was exercised rather than read:

`benchmarks/p2w.py` — `_failed()` at `:903`, the try count at `:932`, consumed at `:2030`, `:2082`
and `:2304`. Four synthetic `DIST` records driven through `p2w._failed()` this run:

| record | `_failed()` | the finding says |
|---|---|---|
| `tries=1` | `False` | retried once, still in the queue |
| `tries=2` | `True` | retired until its bytes or the instrument change |
| `tries=2`, different reuse key | `False` | a rebuild is measured again |
| a successful record | `False` | not a failure |

4 of 4. The behaviour the finding claims is in the tree and does what it says.

Both rows were recorded through `skip.py --attempt` with that measurement in the reason.
`snapshot.py` then read:

    refusals: PENDING FIRST: 18 frozen row(s) carry no attempt record

20 undecided -> 18. The two rows are decided: landed.

## What was NOT done, and why

The instrument defect is real and it is not fixed here: a `# Moved` stub must not become a group.
The change is a few lines in `findings-group.py` — resolve a stub to its target and attribute it
there instead of creating a group — but that file feeds `pending.py`, `snapshot.py` and
`classpick.py` at once, and reshaping the live queue without a full-corpus measurement of the
result is the failure mode this pipeline has already paid for. It is the next run's first Stage D
job, and the measurement that would prove it is `snapshot.py` before and after plus a row-count
diff of `pending.py --json`.

The narrow, testable statement for whoever takes it: a file whose body is a redirection to another
findings file is not a finding. Two of the twenty undecided rows and two of the twenty-three open
ones are exactly that, and both of them point at work that landed on 01 Dec.
