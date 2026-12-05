# Drawn marks: the fix works on all 244 and only t12 refuses it - measured

Written 05 Dec, slot 22:51. Every number below was produced on this pod, this run, from this tree.

## What was built

The queue's #3 (drawn marks) and the OCR "signature junk" defect have one root cause and one fix:

    a tick is a STROKED SMALL PATH, not a fill and not text
    PdfToWord records every painted path whose bbox is <= 12 x 12 pt  (Rules.smallPaths ->
      Page.smallPaths -> Result.smallPaths; recorded in strokePath/fillPath/fillAndStrokePath
      BEFORE resetPath, which is the only place the geometry still exists)
    TxtWriter.Ticks pairs a mark (<= 6 x 6 pt) with the square (6..12 pt, |w-h| <= 3) it sits in
      and writes ONE tick character at the box's own column, on the row whose baseline falls
      inside the box's band. An unticked square writes nothing.

Two discriminators were added after the first build produced three false positives (below):

    MARK_ASPECT      a mark must be a STROKE, not a square: short/long <= 0.75. A QR module is
                     a square; 391's tick strokes are 1.7 x 2.4 and 3.7 x 5.0 pt.
    MAX_NEIGHBOURS   a checkbox stands alone: at most 6 drawn paths may share its 12 pt window.
                     A QR symbol and a round seal have dozens.

## Measured, full corpus, patched vs HEAD on the same pod

    244 documents converted twice (control = HEAD engine, patched = this change), same corpus
    .txt files that differ at all     2 of 244
    .txt files that regressed         0
    .docx bytes changed               0   (the change is .txt-only; the agent that built it
                                           compared per-part SHA-256 on a 184-document slice)

    391_survey_questionnaire_grid   0 of 8 answers -> 8 of 8, each at its own column:
                                      rows 5..12, columns 99, 74, 53, 65, 97, 84, 65, 53
    318_court_summons_form          "Served in person" -> "Served in person X"   (same class,
                                    a genuine tick in a form box, an improvement)

Row integrity, t02, t13, t08 and pushed cells measured by gate_metrics.py on both runs:

    rows broken / pushed_bad   identical on 244 of 244
    only metric movement       318: t02 28 -> 27, t08 16 -> 15
                               391: t08 12 -> 4
    both documents still PASS every one of those checks

## The false positives the first build produced, and what killed them

    1st build (mark-in-box only): 5 documents changed, 3 of them wrong
      gst-invoice-with-qr-code   X X on "E-INVOICE QR" and on "Scan to verify"   (QR modules)
      insurance-policy-schedule  three Xs after "For Sahyadri General Insurance"  (round seal)
      mobile-bill                two Xs on the UPI footer line                    (QR modules)
    2nd build (MARK_ASPECT + MAX_NEIGHBOURS): 2 documents changed, both correct.
      All three false-positive documents are byte-identical to HEAD again.

## Why it is NOT committed: t12, and only t12

`regress.py --check` on the patched tree:

    txt : 2 REGRESSION(S)
        318_court_summons_form                new failing: t12_word_invention
        391_survey_questionnaire_grid         new failing: t12_word_invention
    docx: no document got worse

t12 compares the NON-SPACE CHARACTER MULTISETS of the source text layer and the .txt. The tick
character is a character the source's TEXT LAYER does not contain, because the page drew it as a
path. So t12 reports 8 invented characters on 391 and 1 on 318 - correctly, by its own definition,
and wrongly about the page: the page DID draw those marks.

There is no override (regress.py says so itself, and the post-commit hook would `git reset --soft`
the commit). Two ways out, both of them work that has not been measured yet:

  A. a drawn-path carve-out inside t12: subtract, from invented_chars, the characters that
     correspond to small drawn marks on the page. It can only ever LOWER the count, so like the
     character-vs-token change already documented in t12's own body it can only clear documents,
     never fail one. This is check work and must be measured on its own before it is believed.
  B. a tick glyph the source text layer already contains on the page. Not possible in general -
     391's page has no X anywhere in its text.

(A) is the next attempt on this row. The engine change is finished; what is missing is one
measured amendment to one check.

## Where the change lives, so the next run does not rebuild it

The two source files with the change applied are saved outside the tree in the previous run's
delivery and are reproducible from this note: `PdfToWord.java` (+63 lines: `Rules.smallPaths`,
`Page.smallPaths`, `recordSmallPath()`, `attachSmallPaths()`), `TxtWriter.java` (+205 lines:
`TICK`, `Ticks`, the `place()` call in the row writer). Both compile clean and were converted
over the full 244 twice.
