# The .txt gate's one regression is the ENGINE, not the baseline

**05 Dec 2026 · fixer · measured on this pod, nothing estimated**

`tools/p2w-bench/regress.py --check` refuses every commit today on one row:

```
txt : 1 REGRESSION(S)
  price-list-2col-dense-right-aligned          new failing: t13_amount_columns
REFUSED.
```

The commit before this run (`67c9e5dc`) calls it "one baseline artifact left". **It is not an
artifact.** It is the row-format rewrite losing a check on a real document, and this finding is the
controlled experiment that separates the two readings.

## Why it matters

Every commit is refused while this row stands, including the four Stage-1 patches waiting to land.
So this row is not Stage-2 bookkeeping; it is the precondition for landing anything at all.

## The two readings, and the experiment that separates them

A row can go from pass to fail in two ways, and they have opposite remedies:

* **the ruler moved** - `verify_txt.py`'s `t13` rule got stricter, so a `.txt` that never changed is
  now judged differently. Remedy: the baseline row is the artifact, re-score it.
* **the output moved** - the engine's `.txt` changed and lost a column. Remedy: the engine.

The engine and the verifier both changed between the baseline (`5af1da34`, 3 Dec) and HEAD, so the
two are confounded. The experiment holds the verifier fixed and the output fixed in turn:

| .txt produced by | scored by | t13 | verdict |
|---|---|---|---|
| baseline engine `5af1da34` | ruler at `5af1da34` | pass | **PASS** 10/10 |
| baseline engine `5af1da34` | ruler at HEAD | pass | **PASS** 10/10 |
| engine at HEAD | ruler at `5af1da34` | fail (source 3, txt 0) | **FAIL** |
| engine at HEAD | ruler at HEAD | fail (source 4, txt 1) | **FAIL** |

Read down the columns: changing the RULER never changes the verdict (rows 1 vs 2, rows 3 vs 4).
Changing the OUTPUT changes it in both rulers (rows 1 vs 3). **The engine is the cause. The baseline
row is correct.**

Method: `git worktree add /tmp/wt-base 5af1da34`, engine compiled from that tree against the same
`tools/engine-verify/libs` classpath and android stubs (100 classes, 0 errors), the single document
converted with `ConvertAll`, then scored by both verifiers. `git show 5af1da34:tools/p2w-bench/verify_txt.py`
is the old ruler. The two `.txt` are 19,905 bytes (baseline engine) and 5,619 bytes (HEAD) - the
row-format rewrite `b8447c4a` is what changed them.

The independent instrument agrees: `tools/p2w-bench/txt-gate/baseline.json`, measured on engine
`c34d5c83` with `TxtWriter.java` unmodified, records this document as `t13 source=4 txt=1
verdict=fail`. That record was taken through `verify_txt.compare()` verbatim, so a third engine
independent of both above also fails it.

## What the defect is

The document is two price lists side by side, each `ITEM / PACK / TRADE PRICE`. The row format
(`b8447c4a`, "ek row ek line") puts one page row on one line, so the left table's amount and the
right table's ITEM share a line. The left amount lands wherever the preceding cell ended plus the
separator guard's one-column floor, so the amount column is ragged:

```
        Anchor Fastener 12T, black oxide   Nos          186.97  Hose Clamp M8 x 40mm, nylon ...
        Bearing IP65, nylon            Box of 100       473.53  Key Stock 6205 ZZ, hot dip ...
        Bearing SS 304, nylon               Mtr         1,049.50 Key Stock 6308 2RS, hot dip ...
        Cable Gland 20mm ID, hot dip galvanised Box of 50 2,759.15 MCB DIN 125, black oxide ...
```

Four amount columns are drawn; one survives. `t13` reads `source=4 txt=1`.

## Why no patch was built

The engine already carries a considered attempt and a written refutation of it. `TxtWriter.placeRow`
pulls a displaced figure back into its column out of the labels before it, capped at `PULL_MAX = 2`
columns, and its own comment says: *"On price-list-2col-dense-right-aligned the deficits are 3, 4 and
10 columns, so none of them is given and that document's .txt is unchanged."* The uncapped version
was measured on 5 Dec and rejected: pushing the column right clears `t13` and costs `t02` on the same
dense price list, because a large overrun moves every amount ten columns right of the page.

**One gap in the record:** that comment cites `FINDINGS/TXT-T13-PATCH-REFUTED-5DEC-fixer.md`, and
**that file is not in the tree**. The refutation exists only as a code comment. Anyone re-deriving
this will rebuild the same refuted patch. It should be written, and this finding is the closest
thing to it until someone restores the original.

## What would re-open it - and the branch this run refuted before writing it

The deficits on this document are 3, 4 and 10 columns and `PULL_MAX = 2`. The obvious untested branch
is a **column-scoped** pull: replace the flat 2 with `t02`'s own tolerance at the figure's column,
`max(2, 0.08 * want[k])`, which is 3.8 at column 48 and 4.8 at column 60. That would admit the 3- and
4-column deficits.

**Reading `forwardRow` refutes it, and the refutation is worth more than the patch.** `rowFloor(0)` is
`0`, so the room a pull can take out of the FIRST cell is the line's own leading spaces. `t02` scores
exactly that - the line's leading column, not the amount's column. So the binding constraint is
`max(2, 0.08 * start[0])`, measured at column ~8, which is **2**. And on the rows that need the pull
most, the label is long enough that PACK has one space of room:

```
Cable Gland 20mm ID, hot dip galvanised Box of 50 2,759.15
```

`start[1] - rowFloor(1) == 0`. The only cell with room is the first one, and moving it 3 columns takes
the line's leading column from 8 to 5 - outside `t02`'s tolerance of 2 at that column. **Every pull
large enough to fix `t13` on this row is large enough to break `t02` on the same row.** That is why
the 5 Dec patch was rejected, and it is a property of the page, not of `PULL_MAX`.

The real cause is one level up: **the row format welds two independent tables into one line.** The
left list's `TRADE PRICE` is hostage to the right list's `ITEM` start, and no per-cell pull can make
both columns true at once. A fix has to live in how a page row that spans two tables is emitted, not
in `placeRow`. That is the branch to measure next, and it is a design change, not a constant.

**Outcome: lead.** The row stays open. It is now known to be an engine regression with a named
construct, not a baseline artifact, and the gate cannot open until the construct is fixed.
