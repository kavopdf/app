# 18_displacement: the arithmetic is faithful, the POPULATION is not

**Run:** fixer, 22 Dec 2026. **Agent finding, read-only, not yet acted on.** The agent read
`verify_google.py` and reproduced every claim below with synthetic renders; I re-read the quoted
lines against the file in the tree and they are where it says they are.

## What is right

`18_displacement` is an inline block inside `compare()` (starts line 5183; the check is
6304-6456) with one helper, `_tol(size)` at 6366:

    6366|    def _tol(size):
    6367|        return min(max(0.35 * size, 1.5), 4.5)
    6402|        n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
    6407|        _budget = max(2, -(-len(ds) * 5 // 100))
    6408|        _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)

The tolerance, the budget and the tail factor are exactly what the module docstring says. `dy` is
baseline-to-baseline (`g["roy"] - r["roy"]`), not bbox top - the 27 Nov change that made it so is
recorded at 6425-6427. A rigid block offset is caught: +5.0 pt at 6, 6.8, 8 and 11 pt fails every
size; the boundary is sharp (at 8 pt, +2.5 passes and +2.9 fails; at 20 pt, +4.0 passes because
the tolerance caps at 4.5 and +4.6 fails).

**So this is not an instrument that measures the wrong thing. It is an instrument whose verdict
depends on the denominator.**

## What is wrong - four demonstrated ways a reader-identical page fails

`ds` is built from `pairs` (line 6388), i.e. only source runs the matcher paired, so `n` in
`max(2, ceil(0.05*n))` is a **match count, not the page's upright run count**. Clause 2
(`n_out == len(ds)`) then carries no minimum population at all.

1. A two-run page (cover title + subtitle), both 2.2 pt low at 6 pt type: tolerance 2.10, budget 2
   not exceeded, **fails** on `n_out == len(ds)`. The same 2.2 pt on 2 runs of 20 **passes**.
2. A one-run page 4.0 pt low at 11 pt (ratio 1.04, inside budget) **fails**; the same on a 24-run
   page **passes**.
3. One 6 pt run 4.3 pt out (ratio 2.05) fails a 24-run page under the tail clause; 4.1 pt passes -
   0.72 em of a 6 pt run, which is invisible.
4. Four upright runs whose render text differs only by a U+200B tab marker **fail with no dy
   measured at all** - line 6399-6401 appends the page to `bad_pages` when `ds` is empty, which
   charges a *completeness* failure (17's question) to 18.

Also: the upright filter is `abs(sin(angle)) <= 0.02`, and `sin(180) = 0`, so **180-degree text is
in the population** although the docstring says "upright". The code's own comment at 6357-6362 says
the 180-degree line belongs there, so this is a docstring defect, not a code defect.

## Why this matters to the goal

217 of the 223 failing documents fail 18_displacement. If a measurable share of those are failing
on clause 2 or clause 3 of a two-run page, then the clean count is understated and the ranking is
pointing at the wrong documents. **Before any change to the check, measure how many of the 217
fail 18 with `n_out == len(ds)` on a page carrying fewer than five matched runs** - that number
says whether this is worth an instrument change at all.

An instrument change cannot be landed cheaply: every verdict in `benchmarks/gverify/` is stamped
with the instrument's hash, so a change to this check re-measures the corpus. Do it in a run that
has the Drive budget for 244 documents, not in one that is landing an engine fix.
