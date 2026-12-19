# Row 1 bisected to a commit boundary, and the trap that made the first bisect lie

19 Dec 2026, fixer run. Slot claimed 15:22Z, engine in the tree `76ea28c21e01ef34`.
Row: `regression:gst-invoice-multipage-item-table`, pending.py row 1, attempt 4 of 5.
Stage: B (both refusal counts read 0 - google 0 of 244, libreoffice 0 of 244).

## What the row said, and what the instrument reproduces

    pending.py    share5 10.44 -> 28.55 (+18.11); Google on this engine 43/47

`measure1.py` on a clean build of HEAD reproduces the store exactly:

    HEAD 76ea28c21e01ef34          share5 28.55  share10 5.31  median 2.88  max 11.52
    15 Nov engine (ead0d0ef4)      share5 10.44  share10 10.10 median 3.84  max 52.32

The 15 Nov leg is 10.44 - the baseline number to the hundredth - so the row is a real
writer regression and the instrument is sound at both ends.

## THE TRAP: `javac -d out` OVER AN EXISTING BUILD IS TWO ENGINES IN ONE DIRECTORY

The first bisect of this run measured **10.44 at all eight commits it visited**, including
HEAD, which measures 28.55 on a clean build. The cause is not the bisect: `javac -d out` does
not delete classes whose sources no longer exist, so a rebuild over an older build leaves the
old engine's classes in `out/` beside the new ones. Every step was a mixture and every step
read the mixture.

    contaminated out/   share5 10.44 at 8 of 8 commits   (every step after step 0)
    clean out/          share5 28.55 at HEAD, 10.44 at 15 Nov

**Any bisect, any arm, any "the engine says X" measurement on this pod must start with
`rm -rf tools/engine-verify/out`.** A pod-prep that reports "out/ up to date with the engine
skipped (warm)" is asserting that the classes are not older than the sources, which is not the
same claim. `ladder.py`/`bisect.py` in this run delete `out/` per step for that reason.

## THE BOUNDARY

Clean builds, `app/src/main/java` checked out per commit, `measure1.py`, one document:

    15 Nov  ead0d0ef4                              10.44
    i=101   fe6d8f0bc  9 Dec                      0.43
    i=102   e3d0ac784  9 Dec  re-land auto line box  0.84
    i=103   e46dc8b21 10 Dec  the page-count lever   7.34
    i=104   ad7004ec6 10 Dec  the footer's gap       28.55
    HEAD    f8e22bf28 19 Dec                        28.55

The document was **clean at 0.43** on 9 Dec and lost 18.11 points across three commits in two
days. The 10 Dec pair (the page-count lever and the footer's-gap arm) is the whole of it.

## WHAT ACTUALLY MOVED IT - TWO FLAGS, ONE ANSWER

`ad7004ec6` is the footer's-gap arm, so the obvious suspect is the footer. It is not:

    HEAD default                     share5 28.55
    -Dp2w.autoScope=single           share5 28.55   (the page rewrite is not scope-gated)
    FOOTERGAP condition -> pinned    share5 28.55   (the foot shave is not the payer)
    pinned>=1500 / needTw variants   share5 28.55

The payer is the page rewrite's line boxes. Diffing `word/document.xml` between the 9 Dec
build (0.43) and HEAD (28.55), same 384 paragraphs, same file size to 3 bytes:

    OLD  w:before="1023" w:line="13"  w:lineRule="exact"
    NEW  w:before="760"  w:line="240" w:lineRule="auto"

Every paragraph of every page is re-laid into `lineRule="auto"` with the pitch solved as
`w:line = 240ths of the face's single line`. That is exact only for the face ratio the reader
picks, so it accumulates a small error per line - median 2.88 pt over the document, which is
share@5 28.55. Google is the primary renderer and the same construct is what the 14:51 finding
measured as the running foot 64.4 / 110.4 / 110.4 / 91.0 pt high on pages 1-4.

## WHY THE REWRITE FIRES ON A PAGE GOOGLE RENDERS CORRECTLY

`-Dp2w.debugFlow=1`, this document, HEAD:

    AUTOPAGE exact=16329 google=18362 extra=2033 budget=16836 auto=14969   (pages 1-3)
    AUTOPAGE exact=16310 google=18486 extra=2176 budget=16836 auto=17083   (page 4)
    FLOW page=1 flowTw=16459 budgetTw=16836 overTw=-377

The page's own sum is 377 twips UNDER the paper and Google renders the document at its source
count (4 -> 4, page-count clean). The rewrite fires only because `googleExtraTw` charges 2033
twips of Google line excess (7.5 lines at 1.18 em less the hairline) that Google does not lay
on this page - the growth is inside table rows whose own height holds it, which is exactly what
`cellGrowPinnedTw` measures and what the arm at `:2570` already uses in place of `cellGrowTw`
for the same reason ("324_loan_amortisation_schedule, 246 rows, where cellGrowTw invents 6191
twips and the pinned growth is 0 - and Google renders that document at its source page count").

**The next attempt on this row: charge the rewrite's trigger with the pinned growth on a page
whose lines are table-cell lines, not the full 1.18-em excess.** That is a change to a
trigger every page in the corpus passes through, so it needs the whole corpus converted and
measured on both legs, plus a Google page count on every document it moves - not one document.
It is not landed here for that reason and that reason only; the measurement that would size it
is written down above.

## Not landed, and what was landed instead

* Engine: **reverted to HEAD**, corpus reconverted at HEAD, `regress.py --check` PASS.
* Landed this run: `gverify.py`'s check stamp - a content hash under its own key
  (`checks_stamp`), written outside the engine branch, with `checks` left for per-check results.
  Measured: `--report` byte-identical before and after; the stamp stable across an `os.utime`
  (what a clone does) and moving on a one-line edit; `test_gverify_checks_stamp.py` 4 of 4.
  Before it, 244 of 244 records read "measured against an older check" on a clone where no line
  of `verify_google.py` had changed, and 0 of 244 carried a per-check `18_displacement` detail.
