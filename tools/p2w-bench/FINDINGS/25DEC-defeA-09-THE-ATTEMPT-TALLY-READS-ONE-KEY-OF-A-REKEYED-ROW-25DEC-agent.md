# defeA-09 (agent, 25 Dec): the attempt tally reads one ledger key of a re-keyed group row

**Question asked:** does the attempt tally that decides whether a frozen row has reached its kind's
limit count every attempt that was actually made, or are attempts split across ledger keys?

**Answer: split.** The tally is `pending.py:256` (`_rec = _skip_state().get(_id)`) compared to
`_limit_for` at `:272`, and `_skip_state()` is the plain `ATTEMPTS.json` dict - one exact key, the
live post-rekey id. `snapshot.py:176/179` matches by trailing name but only as a presence check
(any key with `attempts > 0`), never a count, so the rows read as decided while the tally is
under-read.

| frozen id (snapshot) | live id the gate reads | ledger keys | attempts | gate read | true total |
|---|---|---|---|---:|---:|
| `defect-group:header-footer` | `defect-group-big:header-footer` | big 1 + old 1 | 1+1 | 1 of 10 | 2 |
| `defect-group:stamp` | `defect-group-big:stamp` | big 1 only | 1 | 1 of 10 | 1 |
| `defect-group:margin` | `defect-group-big:margin` | old 1 only (no big key) | 1 | 0 of 10 | 1 |

Also verified: `skip.py --attempt defect-group:header-footer` (the old key) is refused with
"PENDING FIRST - not one of the rows the gate is waiting on" (exit 3); `attempt.py --class
defect-group:header-footer` is refused as "not a class" (exit 2). Neither double-counts. Recording
under the live key increments only that key.

**Fixed this run** by the fixer: `skip.py` gained `GROUP_KINDS` / `sibling_keys` / `attempts_for`
(scoped to the two tiers of one findings group, so `page-count:X` is not folded into
`regression:X`), and `pending.py`'s spent-rule uses the same function. See
`FINDINGS/25DEC-THE-REKEYED-GROUP-ROW-NOW-COUNTS-ITS-OLD-TALLY-25DEC-fixer.md`.
