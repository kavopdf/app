Nothing was kept because the change that should have been kept ran out of slot at the last gate leg,
not because the measurement failed. Three arms of the same two-hunk revert were measured in full.

The class was 18_displacement: the largest debt in the repo. The 05:59 run reverted both hunks the
29 Nov study blamed, was refused on 8 documents, and left "measure those 8 in Google" as the next
step. This run did that first. Eight documents went to a probe folder, Drive converted them, they were
exported and scored on engine c3d683fab13bc32b: **0 of 8 strictly improve, 1 strictly worsens**
(text-held-twice-shadow-text 3 -> 4 failing checks). regress.py:367-381 needs g_after < g_before, so
the escape the 05:59 run left for itself does not exist. The joint revert is dead as a landing and
should not be re-run. Six of its eight LibreOffice "regressions" are invisible to Google.

So the two hunks were split and each measured:

- **Arm B, row rung 10 -> 0, cell-fill kept.** 61 documents moved; 27 measured: 10 better, 3 worse,
  14 same. REFUSED.
- **Arm C, row rung left at 10, cell-fill disabled.** 71 documents moved; 27 measured: 24 better,
  0 worse, 3 same. Then a full corpus pass, 213/213 scored on engine 0b930c84d8717c6f, and rank.py
  returned `OK: no regressions against baseline`. Debt against the 15 Nov baseline **84 -> 31**,
  mean share5 **7.2034 -> 6.6982**, 72 documents at share5 0.00. Arm C also clears the ten stamp
  documents and the `_txtpos` set outright.

Arm C is the fix. It is not committed because `regress.py --check` refused on the txt leg: editing
DocxWriter.java moves the txt engine fingerprint as well (e0388ef4306576d8 -> c13b94255f98a3), so the
gate calls the txt table unmeasured even though no .txt byte can come from that file. The docx leg is
stamped and passes. The second refusal was a stale Google row - the 8 joint-revert results describe
engine c3d683, not the tree - and those were restored to HEAD, with the measurements kept under
FINDINGS/02dec-jointrevert-google/.

That is 21 minutes of scoring ending at minute 75, and the txt leg needs its own measurement. Rushing
a commit through an unstamped leg is the exact thing the gate exists to stop, so the run stopped.

Next run, in order: apply FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch, build, convert, score five
slices (55/57/80/18/3 documents, ~21 min), rank, then settle the txt leg - re-measure it, or teach
scope.py that a DocxWriter-only edit cannot move the txt table - and only then stamp and check.

Zero agents were deployed. delegate_task blocks a scheduled run's turn anyway, measured at 27, 38.7,
30.6 and 49 minutes in BLOCKERS.md, and this slot had a 21-minute corpus score that had to finish.
The two angles were worked serially instead: three arms and one Google measurement, all recorded.
