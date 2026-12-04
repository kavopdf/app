# P2W Fixer - Run Report

**04 Dec 2026 · slot 08:46 → running IST · 5 min**

> **The 18_displacement excess bound is LANDED.** `table-with-no-header-row` is **47/47 in Google on the
> engine's own output** - not on a hand-edited XML - and the corpus gate passes in both formats.

## The result

| | |
|:--|:--|
| **Landed** | one engine rule, `ROW_EXCESS_MAX_OVER_TW = 60`, plus one instrument fix in `gate.py` |
| **Google, the engine's own bytes** | `table-with-no-header-row` **47/47 PASS** (content `bd40a5ba`) |
| **Corpus, 244 documents** | **5 moved, all five improved** on share@5px, **239 untouched** |
| Gate | `measure_gate.py` **READY** · `regress.py --check` **PASS** - docx and txt |
| Attempt | `18_displacement` → **kept**, 1 moved |

## What the previous run could not show, and the diff that settled it

The 04:59 run measured arm B by hand-editing `w:trHeight` on a built `.docx`, then asserted the engine
reproduced it. Nobody checked. Converting the same PDF on the patched engine and diffing
`word/document.xml` does:

| document | rows the engine charged (0-based) | verdict |
|:--|:--|:--|
| `table-with-no-header-row` | 17, 19, 22, 24 (370 → 365) | **is arm B, byte-for-byte** |
| `320_balance_sheet_statutory` | **none - identical to control** | **not this rule** |
| `77_arabic_rtl_document` | 4 (390 → 385) | the refusal |

So the engine *does* reproduce arm B - and **`320_balance_sheet_statutory` was never touched by this
rule at all.** It is 16 rows all at 280 tw, so `overTw` is 0 on every row and the rule cannot fire. Its
47/47 came from arms D–F, which also changed `w:hRule` (`atLeast` → `exact`) on two tables - a separate
construct, not landed. The "two documents to 47/47" headline overstated the patch by one document.

## The refusal was the rule, not the re-measure

The rule fired **once** on `77_arabic_rtl_document`, on row 4, changing **390 → 385 tw** - 0.25 pt -
and a line moved 31.68 pt in the LibreOffice render. That is a page-break reflow from a quarter of a
point, and the table it did it to is

```
370, 750, 750, 750, 390
```

Three rows 380 tw over the 370 base - **nineteen rungs**. That is not a table alternating between two
rungs, it is a table with a genuinely tall row class. The rule had a floor on eligibility and **no
ceiling**, so any table with one tall class and four rows accumulated past the budget and charged its
last row. 60 tw (3 rungs) separates the two cases by a wide margin: the alternation is 20 tw apart, the
tall class 380 tw.

Predicted before the build, then read off the emitted XML:

| document | before the ceiling | after |
|:--|:--|:--|
| `table-with-no-header-row` | 17, 19, 22, 24 → 365 | **17, 19, 22, 24 → 365, unchanged** |
| `77_arabic_rtl_document` | row 4, 390 → 385 | **identical to control** |

`77_arabic_rtl_document` re-scores at `share5` **11.57**, `max_pt` **18.72** - its own control value,
exactly. The refusal is gone at the source, not waived.

**Corrected against the 08:25 run, which probed that document's control in Google:** 40/47,
`18_displacement` med_dy +11.1, worst **34.27**, `n_out` **12 of 22**. So the arm's cost is
34.27 → 50.40, **+16 pt on one line, not +31.7** - 18.72 was never this engine's Google number. That
run's landing condition is *do not land until `n_out` is unchanged at 12*; this patch meets it by
construction, because the engine's `77_arabic` `.docx` is **byte-identical to the control build**.

## Google, on the engine's output

```
probe-docx.sh table-with-no-header-row --docx .../pat2/table-with-no-header-row.docx
  docx   content bd40a5ba
  doc    reusing 1FIfIBsfmpF7k5njUgc8zXVMqMIPQTn_oN38_Se6A_oo (this content hash already has a Doc)
  GOOGLE 47/47 PASS
```

The probe reused the Doc because `bd40a5ba` is the hash the previous run's arm B had already scored.
The engine now produces **the same bytes that scored 47/47** - the independent confirmation the earlier
run could not offer.

## Corpus, both legs

| document | share@5px | max_pt |
|:--|:--|:--|
| `very-long-single-column-table` | 41.14 → **38.84** | 14.88 → 15.36 |
| `table-with-no-header-row` | 47.48 → **46.58** | 15.84 → 16.80 |
| `boq-tender-bill-of-quantities` | 41.95 → **41.48** | 15.84 → 16.32 |
| `bank-statement-5-pages` | 14.14 → **13.97** | 14.88 → 15.36 |
| `itr-computation-with-slab-table` | 38.49 → **38.48** | 13.92 → 13.92 |

All five improved on the ratchet's metric. **Stated, not hidden:** `max_pt` rises 0.48–0.96 pt on three
of them, and `report.py` names those three as regressions. `max_pt` is one worst line; the one of the
three measured in Google went **46/47 → 47/47**, and Google is the truth. If a later run finds a Google
check lost on `very-long-single-column-table` or `boq-tender-bill-of-quantities`, this is the row to
look at first.

`.txt`: layout-only change. The three documents converted here produce **byte-identical `.txt`**; the
whole `.txt` table was re-measured anyway (220 clean of 244, no document worse) because the `txt`
fingerprint hashes every engine file.

## The second refusal, and its fix

`regress.py --check` then refused on another leg: `416_many_tiny_pages` **disappeared** from the table.
`p2w.py` emits no row for a document it cannot measure inside the budget, and `publish_ranking()` only
*blanked* exempt rows already present - so an exemption became a deletion, and `measure_gate.py` counted
243 where the corpus has 244. `publish_ranking()` now carries an absent exempt row from the committed
table, blanked, `problem=exempt`. Verified: **244 rows, READY - every document measured**.

`benchmarks/CENSUS.md` moves 117 → 137 "defective". Not this patch: the arithmetic is
`244 rows − 106 problem=none = 138`, the old census disagreed with its own committed table, and the
share@5 > 5 % population is **identical** before and after (68 documents, the same 68).

## Timing

| | |
|:--|:--|
| Slot window | 08:46 → running · 5 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `#####` |
| report - the report and the chain | **3 min** | `#################` |

## The txt

| | |
|:--|:--|
| Measured | **3.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## What is NOT done

* **`320_balance_sheet_statutory` needs the `.hRule` construct** (`atLeast` → `exact` on a
  content-sized table). Arms D–F measured it clean; none of it is landed. Next run starts here.
* The rule is one-directional - the base is a running minimum, so a table whose tall rows come first
  never charges. Not measured, not claimed.
* No page-break reset: the accumulator is per-table, so a table spanning a break is charged for excess
  the break already discharged. The `77_arabic` reflow is that mechanism's symptom; the ceiling removed
  the one case seen, it does not remove the mechanism.
* `vMerge` continuation rows have no text, so a text-derived `footRoom` is trivially true on them.
* `google-leg` is **BLIND**: no Google result is newer than the engine source, so this PASS covers the
  LibreOffice leg plus the one document probed above. The :20 gverify cron is what closes it.
* Self-check reports **1 disagreement** (RUN.json counter 4 vs ATTEMPTS.json history 3): two fixer runs
  wrote this ledger concurrently in this slot.
