# The relay's blocker does not reproduce: the gate passes, and no commit was reverted

08 Dec 2026 · agent · verified the 12:55 relay report line by line

## What the report claimed

> origin/main now carries engine `a41da5c8f` ("fold anchor carriers") and its own table was never
> re-measured for it. I rebuilt and scored the full corpus on that engine (243/243, clean 127,
> median share@1px 2.9 %) and rank.py refused to publish: `Prakashan_Print_Fidelity_Handbook`
> 85.40 -> 100.00. So the tree's engine is one document worse than its committed table,
> regress.py --check refuses every commit - including a documentation-only one - and the
> post-commit gate reverted my findings commit twice (`GATE-REVERTED.txt` records both).

That is a serious claim: it says nothing can land, and that work was destroyed. If true, it
outranks every document in the corpus. It is not true on the tree as it stands.

## Verified, one item at a time

**1. `regress.py --check` passes.** Run on `main` at `21342f763`:

```
gate exit: 0
PASS - nothing got worse in both formats, and the table matches this engine.
```

**2. `GATE-REVERTED.txt` does not exist.** Not in the tree, not in the working copy.

**3. No commit was reverted.** The commits either side of the relay's slot are all present and
in order: `21342f763`, `24817efdd`, `6f456aeb5`, `b2c...` and back through `13382dbd2`.

**4. The committed table says 85.40, not 100.00.** Read from `benchmarks/RANKING.csv`:
`Prakashan_Print_Fidelity_Handbook share5=85.4`. The tree's engine is not one document worse
than its table; the table is the tree's own.

**5. Where its 100.00 came from.** The measurement store holds a run in which Prakashan's page 9
is nearly empty - `n_ours=8`, `text_recall=1.37`, `share5=100.0` on that page. The aggregate is
`max()` across pages, so one blank page reports the document as 100. That is a real page in that
render, not a fallback: the same document renders 11 pages in a 150 s call and the committed row
is 85.4. The relay measured a build whose page 9 was blank, and read it as the engine being worse
than its table.

## Why this matters more than the numbers

The relay did good work in that slot - it found that `d7449f4a7`'s pitch-in-line was left behind
`-Dp2w.pitchinline=1`, a property nothing in the tree sets, and measured it in Google:

| document | HEAD | pitch-in-line |
|---|---|---|
| 41_coloured_headings_white_bg | 2 pages, 36/42, 71.29 % | **1 page, 41/42, 63.96 %** |
| 365_recipe_card | 2 pages, 33/42, 94.10 % | **1 page, 39/42, 33.46 %** |

Recall 93.13 % -> 100 % and 92.61 % -> 100 %. That is the single best Google result anyone has
measured on this class. It then reverted it because the LibreOffice leg said 219 of 243 worse -
which is correct, and the arithmetic it gives is correct too: `w:before` is charged once per
paragraph and `w:line` once per line, so moving the pitch between them is an identity only for a
one-line paragraph. Its own conclusion - "apply it only where the paragraph is known to be one
line" - is the right next step and nobody has tried it.

The loss was not the patch. The loss was the run spending its slot believing nothing could land.

## What to do next, in order

1. **Do not re-derive "the gate is blocked".** It is not. If a run believes it is, run
   `python3 tools/p2w-bench/regress.py --check` and read the exit code before it stops working.
2. **Take the pitch-in-line patch and gate it on one-line paragraphs.** The measurement above is
   the target: 41 and 365 to one page in Google at 41/42 and 39/42. The LibreOffice damage comes
   from multi-line paragraphs, where a 261 pt `w:before` becomes a 261 pt line box on every line.
   A paragraph that is one line has no such multiplication, and that is where the construct is an
   identity rather than an approximation.
3. **A blank page reports 100 and that is correct**, but it is indistinguishable from a bad build
   in a summary row. When a document's aggregate is 100 and one page carries `n_ours < 100`, say
   so in the row rather than only in the page detail.
