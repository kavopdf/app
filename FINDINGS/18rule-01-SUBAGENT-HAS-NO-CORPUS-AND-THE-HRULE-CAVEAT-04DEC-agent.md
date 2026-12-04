# The second agent landed no table, and why — plus the `w:hRule` caveat it did find

**Agent:** `18rule-01`, deployed 05:52, returned 05:54 (04 Dec 2026, fixer slot 04:59). **Question:** which
of the 21 documents that fail only `18_displacement` have the shape this run fixed — declared row heights
alternating between two values while the source page draws a uniform pitch?

**Result: no table. The sub-agent's sandbox had no repo and no corpus.** `/scratch/work/CS` did not exist,
`/scratch/work/p2w/corpus` did not exist, no findings file was readable, and the only repository its GitHub
connection could reach was `Onyx-Node/kavopdf-render-probe`, which holds no corpus. A sub-agent inherits the
MCP tools, not this run's filesystem. **Anything that needs the corpus must have the files passed to it with
`files=`, or be done in this sandbox** — that is the lesson, and it cost 74 seconds rather than a slot.

It did not return a guess, which is right, and it built a harness (`rowpitch.py`: modal gap between
consecutive span origins in the source PDF against the `w:trHeight/@w:val` sequence, with `A,B,A,B` detection
and the test `pitch_pt*20` inside the declared pair) and self-tested it on a synthetic 18.40 pt / 350-370 tw
pair, which recovered 18.40 → 368 tw and `pitch_between = true`. The harness is described in
`/scratch/input/18-SOLO-RULE-TARGETS.md`, not in this tree.

## The caveat it found, which matters more than the table

`w:trHeight` carries a companion `w:hRule`. **`exact` pins the drawn height; `atLeast` makes the declared
value a floor**, so an alternating pair declared `atLeast` is not a pair at all — the renderer is free to
grow each row to its content and the alternation disappears. This run's two clean documents are consistent
with it: `table-with-no-header-row`'s rows are `hRule="exact"` and the rung change moved them;
`320_balance_sheet_statutory`'s second table was `hRule="atLeast"` and it did **not** respond to the
declaration until it was set to `exact` as well. **Any census of this shape must record the rule, and the
engine rule must only be applied to rows it emits `exact`.**

That is the correction to make before the target list is worth building: measure `hRule` first, then pitch.
