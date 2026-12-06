# The Indic cluster split: the fragments are two PARAS, and attempt 2 passes the .txt gate

**06 Dec 2026, fixer slot.** Engine at HEAD `ebbffd9f8191d9ca`. Three attempts made, each built and
measured. **Not committed**: the change is in `PdfToWord.toLines`, which feeds the `.docx` as well as
the `.txt`, and the docx rescore (`score-slice.py`) needs ~35 minutes this slot did not have. The
patch is saved at `FINDINGS/TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch`.

## First: the question the 04 Dec run left open is answered, and it kills the 04 Dec conclusion

That run ended with one decisive step named:

> dump the `PdfToWord.Result` for `script-tamil-01` and read whether the two fragments are one Para
> with two `lineY` entries or two Paras.

Done (`tools/engine-verify/Probe.java`, 40 lines, `Para.runs` / `Para.lines` / `lineX` / `lineY`):

```
--- para 2 top=97.00079 left=51.1        lines=1  L0 x=51.1      y=97.00079 |பள்|
--- para 3 top=97.00079 left=74.783005   lines=1  L0 x=74.783005 y=97.00079 |ளி விழா அறிக்கை|
```

**Two Paras, one line each, the same y.** Not one Para with two lines.

So `TXT-INDIC-CLUSTER-SPLIT-IS-A-TXTLINE-NOT-A-TOLINES-CUT-04DEC-fixer.md` is **wrong**: the break is
NOT downstream of `toLines`, and it is not `TxtWriter`'s column split. `toLines` cut the line into two
segments and each segment became its own `Para`. The `.txt` indent tracks the segment's own x (74.783,
the virama's ink position) because that is the Para's `left`.

The sibling note's "do not re-probe `toLines`, it is measured out" is itself measured out: the 04 Dec
refutation (t01 60.5 -> 59.7) was produced by the patch version that wrote
`ref = gAdvances ? prev : anchor`, which still measured from the mark in the common case. The patch on
disk is the corrected `ref = anchor`.

## ATTEMPT 1 - the recorded patch as written, `ref = anchor` AND `gAdvances &&` on the cut

Built, whole corpus converted, measured against HEAD with `gate_metrics` (before = HEAD engine,
after = patched engine, 244 of 244 both sides).

The word split IS fixed: para 2 becomes one line `பள்ளி விழா அறிக்கை`, `சென்னை` rejoins.

**REFUTED by row integrity.** `GATE: FAIL`.

```
script-bengali-02    rows 10/14 intact -> 7/14 intact   (3 rows became broken)
script-gujarati-04   rows 15/26 intact -> 14/26 intact  (1 row became broken)
Account_Opening_Form_Fillable_filled   t08 population 264 -> 263, verdict still pass
```

Cause: the patch also refuses to cut AT a zero-advance glyph (`if (gAdvances && ...)`). Where a mark
sits at a real row boundary the cut is genuine, and suppressing it welds two cells into one line.

## ATTEMPT 2 - keep the measurement fix, drop the cut suppression

One line removed: `gAdvances &&`. `ref = anchor` stays, so the phantom gap is still measured from the
last glyph that actually advanced the pen.

**GATE: PASS** (244 documents against 244 in the baseline):

```
IMPROVED: 1
  script-tamil-01                rows_intact 11 -> 12
no document got worse on rows, t02, t13, t08 or pushed cells.
worse = 0, better = 1  (per-document rows_intact, 244 compared)
```

Structure checks on the same 244 `.txt`, four checks, unchanged instrument:

| | before (HEAD) | after (attempt 2) |
|---|---:|---:|
| documents failing >= 1 structure check | **33** | **32** |

The remaining split is the **space**, not the line: `சென ்னை`, `இன   ்று`,
`பாடநூல்களும     ்`. The line is joined; a space is still written in front of the virama.

## ATTEMPT 3 - no space before a combining mark (Unicode class, not geometry)

`Character.getType(g.text.codePointAt(0))` in `{NON_SPACING_MARK, ENCLOSING_MARK,
COMBINING_SPACING_MARK}` -> never insert the space. Built, converted `script-tamil-01`,
`78_mixed_english_devanagari_line`, `77_arabic_rtl_document`, `script-mixed-indian-07`,
`script-bengali-02`, `script-gujarati-04`.

**No effect**: `சென ்னை` is byte-identical. So the space in front of a Tamil virama does not come from
the space test in the text assembly this run patched, and the guard is reverted rather than landed as a
no-op. That is the next run's first question: the space is inserted by a different writer than the one
at `PdfToWord` ~4679 (`glyphText(...)` ~8712 has its own `prevAdvances && gap > max(1.5, size*0.18)`
test, and it is not yet established which of the two writes a body line).

## What the next run does, in order

1. `git apply FINDINGS/TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch`
2. `python3 tools/p2w-bench/score-slice.py` until it says DONE (~35 min), then `rank.py`
3. `python3 tools/p2w-bench/regress.py --stamp --only docx && python3 tools/p2w-bench/regress.py --check`
4. commit with: `.txt` gate PASS (0 worse, script-tamil-01 rows 11->12, structure 33->32), and the
   docx numbers step 3 prints.

Do not re-run the `gAdvances &&` variant: it is measured, 2 documents, 4 rows.
