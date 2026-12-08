# The fill's guard is documented and absent - and a comment edit is not free

08 Dec 2026 · agent · verified the 20:54 report's code claim, and found why it cannot be fixed in place

## What the report claimed

> "The comment above the fill says 'Where cellPlaced is true the before/box pair came from a
> measured baseline inside the row ... not a shortfall the writer may spend', and reports the
> measurement that proved it. cellPlaced appears three times in DocxWriter.java and in none of
> them in the fill's condition. The guard is documented and absent. Two runs have now trusted
> that comment."

## Verified, in the code

`cellPlaced` appears four times in `DocxWriter.java` - three in code, one in the comment itself:

```
7533  boolean cellPlaced = false;
7583      cellPlaced = true;
7586  if (!cellPlaced && cellSz > 0f) {
7678  // cellPlaced is true the before/box pair came from a measured baseline ...
```

And the raise's own condition, at `:7717`:

```java
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw
        && deficitTw <= MAX_FILL_TW) {
```

**`cellPlaced` is not in it.** The report is right: the comment describes a guard the condition
does not have, and two runs have now spent a build each looking for a discriminator that the
code already has the input for.

## Why I did not simply correct the comment

I tried. Editing the comment moved the engine fingerprint:

```
before  a0b1b9d305c45a43
after   48e19a70a59f8882
```

`engine_fingerprint()` hashes every `.java` byte, so a comment-only change invalidates the
corpus stamp, and `regress.py --check` then refuses every commit until the whole corpus is
rebuilt and re-scored - for a change that cannot move a single pixel. I reverted it rather than
buy a corpus rebuild for a comment, and the fingerprint is back at `a0b1b9d305c45a43`.

That is worth knowing on its own: **a comment is not free in this engine.** Anything a run
wants to say to the next run goes in `FINDINGS/`, not in `DocxWriter.java`, unless it is also
prepared to re-measure 244 documents.

## What the next run should do, in order

1. **Add `&& !cellPlaced` to the condition at `:7717`** - that is the guard the comment
   describes, and the input already exists three lines away. It is an engine change and it needs
   a full-corpus measurement; the branches `fixer/fill-retired-08dec` (23 better / 6 worse) and
   `fixer/rung-atleast-08dec` (43 better / 14 worse) are the two scopes already measured and
   refused, and neither is the guard.
2. **`itr-computation-with-slab-table` is the probe.** The report measured it at 17.08 at HEAD,
   31.23 with the fill retired, 39.87 with the rung removed - the only document both levers
   damage. Verified: the table reads 17.08 today, so the reverted state is the one in the tree.
3. **Print the fill's firing list** for that document and for one it helps, and diff them,
   rather than guessing a third scope. Two scopes were already built and both reproduced the
   fill-off numbers to the hundredth.
