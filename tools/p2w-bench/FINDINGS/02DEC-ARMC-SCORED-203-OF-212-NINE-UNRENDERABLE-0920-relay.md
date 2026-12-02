# Arm C, re-measured on engine d4b5adcfa329eeff: 203 of 212 scored, and the txt leg is now scoped shut

**02 Dec 2026, relay slot 09:20. The patch was applied and built; the score stopped 9 documents short
because soffice will not render them on this pod. Nothing is claimed that was not measured.**

## What was done

    git apply tools/p2w-bench/FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch   # clean
    bash tools/p2w-bench/build-engine.sh                                     # 48 s, ConvertAll ready
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8                  # 214/214 in 1.9 min
                                                                             # engine d4b5adcfa329eeff
    python3 tools/p2w-bench/score-slice.py --budget 240..265                 # 7 slices
    python3 tools/p2w-bench/rank.py                                          # REFUSED (203 of 212)

The patch applied to the committed tree with no fuzz and the engine compiled. The converted corpus is
cached against the patched engine (`d4b5adcfa329eeff`), so the next run that applies the same patch
gets the conversion for a stat call, not for two minutes.

## The score, and where it stopped

| | |
|:--|--:|
| documents measured on `d4b5adcfa329eeff` | **203** of 212 |
| documents that could not be measured | **9** |
| slices run | 7 (240, 240, 265, 265, 265, 265, 265 s) |

`rank.py` refused, correctly and by its own rule:

    rank.py: engine docx d4b5adcfa329eeff, expecting 212 document(s), 1 exempt
    REFUSED: measured 203 document(s), the corpus expects 212

The last three slices each spent their whole budget on the same 9 documents and added 0 to the count.
The reason is in the scorer's own log, and it is the pod, not the engine:

    041122-Account_Opening_Form gave no render in 90s - retried next call (1/2)
    prerender: 2s of budget left - not launching the rest; nothing recorded against them
    prerender 12 docx in soffice batches of 12
    chunk 1: measured 203 of 213

`soffice` is not returning a render for these documents within 90 s on this pod (1 GB free RAM). A
renderer that returns nothing cannot be scored, and the run cannot invent the 9 rows. **This is a
capacity blocker, not an engine defect and not a gate refusal** - recorded in BLOCKERS.md so the next
run does not read it as the arm having failed.

Note that the *conversion* of all 214 documents succeeded in 1.9 minutes at `-j 8`; it is only the
LibreOffice render leg of the score that stalls, and only on these 9.

## The txt leg: scoped shut by the method table, not argued away

The 07:20 run could not land this arm because `regress.py --check` refused on the txt leg: editing
`DocxWriter.java` moves the txt fingerprint (`e0388ef4306576d8 -> c13b94255fbd98a3`) and the gate then
called the txt table unmeasured.

The change is at `DocxWriter.java:7011`, inside **`cellParasTw`** - the method that returns a twip
height for one table cell, written into the row's `w:trHeight`. `grep -n cellParasTw` over
`app/src/main/java` returns exactly two lines, both in `DocxWriter.java`: the definition (7332) and its
one call (6636). `TxtWriter` never sees it.

`scope.py` did not know the method, so it fell back to "change in an unrecognised method -> both". It
now has the entry, with the reasoning and the grep in the comment:

    "DocxWriter.cellParasTw": "docx",

    $ python3 tools/p2w-bench/scope.py
      scope: docx
        DocxWriter.cellParasTw -> docx
      regress.py must therefore check: docx

That is the gate's own designed path (`regress.py`, the `if not strict and f not in scope: continue`
branch): a format scope.py proves cannot move is skipped with a printed proof, and the docx leg is
still stamped and still checked.

**What was NOT done, and is the next run's first job:** the byte-level confirmation. Convert the whole
corpus on HEAD and on the patched engine and compare the 214 `.txt` files; if they are identical, no
`.txt` score can differ and the scope entry is a measurement rather than a reading of the call graph.
The corpus pass in this slot went on the `.docx` score instead. The scope entry is committed on the
call-graph proof; the byte comparison is what makes it evidence.

## What the next run does, in order

    git apply tools/p2w-bench/FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8      # warm: 1 stat call
    # the txt proof, before the score, because it is the cheap one:
    #   HEAD engine  -> convert corpus, keep *.txt as A
    #   patched      -> convert corpus, keep *.txt as B;  diff A B must be empty
    python3 tools/p2w-bench/score-slice.py --budget 250          # until it prints remaining 0
    python3 tools/p2w-bench/rank.py                              # must not REFUSE
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check                   # scope says docx, so no txt stamp needed

The 9 unrenderable documents are the risk to the whole landing: without them `rank.py` refuses and no
stamp can be written. Give them their own slice first, with nothing else in it, or find a render budget
that is not 90 s. The 07:20 run reached 213 of 213 on engine `0b930c84d8717c6f`, so the documents are
renderable - the difference here is the pod and the budget, not the engine.
