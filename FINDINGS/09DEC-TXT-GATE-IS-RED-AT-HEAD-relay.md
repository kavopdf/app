# The txt gate is RED ON AN UNMODIFIED HEAD — measured 09 Dec 01:22-02:40 IST, relay slot

## What was measured

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` was run twice on the same pod, minutes apart:

| tree | result | documents it calls worse than the recorded baseline |
|---|---|---|
| **HEAD, nothing changed** (`git stash` of the only patch, engine rebuilt from the tree) | **GATE FAILED** | `315_gazette_notification`, `62_two_col_newsletter_pull_quote`, `magazine-2col-pullquote-spanning` |
| HEAD + the eq-inline-01 patch (attempt 3) | GATE FAILED | the same three, **plus** `Prakashan_Print_Fidelity_Handbook` |

The exact numbers, HEAD:

```
315_gazette_notification            rows 12/21 intact -> 8/21 intact
62_two_col_newsletter_pull_quote    rows 28/31 intact -> 26/31 intact
magazine-2col-pullquote-spanning    rows 29/35 intact -> 27/35 intact
```

## Why this matters more than any one patch

HARD RULE 1 of the fixer prompt names two gates that must pass before a commit:

    python3 tools/p2w-bench/regress.py --check
    bash tools/p2w-bench/txt-gate/regress-txt-gate.sh

The first passes. The second **cannot pass on this tree at all**, because it fails on a tree with
no change in it. Every engine patch in every class is therefore unlandable through this gate until
either the three documents are fixed or `txt-gate/baseline.json` is re-recorded against an engine
that actually produces these `.txt` files.

This is not a claim about intent — it is the difference between the two runs below, taken on the
same corpus, same pod, same baseline file, one after the other.

## Proof it is not the patch: `magazine-2col-pullquote-spanning`

For that document the patched engine produced a `.txt` **byte-identical to HEAD's**:

    diff head3/magazine-2col-pullquote-spanning.txt mine_mag.txt   -> 0 lines

and the gate still reported it as `29/35 intact -> 27/35 intact`. A document whose bytes did not
change cannot have been made worse by the change. The three documents are a baseline problem.

## The one document the patch DID move: `Prakashan_Print_Fidelity_Handbook`

Attempt 3 (a 1.6 em width gate on the superscript fold) changed that document's `.txt`: nine blank
lines removed and the footnote-marker line rewritten, taking row integrity 381/471 -> 380/471. That
is a real, attributable regression in the `.txt` half, and it is the reason attempt 3 was reverted
rather than committed. Attempt 5 (a size-uniformity discriminator) removed that regression and
removed the fix with it.

## What a run should do next

1. Decide which is true for the three documents: the baseline is stale, or the engine regressed.
   `--baseline-from-txt` re-records a baseline from `.txt` already on disk, and doing that without
   first saying which of the two it is would be changing the ruler to pass.
2. `315_gazette_notification` is a legal gazette — 4 of its 21 rows are judged broken by the
   instrument, including `PUBLISHED BY AUTHORITY` and `(1) (2) (3)`. A column-header row being
   called broken is worth checking against the instrument, not the writer.

## What was NOT done

Nothing was re-recorded, nothing was deleted, and no gate was waived. The tree is at HEAD.
