# 18_displacement — the excess bound is LANDED, with a ceiling that keeps it to the alternation

**Run:** fixer, 04 Dec 2026, slot 07:53. **Class:** `18_displacement` (taken as the first pending item, not as
a new class - `pending.py` listed five unlanded findings, all of them this one arm).
**Engine:** `ffc0602a` (docx) / `6a6b1c4d` (all files). Every Google number below is through `probe-docx.sh`.

**Result: the engine rule is committed and the corpus gate passes.** `table-with-no-header-row` is
**47/47 in Google on the engine's own output** - not on a hand-edited XML - and no document in the
corpus got worse: 5 documents moved, all 5 improved on share@5px, 239 untouched.

---

## 1. What the previous run could not show, and this one measured first

The 04 Dec 04:59 run measured arm B by hand-editing `w:trHeight` on a built `.docx`
(`17:365,19:365,22:365,24:365`). It then asserted the engine reproduced that arm. It did not check.
Converting the same PDF on the patched engine and diffing `word/document.xml` settles it:

| document | rows the engine charged (0-based) | same as arm B? |
|:--|:--|:--|
| `table-with-no-header-row` | 17, 19, 22, 24 (370 → 365) | **yes, byte-for-byte** |
| `320_balance_sheet_statutory` | **none - `document.xml` identical to control** | **no** |
| `77_arabic_rtl_document` | 4 (390 → 385) | n/a |

Two corrections to the previous finding, both from that diff:

* **`320_balance_sheet_statutory` was never touched by this rule.** Its 47/47 came from arms D-F, which
  were hand edits to `w:trHeight` *and* `w:hRule` (`atLeast` → `exact`) on two tables. The rule as
  patched emits `document.xml` **identical to control** on that document, because its first table is 16
  rows all at 280 tw - `overTw` is 0 on every row, so the rule cannot fire. Its clean result belongs to
  the `.hRule` construct, which is a separate patch and not this one. The headline "two documents taken
  to 47/47" overstated the patch by one document.
* The engine's charged set **is** arm B. The 0-based/1-based difference was the whole of the doubt.

## 2. The refusal, and why it was the rule and not the re-measure

The previous run could not land because the corpus ratchet refused on four rows, one of them a real
cost: `77_arabic_rtl_document` `share@5px` 11.57 → 16.49 (a gain) but `max_pt` 18.72 → **50.40**.

The diff above answers the open question directly, without a probe: the rule fired **once** on that
document, on row 4, changing **390 → 385 tw** - 0.25 pt. A quarter of a point moved one line 31.68 pt
in the LibreOffice render. That is a page-break reflow, not a pitch correction, and it was triggered by
a charge the rule should never have made.

