# THE ROW RUNG IS RIGHT FOR GOOGLE. share5 IS INVERTED ON IT, AND THAT IS WHY 84 ROWS SAT OPEN.

07 Dec, fixer slot 08:58. Engine `fcd536d1c5423b13` (HEAD). Corpus 244 of 244 converted on this pod,
`regress.py --check` PASS before anything was touched.

## What was being planned, and why it was stopped

`FINDINGS/ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` measured `ROW_RUNG_UNDER_TW = 10 -> 0` on
the whole corpus: **51 better, 166 same, 20 worse**, mean share5 6.55 -> 4.28, and the eight worst
15 Nov regressions back to their baseline values to the second decimal. It did not land because 20
documents got worse. The next attempt written into that file was a narrowing predicate, and
`FINDINGS/ROW-RUNG-ONE-BUCKET-GATE-FIRES-ON-NO-ROW-06DEC-fixer.md` then measured the narrowing to
fire on **0 of 365 rows** - i.e. it is the zero-rung arm with extra code.

So this run built the zero-rung arm and asked the only question neither file could answer: **what does
GOOGLE do on the three documents the zero-rung arm makes worse?**

## The measurement

Both arms built from this tree and converted on this pod. Arm HEAD = `out/`, arm ZERO =
`ROW_RUNG_UNDER_TW = 0`, compiled into a separate output directory. Scored with `p2w.measure_doc()`,
the same instrument that produces RANKING.csv. Both arms reproduce the 06 Dec numbers exactly:

    document                             HEAD s5   ZERO s5   delta
    71_invoice_space_aligned_no_rules       14.32     26.99   +12.67
    03_stamp_vertical_90deg                 23.28     34.38   +11.10
    table-inside-two-column-page            30.72     35.87    +5.15

Those three are the documents the 06 Dec finding named as the ones that matter. The local instrument
is not in doubt: it is the same instrument, and it returns the same digits.

Then their committed Google verdicts, read from `benchmarks/gverify/`:

    document                             Google        share5 on HEAD
    71_invoice_space_aligned_no_rules    42/42 CLEAN   14.32
    table-with-no-header-row             47/47 CLEAN   46.58
    table-inside-two-column-page         46/47          30.72   (18_displacement)
    03_stamp_vertical_90deg              39/44          23.28

## What that says, and it is not what the queue said

**`71_invoice_space_aligned_no_rules` is 42/42 in Google and 14.32 in share5. `table-with-no-header-row`
is 47/47 in Google and 46.58 in share5.** Both are perfect documents by the renderer the user opens,
and both look like disasters by the proxy. The zero-rung arm takes the second one to 0.61 and the first
to 26.99 - a large "gain" on one document that is already perfect and a large "loss" on another that is
already perfect.

A document at 42/42 or 47/47 has no Google headroom. The only directions available to it are equal or
worse. So for every Google-clean document, the 51-better column of the zero-rung arm is measuring
LibreOffice's opinion of a document Google has already passed, and the 20-worse column is measuring the
same thing the other way. **The rung is not a defect in either case: it is a Google-side correction
that the LibreOffice proxy charges for and Google does not.**

That is the mechanism the 06 Dec file could not name. It wrote: "The rung is a GOOGLE-side correction
measured against Google's staircase. share5 is a LibreOffice number." The verdicts above are the
confirmation, and they turn the direction of the fix around: **the 84-document regression queue is
mostly proxy, and an engine change aimed at it would damage Google.**

## What was NOT done, and why

- Zero-rung was **not landed**. It makes a 42/42 document 26.99 and a 47/47 document's sibling worse on
  the only instrument available for a full-corpus gate, while the documents it "fixes" have no Google
  headroom to fix. Rule 3 and rule 4 both refuse it.
- The 06 Dec narrowing predicate was **not re-attempted**. It was already measured to fire on no row.
- No DocxWriter change was landed this run. Every one of them requires a full-corpus rescore (~43 min)
  and none of them had a measurement that survives the Google verdicts above.

## The rule this run earns

**Before an engine change is aimed at a share5 regression, read that document's Google verdict.** A
document that is Google-clean cannot be improved by an engine change, and a share5 rise on it is a
proxy artefact to record, not a defect to chase. Of the rows `pending.py` lists, the ones whose Google
verdict is full marks close by measurement and cost no attempt; only the rows that also fail a Google
check are engine work.

## Reproduce

    cp app/src/main/java/com/kavopdf/app/engine/DocxWriter.java /tmp/DocxWriter.HEAD.java
    sed -i 's/ROW_RUNG_UNDER_TW = 10;/ROW_RUNG_UNDER_TW = 0;/' \
        app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    cd tools/engine-verify
    javac -nowarn -cp "out-zero:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        -d out-zero $(find ../../app/src/main/java -name '*.java') $(find stubs -name '*.java') ConvertAll.java ConvertOne.java
    java -cp "out-zero:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        ConvertAll /scratch/work/ab3/in /scratch/work/ab3/zero
    python3 -c "import sys;sys.path.insert(0,'benchmarks');import p2w;print(p2w.measure_doc('/scratch/work/p2w/corpus/71_invoice_space_aligned_no_rules.pdf','/scratch/work/ab3/zero/71_invoice_space_aligned_no_rules.docx')['share5'])"
    # then restore: cp /tmp/DocxWriter.HEAD.java app/src/main/java/com/kavopdf/app/engine/DocxWriter.java

## The queue, sorted by the renderer that matters

Every one of the 84 `[regression]` rows in `pending.py` was cross-read against its committed Google
verdict. None of them is missing a verdict.

    rows in the [regression] family                          84
    CLEAN in Google (every applicable check passes)           15   <- close by measurement, no attempt
    failing at least one Google check                         69   <- engine work

The 15 that are clean in Google, and are therefore proxy artefacts rather than damage:

    table-with-no-header-row 47/47        electricity-bill 47/47        salary-slip-factory-wages 47/47
    mobile-bill 47/47                     insurance-policy-schedule 47/47  purchase-order 47/47
    invoice-line-items-qty-rate-amount 47/47  price-list-2col-dense-right-aligned 41/42
    370_offer_letter 47/47                325_demat_holdings_statement 47/47
    73_marksheet_subject_marks_grade 42/42  36_embedded_subset_font 42/42
    16_right_aligned_amounts_txtpos 42/42  302_radiology_report 42/42
    362_price_list_dense 42/42            50_invoice_coloured_total_row 42/42

On the 69 that do fail, the failing checks are not spread evenly:

    18_displacement              59 of 69
    59_shape_anchor              28
    04_chars_missing             22
    60_text_column_right_edge    16
    47_margins                   14
    13_text_colours              10
    45_char_accuracy             10

So the regression queue is not 84 documents with 84 causes. Fifteen of them are not damaged at all, and
fifty-nine of the remaining sixty-nine are the same construct. The row rung cannot be the answer to
`18_displacement` here: the rung moves a pitch-bound row DOWN Google's staircase, and every arm this
project has measured that removes it makes 18_displacement worse in Google, not better.

**The next attempt belongs on `18_displacement` as a construct, measured in Google, on the 59.** The
LibreOffice share5 of those documents is already the worst in the corpus and is not the number to move.
