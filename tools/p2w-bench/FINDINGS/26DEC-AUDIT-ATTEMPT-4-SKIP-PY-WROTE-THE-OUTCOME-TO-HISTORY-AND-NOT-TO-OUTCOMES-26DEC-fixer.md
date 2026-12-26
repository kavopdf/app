# 26 DEC — `defect-group:audit` attempt 4/6: `skip.py --attempt --kept` wrote the outcome to `history[]` and not to `outcomes`, so a class landed through skip.py never got the ratchet row its landing earns — fixed and backfilled

**Run:** fixer, 26 Dec 12:2x IST slot · **Row:** `defect-group:audit`, frozen (4/6 after this) · **Outcome: kept (LANDED)**

## The defect, measured

`skip.py --attempt <id> --kept` appends `{'outcome': 'kept', ...}` to the row's `history` (the
25 Dec change) but never appends to the row's `outcomes` list — while `attempt.py:1029` does
(`row.setdefault("outcomes", []).append(outcome)`). Two fields, one ledger, two answers.

Two readers depend on `outcomes`:

* `pending.py:1601` — `if "kept" not in (row.get("outcomes") or []): continue` gates the
  `ratchet` pending row. A class landed through skip.py therefore never gets the corpus-scale
  ratchet item its landing earns.
* `attempt.py:966` — `moving = any(o in ("partial", "kept", "improved") for o in recent)` reads
  the same list to decide whether a class is stuck and should be PARKED, so a class with a
  landed attempt recorded through skip.py can read as stuck.

Measured on `ATTEMPTS.json` before the change: **15 rows** carry a `kept` outcome in
`history[].outcome` and no `'kept'` in `outcomes`:
`INSTRUMENT_docx_gate_blind_to_the_change`, `INSTRUMENT_lo_clean_count_read_an_empty_name_field`,
`INSTRUMENT_lo_store_row_carried_no_name`, `INSTRUMENT_score_starvation`, `TXT_DRAWN_MARKS`,
`TXT_EQ_SYMBOLS`, `defect-group-big:encoding` (this run's own landed attempt),
`defect-group-big:header-footer`, `defect-group-big:margin`, `defect-group-big:stamp`,
`defect-group-closed:symbol`, `defect-group:txt-structure`,
`regression:33_sans_nondefault_body`, `regression:35_four_typefaces_one_page`,
`regression:eq-display-02`.

## The change

* `tools/p2w-bench/skip.py`, `cmd_attempt`: after the `history` append,
  `e.setdefault('outcomes', []).append(outcome)` — the same rule attempt.py already applies.
* `tools/p2w-bench/ATTEMPTS.json`: the 15 rows' `outcomes` backfilled with `kept` from their own
  `history`.

## Measured before / after

| | HEAD | with the change |
|---|---:|---:|
| `pending.py` rows | 142 | **142** (unchanged) |
| snapshot frozen / still open | 68 / 11 | **68 / 11** (unchanged) |
| rows whose `outcomes` disagrees with `history` | 15 | **0** |
| documents failing any of the 15 class keys (Google store) | — | 0, so the ratchet block adds no row |

A scratch call of `skip.py --attempt --kept` on a throwaway row wrote `outcomes: ['kept']`
(the new line fires); the scratch row was deleted again from `ATTEMPTS.json`.

`python3 tools/p2w-bench/regress.py --check` -> PASS; `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh`
-> GATE PASS.

## Why this is the audit row's work

`defect-group:audit` is the infra keyword bucket (no patch, no Google check carrying the key);
its previous attempts were a debug-print sign fix, the `selfcheck.py` main-runner defect and a
stale charter count. This is the same kind of work: a detector that reads a field its own
recorder never wrote.
