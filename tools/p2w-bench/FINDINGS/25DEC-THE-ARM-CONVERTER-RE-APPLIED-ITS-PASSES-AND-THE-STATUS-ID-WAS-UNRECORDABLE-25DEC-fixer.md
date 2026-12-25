# 25 Dec fixer — the arm converter re-applied its passes, and `--status` printed an id the recorder refuses

Slot 09:57 IST. Stage B (refusals google 0 of 244, libreoffice 0 of 244; snapshot 68 frozen,
17 open, 0 undecided). Three patches landed, three attempts recorded, two sub-agents deployed.

## 1. `defect-group-big:measurement` attempt 4/10 — the "variant-convert is not the product" claim

`FINDINGS/...` attempt 3 (25 Dec 09:36) reported that a fresh `variant-convert.py` build with no
props differed from the product on 1 of 244 documents (`table-across-page-break-repeated-header`,
`w:trHeight` 352 vs 360).

Measured this run, on the engine in the tree (`f909929be1cbc03c`):

* a fresh full run of `variant-convert.py` into an empty directory (244 of 244, 3m50s, carriers
  1381, baselines 358, page_fit 6579) compared `word/document.xml` sha256 against the committed
  `benchmarks/gverify/*.json` `docxml`: **244 of 244 identical, 0 differ**;
* a single-document rebuild through the same path gave `52181ee5e9a6c536`, equal to the product
  `/scratch/work/p2w/out` bytes and to the store record;
* `/scratch/work/p2w/out` against the store: **244 of 244 identical**.

The sub-agent read found the mechanism: `_fit_costs` (`corpus-convert.py:632-658`) decides the
page-fit restore on a **live render**. `_share5` returns `None` on a 280 s render timeout and the
`if a is None or b is None: return False` branch then **keeps** the fit. That document's store
`docxml` has flipped `52181ee5` <-> `dab66ccb` five times in two days (24 Dec 02:03, 06:07, 08:58;
25 Dec 03:01, 04:05) with no commit touching the pass.

## 2. `defect-group-big:measurement` attempt 5/10 — the arm converter's post-passes were not scoped

`variant-convert.py` ran its five post-passes over **every** `.docx` in the output directory, not
over the files the JVM had just written. A second run into a populated directory (todo 0,
"carriers 0, baselines 0, page_fit 0") therefore re-ran `_page_fit` on 244 documents it had not
converted — and `_page_fit` is not a fixed point when its gate has to render.

Measured: that re-run changed **2 of 244** documents — `041122-Account_Opening_Form`
`c96e09a7` -> `4592bd80` and `Account_Opening_Form_Fillable_filled` `81418e8f` -> `fe2836f0` — the
two whose `_fit_costs` must render to decide.

Patch (`57899fbb0`): the post-pass loop is scoped to `todo`, and the tool prints a store comparison
(`identical N, differ M`). After the fix the same re-run is a no-op (both hashes unchanged); deleting
the two and re-converting (todo 2, carriers 360, page_fit 4192) gives `identical 244, differ 0`.

## 3. `defect-group-big:ledger` attempt 9/10 — `skip.py --status` printed an id the recorder refuses

The gate's open ids are the re-keyed spellings (`defect-group-big:margin`,
`defect-group-big:header-footer`), the ledger keys are the old ones (`defect-group:margin`,
`defect-group:header-footer`), and `cmd_attempt` refuses any id not in `open_ids`. So the one tool a
run reads to find the id for `--attempt` named an id that could not be recorded, and never printed
the id that could. A two-key row was also printed twice, the stale key under the small tier's limit.

Patch (`63f8e24f8`): `gate_id()` / `gate_open_ids()` resolve a group-kind key to the gate's spelling
(ledger siblings first, then the two tier spellings — `defect-group-big:margin` is in the gate and
not in the ledger at all); `cmd_status` prints one line per row. Measured: 160 tracked, **86 -> 85
OPEN lines** (the phantom `defect-group:header-footer 4/6` line is gone), `defect-group:margin 1/6`
-> `defect-group-big:margin 1/10`, the other 83 lines byte-identical. The first version called
`snapshot.status()` per key and timed out at 120 s; `gate_open_ids()` is computed once (8 s).

## 4. `defect-group:audit` attempt 3/6 — the charter carried a stale scored count

`report.py`'s Self-check row read "1 disagreement(s) - charter: FIXER-BRIEF says ... 28 clean of
211 scored in Google ... vs the stores say ... 212". `charter.py --write` (`551c544eb`) corrects the
line; after it the Self-check row reads "every field agrees with its second source" and
`charter.py --check` exits 0 ("244 PDFs, 28 clean of 212 in Google, 240 clean of 244 in txt").

## What this does not claim

No document became clean. Google clean 28 of 244, LibreOffice clean 74 of 244, refusals 0 of 244 on
both. No engine change, corpus untouched, `regress.py --check` PASS after each commit.
