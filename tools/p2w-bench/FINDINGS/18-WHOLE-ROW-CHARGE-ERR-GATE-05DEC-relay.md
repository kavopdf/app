# 18_displacement: the brief's own next step is algebraically inert; the working form is a ceiling, not a floor

**05 Dec 2026, relay fixer slot 16:24. Status: UNLANDED, two patches ready, nothing measured in Google.**

## What the last run left as the next step

`LAST-MESSAGE.md` (15:57 run) closed with: *"Next attempt: gate the charge on the finding's own per-cell
`err` over the 1.5 pt floor instead of a global boolean - four probes, four minutes, acceptance test
**74 PASS and 362 PASS in one run**."*

This run read the engine to check that before spending the slot on it. It does not hold.

## The gate, as it stands

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:7201-7205`

```java
7201:  int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
7202:  if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
7203:          && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
7204:      cellBeforeTw = rowHeightTw - cellBoxTw;
7205:  }
```

`cellPlaced` is not in this gate. It is declared at `:7061`, set at `:7111`, read once at `:7114`
(`if (!cellPlaced && cellSz > 0f)`) to pick the fallback placement. Arm B's `&& !cellPlaced` was an
addition to a gate that never consulted the flag - which is why it reproduced arm A exactly.

## Why "gate on |err| > 1.5 pt" cannot move anything

`err` is not a variable in the engine; it exists only in the instrumented copy the finding was measured
with. Its engine equivalent, in twips, is

    placeErrTw = (rowHeightTw - cellBoxTw) + round(0.8 * cellBoxTw) - pageBaseTw

and for an unclamped placed cell `pageBaseTw` is the page's own baseline, so this reduces to
`deficitTw` - the same quantity line 7203 already gates on. Numerically on 362: rowH 168, box 8, page
baseline 128 + 6.4 = 134.4 tw, err = 168 - 8 + 6 - 134 = 32 tw = 1.6 pt = deficit 168 - 128 - 8 = 32.

So `|err| > 1.5 pt` is `deficitTw > 30 tw`, and the finding's own sample keeps 882 of 892 fired cells.
It is a re-spelling of the existing rule, not a new condition.

| reading | cells kept | 74 (err med 2.49) | 362 (err med 1.60) |
|:--|--:|:--|:--|
| charge iff `|err| > 1.5` (the brief) | 882/892 | charge kept -> stays FAIL 18 | charge kept -> stays PASS |
| charge iff `|err| <= 1.5` | 10/892 | PASS | FAIL 18 = arm B, already measured |

The floor sits in the wrong place for this pair. 362's median is 1.60 pt, 0.1 pt above it. What
separates the two documents is a **ceiling**: 362's max is 2.30 pt, 74's median is 2.49 pt.

## The two patches, both `git apply` clean against main

* `patches/P1-18-whole-row-charge-err-floor.patch` - the brief's hypothesis verbatim. **Predicted
  inert** (zero documents move). Safe, and its only value is that it settles the question.
* `patches/P2-18-whole-row-charge-err-ceiling.patch` - charge only where `|placeErrTw| <= 40 tw`
  (2.0 pt). **Predicted: 74 PASS, 362 PASS, 0 regressions.** This is arm B restricted to the cells
  where arm B was right: 362 keeps the charge on its whole population, 74 loses it.

Neither adds a paragraph, a `w:line` or a `trHeight`, so arm A's confound is absent. `pageBaseTw`
defaults to the writer's own foot placement, so non-placed and empty cells keep today's behaviour.

## Why it was not measured

`probe-docx.sh` needs Drive and Google export; this slot spent its measurement budget on the `.txt`
half (see `T01-SOURCE-CENSUS-05DEC-relay.md`). P2's 40 tw is a **pick between two documents'
medians**, which the comment at `:7185-7200` explicitly refuses ("MEASURED, NOT PICKED"). It needs
the four-probe run before it is worth anything.

## What would refute P2

The discriminating variable may not exist in the writer at all: with the charge on, 74 renders at
med_dy **+1.5 / worst +4.6** (text too low) and 362 at **-1.3 / worst 2.8** (flat, slightly high). Both
have `err > 1.5` on the same cells and the same rule helps one and hurts the other. That asymmetry
lives in how Google lays the row (content height vs declared `trHeight`), not in any declaration
`DocxWriter` writes. If so, no writer-side gate on `err` holds both, and the answer is pending item 1's
ramp construct, not this block.

Also unchecked: multi-paragraph cells. The charge's `cellBeforeTw` is reused as `before0` at `:7221`,
but `placeErrTw` is computed with the single-line `cellBoxTw`. Arm A dodged this with a
`parasAt(r,c).size() < 2` guard; neither patch adds it.

## The measurement that would land it

1. `git apply patches/P2-...` on a clean engine, build.
2. `probe-docx.sh` on 74 and 362. Accept only if **both PASS**.
3. If both pass, probe the five one-check-from-clean documents on 18: `marksheet-university-consolidated`
   (n_out 16 vs budget 9), `72_bank_statement_no_rules_right_amounts` (7 vs 4), `342_packing_list`
   (10 vs 3), `363_warranty_card` (11 vs 2), `41_coloured_headings_white_bg` (20 vs 2).
4. Regression watch: `16_right_aligned_amounts_txtpos` (42/42, half its cells lose the charge under P2).
