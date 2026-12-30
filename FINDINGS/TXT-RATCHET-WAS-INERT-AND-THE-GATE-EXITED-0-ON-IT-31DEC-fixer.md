# The .txt ratchet was INERT and the gate exited 0 on it — fixed 31 Dec

**31 Dec 2026 · fixer run · tools/p2w-bench/txt_gate.py + tools/p2w-bench/txt/RATCHET-TXT.json ·
Stage D (pipeline), not document work**

## The defect, in four links

1. `tools/p2w-bench/txt/RATCHET-TXT.json` carried `instrument.sha = 18d2c574309a`; the live universe
   computed from `verify_txt.py` is `2721671832e0` (12 checks, same ids, different bodies).
   `txt_marks_reset.py --show` printed **`STALE - the ratchet compares nothing`**.
2. `txt_rank.py:236` — `stale = bool(marks) and marks_universe != live_sha` → True, so the whole
   comparison at `:238` (`if not unmeasured and not stale:`) and the mark-raising at `:253` are
   skipped. It still writes the CSV, then prints STALE MARKS and returns 3.
3. `txt_gate.py` `--score` branch: it printed
   `the txt ratchet did NOT COMPARE (txt_rank exit 3) - nothing was proved about any document`
   **and then fell through to the row count and `return 0`** (the final line of `main()`).
4. The only scheduled caller (`gverify.py`, `txt_gate.py --score 60`) runs it with
   `capture_output=True` and ignores the return code. So the warning reached nobody.

Observable proof that nothing was being compared: the marks still held the pre-improvement counts
while the table had moved — **240 same, 4 better, 0 worse**
(`Prakashan_Print_Fidelity_Handbook 2→1`, `eq-inline-01 1→0`, `legal-pleading-us-02 1→0`,
`script-telugu-03 1→0`). Those four improvements landed on 26–27 Dec and no mark ever moved, which
is only possible if the `if not stale:` branch never ran.

Consequence: a .txt document going 0 → 1 failing would be written into `RANKING-TXT.csv`, the gate
would print `242 clean (99.2%) | 2 failing` and **exit 0**. The .txt half was a counter, not a gate.

## The fix, landed

* `tools/p2w-bench/txt_gate.py` — `score_rc = 0` initialised at the top of `main()`; the `--score`
  branch sets `score_rc = r.returncode` when txt_rank refuses; the final `return 0` became
  `return score_rc`. Measured before: `txt_gate.py --score 1` → exit **0** with the STALE warning.
  Measured after: exit **3**.
* `tools/p2w-bench/txt/RATCHET-TXT.json` reset with the tool that exists for it:
  `txt_marks_reset.py --reason "..."` — archived the old file to `RATCHET-TXT-20261230T200235.json`,
  stamped `2721671832e0`, 244 documents re-marked at their current failed count. Safe because the
  comparison was 0 worse / 4 better: the reset lowers 4 marks in the good direction and loses no
  high-water mark. `txt_marks_reset.py --show` now reads **`IN STEP`**, and
  `txt_gate.py --score 1` prints `ratchet: no document got worse` and exits 0.

## What the .txt half actually reads

`txt_gate.py`: **txt 244 scored | 243 clean (99.6%) | 1 failing** — the target (243 of 244) is met.
The one failure is `Prakashan_Print_Fidelity_Handbook`, `t01_word_accuracy` 98.6 against a
deliberate 99.0 bar (`verify_txt.py:209`, `:2877`), genuine: 14-character deficit and 57 lost word
tokens on 4001 source words. `t15..t18` structure checks live in `txt-structure.py` and are in no
scored universe, no gate and no ratchet — `STRUCTURE-LAST.json` reads
`{"fail": 25, "measured": 244, "per_check": {t15: 21, t16: 4, t17: 0, t18: 2}}` — so "243 of 244
pass every check offered" is true of the 12 scored checks only.

## Left for the next run

`txt_rank.py:244-248` compares only the *count* (`best_failed` vs `failed`), never `best_ids`, so a
document that swaps one failing check for another at the same count is invisible to this ratchet
(the .docx ratchet compares failed sets). And `gverify.py:1955-1956` still discards the return code
of `txt_gate.py --score 60` — the gate now exits non-zero, but nothing reads it yet.
