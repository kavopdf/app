# The mark-edge guard fixes the Tamil word split and breaks Bengali — MEASURED, REVERTED

**23 Dec 2026 · fixer slot · engine at HEAD `64b0ff96fafdab9b` · NOTHING LANDED**

## Why this run opened this at all

`pending.py` row 2 is `txt:Prakashan_Print_Fidelity_Handbook` and row 6 is
`regression:script-tamil-01`. Nine `.txt` documents fail (235 of 244 pass). Five of them fail the
SAME pair — `t01_word_accuracy` together with `t07_symbol_counts` — and four of those five are
Indic-script documents:

| document | t01 before |
|:--|--:|
| `script-tamil-01` | 62.0 |
| `script-bengali-02` | 96.3 |
| `script-kannada-05` | 75.2 |
| `script-malayalam-06` | 70.0 |
| `Prakashan_Print_Fidelity_Handbook` | 98.3 |

A single defect in the shared extractor would explain all five, so it was worth one attempt.

## The mechanism, read out of the engine rather than reasoned about

`PdfToWord.toLines` cuts one baseline into segments at three tests — `wideGap`, `overlap`,
`crossesGutter` — and every one of them reads the space between two glyph **boxes**. A combining
mark has no box: the page gives it a zero advance and draws it inside the cluster it belongs to.

Instrumented with a temporary `-Dp2w.debugCuts` print in the cut branch (removed again before this
commit — it is not in the tree) and converted `script-tamil-01` through `ConvertAll`:

    CUT wide=true  ovl=false gap=6.19  outlier=6.00 median=0.00 prevW=0.00 gW=13.87 prev=் next=ள   x=74.78
    CUT wide=false ovl=true  gap=-7.11                prevW=14.71 gW=0.00 prev=ன next=்   x=76.40
    CUT wide=true  ovl=false gap=7.10  outlier=6.00 median=0.03 prevW=0.00 gW=14.35 prev=் next=னை x=83.50
    CUT wide=true  ovl=false gap=6.13  outlier=6.00 median=0.00 prevW=10.16 gW=0.00 prev=ம next=்  x=443.63

**142 cuts on that one page, and 80 of them have a zero-width glyph on one side.** The mark sits a
whole advance away from its base (`prevW=0.00`, `gap=6.19` against a 6.00 pt floor) so it reads as a
`wideGap`, or it sits before the end of the base so it reads as an `overlap`. Either way the line is
cut in the middle of a word: the `.txt` carries `பள்` and `ளி விழா அறிக்கை` as two rows, the `.docx`
carries them as two paragraphs, and `t01` reads 62.0 where the source is 100.

## The change that was built

One guard in `toLines`, suppressing all three cut tests when either side of the boundary is a
zero-advance glyph (`prev.width <= 0.01f || g.width <= 0.01f`). The gutter test is suppressed for
the same reason. A cut between two glyphs that both have ink is untouched.

Built (`javac` over `app/src/main/java`), converted through `ConvertAll`, scored with
`verify_txt.py` — the instrument the `.txt` rows are scored with.

## Measured, before -> after

| document | t01 before | t01 after | t07 | verdict |
|:--|--:|--:|:--|:--|
| `script-tamil-01` | 62.0 | **73.6** | 758/756 unchanged | better, still fails |
| `script-malayalam-06` | 70.0 | **70.9** | unchanged | better, still fails |
| `script-kannada-05` | 75.2 | 75.2 | unchanged | no change |
| `eq-inline-01` | 92.3 | 92.3 | — | no change |
| `Prakashan_Print_Fidelity_Handbook` | 98.3 | **98.2** | 1120 unchanged | very slightly worse |
| `script-bengali-02` | 96.3 | **79.9** | 733/728 unchanged | **WORSE by 16.4** |

`script-tamil-01`'s paragraph count fell 41 -> 16, which is the word split actually closing. And it
is still a failed attempt, because Bengali falls sixteen points.

## Why Bengali falls, and why that is the real finding

Welding the fragments into one line exposes a SECOND defect that the cut was hiding. Bengali:

    before  'বিদ্যালয়ের বার্ষিক সাংস্কৃতিক উৎসব'
    after   'ৃবিদ্যালয়ের বার্ষিক সাংস্কতিক উৎসব'

The pre-base vowel sign `ৃ` moves from inside `সাংস্কৃতিক` to the START of the line, and one
character of the word is lost with it. The `.txt` places characters by column, and a pre-base mark
is drawn to the LEFT of its base — so once the fragments are one line, x-order is not Unicode order
and the mark lands before the word it belongs to.

That is the same statement `FINDINGS/INDIC-JOIN-IS-A-DOCX-REGRESSION-AND-THE-TXT-WELD-IS-REFUTED-06DEC-relay.md`
made from the other side: *"the glyph stream knows and the Para model has thrown away"*. This run
adds the measurement that settles what the next attempt must carry.

## What the next run must NOT do

1. **Do not land the mark-edge guard alone.** It is `+11.6` on Tamil and `-16.4` on Bengali. A guard
   that lowers one document and breaks another is not a fix, and the commit gate would refuse it.
2. **Do not re-run the 06 Dec `toLines` join or the `TxtWriter` cross-para weld.** Both are refuted
   on 179 documents and the patches are kept.

## What is left, now with a number on it

The cut and the cluster order are ONE defect and must land together. Preventing the cut is
necessary (it is worth +11.6 on Tamil on its own) and it is not sufficient: the welded line has to
carry its glyphs in CLUSTER order, not in x order, or the pre-base marks move to the front of the
word. Concretely, the next attempt should:

* keep the mark-edge guard in `toLines`, and
* in the same change, order the welded segment's text by Unicode cluster (base + following marks)
  instead of by x, so `ৃ` stays inside `সাংস্কৃতিক`,

