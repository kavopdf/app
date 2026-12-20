# RETRACTED 21 DEC, SAME RUN - DO NOT USE THE NUMBERS BELOW

**The claim in this file is false and was disproved by the run that wrote it.** `RANKING.csv`
reproduces **exactly** from the pipeline's own cached `.docx`, scored with `p2w.measure_doc`:
`322_mutual_fund_factsheet` 7.04, `600_reviewed_invoice_with_annotations` 38.53,
`80_gstin_pan_cin_ifsc_table` 5.41 - all three identical to the table.

The error was comparing the table against `measure1.py`, which emits a **different
`word/document.xml`** than the pipeline converts (three distinct hashes for one document on one
engine). The whole difference, including the 7.04, is that tool's document, not a stale table.

The real defect this run found is in `measure1.py`. Read
`FINDINGS/21DEC-MEASURE1-CONVERTS-A-DIFFERENT-DOCUMENT-THAN-THE-PIPELINE-fixer.md`.

The file is kept, not deleted, because the next run must be able to see that this reasoning was
tried and failed, and why. Everything below the line is the retracted text, unchanged.

---

# RANKING.csv does not reproduce on the engine in the tree, for four of eight documents checked

**Date.** 2026-12-21
**Run.** fixer, slot claimed 01:01 IST.
**Engine in the tree.** `52aee07e3fb0f26f` (HEAD `ce8c58956`); nothing in this finding changes it.
**What was measured, and by what.** `tools/p2w-bench/measure1.py`, which calls
`p2w.measure_doc(pdf, dx)` - the *same* function the corpus pass calls - on a `.docx` this tool
converts from the source PDF with the engine as built.

---

## 1. The number that does not describe the thing it is printed against

`benchmarks/RANKING.csv` is the table `pending.py` builds its 185 rows from (share5 against
`RANKING-BASELINE.csv`) and the table `regress.py --check` compares. Measured today, on the tree's
own engine, one document at a time:

| document | RANKING.csv share5 | fresh, this pod | delta | verdict |
|---|---|---|---|---|
| `322_mutual_fund_factsheet` | **7.04** | **0.00** | -7.04 | does not reproduce |
| `323_credit_card_statement` | **4.55** | **0.00** | -4.55 | does not reproduce |
| `600_reviewed_invoice_with_annotations` | **38.53** | **8.22** | -30.31 | does not reproduce |
| `legal-lineno-table-04` | **1.58** | **0.00** | -1.58 | does not reproduce |
| `Prakashan_Print_Fidelity_Handbook` | 68.08 | 68.95 | +0.87 | does not reproduce (small) |
| `80_gstin_pan_cin_ifsc_table` | 5.41 | **5.41** | 0.00 | reproduces exactly |
| `76_devanagari_table` | 12.25 | **12.25** | 0.00 | reproduces exactly |
| `very-long-single-column-table` | 2.36 | **2.36** | 0.00 | reproduces exactly |

Four of eight differ materially, and all four differ in the same direction: **the table says the
document is worse than a fresh measurement finds it.** Three reproduce to the hundredth.

## 2. Why this is not the pod

The obvious competing explanation is that this pod renders differently - a different LibreOffice, a
missing font, a different DPI - and that the comparison is therefore not like-for-like. It is ruled
out by the same table:

* The pod runs **LibreOffice 7.4.7.2**, the exact version in `RANKING.csv`'s own `renderer` column
  (`lo-7.4.7.2-c2cb43f9c758a342`); `cut -d, -f22 RANKING.csv | sort -u` holds one value and it is
  that one.
* A pod-wide difference would move **all eight** documents. Three reproduce **exactly** - 5.41,
  12.25 and 2.36 to the hundredth - so the render path, the scoring path and the fonts are the ones
  the table was written with. The disagreement is **per document**, which is what a stale row looks
  like and not what a different environment looks like.
* The `.docx` is not the variable either: `cache-vs-build.py` on seven of these stems prints
  **"7 of 7 rebuild to the DOCUMENT in the cache; 0 do not"**, so the cached `.docx` a corpus pass
  would score and the `.docx` `measure1.py` builds are the same document.

## 3. The mechanism, as far as this run can prove it

The score store is **empty in this pod**: `python3 benchmarks/p2w.py --status` prints

```
[19:42:05] corpus 244/244  docx 244/244  measured 0/243  remaining 243
```

`p2w.DIST` is `/scratch/work/p2w/dist2`, which does not exist. So no record in this run can confirm
any row of `RANKING.csv`; the table is a **committed artifact of an earlier store** and the only way
to check a row is to re-measure the document, which is what §1 does.

