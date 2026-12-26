# 26 DEC — `defect-group:audit`, attempt 6/6: `pending.py`'s printed attempt tally read ONE ledger key and understated the count — LANDED. The row closes at its 6/6 limit.

**Run:** fixer, 26 Dec 12:58 IST slot · **Row:** `defect-group:audit`, frozen ·
**Outcome: kept** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **11 of 68 frozen rows still open** at the start of the attempt.

## The defect

`pending.py` prints an `attempts: N of M` line for every row that carries a ledger record
(`pending.py:2137`, the number a fixer decides an attempt budget from). It read
`_skip_state().get("<kind>:<who>")["attempts"]` — ONE key.

The same file already defines `_attempts_for(it, _sk)` (`pending.py:135`), which sums the sibling
ledger keys through `skip.py::attempts_for` (`skip.py:244`) — the tally `skip.py --status` prints.
It was wired into the ordering at `pending.py:278` and never into the printed line.

A findings group is re-keyed when its size tier changes (`defect-group` → `defect-group-big`), and
the tally stays under the old key. Measured on the ledger: `defect-group-big:margin` holds **5**
and `defect-group:margin` holds **1** — true tally **6**.

## Measured before / after

    before:  pending.py ... 143. [defect-group-big] margin
                              attempts: 5 of 10   <- copied from ATTEMPTS.json, not remembered
             skip.py --status  OPEN  defect-group-big:margin  attempts 6/10
    after:   pending.py ...  attempts: 6 of 10

`diff` of the whole `pending.py` output before vs after: **exactly one line changed** (that one).
141 pending rows before and after; `pending.py --json` still 141 rows; `snapshot.py` 11 open before
and after; `regress.py --check` **PASS** (nothing worse in either format, google-leg all 244 on the
tree engine).

## The change (one file, `tools/p2w-bench/pending.py`)

    _sk_all = _skip_state()
    _st = _sk_all.get("%s:%s" % (it["kind"], it["who"])) or {}
    _n = _attempts_for(it, _sk_all)
    if not _st and not _n:
        _n = None

A row with no ledger record still prints nothing, so the 128 rows with no record are untouched.

## Closure

`skip.py --attempt defect-group:audit --kept "<this finding>"` → **attempt 6/6 → NOW SKIPPED**.
`snapshot.py`: **68 frozen, 10 still open** (was 11). Committed `71dc10277`, pushed.

## What the two agent reads added (this run)

* `26DEC-CLOSABILITY-ELEVEN-FROZEN-ROWS-...-agent.md` — of the 11 frozen rows, **no row's own
  Google check is at 0 of 244** (nearest: `field` 3, `font` 10); four rows are vacuous (encoding,
  audit, image, stamp own no Google check); the only build-free closure is bookkeeping
  (`defect-group-big:stamp`'s single attempt landed and its outcome was corrected to `kept` today).
* `26DEC-SPLIT-KEY-ATTEMPT-TALLY-AUDIT-...-agent.md` — `pending.py:2137` is the one live single-key
  tally defect; `snapshot.py`, `classpick.py`, `report.py`, `round.py` are not affected by the tier
  split. `attempt.py:916` reads one key but on the class namespace (no tier split there).