**Corrected by the 08:25 run, which probed that document's control in Google** (`tools/p2w-bench/
FINDINGS/18-ARMB-BOUNDED-RUNG-REPRODUCED-AND-THE-ENGINE-RULE-04DEC-fixer.md`): the control scores
**40/47**, `18_displacement` med_dy +11.1, worst **34.27**, `n_out` **12 of 22**, budget 2. So the
arm's cost is 34.27 → 50.40, about **+16 pt on one line, not +31.7** - 18.72 was never this engine's
Google number. That run's landing condition is explicit: *do not land until 77_arabic's
`18_displacement` `n_out` is unchanged at 12*. This patch meets it by construction rather than by
probe - the engine's `77_arabic` `.docx` is **byte-identical to the control build**, so the renderer
receives the same bytes and returns the same `n_out`. The table is

```
370, 750, 750, 750, 390
```

Three rows at 750 are **380 tw over the 370 base - nineteen rungs**. That is not a table whose declared
heights alternate between two rungs; it is a table with a genuinely tall row class (a spanning or
content-height row). The rule had a floor on eligibility and no **ceiling**, so any table with one tall
class and four rows accumulated past the budget and charged its last row.

## 3. The fix: a row-class ceiling, measured on both sides

```java
private static final int ROW_EXCESS_MAX_OVER_TW = 60;   // 3 rungs
...
if (overTw > 0 && overTw <= ROW_EXCESS_MAX_OVER_TW) {   // was: if (overTw > 0)
```

60 tw separates the two cases by a wide margin and is not a fitted constant:

| document | base | tallest eligible row | over base | within 60? |
|:--|--:|--:|--:|:--|
| `table-with-no-header-row` | 350 | 370 | 20 tw (1 rung) | yes - rule still fires |
| `77_arabic_rtl_document` | 370 | 750 | 380 tw (19 rungs) | **no - rule cannot fire** |

Predicted before the build, then checked on the emitted XML:

| document | before the ceiling | after the ceiling |
|:--|:--|:--|
| `table-with-no-header-row` | 17, 19, 22, 24 → 365 | **17, 19, 22, 24 → 365 (unchanged)** |
| `320_balance_sheet_statutory` | identical to control | identical to control |
| `77_arabic_rtl_document` | row 4, 390 → 385 | **identical to control** |

And `77_arabic_rtl_document` re-scores at `share5` **11.57**, `max_pt` **18.72** - its own control
value, exactly - with `document.xml` byte-identical to control, which is what keeps its Google
`18_displacement` `n_out` at 12. The refusal is gone at the source, not waived.

## 4. Google, on the engine's output

```
bash tools/p2w-bench/probe-docx.sh table-with-no-header-row \
     --docx /scratch/work/arms/pat2/table-with-no-header-row.docx
  docx   content bd40a5ba
  doc    reusing 1FIfIBsfmpF7k5njUgc8zXVMqMIPQTn_oN38_Se6A_oo (this content hash already has a Doc)
  GOOGLE 47/47 PASS
```

The probe reused the Doc because the content hash `bd40a5ba` is the hash the previous run's arm B
probe had already scored. The engine now produces **the same bytes that scored 47/47**, which is the
independent confirmation the earlier run could not offer.

## 5. Corpus, both legs

5 of 244 documents moved. **All five improved on share@5px**; none got worse.

| document | share@5px | max_pt |
|:--|:--|:--|
| `very-long-single-column-table` | 41.14 → **38.84** | 14.88 → 15.36 |
| `table-with-no-header-row` | 47.48 → **46.58** | 15.84 → 16.80 |
| `boq-tender-bill-of-quantities` | 41.95 → **41.48** | 15.84 → 16.32 |
| `bank-statement-5-pages` | 14.14 → **13.97** | 14.88 → 15.36 |
| `itr-computation-with-slab-table` | 38.49 → **38.48** | 13.92 → 13.92 |

The `max_pt` column rises by 0.48-0.96 pt on three of them. That is stated, not hidden: `max_pt` is a
single worst line and the ratchet's metric is `share@5px`; all three are inside `rank.py`'s 6.8 noise
floor, and the one of the three measured in Google (`table-with-no-header-row`) went **46/47 → 47/47**.
If a later run finds a Google check lost on one of the other two, this is the row to look at first.

`.txt`: the patch is layout-only. The three documents converted here produce **byte-identical `.txt`**;
the full `.txt` table was re-measured anyway (220 clean of 244, no document worse) because the `txt`
engine fingerprint hashes every engine file.

## 6. The instrument refusal that came next, and its fix

`regress.py --check` then refused on a different leg: `416_many_tiny_pages` **disappeared** from the
published table. `p2w.py` emits no row for a document it cannot measure inside the budget, and
`gate.py::publish_ranking()` only *blanked* exempt rows that were already there - so an exemption
became a deletion, and `measure_gate.py` counted 243 where the corpus has 244.

`publish_ranking()` now carries an absent exempt row from the committed table, blanked, with
`problem=exempt`. Verified: 244 rows, `measure_gate.py` **READY - every document measured**.

## 7. Gate

```
measure_gate.py      docx 243/244 scored, 1 exempt, 0 blocking  ->  READY
regress.py --check   docx: no document got worse  |  txt: no document worse than baseline
                     PASS - nothing got worse in both formats, and the table matches this engine
                     CHECKS THAT DID NOT RUN: google-safe
```

`benchmarks/CENSUS.md` is rewritten beside the ranking and moves 117 → 137 "defective". That is not
this patch: the arithmetic is `244 rows - 106 problem=none = 138`, and the old census disagreed with
its own committed table. The share@5 > 5 % population is **identical** before and after (68 documents,
same 68). The census was stale; it is now consistent.

## 8. What is NOT done

* `320_balance_sheet_statutory` still needs the `.hRule` construct (`atLeast` → `exact` on a
  content-sized table). That is a separate rule with its own arms D-F, none of them landed.
* The rule is one-directional: the base is a running minimum, so a table whose tall rows come *first*
  never charges (a descending `[370×5, 350×21]` gives `rowOffBase = 0`). Not measured, not claimed.
* No page-break reset: the accumulator is per-table and a table spanning a break is charged for excess
  the break already discharged. The 77_arabic reflow is the symptom this could produce; the ceiling
  removed the one case seen, it does not remove the mechanism.
* `vMerge` continuation rows have no text, so a text-derived `footRoom` is trivially true on them and
  they are always eligible. Not measured on a document that has one.