then measure `script-bengali-02` and `script-tamil-01` together — Bengali is the document that
fails when only the first half is done, so it is the acceptance test for the second half.

`eq-matrix-05` and `script-telugu-03` were converted with the guard too and were unchanged
(`t12_word_invention` is their only failure, before and after); `legal-pleading-us-02` unchanged.

## State left behind

The engine is reverted to HEAD; `git diff app/` is empty. Nothing was committed to the engine. The
`.txt` artefacts in `/scratch/work/p2w/out` are the HEAD build.

## The second half, specified from the code (sub-agent, same run)

Two sub-agents were deployed this run. The second was asked only this: *can the .txt emit Indic text
in cluster order with the data that already reaches it?* Answer, with the evidence it returned:

* **The glyph list is not x-sorted — it is baseline-sorted and stable, and `orderRuns` sorts only at
  RUN granularity.** `PdfToWord.java:4371-4381` sorts by `a.y` with the comment *"Sorting by x here
  interleaved them"*, and `PdfToWord.java:3986-3994` sorts runs by `a.get(0).x` and never touches the
  glyphs inside a run. So a shaper that draws a pre-base matra before its base leaves
  mark-then-base in the list.
* **`textOf` concatenates `Glyph.text` in list order and never reorders an Indic line.**
  `PdfToWord.java:5011-5067`; the only post-pass is `logicalOrder`, which returns the string
  untouched unless the line is RTL-dominant (`PdfToWord.java:10770`).
* **By the time `TxtWriter` runs, the glyphs are gone.** `Para` has `List<String> lines`,
  `List<Float> lineX/lineY/lineSize` and `List<Run>` of strings (`PdfToWord.java:155-183`); `Line`
  still holds `List<Glyph>` (`PdfToWord.java:3849`) but no `Line` reaches the writer. `TxtWriter`
  reads only `para.lines` + `lineX` (`TxtWriter.java:1319-1323`).
* **A pre-base swap is a pure, length-preserving string transform**, so it can live in
  `TxtWriter.appendPara` at `TxtWriter.java:1319` without moving a single column.
* **But that would fix only the .txt.** The .docx runs are built from the same glyph order
  (`runsOf(Line)`, `PdfToWord.java:6263`, appends `g.text` per glyph), so the Word output keeps the
  mark first.
* **There IS already cluster machinery in `PdfToWord` and none in `TxtWriter`:** `combiningMark`
  (`3937`), `isCombiningMark` (`10745`), `startsWithCombiningMark` (`6213`), `mergeClusterTails`
  (`910`) and the `buildPara` box-level tail join (`6166-6170`). `TxtWriter.java` has no `cluster`,
  `combining`, `virama` or `grapheme` reference at all.
* The smallest thing that would carry the fact across the boundary: a `List<String> linesCluster`
  parallel to `lines`, populated in `buildPara` beside `p.lines.add(tt)` (`PdfToWord.java:6064`),
  and copied in `Para.copyForWrite` (`218-221`).

**So the next attempt is now a specified change, not a hunt:** add the mark-edge guard to `toLines`
AND order the welded segment's text by Unicode cluster (moving a pre-base matra after its base) in
`textOf`, which fixes both products because both read that string — and keep `script-bengali-02` as
the acceptance test, since it is the document that fails when only the guard is applied.

## Second arm, same run: the cluster repair does not rescue Bengali, and the reason is not order

The guard plus `textOf.baseAfterMark` (a combining mark that begins a cluster is moved after the base
it precedes) was built and measured on the same nine documents:

| document | HEAD | guard only | guard + repair |
|:--|--:|--:|--:|
| `script-tamil-01` | 62.0 | 73.6 | 73.6 |
| `script-bengali-02` | 96.3 | 79.9 | **79.9** |
| `script-malayalam-06` | 70.0 | 70.9 | 70.9 |
| `script-kannada-05` | 75.2 | 75.2 | 75.2 |
| `Prakashan_Print_Fidelity_Handbook` | 98.3 | 98.2 | 98.2 |

The repair **does** fire — `ৃবিদ্যালয়ের` becomes `বৃিদ্যালয়ের`, base first — and Bengali does not
move, because order was not the defect. The `.txt` says what is:

    বৃিদ্যালয়ের বার্ষিক সাংস্কতিক উৎসব          <- 'সাংস্কৃতিক' lost its ৃ, and ৃ appears after বৃ
    · সাংস্কতিক কমিটিৃশিক্ষাবর্ষ ২০২৬            <- the lost ৃ has landed inside another word

The marks are **orphans**: cut away from the base they belong to and re-attached to a different
word. One `ৃ` is missing from `সাংস্কৃতিক` and an extra one stands between two other words.

## And they do not come from the cut

The guard was then widened from zero-width to character level (`endsInMark` / `startsWithMark`, so an
`Mc` mark with an advance counts too). **Not one number moved** — all nine documents identical to the
guard-only column. A cut in `toLines` that had been doing this would have changed when the test
changed. It did not.

So the orphan marks are attached **after** `toLines`, in `attachMarks` (`PdfToWord.java:4621`) or the
`buildPara` tail join (`PdfToWord.java:6166-6170`) — the two places that exist precisely to put a
mark back with its base.

## What the next run must do, revised

Start from `attachMarks` and the `buildPara` tail join, not from `toLines`. The mark-edge guard is
still worth having (it is `+11.6` on Tamil on its own) but it cannot be landed alone, and the second
half is not an ordering pass — it is finding why a mark whose base is on the same baseline is
attached to the wrong word. `script-bengali-02` remains the acceptance test; it is the document that
falls when the guard is applied and does not recover when order is fixed.
