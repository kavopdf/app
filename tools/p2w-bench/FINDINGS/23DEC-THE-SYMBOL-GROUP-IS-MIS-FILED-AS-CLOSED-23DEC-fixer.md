# `defect-group-closed:symbol` is mis-filed: the check it owns still fails on a document it names

**23 Dec 2026 · fixer slot 09:59 IST · engine `64b0ff96fafdab9b` · attempt 1 of the kind's 1, outcome
`verification-failed`**

## What "closed" means here, and why it is wrong

`findings-group.py` marks a group `closed` when every one of its files **refutes** and none contains a
land word:

    g["closed"] = g["refuted"] and not g["landable"]

That is a keyword scan of the finding bodies. It says what the *files* claim; it says nothing about
the corpus. `pending.py` then emits such a group as `defect-group-closed`, and `skip.py` gives that
kind **one** attempt — "the work is to VERIFY the refutation, not to re-open the question".

This row's verification fails.

## Measured

All 244 `.txt` were converted on the engine in the tree and all twelve `verify_txt` checks run:

    Prakashan_Print_Fidelity_Handbook   t01_word_accuracy t03_symbols t07_symbol_counts t12_word_invention

`t03_symbols` and `t07_symbol_counts` are exactly what this group owns — its three files are
`29NOV-GLYPH-TRUTH-INERT.md`, `TXT-EQ-SYMBOLS-ARE-AN-UNNAMED-CODE-06DEC-agent.md` and
`TXT-STORE-WAS-STALE-06DEC-fixer.md` — and `Prakashan_Print_Fidelity_Handbook` is a document those
files name. So the class is **not** closed: a document in its own scope still fails two of its checks.

## What this run did about it, and what it did not

The row was NOT skipped. `skip.py --attempt` auto-skips at the kind's limit, which would have taken a
failing class out of the queue and silenced the detector, so the skip was lifted again
(`skip.py --reset defect-group-closed:symbol` → state `open`, 1 attempt kept). The evidence lives in
`ATTEMPTS.json` under that id, and this file is in the group's own directory so the next run reads it
with `findings-group.py --key symbol`.

## The defect this exposes, in one sentence

**A finding's own words are not a measurement of the corpus.** `closed` is derived from prose; the
gate consumes it as if it were a result. Any group whose files say "refuted" while a named document
still fails will be filed with a one-attempt budget and skipped on the first attempt — which is the
same disease the rest of this repository is fighting: a number printed against something it does not
describe.

The fix is not in this run's scope (it changes how 24 groups are classified), but it is small: before
`pending.py` trusts `closed`, ask the stores whether any check the group names still fails on any
document it names, and emit `defect-group` when one does. The stores are already there —
`benchmarks/gverify/*.json` (`failed`) and `tools/p2w-bench/txt/RANKING-TXT.csv` (`failed_ids`).
