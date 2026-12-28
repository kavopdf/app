# The .txt class table was two days stale, and classpick.py suggested a class with no document in it

**28 Dec 2026 · fixer slot 17:18 IST · engine in tree `2adf93eb9e144e04`**
**Stage at the time: STAGE C (snapshot CLEAR, refusals 0/0).**

## What was printed, and what the CSV said

    python3 tools/p2w-bench/classpick.py
    suggest : t12_word_invention
    because : ... moving to the next open class in the .txt half: t12_word_invention, 2 documents

    python3 - <<'EOF'   # RANKING-TXT.csv, the file the class table is built from
    rows with failed > 0:
      Prakashan_Print_Fidelity_Handbook  t01_word_accuracy 1
      eq-inline-01                       t01_word_accuracy 1
    EOF

Zero rows in `txt/RANKING-TXT.csv` fail `t12_word_invention`. The only failing check in the
.csv is `t01_word_accuracy`, on two documents - which is the number `truth.py` prints
(`CLEAN IN TXT: 242 of 244 measured`, `checks left: 1=2`).

`txt/DEFECT-CLASSES-TXT.md` on HEAD was the 25 Dec build:

    Documents measured: 244 of 244 - 240 clean, 4 failing at least one check
    | t01_word_accuracy    | 2 | OPEN |
    | t12_word_invention   | 2 | OPEN |
    | t08_line_order       | 1 | OPEN |
    | Prakashan            | t01 + t12 |
    | legal-pleading-us-02 | t08 |
    | script-telugu-03     | t12 |

and the CSV last moved on **26 Dec** (commit 26dec fixer: ... Prakashan t12_word_invention
FAIL->PASS). So for two days `classpick.py` - which reads the .md, not the .csv - has been
naming a class whose document set is empty, and `step_txt.py` would have printed 4 failing
where the CSV holds 2.

## Where the staleness comes from

`restamp_txt.py --apply` is the supported writer of `RANKING-TXT.csv` (txt_rank.py:49 says so
and defers to it). It writes the CSV and STATE-TXT.json and never runs `classify_txt.py`, the
only thing that rebuilds the four .txt records from that CSV. `step_txt.py` prints
`classify_txt.py # refresh the four records` as a manual last step, so the table moves only
when a run remembers to type it.

## What changed

1. `classify_txt.py` was run on the current CSV: 244 scored, 2 failing, both
   `t01_word_accuracy` -> `txt/DEFECT-CLASSES-TXT.md`, `CENSUS-TXT.csv`, `CAUSES-TXT.json`,
   `UNMEASURED-TXT.json` regenerated.
2. `restamp_txt.py --apply` now calls `classify_txt.py` after writing the CSV, and prints a
   STALE line if it exits non-zero. The writer that makes the table stale now refreshes it.

## What it looked like after

    python3 tools/p2w-bench/classpick.py
    suggest : 51_field_values     (the .docx rotation class, unchanged)

## The other thing this run found in the same gate

`check-regressions.py` failed on unmodified HEAD: four per-run state files (REPORT.md,
LAST-MESSAGE.md, ROUND.json, RUN.json) flagged as whole-file rewrites by the previous run's
commits. They are overwritten by design and the same shape is already recorded in
`tools/regressions-known.txt` (1b064ef REPORT.md, df5ae41 LAST-MESSAGE.md, 2cd2cf454
ROUND.json). The four were added there, with the reason, so precommit passes again.

## Not done

No document attempt this run: the class the gate suggested was the dead one above, and the
next one it suggests (51_field_values, 1 document, worth 0.0 clean) has an agent finding from
today saying no untried lever remains (`28DEC-fielC-01-...`). Engine unchanged at
`2adf93eb9e144e04`; corpus at HEAD 244/244.
