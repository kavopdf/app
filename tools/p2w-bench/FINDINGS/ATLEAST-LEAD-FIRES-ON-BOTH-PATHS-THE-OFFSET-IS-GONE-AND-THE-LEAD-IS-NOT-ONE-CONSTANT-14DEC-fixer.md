# The atLeast lead now fires on BOTH flow paths — the 6.7 pt offset is gone — and the arm is still refused, because the lead is right for Noto and three times too big for Liberation

**14 Dec 2026, fixer slot 07:55 IST · STAGE A · engine in the tree at the start and at the end
`a8562a56bb5e7cb3`. Nothing landed. The tree is at HEAD.**

    gverify.py --report   : 244 verified | 13 pass every check | 215 fail at least one | 16 refused
    pagecount.py          : Google refused 16, LibreOffice refused 7, refused by both 4, Google-only 12
    pending.py            : 238 rows
    classpick.py          : exit 3, "PENDING FIRST"

Both refusal counts above zero, so STAGE A was the only work and `[page-count]` the only row kind.
Row 241, `363_warranty_card` (3 of 5 attempts at the start), was taken.

## 1. What was tried, and why this and not something new

`FINDINGS/THE-ATLEAST-ARM-MEASURED-ON-THE-INK-GATE-19-WORSE-AND-ITS-PAGE-FIRST-LEAD-IS-DEAD-13DEC-relay.md`
names one unmeasured 20-line change and nothing else: *a page-first signal that is true on both flow
paths (`DocxWriter.java:5595` and `:6522`), with the lead `0.4 x naturalEm(face) x size` twips*, and
it states the success criterion — *render the arm's .docx and HEAD's, diff every line's y; the first
line must land within 0.5 pt*. That is the work this run did.

**It was not the only thing found.** `atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch` does
not build on HEAD on its own: it calls `PdfToWord.FACE_LINE_EM` and that map is added by a *different*
patch (`atleast-reader-face-guard-13DEC-fixer.patch`). A patch that cannot build alone is a patch the
next run cannot use. The `PdfToWord.java` hunk was taken from the other patch and the pair is saved
as one patch here.

## 2. The change

    tools/p2w-bench/FINDINGS/patches/atleast-lead-on-both-flow-paths-AND-LATIN-DESCENT-UNSOLVED-14DEC-fixer.patch
    310 lines, applies cleanly to a8562a56b, builds with tools/p2w-bench/build-engine.sh

Two edits on top of the 13 Dec patch:

1. **`DocxWriter.java:6497`** — the second flow path cleared `ctx.newPage` *before* the `spacing(...)`
   call 30 lines below that reads it, exactly as the first path did. Captured into
   `boolean firstOnPage` before the reset. This is the change the 13 Dec finding asked for and it is
   the first time it exists.

2. **`PdfToWord.java`** — the `FACE_LINE_EM` map the patch needs, from the other patch.

## 3. The discriminating measurement — the criterion is MET

Converted HEAD and the arm with `ConvertOne`, rendered both in the same LibreOffice, compared every
text line's y by its text.

```
script-devanagari-heavy-08        HEAD     arm     delta
  line 1  हिंदी पाठ्यपुस्तक       58.20   58.10   -0.10
  line 2  श्रृंखला, संस्कृति…      93.70   93.20   -0.50
  line 3  कृष्ण जन्माष्टमी…       145.50  145.40   -0.10
  line 4  सस्वर गाययन कियया…       176.90  176.40   -0.50
```

The 13 Dec offset was **-6.70 / -7.00 on every line**. It is now **-0.10 / -0.50**. The page-first
lead fires, on both paths, and the per-page baseline offset the arm was refused for is gone. Criterion
met.

## 4. And the arm is still refused, on the LibreOffice ink gate

`measure1.py` against each document's own source, HEAD `share5` from `benchmarks/RANKING.csv`:

```
document                                HEAD     arm     verdict
script-devanagari-heavy-08              1.69    5.58    worse +3.89
script-kannada-05                       8.47    5.97    better -2.50
script-telugu-03                        3.67    4.56    worse +0.89
script-bengali-02                       2.84    3.19    worse +0.35
script-malayalam-06                     5.29    8.53    worse +3.24
gst-invoice-horizontal-rules-only       0.38   30.40    WORSE +30.02  <- the blocker
```

`gst-invoice-horizontal-rules-only` is a one-page Latin invoice that HEAD renders almost perfectly
(0.38). The arm displaces 30 % of its ink. `regress.py --check` refuses that, and it is right to.

