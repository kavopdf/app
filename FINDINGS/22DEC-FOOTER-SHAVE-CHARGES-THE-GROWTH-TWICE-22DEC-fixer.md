# THE FOOTER SHAVE CHARGES THE TABLE'S GROWTH TWICE, AND TAKES 200 pt OUT OF A FOOTER THAT FIT

**Run:** fixer, 22 Dec 2026, slot claimed 20:02 IST.
**Row:** `open:balance-sheet-and-profit-loss` (pending row 1, attempt 3 of 3).
**Outcome:** NOT LANDED. The diagnosis is measured and stands; the change it implies was
built and measured and could not be committed inside this run. Recorded so the next run
does not have to re-derive it.

---

## 1. WHAT THE DOCUMENT FAILS, AND WHERE THE FAILURE IS

Stored Google result (`benchmarks/gverify/balance-sheet-and-profit-loss.json`, 22 Dec 12:17):
45 of 47 checks pass; `18_displacement` and `44_header_footer` fail. 172 text runs matched,
168 out of tolerance. The two worst runs in the whole document are the two footer lines:

    -178.36 pt   "Orbit Polymers Pvt. Ltd.  ·  Annual report 2025-26"
    -178.36 pt   "Page 2 of 2"          (-172.39 on page 1)

The source PDF draws that footer at y = 811.4 pt on an 841.9 pt sheet. Google renders ours
178 pt above it.

## 2. WHY, MEASURED

`-Dp2w.traceLines` on the conversion shows the measuring pass placing the footer correctly:

    LINE  p=1  flowRow  y=816.38  before=4668  line=9  flowBefore=582.51  flowAfter=816.36
          Orbit Polymers Pvt. Ltd.  ·  Annual report 2

The emitted document says something else. The footer paragraph carries
`w:before="530"` (26.5 pt) instead of 4668 (233.4 pt) - 4138 twips, 207 pt, given up.

`-Dp2w.debugFlow=1` names the arm that gives it up:

    page 1  FOOTERSHAVE? auto=16707  grow=4000  budget=16836  autoOver=false  sumOver=true
            FOOTERGAP   grow=4000   gave=4000  auto=12707  budget=16836
    page 2  FOOTERSHAVE? auto=16963  grow=3520  budget=16836  autoOver=true   sumOver=true
            FOOTERGAP   grow=3520   gave=3520  auto=13443  budget=16836

`autoTw` is `spacingTw()` of the page **as rewritten**, and the rewrite is the pass that
charges the table's growth into the flow. So the growth is already inside `autoTw`. The guard

    if (cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw)

adds it a second time. The comment three lines above the guard states the test it was meant
to be: *"only a rewrite that still overruns by its own cell growth gives that growth up. A
page that fits today is not touched by a byte."*

Page 1 fits: 16707 against a 16836 budget, 129 twips of slack. `autoOver` is false. The sum
test fires anyway and takes 4000 twips out of a footer gap the page could afford - which is
exactly the 178 pt Google renders it too high by, less Google's own 29 pt of flow drift.

## 3. WHAT WAS BUILT AND MEASURED

Change (one token, in `DocxWriter.java`, the rewrite block's shave guard):

    - if (cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw) {
    + if (cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw > pageBudgetTw) {

Built, corpus converted, and measured on the row's own document:

    footer w:before, page 1     530  ->  3128   (+129.9 pt down the sheet)
    footer position, page 1     604.5 pt -> 734.4 pt   (source draws it at 811.4)
    page count                  2 -> 2   (unchanged)
    page 2                      unchanged: autoOver was true there, the shave still fires

So the direction is right and it is worth 130 pt on the worst failure in the document. It
does not close the row: 77 pt of footer displacement is left, and `18_displacement` needs
5 of 85 runs out, not 77 pt of one.

## 4. WHY IT WAS NOT COMMITTED

`regress.py --check` refused, and it refused for the right reason - not a regression, a
missing number:

    26 document(s) have NO measurement of the bytes this change produces
    325_demat_holdings_statement: w:before-any 81 now, the mark has 80

The change moves 26 documents' `document.xml`, and none of them carries a Google verdict on
the new bytes. `gverify.py --lo-stale 40` re-measured 40 of 234 and left 194 stale; the rest
is more than this slot had left, and the LibreOffice leg alone would not be the renderer the
user opens anyway. So the tree was restored to HEAD and the patch is a finding, not a claim.

## 5. THE NEXT MOVE, IN ORDER

1. Land the guard change (`autoTw > pageBudgetTw`) once the 26 documents carry a Google
   verdict on the new bytes. Expect `balance-sheet-and-profit-loss` page 1's footer to move
   from -178.36 pt to roughly -48 pt and the page count to hold at 2.
2. Page 2 is a second, different defect: it overruns by **127 twips** and the shave gives up
   **3520**. Giving up `min(cellGrowTw, autoTw - pageBudgetTw)` instead of the whole growth
   would leave page 2's footer where the page drew it. That is a second change and it must
   be measured on its own - 302_radiology_report and 375_attendance_register are the two
   documents the existing comments name as having been hurt by moving this arm.
3. Do NOT re-try the pinned-growth discriminator on this arm. It was attempt 1 on this row
   (22 Dec 17:48) and it lost `23_line_pitch` for a 130 pt gain: the shave was acting as a
   whole-page pressure relief, and correcting only the footer made the paired gaps diverge.

## 6. SECOND DEFECT FOUND ON THE WAY

The corpus conversion writes its 244 converted documents into `tools/engine-verify/--help/` -
a directory literally named `--help`. Verified 22 Dec: running `corpus-convert.py --force -j 6`
marked all 488 files in it modified in `git status`, so that path is where the conversion lands.
It is tracked in git because `round.py --claim-fixer` commits with `git add -A` and swept it in
(commit 002be803d, 14:47 today, 488 files, message "claim: fixer takes the slot"). That is why `selfcheck.py` reports
`checkbody.py`, `gpage-ink.py`, `pgcensus.py` and `pgfloor.py` as `IsADirectoryError: Is a
directory: '--help'`: the flag is being taken as an output path. Two symptoms, one cause, and
neither is the tool being broken.
