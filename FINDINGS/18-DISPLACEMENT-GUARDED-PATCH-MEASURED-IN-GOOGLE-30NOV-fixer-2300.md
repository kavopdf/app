# 18_displacement — the guarded row-pitch patch, measured in Google on four documents

**30 Nov 2026 · fixer run 22:18 · engine HEAD `f4ce54f257d15f1c` → patched `072b500a4f61de28`**

The patch was applied, built and rendered by Google on four documents this run. It does what the 30 Nov
brief said, and one claim made against it is wrong.

## 1. What was believed, and what was measured

Believed, from `LAST-MESSAGE.md` and the 30 Nov brief: `ROW-BORDER-PAIR-GUARDED-30NOV.patch` takes
`303_discharge_summary` and `342_packing_list` to 47/47 and leaves `314_tender_rfp_boq` unchanged.
Believed against it, from `HANDOFF.json` agent `regr-01` (06:34): the patch takes **314 from 44/47 to
41/47**, gaining `18_displacement` and `25_invisible_text`.

Both were measured this run, end to end, in Google Docs — upload → create Google Doc → export PDF →
`gverify.py --collect` — on the patched engine `072b500a4f61de28` (build 53 s this run).

| document | before, HEAD `f4ce54f` | after, patched `072b500` | change |
|:--|:--|:--|:--|
| `303_discharge_summary` | 46/47 — `18_displacement` | **47/47 CLEAN** | +1, document CLEAN |
| `342_packing_list` | 46/47 — `18_displacement` | **47/47 CLEAN** | +1, document CLEAN |
| `314_tender_rfp_boq` | 44/47 — `42_justification_edges`, `60_text_column_right_edge`, `63_table_rows` | **44/47 — the same three** | none |
| `boq-tender-bill-of-quantities` | 45/47 — `18_displacement`, `60_text_column_right_edge` | **45/47 — the same two** | none |

**The guarded patch is clean on all four.** The `regr-01` claim that 314 falls to 41/47 is refuted for
this patch: 314 is unchanged, check for check. The most likely explanation is that `regr-01` measured the
**unguarded** patch (`ROW-BORDER-PAIR-30NOV.patch`), which the guarded one was written to replace — the
guard `!ctx.tableFollows` exists precisely because 314's corrected table is the first of three. Whoever
re-reads `regr-01` should read it as a measurement of the unguarded patch until it says otherwise.

`boq-tender-bill-of-quantities` is the second shape the brief asks for: a document the correction engages
and the guard blocks (a table follows). It moved by nothing, which is the guard working, not the fix
failing.

## 2. The landing price, corrected

`LAST-MESSAGE.md` (21:15 run) priced landing at "214 Google renders, not 129" because "the gate holds one
engine stamp for the whole docx table". **That is true of `benchmarks/RANKING.csv` and false of the Google
verdicts.** Read the code, not the summary:

* `regress.py:213 google_failed_committed()` reads `{document: len(failed)}` from `git ls-tree HEAD
  benchmarks/gverify`, and `regress.py:255 google_failed_now()` reads the same count from the working tree.
  The comparison is **counts per document, HEAD against working tree**. Neither function reads the `engine`
  field, and no code in `regress.py` requires a gverify row to be on the current engine.
* A document you do not re-measure keeps its HEAD count, so it is neutral: it can neither pass nor fail the
  Google leg. Only a document whose working-tree verdict has **more** failures than its committed one is
  refused.

So the price of landing the patch is **the local rescore, not a corpus restamp**:

| leg | cost, measured |
|:--|:--|
| patch + build | 53 s (this run) |
| convert 214 on the patched engine | ~9.5 min in slices (`corpus-slice.py`) |
| `score-slice.py` until DONE — 213 documents | **~43 min** — the only wall |
| `rank.py`, `regress.py --stamp --only docx`, `regress.py --check` | minutes |
| Google evidence | **4 documents, ~2 min**, which is what this file is |

The Google leg is cheap enough to be done properly: 4 documents cost about two minutes of wall clock
including `--collect` (which runs the 47 checks on the render). A 214-document restamp at that rate would
be 70–100 minutes, which is why it should never be attempted — and, per the code above, never needs to be.

## 3. What this run did not do

It did not land the patch. 43 minutes of rescore plus a build, a conversion and a report did not fit in
the slot that was left after the measurement, and a rescore killed mid-flight leaves the tree unmeasured
for the next run. The patch is reverted; `regress.py --check` passes on HEAD.

**The next run that wants these two documents: apply `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, build,
convert, and start `score-slice.py` in the first ten minutes.** Everything else in the sequence is minutes.
The Google side needs no corpus pass — re-measure `303`, `342`, `314` and one guarded document, and the
numbers above are what you should get; if you do not get them, the engine has moved and the patch needs
re-reading.

## 4. What would prove this wrong

* A fifth document, of a shape neither 314 nor `boq-tender` has, that the patch takes **down** in Google.
  The guard is one predicate (`a table follows on this page`); a document where a table follows but the
  following content is not page-anchored rules would test the guard's edge, and nothing has yet.
* A run that lands the patch and finds `regress.py --check` refusing on the Google leg for a document this
  run did not measure. That would mean the Google leg is stricter than the code above reads, and this file
  is wrong.
