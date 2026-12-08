# eq-inline-01 is the superscript fold; the fold cannot be narrowed without spreading a box

**08 Dec 2026, fixer.** Row `regression:eq-inline-01`, `pending.py` row 1. Attempt 1 of 5.
Patch: `fixer/eq-inline-01-superscript-fold-08dec` @ `b5f09ec74`. **It did not land.**

---

## 1. What the row said, and what is actually true of it

`pending.py` row 1 read `share5 3.36 -> 6.16 (+2.80)`, "better on 15 Nov".

**That framing is wrong, and the row should be re-read before it is worked again.** eq-inline-01
was added to the corpus on 3 Dec (`4685fb772`) and its baseline row was back-filled the same day
(`3a2292157`). The 15 Nov engine, `ead0d0ef4`, measures **6.85** on this document. The engine's real
trajectory is:

```
6.85  (15 Nov engine, ead0d0ef4)
3.36  (3 Dec, accfd2637)      <- the number the baseline row records
6.16  (4 Dec, 5f025c389)      <- the regression
6.16  (HEAD today)
```

So there IS a real single-commit regression of **+2.80**, and it is isolated below. But the
document is *still better today than it was on 15 Nov*, so "restore a known-good state" here means
"get back to 3.36", not "get back to 15 Nov".

## 2. The commit, measured

`5f025c389` *"PdfToWord: widget ka appearance text aur superscript marker ab .txt mein aate hain"*
(4 Dec). Its parent `8842d3f37` is adjacent - no commit between them.

| engine | share5 | share10 | text_recall |
|---|---:|---:|---:|
| `8842d3f37` parent | 3.36 | 1.88 | 99.68 |
| `5f025c389` the commit | **6.16** | 4.51 | 96.83 |
| HEAD | 6.16 | 4.51 | 96.83 |
| `5f025c389` with `attachSuperscripts(split);` commented out | 3.36 | 1.88 | 99.68 |

The ablation is the proof: one call commented out, the rest of the commit still in the build,
3.36 exactly.

## 3. The mechanism, and the one that is NOT the mechanism

`attachSuperscripts(List<Line>)` in `PdfToWord.java` folds a raised line back onto a host line so
that `"cent.1"` is one string. A `Line` carries **one** baseline, so the folded glyphs are written on
the host's baseline and lose their rise.

**The rise is not the damage, and this was measured, not argued.** `w:position` was added to
`Run` and written into `rPr` (13 raised runs appeared in the .docx, `w:val="8"` and `"9"`, and
LibreOffice put the exponent back at top 104.90 against the source's 106.09):

```
eq-inline-01 with the fold + a real w:position raise   6.18   (was 6.16)
```

It moved the number **up by 0.02**. Two independent reasons:

* **`w:position` is a construct Google ignores.** `google_safe.py` lists it -
  *"Google ignores w:position; a raised or lowered run renders on the baseline."* Restoring the
  rise that way cannot fix anything in the renderer that is the truth. The gate refused it on
  `eq-mixed-06`, `journal-2col-with-footnotes`, `property-tax-receipt`, `script-bengali-02` and
  `eq-matrix-05` - 3 to 9 `w:position` carriers each against a mark of 0.
* **The damage is TEXT, not height.** `text_recall` stays at 96.83 with the raise restored, and
  goes to 99.68 the moment the fold stops taking the fragment. The produced text reads:

  ```
  V and the= 4pr33surface area is S = 4pr2.
  ```

  A whole display-equation fragment, `= 4πr3`, was welded into the middle of a sentence and the
  characters that fell out of order left the page. `share5` counts ink that is no longer where the
  page drew it, and 30 characters of it were.

## 4. The cause: every gate accepts a fragment as a marker

`attachSuperscripts` was written for a footnote marker - one to three glyphs that FOLLOW the last
word of a line. Its gates are:

```
supMax <= kMax * 0.9            smaller than the host
gap in (0.2, kMax * 0.55]       raised
sup.left  >= k.left  - kMax*0.6
sup.right <= k.right + kMax*1.5
supW <= max(kMax*4, (k.right-k.left)*0.5)
```

A fragment of a display equation is smaller than the prose around it, raised, and sits **inside**
the prose line's bounds - so it passes all five. Nothing in the list asks whether the raised run is
a marker at all.

## 5. The patch, and why the gate refused it (correctly)

One guard, ten lines, on the width of the raised run:

```java
// A MARKER IS SHORT. A footnote marker is one to three glyphs - "1", "12", "*" - and so is a
// formula exponent. A FRAGMENT of a display equation is not.
if (supW > kMax * 1.6f) continue;
```

Full corpus, 243 scored, `rank.py` verdict **`OK: no regressions against baseline`**:

| document | before | after | text_recall |
|---|---:|---:|---|
| **eq-inline-01** | 6.16 | **3.61** | 96.83 -> **99.68** |
| eq-mixed-06 | 8.25 | 8.25 | unchanged |
| journal-2col-with-footnotes | 6.31 | 6.31 | 100.00 unchanged |
| eq-matrix-05 | 23.87 | 23.87 | unchanged |

An earlier variant that narrowed on *position* instead of width (`sup.left >= k.right - kMax*0.35`)
gave eq-inline-01 **3.53** - marginally better - and **eq-mixed-06 8.25 -> 9.89 (+1.64)**, a real
share5 regression. So the discriminator has to be the width of the marker, not where it sits: on
eq-mixed-06 the folds that matter are narrow, and taking them away costs layout.

**`regress.py --check` then refused, and the refusal is right:**

```
Prakashan_Print_Fidelity_Handbook: w:drawing 503 now, the mark has 502 for this document
Prakashan_Print_Fidelity_Handbook: wp:anchor 503 now, the mark has 502 for this document
Prakashan_Print_Fidelity_Handbook: w:spacing-letter 93 now, the mark has 88 for this document
```

Measured both ways, so this is the patch and not drift: the unpatched engine gives **502 / 502 / 88**
on that document and the patched engine gives **503 / 503 / 93**. The cause is structural - a raised
line that is no longer folded stays a `Line` of its own, and a `Line` that is not on the text grid is
what `ctx.positioned` routes into an anchored box. **Not folding a fragment buys the text back and
pays for it with a box Google rasterises**, which is the construct the whole project exists to
reduce.

`google_safe.py --mark` may only fall, and `--reason` is for "the old number was measured on
something other than this engine's output". Neither is true here. There is no honest way to raise
the mark for this, so **the patch is on a branch and main is clean**:
`fixer/eq-inline-01-superscript-fold-08dec` @ `b5f09ec74`.

## 6. What the next attempt should do, in one line

**The fold must not be avoided - it must be made lossless.** Keeping the fold and putting the raise
back is dead (`w:position` is ignored by Google). What is left is the other half: `attachSuperscripts`
rebuilds `k.text = textOf(k.glyphs)` after inserting the fragment's glyphs **by x**, and that
re-ordering is where the 30 characters go. Fold the glyphs, but do not re-derive the host's text from
an x-sorted list that now mixes two rows. Measure `text_recall` on eq-inline-01 - it is 99.68 the
moment the text survives, and share5 follows it.

The second half of the same question, unmeasured: `sameRow()`/`addRowMates()` already write
same-baseline fields as one paragraph. Whether the fragment is a *row* that should have been merged
there, rather than a superscript at all, has not been checked.
