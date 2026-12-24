# The refusal that was not there, the 5 stale rows, and the LO half cannot prove itself

**24 Dec 2026 · fixer slot 11:04 IST · engine `f909929be1cbc03c` · Stage B · 4 frozen rows closed by
the queue itself, 1 frozen row decided, 5 Google rows re-measured**

## 1. A refusal record that was not the bytes the tree emits

`benchmarks/gverify/305_vaccination_certificate.json` carried `status: page_count_refused`
(`at 2026-12-24T05:02:45`, pages 2 for 1, extra page = 45 images + 1 drawing) with
`word/document.xml 7647966d`, while the tree's own build of that document is `110fce4e` - the
`superseded` record from 00:04, scored 39/47. `_record_current` compares the docxml, so `_done()`
excluded the row and `gverify.py --report` read

    239 verified | ... | 0 refused (page count)

over a store that held a refusal record on the tree's own engine stamp. The same stale refusal was
also the reason `pending.py`'s spent-row rule was off: `_refusals = len(_page_count_refused()) + ...`
was 1, so the rule's `not _refusals` was False and three regression rows at 5 of 5 attempts stayed
in the queue as row 1 work.

**Four more rows carried a docxml the 05:41 corpus rebuild no longer emitted**:
`gst-invoice-horizontal-rules-only`, `script-gujarati-04`, `script-kannada-05`, `script-telugu-03`.
`gverify.py --plan 0` named all five: "239 of 244 documents have a Google result; 5 to go".

## 2. The change - a measurement, not a code change

`gcheck.py` over a release holding the five .docx this tree emits
(`p2w-remeas5-24dec`, suffix `remeas5-24dec`), 2 workers, through Google Drive:

| document | Google | LO |
|---|---|---|
| 305_vaccination_certificate | 39/47 (no longer refused) | 45/47 |
| gst-invoice-horizontal-rules-only | 32/42 | 37/42 |
| script-gujarati-04 | 37/47 | 45/47 |
| script-kannada-05 | 34/42 | 39/42 |
| script-telugu-03 | 36/42 | 38/42 |

Before -> after, same tree:

| | before | after |
|:--|--:|--:|
| Google rows current on the tree | 239 of 244 | **244 of 244** |
| Google refused | 0 of 239 | 0 of 244 |
| Google clean | 28 | 28 |
| LibreOffice clean | 75 of 239 | 74 of 244 |
| `snapshot.py` open frozen rows | 24 | **20** |

The four freed rows are the three at-limit regressions (`35_four_typefaces_one_page`,
`52_one_cm_margin_wide_body`, `eq-display-02`, all 5 of 5) plus the stale refusal they were waiting
behind. No document became clean: the five were failing documents before and after.

## 3. `defect-group:audit` - attempt 1 of 6

The group is an INFRA keyword bucket (`audit, review, sweep, inventory`) of 15 unrelated files; its
only unlanded candidate is its own debug print. `DocxWriter.java:3539` printed
`overTw = ctx.flowTw - ctx.budgetTw` beside `writtenTw`, two numbers that contradict each other.
Changed to `overTw = writtenTw - budgetTw` and `flowOverTw = flowTw - budgetTw` inside the
`-Dp2w.debugFlow` branch.

Built (`25b30c35f4b4858a`), corpus converted 244/244: **0 of 244 `word/document.xml` changed**.

**And it cost the second half its currency**: `benchmarks/gverify-lo/*.json` carry no `docxml`
field, so `_record_current` falls back to the engine stamp alone - a debug-only engine change turns
the LibreOffice column from 244 of 244 current to **0 of 244**, and `--report` says "the two halves
are NOT on one engine" over 244 byte-identical documents. Reverted (engine `f909929be1cbc03c`,
corpus reconverted 244/244; both halves current again, Google 28, LO 74).

That is a real gap in the store, recorded here and not fixed this run: **the LO half cannot be
proved current by bytes**, so any engine edit - even one that moves no byte - invalidates 244 LO
rows. A `docxml` written into each LO record at collect time would close it.

`regress.py --check` PASS; `txt-gate/regress-txt-gate.sh` PASS.
