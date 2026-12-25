# 25 DEC — the re-keyed group row now counts the tally it already had (`defect-group-big:ledger`, attempt 8 of 10)

**Run:** fixer, 25 Dec (slot 04:56) · **Row:** `defect-group-big:ledger`, frozen, attempt 8 of 10
· **Outcome:** kept (landed) · **Stage:** B (google refused 0 of 243, libreoffice refused 0 of 244;
snapshot 18 frozen rows still open).

## The defect, measured

A findings group's kind is its size tier: `defect-group` while it holds fewer than 20 items,
`defect-group-big` after. When the tier changes the row is RE-KEYED, and the attempts already
spent stay under the old key. The gate reads the live key only.

Read this run from `ATTEMPTS.json` (and confirmed independently by a sub-agent read of
`pending.py`, `skip.py`, `snapshot.py`, `attempt.py`):

| frozen/live id | ledger keys | attempts | gate read before | true total |
|---|---|---:|---:|---:|
| `defect-group-big:header-footer` | `defect-group-big:header-footer` 1 + `defect-group:header-footer` 1 | 1 + 1 | **1 of 10** | **2** |
| `defect-group-big:margin` | `defect-group:margin` only (no big key exists) | 1 | **0 of 10** | **1** |
| `defect-group-big:stamp` | `defect-group-big:stamp` only | 1 | 1 of 10 | 1 |

The 25 Dec 01:55 FINDINGS file named the mechanism. Its numbers were wrong on two of the three
rows (it reported `stamp` as split 1+1 - no `defect-group:stamp` key exists - and `margin` as
read under a limit of 6; the gate reads it under the live kind's limit of 10 at 0 attempts).

`skip.py --status` before the change printed `defect-group-big:header-footer attempts 1/10`.
After: `2/10`. `defect-group-big:margin` was not listed at all (no ledger key); after the change
`skip.py --status` shows its total from the sibling key as 1 of 10.

## The change

`tools/p2w-bench/skip.py`: `GROUP_KINDS = ('defect-group', 'defect-group-big')`, plus
`sibling_keys(d, key)` and `attempts_for(d, key)` - the sum of the ledger's attempt counts over
every key that is this group row under another size-tier kind. `cmd_attempt` compares
`attempts_for` to `limit_for` and prints the total; `cmd_status` prints the total.

`tools/p2w-bench/pending.py`: `_attempts_for(it, _sk)` calls the same `skip.attempts_for` and the
spent-rule at `_apply_skip` uses it instead of the single key's count.

SCOPED TO THE GROUP KINDS ON PURPOSE: summing every key that shares a trailing name would fold
`page-count:52_one_cm_margin_wide_body` (2) into `regression:52_one_cm_margin_wide_body` (5) and
park a row at 7 of 5 - two different rows, two different limits, one document. Only the two tiers
of the same findings group are the same row.

## Measured before and after (no engine change; the corpus is untouched)

* `pending.py --json`: 151 pending / 39 skipped, and the id list is IDENTICAL before and after
  (compared element by element). No row moved state.
* `skip.py --status`: `defect-group-big:header-footer` 1/10 -> 2/10; every other group row
  unchanged (only header-footer and margin have a sibling key with attempts).
* The two rows whose sum crosses a limit (`defect-group-big:page-count` 10+6 = 16 of 10, and
  `defect-group-closed:symbol` 2 of 1) were ALREADY skipped before the change; the sum moves no
  row into skipped.
* `snapshot.py`: 68 frozen, 18 still open, 0 undecided - unchanged.
* `regress.py --check`: PASS - nothing got worse in the .txt, the table matches this engine,
  google-safe unchanged.

## What it changes for the next run

`defect-group-big:margin` is one attempt into its budget, not zero; `defect-group-big:header-footer`
is 2 of 10, not 1. The gate's verdict is unchanged (the row is open either way) - this makes the
counter agree with the ledger before a row is judged spent.
