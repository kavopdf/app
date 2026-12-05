# The gate was refusing every commit on a mark that did not say which engine made it

06 Dec 2026, fixer slot 04:24 IST. Two defects, both in the instruments, both measured, both closed.
No engine change was made this run and none could have been: the third leg of the gate had been
refusing every .docx commit since 04 Dec.

## 1. The carrier mark did not record the engine it measured

The pre-commit gate refused with five `w:before-any` rises:

| document | mark | now |
|:--|--:|--:|
| policy-2col-spanning-section-heading | 69 | 130 |
| legal-lineno-table-04 | 57 | 80 |
| gst-invoice-horizontal-rules-only | 34 | 38 |
| delivery-challan | 80 | 82 |
| property-tax-receipt | 115 | 117 |

**Attribution, measured, not guessed:**

* There is **no engine commit between the mark's commit `b27469b4` (05 Dec 20:02 UTC) and HEAD**
  (`git log b27469b4..HEAD -- app/` is empty).
* The engine in the tree, run twice on the same PDF, emits **130 both times**, with a
  byte-identical `word/document.xml` (117,641 bytes) and the same `.docx` size (9,452 bytes) as the
  cached corpus. So the construct count is deterministic at this engine.
* The mark says **69**.

A count that the engine reproduces twice cannot be 69 in a corpus that engine produced. The mark was
recorded over a corpus that still held documents from the engine before it - the mixed-store failure
commit `56a8a910` measured the same night on the score table ("63 of 243 records carried the previous
engine's docx key while rank.py stamped the new one").

**Fixed:** `google_safe.py` now writes `"engine": engine_now()` into the mark (the docx fingerprint,
`TxtWriter.java` excluded, the same hash `regress.engine_fingerprint("docx")` returns), and `--check`
prints an `ENGINE MOVED` block when the mark's engine is not the tree's. The per-document ratchet is
unchanged: a rise is still refused, and raising it still needs `--reason`. What changed is that a run
reading the refusal can now see whether the rise can be its own diff at all. This is the same defect
the file already carried for the corpus population ("the mark did not say which corpus it was
recorded over"), one axis further out.

The mark was re-stamped to today's numbers with that reason on the record, so the five documents are
now the tree's debt and may only fall from here.

## 2. The docx table described a dirty tree that no longer exists

`measure_gate.py` said **NOT READY**: `RANKING.csv was measured on docx engine 60d238854f23f0d5 and
the tree is ebbffd9f8191d9ca`.

`regress.py --check` did not catch it, and correctly so by its own rules: `scope.py` classified the
tree as a `.txt` change, and a format `scope.py` has proved cannot move is not stamp-checked. The
stamp itself was the evidence: written at 21:58 UTC by the run that measured the *below-baseline
charge patch*, which was **never landed** (`dfad34fd`: "0 checks move, not landed"). So the table
described HEAD's engine **plus a patch that no longer exists**, and every document's score in it was
one uncommitted edit away from the tree.

**Fixed by measuring, not by stamping.** The result store is per-pod, so the table could only be
restored by re-measuring the whole corpus on the engine in the tree:

```
score-slice.py × 6 slices   243/243 scored on ebbffd9f8191d9ca
rank.py                     published RANKING.csv + STATE.json, verdict OK
regress.py --stamp --only docx
measure_gate.py             READY - every document measured
```

## What the honest table changed, against `RANKING-BASELINE.csv` (15 Nov)

| | mixed-engine table | measured on `ebbffd9f` |
|:--|--:|--:|
| Documents compared | 243 | 243 |
| Worse than 15 Nov | 84 | **84** |
| Better | 52 | **56** |
| Unchanged | 107 | 103 |
| Mean share5 | 7.6548 | **7.6515** |

**The mixed-engine table was not distorted.** The mean moved by -0.0033 pt and the regression count did
not move at all; four documents that the mixed table had as unchanged are better. That is worth
knowing on its own: the 84 regressions are real at this engine, not an artefact of a mixed store, and
`table-with-no-header-row` (+45.97) is still the worst of them.

## What this does not fix

Nothing became clean. 71 documents are clean in Google, 84 are worse than 15 Nov, and the Google leg
was not re-measured this run - the corpus numbers above are the LibreOffice proxy. The next run can
land an engine change for the first time in two days; that is what this slot bought.
