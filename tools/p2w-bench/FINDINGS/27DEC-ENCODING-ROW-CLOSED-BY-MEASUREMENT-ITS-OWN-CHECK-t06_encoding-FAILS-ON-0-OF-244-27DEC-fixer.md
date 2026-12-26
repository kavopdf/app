# 27 DEC — `defect-group-big:encoding` is closed by measurement: its own check `t06_encoding` fails on 0 of 244

**Run:** fixer, 27 Dec 01:50 IST slot · **Stage B** · frozen row `defect-group-big:encoding` (7 of 10)
· **no engine change** — this is a measurement of the store, and the row is closed by it.

## The precedent this follows

`defect-group-big:annotation` left the gate the same way, at 1 attempt:

    "VERIFIED CLOSED by measurement on the engine in the tree (108b18688a15b3fc): the group's own
     check is 50_annotation_text - the only check id carrying the group key - and it fails on 0 of
     244 documents in the Google store (244 records with a failed list, 0 name it)."

A frozen row whose own measurable defect is gone from the stores cannot be closed by an attempt:
there is nothing an attempt could change. `skip.py --skip` closes it, the reason carries the
measurement, and the row stays in `ATTEMPTS.json` (revisitable with `--reset`).

## The measurement, from the tool that owns the .txt half

`findings-group.py --key encoding` -> `encoding - 55 items, 3 patches, landable=True, closed=False`.

`closed_is_measured()` counts a check as THE GROUP'S OWN only when its id carries the group key.
In the .txt registry (`verify_txt.py:251-256`) that is **`t06_encoding`** — a live check, not a
retired one.

    python3 -c "read tools/p2w-bench/txt/RANKING-TXT.csv, 244 rows, failed_ids"
        t06_encoding   0 of 244 failing
        t12_word_invention   0 of 244 failing      <- the group's actual subject, 55 findings

Measured 2026-12-27 01:27 by `restamp_txt.py --apply` on the engine in the tree
(`tools/p2w-bench/txt/STATE-TXT.json`: scored 244, clean 242, failing 2).

The only two .txt failures left in the whole corpus are `t01_word_accuracy` on
`Prakashan_Print_Fidelity_Handbook` and `eq-inline-01` — neither is an encoding check, and
Prakashan's is a 21-character deficit lost in the MODEL (the `.docx` lacks the same characters,
checked: `ଅEନକ` / `ਸ4ਤਿ` / `નಮಸಾ್ಕಾರ` are absent from `word/document.xml`), not in the writer.

## What this run's two attempts on the row already landed

`defect-group-big:encoding` went 5 -> 7 of 10 in the 00:56 IST slot: attempt 6 reverted (the
duplicate-cell drop broke four rows the page draws on one baseline), attempt 7 **KEPT** — the
baseline-shared cell distinction in `TxtWriter.java` (`ReTold` / `reToldCells` /
`rowSharesBaseline`), which cleared `t12_word_invention` on Prakashan (89 -> 0) and took
`.txt` clean 241 -> 242 with the txt gate PASS. That is the landing the group's subject was
waiting on; `t12_word_invention` is now 0 of 244.

## The closure

    python3 tools/p2w-bench/skip.py --skip "defect-group-big:encoding" "<the measurement above>"

`snapshot.py` then reads **6 still open** (was 7). The row is not deleted: it stays in
`ATTEMPTS.json` with `state: skipped` and can be re-opened with `skip.py --reset`.

**What would overturn it:** any document in the 244 failing `t06_encoding` or `t12_word_invention`
in a fresh `restamp_txt.py` run on the engine in the tree. None does, measured 01:27 today.