## 5. Where the remaining error is, measured — it is the LEAD, and it is face-specific

The lead is `0.4 x naturalEm(face) x size`. Measured by rebuilding with `-Dp2w.atleastDescent=0` and
diffing every line again (the zero-lead arm's shift IS minus the descent the reader applies):

```
document                          face                    zero-lead shift   lead 0.4em gives   true D
script-devanagari-heavy-08        Noto Serif Devanagari   -6.70 (11 pt)     +6.84              ~6.70  OK
gst-invoice-horizontal-rules-only Liberation Sans         -1.30 median      +3.96 at 8.5 pt     ~1.30  3x too big
```

`0.4 x naturalEm` is 0.392 of the natural box for the Indic face and 0.131 for the Latin one. **The
descent share is not a constant of the construct.** One constant cannot serve both, and that is why
six arms have now been refused on this leg for six different documents.

The 13 Dec finding's own claim — *"the offset is the face's descent, `D = 0.4 x` the face's natural
line box"* — is true for the one face it was measured on and false as a general rule. That sentence
is the defect, not the construct.

## 6. Two narrowing arms tried and refuted in the same run

Both were built, converted and rendered; neither helped, and both are recorded so the next run does
not spend a slot on them.

**Cells out of the construct (`atLeastCells()` false).** Reason: on `363_warranty_card` a header cell
written `before=190 line=10 exact` became `before=0 line=200 atLeast` and LibreOffice laid the face's
natural box instead of the 0.5 pt it was told. Measured: `script-devanagari-heavy-08` goes
**5.58 -> 12.10** — the cell box is where the Indic page's own pitch lives, and taking it out is
worse than the row growth it prevents. **Refuted; cells stay in.**

**Fold the top gap off under the construct (`foldTopGapIntoMargin` skipped).** Reason: with the arm
on, the first paragraph's `w:before` is the lead, and the fold read the lead as a page-top gap —
`363_warranty_card`'s `w:pgMar w:top` went 904 -> 961 tw and every line landed 2.8 pt low. Measured:
`script-devanagari-heavy-08` **5.58 -> 12.10**, identical to the cells-out arm, because its real top
gap then stops being folded into the margin. **Refuted; the fold stays on.** The 2.8 pt on 363 is the
smaller of the two effects and 363 is one page in LibreOffice either way.

## 7. What this leaves the next run

The construct clears six Google refusals (`363_warranty_card` 2->1, `59_landscape_mixed_portrait`
3->2, `bus-timetable` 2->1, `price-list-2col-dense-right-aligned` 2->1,
`price-list-right-aligned-amounts` 2->1, `script-devanagari-heavy-08` 2->1 — measured through Drive by
the 13 Dec fixer). It is blocked by one quantity.

**The next attempt is the lead, and it is a measurement, not a guess:**

    for each face family the corpus substitutes (Liberation Serif, Liberation Sans, DejaVu,
    Noto Serif Devanagari) and two sizes, build with -Dp2w.atleastDescent=0, render in LibreOffice,
    and read D off the first line's shift. Replace ATLEAST_DESCENT_EM with a per-family table of
    D/size, exactly as naturalEm already is.

That is four documents and eight renders, no corpus build. `gst-invoice-horizontal-rules-only` is the
one to get right — it is the document that decides whether this arm can ever land, because it is the
one HEAD renders at 0.38.

Do not re-apply `atleast-reader-face-guard-13DEC-fixer.patch` or
`atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch` alone: the first is superseded by the
combined patch here, and the second does not build without it.

## 8. Numbers this run took, for the record

```
engine at start and end            a8562a56bb5e7cb3
Google refusals, start and end     16   (unchanged)
LibreOffice refusals, start and end 7   (unchanged)
Google clean / LO clean            13 of 244 / 66 of 228
documents measured before and after 6 on the LO ink gate, 2 line-by-line in LibreOffice
worst single document              gst-invoice-horizontal-rules-only 0.38 -> 30.40
full-corpus build                  244 in 1.0-1.6 min (corpus-convert.py -j 4)
regress.py --check on the tree     PASS - nothing got worse in both formats
committed                          this write-up, the combined patch, one ATTEMPTS.json row
```

## 9. The .txt gate fails on HEAD, and this run proved it rather than assumed it

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` prints **GATE: FAIL** with three rows, all of
the shape `population N -> N-1 (fewer partners can be judged); lines in order N -> N-1`:
`601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled` and one more. That is a
denominator drift, not a document that got worse.

**It is not this run's.** This run changed no `.txt` code, and the engine source is byte-identical to
HEAD (`git checkout -- app/src/main/java/com/kavopdf/app/engine/`). To prove it rather than reason
about it, the working tree was stashed and the gate was run again on a pristine `a8562a56b`:

```
GATE: FAIL   (244 documents compared against 244 in the baseline)
```

Same verdict, same three rows, no change from this run in the tree. **The .txt baseline in
`tools/p2w-bench/txt-gate/baseline.json` is stale against the tree's txt engine** and that is a
separate row for a run that takes the .txt side — not something to be silenced, and not something to
be loosened to get a commit through. It is recorded here so the next run does not mistake it for
damage it caused.

## 10. Trying to prove the change wrong — the fix is the load-bearing line

The claim in §3 is that `DocxWriter.java:6497`'s dead `pageFirst` is what stops the lead firing on
the second flow path. That was tested by reverting **only those two lines** and rebuilding, with the
rest of the arm untouched:

```
script-devanagari-heavy-08, first five lines, LibreOffice, y in points
  HEAD                          58.20   93.70  145.50  176.90  208.40
  arm WITHOUT the 6497 fix      51.50   86.70  138.80  169.90  201.70   (-6.7 / -7.0)
  arm WITH the 6497 fix         58.10   93.20  145.40  176.40  208.30   (-0.1 / -0.5)
```

Reverting the two lines restores the 13 Dec offset exactly. The fix is load-bearing and the
mechanism in §5 of the 13 Dec finding was right. The engine was then restored to
`a8562a56bb5e7cb3`, rebuilt, and `corpus-convert.py --ensure` confirms the corpus is warm on it.

## 11. CORRECTED — §11's first version was wrong, and the audit that broke it is recorded here

The first version of this section said the residual is per-line growth from
`max(the face's natural box, w:line)` and that the construct was therefore finished for this class.
**That was reasoning, not measurement, and it does not survive the numbers.** It has been replaced,
not deleted, because a claim this repo has to be able to read back is a claim with its correction
beside it.

**What broke it.** The y-deltas in §3 and §10 are at most **0.5 pt**. The ink instrument counts a
pixel as displaced at **2.40 pt**. A shift of 0.5 pt cannot move one pixel, so the geometry this
write-up measured cannot be the cause of `share5` 1.69 -> 5.58. The two numbers describe different
things and I had put one on the other. On three of the four Indic documents there is **no line-level
measurement in the repository at all** — only the two documents in §3/§10 were diffed line by line.

**The specific mechanism the audit proposed, and the measurement that refutes it.** `naturalEm(face)`
was being called with `runs.get(0).font` — the FIRST run's face — so on a paragraph that mixes a Latin
run with a Noto Indic run the guard read 1.164–1.277 em where the reader lays 1.555, which would let
every drawn pitch between 12.8 and 17.1 pt be declared absolutely and grown per line. That is a real
defect: a line box is the max over its runs, so its floor must be the max over its runs, not the first.
It is fixed in the saved patch (`tallestFace(runs)`, both flow paths). **Measured, it changes nothing:**

```
document                          first-run guard   tallest-face guard   HEAD
script-devanagari-heavy-08             12.10              12.10            1.69
script-kannada-05                       5.97               5.97            8.47
script-telugu-03                        4.56               4.56            3.67
script-bengali-02                       3.19               3.19            2.84
script-malayalam-06                     8.53               8.53            5.29
gst-invoice-horizontal-rules-only      30.40              30.40            0.38
```

Identical to the digit. So the guard was not the load-bearing term either, and **the residual is
still unexplained by any measurement in this run.**

**What is measured and does stand:**

- `atLeastCells()` **must be true**: with cells in the construct `script-devanagari-heavy-08` reads
  5.58; with cells out it reads 12.10. §6 is right.
- The lead is right for Noto and three times too big for Liberation Sans (§5, two builds, every line
  diffed). The per-family table is still worth doing: it is what removes
  `gst-invoice-horizontal-rules-only` 0.38 -> 30.40, the single largest regression.
- `gst-invoice-horizontal-rules-only` is 30.40 with the first-run guard, with the tallest-face guard,
  with cells in and with cells out. Four builds, one number. **That document is the one to solve and
  nothing tried in this run touches it.**

**The next attempt is not another arm and not another constant.** It is one line-level diff per
document, on the four Indic faces plus `gst-invoice-horizontal-rules-only`, of the arm against HEAD —
the same instrument §3 used, run on the five documents nobody has run it on. Every claim about *why*
the ink moves has so far been made without that diff, and two of them have now been refuted by it.
