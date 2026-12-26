# p2w-bench: single-key attempt-tally reads vs the sibling-summed tally

Repo: github.com/kavopdf/app, tools/p2w-bench (cloned to /scratch/work/CS, read-only inspection;
nothing in the repo was modified).

Reference implementation of the summed tally: skip.py:235 `sibling_keys(d, key)` and skip.py:244
`attempts_for(d, key)`. Sibling scope is `GROUP_KINDS = ('defect-group', 'defect-group-big')`
(skip.py:233) — `defect-group-closed` is NOT in it.

## (a) Single-key reads where a summed read exists or is required

### pending.py
| line | expression | what it reads |
|---|---|---|
| 152 | `return ((_sk.get(_id) or {}).get("attempts") or 0)` | attempts, single key — the fallback path of `_attempts_for` when skip.py fails to import |
| 202-203 | `set(k for k, v in _skip_state().items() if ... v.get("state") == "skipped")` | skip state, per key |
| 258 | `if _id in _sk:` | skip state, single key (the row is dropped only if the *live* key is the skipped one) |
| 277 | `_rec = _skip_state().get(_id) or {}` | skip state (history), single key — feeds `_undecided` at 292 |
| 309 | `if _checks and all(_c in _sk for _c in _checks)` | skip state, per key |
| 2137-2138 | `_st = _skip_state().get("%s:%s" % (it["kind"], it["who"])) or {}` / `_n = _st.get("attempts")` | **the printed "attempts: N of M" line (2141)** |

The summed read `_attempts_for(it, _sk)` (pending.py:135, calls `skip.attempts_for`) is used at
pending.py:278 for the spent-budget test but NOT at 2137 for the printed number.

### skip.py
| line | expression | what it reads |
|---|---|---|
| 391 | `e = d.setdefault(key, {'attempts': 0, 'state': 'open'})` | row looked up by the one key given |
| 415 | `_lim0 = limit_for(key)` | limit for the key's own tier (6 for `defect-group:*`, 10 for `defect-group-big:*`) |
| 420 | `e['attempts'] = e.get('attempts', 0) + 1` | increments the one key only |
| 525 | `kept = e.get('attempts') or 0` | **printed at 533: "%d attempt(s) kept/%d"** — single-key tally, while `attempts_for` exists |
| 338 | `attempts_for(d, _disp)` | correct (summed) — the only place the sum is used for display |

(For contrast: 484 `_total = attempts_for(d, key)` is the summed read used by the limit test.)

### attempt.py
| line | expression | what it reads |
|---|---|---|
| 684-685 | `_skipped = set(k for k, v in _ap.items() if ... v.get("state") == "skipped")` | skip state, per key |
| 731, 736 | `if name in _skipped ...` | skip state, single key — a row whose sibling key is skipped is not refused |
| 901 | `row["attempts"] = row.get("attempts", 0) + 1` | increments the one key |
| 908 | `_lim = _limit_for(name)` | limit from the key's own tier |
| 916 | `if row["attempts"] >= _lim ...` | **limit check from a single key** |
| 969 | `if (stuck or row["attempts"] >= MAX_ATTEMPTS) ...` | parking check from a single key |

### classify.py (same ATTEMPTS.json, own namespace)
classify.py:599 `if e["attempts"] >= MAX_ATTEMPTS` — single-key limit check on its own class row
(DEFECT-CLASSES.md names, not pending ids).

## (b) pending.py vs skip.py --status, today

pending.py printed 141 rows. 128 print "attempts: 0 of N" (no ledger row at all, and no
skip.py --status line either). The 13 rows that carry a tally, both numbers:

