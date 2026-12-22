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
