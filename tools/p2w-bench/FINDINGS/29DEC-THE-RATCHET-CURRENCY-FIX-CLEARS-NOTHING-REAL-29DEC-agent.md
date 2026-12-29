# The pending.py ratchet currency fix clears three rows and none of them was real work

29 Dec 2026, fixer slot 09:19 IST. Sub-agent `rati-01`, read-only, on a fresh clone of
`kavopdf/app` at HEAD.

## The question

Commit `34349001d` replaced the ratchet branch's currency test in `pending.py`
(`str(verdict["engine"])[:8] == modal_engine`) with `pending._verdict_current(doc, verdict)`,
which delegates to `gverify._record_current`. It cleared three pending rows:
`ratchet:04_chars_missing`, `ratchet:47_margins`, `ratchet:51_field_values`.
Does that clear anything that is still real work?

## Answer: SAFE

| class | documents failing it in `benchmarks/gverify/*.json` | verdict current per `gverify._record_current` | `docxml` == `benchmarks/DOCX-HASHES.json` |
|---|---:|---:|---:|
| `04_chars_missing` | 61 | 61 | 61 of 61 |
| `47_margins` | 40 | 40 | 40 of 40 |
| `51_field_values` | 1 | 1 | 1 of 1 |

- The store holds 244 verdicts; the modal engine is still `dc5072e4a11656a6` (214 records)
  against the tree's `315bbe2480f682a8`, which is why the old string compare could never see
  any of them.
- Manifest `at` = `2026-12-29T04:00:41`, newest `app/src` commit = `2026-12-29 02:00:25`
  (ct 1798509625) -> the manifest is trusted by the timestamp rule itself.
- Of the 46 kept classes with no `ratchet_at`, only those three have any failing document, and
  no kept class has a failing document without a current verdict (`bad classes: []`).
- After the fix: `pending.py --json` count 124, ratchet rows `[]`; `snapshot.py` 68 frozen,
  0 open, 0 undecided, CLEAR. All 61 / 40 / 1 documents still appear in another pending row,
  so the failures remain in the queue - the ratchet row only asserted "corpus not measured on
  this build".

## Caveat the next run should know

On a **shallow** clone (`git clone --depth 1`) the *first* `pending.py --json` of a session
reported 157 rows with ratchet rows for `04_chars_missing` and `47_margins`; the second and
later runs reported 124 and none. Cause: `pending.py` unshallows itself during the run, and on
a truncated history `gverify._manifest_docxml` cannot satisfy its freshness test
(`git log -1 --format=%ct -- app/src` returns the grafted HEAD), so it fails closed to the
engine-string rule. A full-history clone is unaffected.
