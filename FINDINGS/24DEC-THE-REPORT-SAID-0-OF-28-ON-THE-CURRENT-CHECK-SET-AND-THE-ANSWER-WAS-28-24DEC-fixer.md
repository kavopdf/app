# The report said "0 of those 28 were scored on the full 47-check set" and all 28 were on the check code in the tree

24 Dec 2026, fixer slot. Stage B, frozen row `defect-group-big:ledger`, attempt 6 of 10, outcome `lead`
(the change is a pipeline-accounting fix; the engine and the corpus are untouched, so nothing moved a
document and it is not a `kept`).

## What the row read

`python3 tools/p2w-bench/report.py`, before this run:

    | **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set;
      the other 28 carry a verdict from an older, smaller set |

and the same report's self-check printed one disagreement: FIXER-BRIEF said 211 scored in Google while
the stores said 212.

## Why the first row was wrong

`report.py` defined "the full current set" as `_full_total = max(_totals)`, where `_totals` counts
`total` over every scored record, and then counted a clean record only when `total == _full_total`.

Measured on `benchmarks/gverify/*.json` this run:

    total over the 244 ok records  41: 8   42: 155   44: 2   47: 79
    the 28 clean records           41: 8   42: 20    47: 0

The check code is the same for every record - the set is per DOCUMENT (whichever checks apply), so
`total` is 41, 42, 44 or 47 under one check code and `max(totals)` = 47 can only match a document that
has all 47 checks applicable. Every clean record is a 41- or 42-check document, so the row scored
0 of 28 by construction.

The field that answers the question already exists: `checks_stamp`, written by `gverify.collect()`
and compared by `gverify.stale_by_check()` against `gverify._checks_now()` (sha1 of
`verify_google.py`). All 28 clean records carry `checks_stamp` == `sha1:a0450d9e7ef144a0` ==
`gverify._checks_now()`; 212 of 244 records carry the current stamp; 0 of 244 use the legacy string
under `checks`.

## The change

* `tools/p2w-bench/report.py` - the "Clean against the full current set" loop now skips a record
  whose `checks_stamp` (legacy `checks` string accepted) is not `gverify._checks_now()`, falling back
  to the old `total == max` test only when the stamp cannot be read. The row now reads
  "scored on the check code in the tree (sha1:a0450d9e7)".
* `tools/p2w-bench/cronreport.py` - `_clean_on_current()` had the same `max(totals)` test; same fix.
  (Its `_on_current()` is left alone: it answers "how many scored documents carry the largest check
  count", which is what its own docstring says.)
* `FIXER-BRIEF.md` - `charter.py --write`: the charter said `28 clean of 211 scored in Google`, the
  stores say 212. Re-run: `charter.py --check` exits 0.

## Measured before and after (same tree, no engine change)

| | before | after |
|:--|--:|--:|
| "Clean against the full current set" row | 0 of 28 | **28 of 28** |
| `cronreport._clean_on_current()` | 0 | **28** |
| `charter.py --check` | exit 1 (211 vs 212) | exit 0 |
| report self-check | 1 disagreement (charter stale) | **every field agrees with its second source** |
| `regress.py --check` | PASS | PASS (171 frozen debt, no document worse) |

Engine untouched: `f909929be1cbc03c`. Google clean 28 of 244, LibreOffice clean 74 of 244, both
refusals 0. No document's verdict changed - this fixes what the report SAYS about the store, not the
store.

## Independent check

A sub-agent re-derived the numbers from a fresh clone: 244 ok records, `total` 42:155 / 47:79 / 41:8 /
44:2; 28 clean (42:20, 41:8); all 28 carry `checks_stamp` == `gverify._checks_now()`; 0 legacy. Verdict:
the claim is true. A second sub-agent read the `defect-group-big:annotation` group and found no
landable candidate left (its `.txt` side and markup ink are already in the tree and no check grades
markup ink) - so no attempt was spent there.

## What this does not close

`defect-group-big:ledger` stays open at 6 of 10 attempts: it is a group of 84 findings, and this
attempt resolved one live disagreement (two, counting the charter). The two clean-count rows of
`report.py` (on the engine in the tree, and across all engines) were checked and agree with
`truthnow.py` (28 of 244) and `gverify.py --report` (28 measured on this engine + 0 carried).

---

## Attempt 7 (same row, same run): the distance-to-clean row counted verdicts the tree's check code did not produce

After attempt 6 the report's "Clean against the full current set" was right, so the next row down
was read against the same rule. `report.py`'s "1 check from clean / 2 checks / 3 or more" block
scoped its records by `gverify._record_current()` only - the `word/document.xml` byte proof - and
never read `checks_stamp`.

Measured on `benchmarks/gverify/*.json`: 4 of the 44 records failing exactly `18_displacement` carry
`checks_stamp` `sha1:ece2ca301a924641`, the PREVIOUS `verify_google.py` (341_shipping_manifest,
334_patent_document, 362_price_list_dense, 342_packing_list). They are current by bytes and have
never been asked the question the check code in the tree asks; `gverify.stale_by_check()` already
names that state.

Change: the distance block also requires `checks_stamp == gverify._checks_now()` (legacy `checks`
string accepted), the same rule as attempt 6 and as `stale_by_check()`.

| | before | after |
|:--|--:|--:|
| 1 check from clean | 44 | **40** |
| 2 checks from clean | 48 | **41** |
| 3 or more | 124 | **103** |
| records on the current check code | 212 | 212 |

`regress.py --check` PASS, engine untouched (`f909929be1cbc03c`), google 28 clean, libreoffice 74
clean, refusals 0 / 0. Recorded as attempt 7/10 on `defect-group-big:ledger`, outcome `lead`.