| id | pending.py prints | skip.py --status | agree? |
|---|---|---|---|
| defect-group-big:margin | 5 of 10 | 6/10 | **NO** |
| defect-group-big:table | 5 of 10 | 5/10 | yes |
| defect-group-big:column | 3 of 10 | 3/10 | yes |
| defect-group-big:field | 3 of 10 | 3/10 | yes |
| defect-group-big:encoding | 2 of 10 | 2/10 | yes |
| defect-group-big:chars-missing | 6 of 10 | 6/10 | yes |
| defect-group-big:font | 3 of 10 | 3/10 | yes |
| defect-group-big:stamp | 1 of 10 | 1/10 | yes |
| defect-group:image | 2 of 6 | 2/6 | yes |
| defect-group:colour | 4 of 6 | 4/6 | yes |
| defect-group:audit | 5 of 6 | 5/6 | yes |
| regression:360_restaurant_menu | 2 of 5 | 2/5 | yes |
| open:one-page-rotated-180-degrees | 1 of 3 | 1/3 | yes |

Exactly one disagreement: `defect-group-big:margin` — pending.py 5 of 10 (single key
`defect-group-big:margin` = 5), skip.py --status 6/10 (5 + `defect-group:margin` = 1).

Not in pending's queue today, so no printed disagreement, but the ledger splits are live:
- `defect-group:header-footer` — skip.py --status prints it OPEN at **10/6** (summed 9+1) while
  `defect-group-big:header-footer` is printed SKIPPED in the same output (the row appears twice,
  once OPEN once SKIPPED).
- `defect-group-big:page-count` 10 skipped + `defect-group:page-count` 6 skipped (sum 16).
- `defect-group-big:ocr` 1 open + `defect-group-closed:ocr` 1 skipped → printed 1/10, true 2.
- `defect-group:symbol` 1 open + `defect-group-closed:symbol` 2 skipped → printed 1/6, true 3.
  Both undercount because `defect-group-closed` is outside GROUP_KINDS (skip.py:233).

## (c) Other tools

- snapshot.py — **not affected.** No limit check anywhere in the file. Its only ledger read is
  snapshot.py:174 `if (v.get("attempts") or 0) > 0` inside `_undecided_rows`, which registers both
  the full key and the trailing name (snapshot.py:175-176), so it is already sibling-tolerant.
- classpick.py — **not affected by the tier split.** `attempts_for` (classpick.py:194-201) is a
  single-key read `d.get(cls)`, used at 469, 474, 499, 519, 1100, 1114, but the names come from the
  Google check-id ranking (`18_displacement`, `47_margins`), never a `defect-group*` key, and
  `exhausted()` (254) iterates the whole ledger. No limit check.
- report.py — **not affected.** Reads ATTEMPTS.json only for the RUN.json-vs-history count
  (report.py:196-215, 320-344, 388-434) and iterates all rows; no per-key limit check.
- round.py — **not affected.** Iterates `d.values()` (round.py:1904-1910, 2321-2332); no per-key
  limit check.
- attempt.py — **affected.** attempt.py:916 `row["attempts"] >= _lim` and 969
  `row["attempts"] >= MAX_ATTEMPTS` are single-key limit checks, and 731/736 gate on the single-key
  `_skipped` set (684-685). Measured consequences on the ledger as it stands:
  - `defect-group-big:margin`: attempt.py sees 5 (limit 10); the summed tally is 6 — one attempt
    of budget more than skip.py would allow.
  - `defect-group-big:header-footer`: attempt.py sees 9 < 10, so its own limit check would not mark
    the row skipped; the summed tally is 10/10.
  - `defect-group:header-footer` (the id skip.py --status prints for that row): state None, 1
    attempt, `limit_for` = 6; the row's summed tally is 10. attempt.py would neither refuse it as
    skipped (731) nor park it (916), and would count its limit as 6 not 10.
  - `defect-group-big:ocr` (1) and `defect-group:symbol` (1): both tools read one key, so
    attempt.py agrees with skip.py while both undercount (2 and 3 recorded under the same name).
- preflight.py:145 `at.get(top)` — single-key history read for the ranking class (check-id
  namespace), `att >= 5` at 155; same namespace as classpick, so not a tier-split case.
