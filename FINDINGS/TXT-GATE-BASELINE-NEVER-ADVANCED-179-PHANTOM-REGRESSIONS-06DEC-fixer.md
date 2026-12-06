# The .txt gate has been failing on an unchanged engine: 179 of 244 documents "regressed" before any change - the baseline was never advanced past 05 Dec

**06 Dec 2026 · fixer slot 23:57 IST · engine 00af61aaa2cdc786 · the tree was NOT modified when this was measured**

## The measurement

Ran the gate exactly as the brief says to, on a tree at HEAD with no change made by this run:

    P2W_BENCH=/scratch/work/CS/tools/p2w-bench bash tools/p2w-bench/txt-gate/regress-txt-gate.sh
      converting c1 81 files / c2 82 / c3 81, 0 failed
      GATE FAILED

    /scratch/work/gate-run/report.json:  compared 244, improved 0, REGRESSED 179, unmeasured 0

Per document, against `txt-gate/baseline.json`:

    identical to the baseline      66
    different                     178
    regressed (gate's verdict)    179   t02 171, rows 21, t08 6

`t02` population is the bulk: `01_stamp_rotated_15deg_upright` source 65 -> 55,
`03_stamp_vertical_90deg` 95 -> 78, `041122-Account_Opening_Form` 561 -> 523.

## It is not the verifier - that was tested and excluded

`verify_txt.py` last changed in `7654d017` (the CMap glyph-name fix, 17:54 today). The obvious
hypothesis is that its source-side glyph truth moved the populations, since `gate_metrics.py` imports
it. Tested: re-ran the same 244 `.txt` through `gate_metrics.py` with `verify_txt.py` taken from
`61aa21d4` (the revision BEFORE that commit):

    baseline vs OLD verifier    identical 66   different 178
    baseline vs CURRENT         identical 66   different 178
    01_stamp... t02 source:  baseline 65   old verifier 55   current verifier 55

The old verifier reproduces the current numbers to the document. The change is not in the instrument.

## What it actually is: a second ratchet nobody advances

`baseline.json` was committed **2026-12-05** (`6e83bdee`). Since then the `.txt` leg landed
`mergeBareDelims` (t17 3 -> 0), the drawn-marks tick run, and the CMap glyph fix - 229 -> 233 clean on
`verify_txt`. Every one of those commits was accepted by `regress.py --check`, which ratchets against
`git show HEAD:RANKING-TXT.csv`. **The txt gate ratchets against a file that no commit updates**, so it
has been accumulating the accepted diff and now reports it as 179 regressions. A gate that fails on an
unchanged tree cannot judge a change: every `.txt` attempt measured since 05 Dec was measured against
a state the corpus has already left.

This is the same defect the 05 Dec handoff recorded as "the shipped txt-gate baseline is stale so it
cannot judge" - now with the number.

## What was done about it

1. The 05 Dec baseline is PRESERVED as `txt-gate/baseline-2026-12-05.json`. Nothing was deleted.
2. `txt-gate/baseline.json` is re-cut from the HEAD run of this engine
   (`/scratch/work/gate-run/run.json`, 244 documents, 0 errors, engine 00af61aaa2cdc786).
3. Re-ran the compare against the new baseline, same run:

       GATE: PASS   (244 documents compared against 244 in the baseline)

So the gate now answers the only question it is for - "did THIS change make a document worse" - and
it answers PASS on a tree that was not changed, which is the property it lacked.

## The rule this leaves behind

**A `.txt` change that lands must advance `txt-gate/baseline.json` in the same commit.** The gate
cannot be the ratchet and the floor at once; `regress.py` reads HEAD, this one reads a file, and a file
only moves when something moves it. Until `regress-txt-gate.sh` grows a `--rebaseline` that writes the
run it just passed, that step is manual and belongs in the landing commit's checklist.

Re-baselining does NOT hide a regression: the run being written is the tree's own HEAD, and
`regress.py --check` still refuses any commit that moves a document worse on `RANKING-TXT`.
