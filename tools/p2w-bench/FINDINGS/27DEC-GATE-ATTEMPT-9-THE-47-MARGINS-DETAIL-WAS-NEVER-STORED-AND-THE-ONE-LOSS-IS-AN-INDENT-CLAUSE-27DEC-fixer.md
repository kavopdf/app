# 27 DEC — the `47_margins` detail was never stored, and the one loss is its INDENT clause

Follow-up to attempt 9/10 on `defect-group-big:gate`
(`27DEC-GATE-ATTEMPT-9-THE-DOCUMENT-LEVEL-FLOOR-SCOPE-…-27DEC-fixer.md`).

## What was wrong with the record

`verify_google.py` already computes the evidence: `DETAIL["47_margins"]` carries `margin_bad` and
`indent_bad` (page, count, worst pt) and its own comment says "a failure can be read without
re-running". `gverify.collect()` kept only `passed` / `total` / `failed` — the `detail` key in
verify_google's output json was dropped. So a sub-agent reading the one loss could not find WHICH
page, WHICH clause or HOW MANY POINTS anywhere in the repository, and the only way back to it was
another Drive upload.

**Change (tools/p2w-bench/gverify.py, collect()):** the record now carries `detail` for the FAILING
checks only (a clean document carries nothing; a list over 10 entries is cut if the whole field
exceeds 4000 chars). Reported only — `failed` is still what scores.

## The measurement it bought

`76_devanagari_table` re-measured on the scoped arm bytes (release `p2w-scoped76-27dec`, suffix
`scoped76b-27dec`, 1 of 1 scored): **44/47, failed [18_displacement, 23_line_pitch, 47_margins]**,
and the detail now reads:

    "47_margins": {"worst_median_pt": 0.5, "worst_unregistered": 10,
                   "margin_bad": [], "indent_bad": [{"page": 1, "unregistered": 10, "worst_pt": 9.9}]}

**`margin_bad` is EMPTY** — nothing went outside a margin. The failure is the check's indent clause:
10 unregistered x-pairs on page 1 (budget `max(2, 0.05 * lines)` = 3 with 65 matched runs), worst
9.9 pt, under the 24 pt worst-line cap. So the arm did not move a margin; it changed which source
run pairs with which render run, and the pair set went from ≤3 to 10 out.

Also re-measured a second time (suffix `scoped76a-27dec`): identical 44/47 — the loss is
reproducible, not flaky.

Store records restored to HEAD (`git checkout benchmarks/gverify benchmarks/gverify-lo`); the
numbers are here, not in the store.