`regress.py --check` does not catch this, and cannot: it compares the table with the previous
table, with `RANKING-BASELINE.csv`, and with `DEBT-SNAPSHOT.json`, and it checks the engine
**stamp** against the tree's fingerprint. All three are properties of the *file*, not of whether
any row in it is still what the engine emits. That is the same shape as the defect OWNERSHIP §4b
records for the Google and LibreOffice verdict stores - a number true of an engine that is no longer
in the tree - one layer down, at the ranking table.

## 3b. The rows went stale exactly when the engine changed their bytes - this is measured, not inferred

`benchmarks/DOCX-HASHES.json` (`word/document.xml`, sha256) read back through `git log` on that one
file. The correspondence is complete:

| document | last byte change | manifest hash before -> after | RANKING.csv reproduces? |
|---|---|---|---|
| `322_mutual_fund_factsheet` | **18 Dec** (`25fe506b0`) | `48c802cb3e62` -> `9cff75fae04c` | **no** (7.04 vs 0.00) |
| `legal-lineno-table-04` | **18 Dec** (`25fe506b0`) | `063f70763091` -> `004bb37bf03f` | **no** (1.58 vs 0.00) |
| `600_reviewed_invoice_with_annotations` | **20 Dec** (`581b0cb30`) | `0ec7de2401fe` -> `9b2893d1b5d7` | **no** (38.53 vs 8.22) |
| `80_gstin_pan_cin_ifsc_table` | **not since 16 Dec** | `14f2a3b99c28` throughout | **yes** (5.41 = 5.41) |

Every document whose `.docx` moved on 18-20 Dec has a `RANKING.csv` row that does not reproduce.
The document whose bytes have not moved since 16 Dec reproduces to the hundredth. So the rows were
right once, the engine changed their output, and nothing re-measured them: **this is staleness with
a date on it**, not a wrong row and not a pod difference.

The manifest also proves the mechanism is not exotic - it is the ordinary consequence of an engine
commit, and `corpus-changed.py` was recording those byte changes the whole time. What was missing is
the step `grestamp.py --stamp` performs for the Google and LibreOffice verdict stores: carry a
verdict forward, or re-measure. `RANKING.csv` has no equivalent, so its rows go stale silently on
every engine commit that moves a document.

**What this run cannot separate, stated plainly:** which commit on 18 and 20 Dec moved the bytes, and
therefore which change made each row stale. The manifest brackets it to one day per document; naming
the commit is a `git log --since` over `app/src/main/java` against those dates and is the first thing
the next run should do.

## 4. Why it matters, in the pipeline's own currency

* **`pending.py` hands out rows that are already clean.** `600_reviewed_invoice_with_annotations` is
  carried as share5 38.53 when the engine reads 8.22; `322` and `323` and `legal-lineno-table-04`
  are carried at 7.04 / 4.55 / 1.58 when the engine reads **0.00**. Every one of those is work a run
  can be sent to do that has already been done. With 185 rows on the list and 4 of 8 sampled rows
  stale, the list's own size is not a fact about the corpus.
* **A run cannot tell an improvement from a stale row.** This run's own attempt 4 measured
  `322` 7.04 -> 0.00 and `600` 38.53 -> 8.31 and could have reported two documents fixed. The
  control - rebuild HEAD, measure the same documents - gives 0.00 and 8.22. **The "win" was the
  stale table, not the change.** Without that control this finding would not exist and the report
  would have been false.
* **`regress.py --check` passing is not evidence that the table is current.** It printed PASS on
  this tree while §1 was true.

## 5. What the next run should do, in order

1. Run the `DOCX-HASHES.json` check in §3 to date the four rows.
2. Re-measure the corpus (`score-slice.py --budget 270` until `p2w.py --status` prints remaining 0,
   then `rank.py`) so `RANKING.csv` describes the engine in the tree. This is a measurement, not a
   policy change, and it is the prerequisite for trusting any row of `pending.py`.
3. Only then re-derive the pending list. Rows that land on 0.00 close themselves; rows that do not
   are real work.

Do not "fix" this by editing `RANKING.csv` by hand and do not re-sort `pending.py`. The table must
come from a measurement.

## 6. One line

`RANKING.csv` says `600_reviewed_invoice_with_annotations` is at 38.53; the engine in the tree reads
8.22, and on three more of the eight documents checked it reads 0.00 where the table says 1.58, 4.55
and 7.04 - the table is not a description of the engine in the tree, and `pending.py` and
`regress.py --check` both read it as one.
