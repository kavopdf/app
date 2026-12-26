# Which frozen row can make a document clean?

Source: `benchmarks/gverify/*.json` (244 documents, 36 distinct failing checks, 28 documents already CLEAN).
Own checks resolved by name-substring match against the `verify_google.py` registry (confirmed: 37 check ids present there).
`python3 tools/p2w-bench/snapshot.py` confirms the 8 open rows listed below.

## Counterfactual per frozen row

| row | own check(s) | docs failing own check(s) | docs becoming clean if fixed |
|---|---|---|---|
| defect-group-big:chars-missing | 04_chars_missing | 61 | **0** |
| defect-group-big:column | 60_text_column_right_edge (55) + 62_table_columns (5), union | 56 | **0** |
| defect-group-big:encoding | none (vacuous) | 0 | **0** |
| defect-group-big:field | 51_field_values | 3 | **0** |
| defect-group-big:font | 10_font_sizes | 10 | **0** |
| defect-group-big:table | 62_table_columns, 63_table_rows, 64_table_span_across, 65_table_span_down, 66_table_cell_width (union) | 15 | **0** |
| defect-group:image | no failing own check (08/39/48/54 all pass everywhere) | 0 | **0** |
| defect-group-big:stamp | none (vacuous) | 0 | **0** |

"No document becomes clean" = the 28 documents already clean stay the only clean ones; the clean count is 28 before and after every row. No frozen row has a single document whose failed list is exhausted by that row's own checks.

## Q2 — check 18_displacement alone

- Documents failing 18_displacement: **208 of 244**.
- Documents CLEAN if 18_displacement were fixed: **73** — the 28 already clean plus **45 newly clean** (best single-check counterfactual by far; next best is 0).

## Q3 — solo 18_displacement

**45 documents** fail 18_displacement and nothing else, i.e. they would be clean if only 18_displacement were fixed.
Failed-check-count distribution of the 244 docs: 0 fails = 28, 1 fail = 45, 2 = 48, 3 = 42, then a long tail up to 23.

## Q4 — ATTEMPTS.json, class key `18_displacement` (exact fields)

- `attempts`: 43
- `state`: `"skipped"`; `status`: `"PARKED"`
- `why`: "reached 10 attempts without closing (skip.py limit)"
- `parked_at`: "06 Dec 23:01"; `park_reason`: "no progress in the last 12 attempts (lead, error, lead, lead, lead, lead, failed, reverted, lead, lead, lead, lead)"
- `last` (last attempt): **"23 Dec 07:21"**; `skipped_at`: "23 Dec 07:21"; `reset_at`: "2026-12-22T05:01Z"
- `last_engine`: "d891234b6"; `last_moved`: 1; `last_moved_from`: "google"; `last_total`: 244
- `requeues`: 0; `ratchet_at`: "09 Dec 04:30"; `ratchet_docs`: 3; `first_seen`: null; `history`: 20 entries, last outcome `"reverted"`
- `reason` (latest): census on 7 solo documents — rewind=0 on every page, no writer named; spacer-spend arm already measured (3 gained, 7 lost), no engine change.

## Conclusion

**No.** None of the 8 open frozen rows, fixed on its own, makes a single document clean in Google (0 for every row; clean count stays 28/244). The only counterfactual that moves the gate is 18_displacement: 208 docs fail it, 45 fail it alone, and fixing it would take clean from 28 to 73 — but its attempt record is PARKED/skipped at 43 attempts, last attempt 23 Dec 07:21.
