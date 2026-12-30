# STATE.json's ratchet block is vacuous: current_docs 0, disappeared 243, verdict "OK"

Measured 30 Dec 2026 by the 15:01 fixer run (audit sub-agent + a direct read).

`benchmarks/STATE.json` after `rank.py` publishes:

    "ratchet": { "status": "compared", "baseline_docs": 243, "current_docs": 0,
                 "disappeared": [ ... all 243 ... ] }
    "verdict": "OK: no regressions against baseline"

and the same block is at HEAD~2 (before this run's publish): `current_docs 0`, `disappeared` 243,
same verdict. So it is not this run's doing and it has been this way for some time.

Cause, read from the code: `benchmarks/gate.py:56` hardcodes

    RANK = "/scratch/output/RANKING.csv"

`gate.ratchet()` does `cur = read_rank(RANK)`. On the fixer pod that file does not exist
(`/scratch/output` holds only `STATE.json` and `INSTRUMENT.txt`), `read_rank` returns `{}`, so
`current_docs` is 0, every baseline document is "disappeared", no document is compared, and the
verdict is the else-branch "OK: no regressions against baseline". `rank.py` calls `gate.ratchet()`
from `build_state()` without pointing `gate.RANK` at the table it has just published to
`benchmarks/RANKING.csv`.

It is not a regression detector that is switched off in the gating path - `regress.py --check`
judges the debt ratchet against DEBT-SNAPSHOT.json and passed - but it is a number in the report
that does not describe the thing it is printed against.

What would fix it (not done in this run - the run had already landed its one engine change):
`gate.ratchet()` should fall back to `benchmarks/RANKING.csv` (STATE_REPO's sibling) when RANK
does not exist, or `rank.py` should set `gate.RANK = <published RANKING.csv>` before build_state().
Then `current_docs` reads 243 and the verdict is computed over the corpus.
