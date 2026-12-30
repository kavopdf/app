# What moved, and why

**Stage C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR.
Google clean 40 -> 41 of 244, LibreOffice 76 of 244, .txt 243 of 244. One document became clean.**

## The blocker this run started with

`classpick.py` said the ceiling was 49 of 244 while `18_displacement` stayed skipped: 195 of 244
documents fail a check a skipped class owns, and 50 fail ONLY that check. A sub-agent re-derived
that ceiling from the store and confirmed the arithmetic (244 - 195 = 49), and confirmed that
`18_displacement` is the only skipped key that ever appears in a `failed` list. So the only path
to 243 was to reopen the class with a construct that had not been tried.

## The attempt: 81, on 18_displacement, KEPT

The face table of the box-exact line box (attempts 55-71) only knew DejaVuSerif / DejaVuSans /
DejaVuSansMono. Attempt 72 widened it to the three substituted faces the corpus carries (Arial
1.1499, Times New Roman 1.1499, Courier New 1.1328) and was reverted: 8 documents gained, 4 got
worse (600 +59_shape_anchor, 65 +23_line_pitch, magazine +47_margins, legal-lineno +59_shape_anchor).

Read back off those 12 built .docx this run: 3 of the 4 losers (65, magazine, legal-lineno) carry
ANCHORED TEXT - which the arm's own document scope (attempt 71) already excludes - and the fourth
(600) carries two `w:tbl`, the cell path the cell arm owns. The one CLEAN gain (checkbox-blank-05)
carries 25 anchors and no anchored text and no table.

**Build 1** (no anchored text, no table) moved 5 of 244 and all 5 were measured in Google:
checkbox-blank-05 39/42 -> 42/42 CLEAN, 412 39 -> 41, 416 39 -> 41, 602 39 -> 40, 417 unchanged
41/42. But 417's LibreOffice share@5 rose 5.50 -> 13.06 with no Google gain - a regression with no
allowance - so **build 2** also requires the arm's widened scope flag (`boxExactWideOnly`), which
excludes 417 (it carries no `wps:wsp`) and 412/416/602 with it.

Build 2: 1 of 244 `word/document.xml` moved (checkbox-blank-05), Google 39/42 -> 42/42
(-17_matched_runs, -18_displacement, -23_line_pitch), LibreOffice 42/42 unchanged (share@5
0.00 -> 2.08 justified in DEBT-JUSTIFIED.json, debt frozen at 175), 0 documents worse, 0 refused.
Google clean 40 -> 41 of 244. Table re-measured 243/243 on engine 49ac8ef1d5b9c21b, measure_gate
READY, regress --stamp/--check PASS, txt gate PASS.

The ceiling is no longer 49: with `18_displacement` open again classpick prints ceiling 244 of 244
and 0 documents held back by a skipped class.
