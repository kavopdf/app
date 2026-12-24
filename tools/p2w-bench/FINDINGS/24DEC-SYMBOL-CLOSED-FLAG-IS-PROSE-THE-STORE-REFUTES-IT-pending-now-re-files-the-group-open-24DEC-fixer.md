# 24 DEC — `defect-group-closed:symbol`: the closed flag is prose; the store refutes it; pending.py now re-files the group open

**Run:** fixer, 24 Dec 15:06 IST · **Row:** `defect-group:symbol` (frozen, re-keyed from
`defect-group-closed:symbol`), attempt 1 of 6 · **Outcome:** change built and measured; no engine
change, no document moved.

## The defect

`findings-group.py` marks a group `closed` when every one of its files contains a refute word and
none a land word (`g["closed"] = g["refuted"] and not g["landable"]`) — a keyword scan of prose.
`pending.py` then emitted it as `defect-group-closed`, a kind `skip.py` gives ONE attempt, so the
first verification attempt auto-skips the row. Measured 23 Dec
(`23DEC-THE-SYMBOL-GROUP-IS-MIS-FILED-AS-CLOSED-23DEC-fixer.md`): the `symbol` group is filed closed
while `Prakashan_Print_Fidelity_Handbook`, a document its own files name, still fails `t03_symbols`
and `t07_symbol_counts` in the .txt store.

## The change

* `findings-group.py`: `bodies_by_topic()` (the group's own finding bodies, read once) and
  `closed_is_measured(bodies, failing, docs, checks)` — a document the group's own files name, still
  failing a check the group's own files name, is positive evidence the group is NOT closed. Matching
  is against the 244 corpus names (`benchmarks/RANKING.csv`) and the check ids the stores emit
  (`benchmarks/gverify/*.json` `failed` lists + `tools/p2w-bench/txt/RANKING-TXT.csv` `failed_ids`),
  never free text.
* `pending.py`: `_closed_group_refuted()` builds that index once per process and the group loop asks
  it before trusting `_g["closed"]`. A hit emits `defect-group` / `defect-group-big` by size, with
  the `why` sentence `FILED CLOSED BUT THE STORE REFUTES IT - <doc> still fails <checks>`.

## Measured before and after (same tree, no engine change)

| | before (HEAD 6315fd1b7) | after |
|---|---|---|
| pending.py row for `symbol` | `defect-group-closed:symbol`, attempts 1 of 1 | `defect-group:symbol`, attempts 0 of 6 |
| pending.py rows | 154 | 155 |
| snapshot.py frozen rows still open | 20 | 20 |
| `defect-group-closed:line-order` | closed (skipped) | still closed — 0 hits |
| `defect-group-closed:ocr` | closed (skipped) | still closed — see the tightening below |

**The first cut of this change re-opened `defect-group-big:ocr` as well, and that was a false
positive.** The first rule accepted any check id a group's files mention; the `ocr` group's 29 files
mention `18_displacement`, `44_header_footer`, `59_shape_anchor` beside a table document, and none
of the 14 documents it named is one of the eight scans the group is about (all eight are 41/41 in
both renderers and 5/5 in `.txt` today — read from `benchmarks/gverify/*.json` and
`RANKING-TXT.csv`). So the rule was tightened: the failing check must carry the group's own key in
its id (`t03_symbols`, `t07_symbol_counts` for `symbol`; `t08_line_order` for `line-order`), with
`_` and `-` read as one character. Under that rule `symbol` flips and `ocr` and `line-order` do not,
and the snapshot reads 20 open again — the same count, with the row now carrying 6 attempts
instead of a one-attempt verification.

Gates: `regress.py --check` PASS (no document worse), txt gate PASS, `selfcheck.py --save` exit 0.

## What it does not do

It closes no document and moves no document. It makes the frozen snapshot say 21 open instead of 20
and gives the two mis-filed groups the attempt budget their size earns instead of a one-attempt
verification that auto-skips them.

## Next

`defect-group:symbol` (6 attempts) is open work: the check it owns is `t03_symbols` /
`t07_symbol_counts` on `Prakashan_Print_Fidelity_Handbook` in the .txt writer, not the docx engine.
`defect-group-big:ocr` (10 attempts) is the second row the change re-opened.
