# `350_question_paper`: where the segmentation splits one visual line into three paragraphs

19 Dec 2026, relay run, second Explore agent. Read-only map of `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`
at `ad83d3c73`, with file:line for every claim. **It corrects the repair named in
`QUESTION-PAPER-AUTO-LINE-IS-LOAD-BEARING-19DEC-relay.md`** - see the last section.

## 1. The decision

No separate segmenter class. `toLines()` -> `assignSegments()`/`assignColumns()` -> `toParagraphs()` -> `buildPara()`.
The paragraph decision is one branch in the group loop of `toParagraphs`, `PdfToWord.java:5569-5591`:

```java
if (sameRow(prevOnBaseline(group, line), line, pageWidth, rowWidth(group, line))) {
    group.add(line);
} else if (sameParagraph(last, line, pageWidth, blockRight)) {
    group.add(line);
} else {
    out.add(buildPara(...)); group = new ArrayList<>(); group.add(line);
```

`sameRow` is "same drawn line" (`:5710`), `sameParagraph` is "prose continuing" (`:5775`).

Upstream, the three fragments are ALREADY one clustered line: `toLines` clusters glyphs by baseline at
`:4167` with `tol = Math.max(0.9f, g.size * 0.18f)` = 1.44 pt at 8 pt, so `Explain the concept ...`
(120.9), `1a.` (121.9) and `[08]` (122.3) cluster. That cluster is then cut into three segments at
`:4219` (`outlier = Math.max(6f, median * 0.85f)` = 6 pt; the gaps are 8.0 pt and 82.3 pt) and each
segment becomes its own `Line` with `line.hardEnd = cutHere` (`:4291-4301`).

## 2. The same-baseline tolerance already passes

`PdfToWord.java:5715` (copies at `:5534`, `:5624`, `:5660`, `:5764`, `:5959`):

```java
float size = Math.max(prev.size, next.size);
if (Math.abs(prev.y - next.y) > Math.max(1.2f, size * 0.25f)) return false;
```

= 2.00 pt at 8 pt. The 1.0 pt and 0.4 pt offsets are **inside** it. **Widening this tolerance changes
nothing on this document** - the fragments are rejected on order and on `hardEnd`, not on y:

* `assignSegments` gives any line wider than 62 % of the content span its own slice (`:5443`,
  `l.right - l.x > span * 0.62f`); the question line is 419.6 pt of a 539.3 pt span, so it sorts
  before the label and becomes the segment head.
* `sameRow` refuses a fragment starting left of its comparator (`:5733`, `next.x < prev.x - 0.5f`) -
  label x 28.0 against question x 50.0.
* `sameParagraph` returns false on `prev.hardEnd` (`:5796`) and on
  `prev.right >= blockRight - size * 2.5f` (`:5797`; 469.6 against 547.3).

## 3. What a widened tolerance would touch

Six call sites in `PdfToWord` (`:5534`, `:5624`, `:5660`, `:5715`, `:5764`, `:5959`) plus the writer's
twin `DocxWriter.isRow` (`:6049`). Consumers of the `Para` structure: `DocxWriter`'s pitch model
(`:6079`, `:7013`, `flowRow` at `:6077-6080` - one pitch per row however many fields), `buildPara`
(`:5810`), `TxtWriter` (`:433-439`, and `:375` which returns null unless `p.lines.size() == 1`),
`mergeClusterTails` (`:889`), and the expected `.txt` for this document, which has `1a.`, the
question, `schemas.` and `[08]` on **four separate lines**.

## 4. The existing fold, and why it does not fire

`tools/p2w-bench/postpass.py:67-69` runs `corpus-convert.py:533`'s `_merge_baselines`, which loads
`tools/p2w-bench/merge-baseline-paragraphs.py`. Its gate (`:88-110`):

```python
def _collapsed_line(p):
    sp, before, line, rule = _spacing(p)
    if rule != "exact": return False
    return line < 0.5 * _natural_tw(p)
```

This document emits `w:lineRule="auto"`, so the pass folds **0 paragraphs**. Relaxing it to accept
`auto` is not enough: the fold appends runs in document order (question -> label -> marks, so it would
write `Explain ... 1a. [08]`) and the XML carries no x except `w:ind`, so a byte-level rewriter cannot
recover that the label sits to the left. `p2w.recut` is table column bands only (`:9327`); `p2w.row`
is row order (`:844`).

## 5. The recommendation, and the correction it forces

The in-engine precedent is `mergeClusterTails` (`PdfToWord.java:889-919`): it moves a `Para`'s first
`Box` into the previous `Para` on a 4 pt tolerance and carries `lines`/`lineX`/`lineY` across so the
`.txt` keeps its lines. A new pass in that shape - fold consecutive `Para`s standing on the previous
`Para`'s last baseline within 2 pt, **keeping the boxes separate and re-sorting by x**, carrying the
line arrays - touches no existing predicate and renders through `flowRow` as one paragraph with tab
stops at the measured x.

**BUT: a fold REMOVES line boxes, and Google bills every paragraph its own box (~2.75 pt measured in
`fold-zeroparas.py`, ~10.24 pt for 8 pt text). Removing boxes can only make Google's page SHORTER. It
cannot restore the 80.7 pt, and it moves the height in the opposite direction from removing the auto
construct (+73.7 pt, measured, and a refusal).** So the fold is a page-count-safety change, not the
height fix, and the sentence in `QUESTION-PAPER-AUTO-LINE-IS-LOAD-BEARING-19DEC-relay.md` that calls
it "the remaining repair" is wrong in the direction it implies. Recorded here rather than edited there,
because the measurement in that file stands and only its recommendation was too confident.

## Measurement that would prove the other 66 were untouched

1. `docx-content-changed.py --record`, rebuild, `--list` - the changed set must be a subset of the 67
   documents that carry the shape; anything else is a stop.
2. `regress-txt-gate.sh` (244 against 244) and `regress.py --check`; the `.txt` of all 67 must come
   back byte-identical, which is what carrying `lines`/`lineX`/`lineY` buys.
3. One Google and one LibreOffice render per changed document, page count against source - 67
   documents, already priced.
4. For this document: `<w:p>` down by 2 per question row, zero `w:line="17"`, 1 page on both renderers,
   and the new last-page ink bottom recorded so the height direction is measured, not assumed.

## What could not be determined without a build

Whether `bandsAreColumns` detects the marks column here (3 or 4 emitted paragraphs); the exact height
each renderer gives a floored `w:line="17" auto` box (measured in the repo's findings, not in the code),
so the sign of the height change from folding is not derivable from source.
