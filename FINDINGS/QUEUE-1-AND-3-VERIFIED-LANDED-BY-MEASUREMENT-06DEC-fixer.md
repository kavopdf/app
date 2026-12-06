# QUEUE #1 AND #3 ARE LANDED - VERIFIED BY MEASUREMENT ON ENGINE ebbffd9f, NOT BY READING THE LOG

06 Dec, fixer slot 15:57. The cron prompt's queue says "land the column fix" and "then the drawn
marks". Both are already in the tree. This is the measurement that closes them, taken this slot on a
freshly cloned repo, a freshly built engine, and a corpus converted from scratch (244 of 244).

## The corpus and the gate, first

    bash tools/install-gate.sh            -> hooks installed, pod prepared
    corpus-slice.py until DONE            -> 244 documents converted, stamp for engine ebbffd9f8191d9ca
    python3 tools/p2w-bench/regress.py --check
      PASS - nothing got worse in the .txt only, and the table matches this engine.

So every number below is this engine's output, not a store carried over.

## #1 the column fix - the two documents it was measured on

    journal-2col-with-footnotes.txt   73 non-blank lines, indent histogram {9: 53, 57: 14, 21: 1, 28: 1, 40: 1, 44: 1}
    66_two_col_footnotes_bottom.txt   31 non-blank lines, indent histogram {10: 20, 57: 9, 81: 1, 96: 1}

Both columns are on their own indent (9 and 57 on the journal, 10 and 57 on the two-column
footnote document), the body reads title -> authors -> abstract -> left column in order, and the
right column follows as a block. The interleaving the fix removed is not present.

    361_product_catalogue_grid.txt    the three-column grid is intact:
      '         Bubble Wrap Roll                           Stretch Film                                Corrugated Car'
      '         500 mm x 100 m                             500 mm x 300 m, 23 mic                      5-ply, 600x400'

    PROTECTED, as the landing note required.

The five-defect patch is commit `627669db` ("txt: two-column reorder, with a third-column guard").
Nothing in this slot's prompt is left to land.

## #3 the drawn marks - the eight ticked answers

    391_survey_questionnaire_grid.txt   eight X glyphs, one per statement, each on its own row

    '       Statement                                        Strongly agree Agree     Neutral   DisagreeStrongly disagree'
    '       Goods are received within the agreed window                                                         X'
    '       Damage rate is acceptable                                                   X'
    '       Inventory accuracy meets our SLA                                            X'
    '       Dispatch documents are accurate                                                                     X'
    '       Staff respond promptly to queries                      X'
    '       Billing matches the agreed tariff                                                       X'
    '       Escalations are resolved within 48 hours                          X'
    '       Overall, we would recommend this facility              X'

Eight squares, eight ticks, eight answers, each at the column of the box that was ticked. The
count is exactly the eight the finding predicted from the 81 drawings (8 squares, 8 small marks,
8 marks), and no glyph is emitted for the 16 unticked boxes.

## What this closes

The prompt's items #1 and #3 need no work. Item #2 (word placement) spent its three measured
attempts before this slot and is skipped with its reason recorded; item #4 (comic labels) depends
on #3, which is landed, so it is now unblocked and is the next drawn-path item.
