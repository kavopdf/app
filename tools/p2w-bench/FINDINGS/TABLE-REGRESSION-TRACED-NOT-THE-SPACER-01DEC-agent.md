# The 84-document table regression: traced to a commit window, and the spacer is NOT the cause

Investigated 1 Dec against RANKING.csv and the 15 Nov baseline. **No engine change was kept** - the
candidate fix was built, converted and measured, and it moved nothing. That is recorded here so the next
run does not repeat it.

## What the regression is

`table-with-no-header-row`, the worst of the 84:

```
signature     displacement
problem       content-present-wholly-displaced
text_recall   100.0      all the text is there
chars_missing 0
median_pt     4.8        the text sits 4.8 pt off
share5        0.61 -> 47.48
```

Nothing was lost. The content was **pushed**. Of the 84 documents that got worse, **40 are table-shaped
with a mean delta of +9.9**, against +3.4 for everything else. One construct, not 84 faults.

## When it happened

| commit | date | share5 |
|---|---|---|
| `6582e6a7` | 26 Nov 20:47 | **0.61** |
| `560986db` | 27 Nov 20:43 | **47.48** |

Two engine commits fall in that window:

- `8fb4f503` 27 Nov 02:13 - "table gap spent as w:before (70 %), pitch-bound rows declared 10 twips under"
- `33863086` 27 Nov 11:57 - "a single-line cell is written at its row's height"

Both are still in the tree. **Neither was reverted.**

## The candidate fix, and why it is wrong

`8fb4f503` replaced a clamp with a fraction:

```diff
-  int spendTw = Math.min(wantTw, roomTw);
+  int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);   // 0.70 * want
```

A clamp cannot spend more room than the page has. A fraction never looks at the room: on a row that
wants 400 tw and has 120, it spends 280 and pushes the row 160 tw - 8 pt - past where it belonged. That
matches `median_pt 4.8` closely enough to look like the answer.

**It is not the answer.** The clamp was restored as `Math.min(Math.round(SPACER_SPEND_FRAC * wantTw),
roomTw)`, the engine rebuilt, the document converted and measured:

```
before 47.48 -> after 47.48   (+0.00)
```

Byte-identical? No. The first difference is the spacer itself:

```
BEFORE  w:before="172"  w:line="75"   lineRule="exact"
AFTER   w:before="0"    w:line="247"  lineRule="exact"
```

The clamp set `spendTw = 0` because `room` was 0, so the whole gap stayed in `w:line` - the behaviour
before 27 Nov. **And the score did not move by a hundredth.** The spacer is not what displaces this
document.

## What is left

`33863086` - "a single-line cell is written at its row's height" - is the untested half. The document
carries **78 `w:tr` rows**, so a row-height rule is the shape of fault that would move it, and the
commit's own reasoning is that Google lays a cell at its content height rather than honouring
`w:trHeight`.

**It has not been tested. Do not treat it as the cause.** The method that refuted the spacer is the one
to use: revert that single commit on a built engine, convert the document, measure, and require the
number to move before believing anything.

## Two things this run got wrong, written down so they are not repeated

1. **The first `ConvertOne` invocations passed a file path where the tool takes a DIRECTORY**
   (`ConvertOne <in.pdf> <outDir>`), so every "docx" was a folder. `measure_doc` then spent nine
   minutes retrying `soffice` against a directory and reporting "no render". Read the usage line.
2. **A plausible mechanism with matching arithmetic is not evidence.** 160 tw = 8 pt next to a measured
   `median_pt` of 4.8 read like proof. It was not; the measurement said no, and the measurement is the
   only thing that counts.

## Cost of the refuted candidate

None - it was reverted before any commit. The engine in the tree is unchanged from `7c4d42a`.
