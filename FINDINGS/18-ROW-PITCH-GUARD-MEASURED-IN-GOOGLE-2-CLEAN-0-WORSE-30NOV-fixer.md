# THE ROW-PITCH GUARD IS MEASURED IN GOOGLE: 2 CLEAN, 1 UNCHANGED, 0 WORSE — AND IT COSTS 129 RESTAMPS, NOT 3

**30 Nov 2026, fixer slot 08:24.** Engine change built, converted and measured in Google Docs on three
documents, then **not landed**, because the gate needs a verdict for every document whose bytes moved and
this patch moves 129 of them. The patch is preserved, applied and one command away:
`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`.

---

## 1. What was measured, in Google Docs, before and after

Three documents staged from `/scratch/work/p2w/out` (engine `072b500a4f61de28` = HEAD +
`ROW-BORDER-PAIR-30NOV.patch` + the last-table guard), uploaded, converted in Drive, exported as PDF and
scored by `verify_google.py`. Nothing else was in the tree.

| document | committed (HEAD `f4ce54f257d15f1c`) | guarded build | what moved |
|:--|:--|:--|:--|
| `303_discharge_summary` | 46/47 — fails `18_displacement` | **47/47 CLEAN** | the class's own proof document, first time it passes every check |
| `342_packing_list` | 46/47 — fails `18_displacement` | **47/47 CLEAN** | held-out; same single check cleared |
| `314_tender_rfp_boq` | 44/47 — fails `42_justification_edges`, `60_text_column_right_edge`, `63_table_rows` | **44/47, the same three** | the document the unguarded patch broke to 41/47 is untouched |

The unguarded patch (variant A, in `PATCHES/ROW-BORDER-PAIR-30NOV.patch`) took 303 to 47/47 and 314 to
**41/47**, gaining `18_displacement` and `25_invisible_text`. The guard is the difference: 314 now measures
exactly what it measured before, check for check, not merely the same total.

**Expectation written down before the run:** 303 47/47, 342 47/47, 314 44/47 with the same three failures.
All three held.

## 2. Why the guard is the right predicate, in one paragraph

The correction moves the page's **flow**, not its **drawing**. Row rules and fills are page-anchored shapes
at fixed offsets; the text is laid out by table flow. Changing `w:trHeight` slides every run after the
table by the table's total height change while the boxes those runs are judged against stay where the page
drew them. On 303 and 342 the corrected table is the page's last one, so what slides is a handful of body
lines and the slide is corrective. On 314 the corrected table is the first of three and 54 of the page's 66
cells sit below it in two tables whose `w:tblBorders` are `nil` — their rules exist **only** as shapes — so
59 % of the page slides against boxes that do not move. Guard: **correct a row only when no table follows it
on its page** (`Ctx.tableFollows`). Corpus census: it fires on 5 of the 78 documents the correction
engages, and 4 of those 5 fail `18_displacement` today anyway, so it costs nothing the patch was buying.
Full evidence: `FINDINGS/` of the explore agent, reproduced in this run's reasoning.

## 3. Why it did not land: 129 documents, and 3 that cannot be uploaded

`corpus-changed.py --record` refuses (correctly) with **129 documents listed as changed and no verdict on
the new engine**. Three of them — `041122-Account_Opening_Form` (154 KB),
`Account_Opening_Form_Fillable_filled` (154 KB), `Prakashan_Print_Fidelity_Handbook` (4.3 MB) — are over
the platform upload tool's ~120 KB ceiling and cannot be measured by this path at all. 126 were staged and
ready; a 126-document Google restamp is one upload call per document, and this slot ran out before it could
be spent. **The next run should start there**: 126 of 129 are already staged in `/scratch/output/gv/`, and
`gverify.py --collect` is resumable.

## 4. What else this run found: a verdict can be credited to the engine that did not produce it

Building the patch exposed a live hole in the instrument, and it is fixed here.

`gverify.py --collect` stamps each verdict with `/scratch/work/p2w/.stamp`, and `corpus-convert.py` writes
that file only when a conversion run finishes its **last** slice. A run killed between slices leaves `out/`
holding `.docx` from two engines and `.stamp` describing the **older** one. That happened in this slot:
`pod-prep.sh` converted 164 of 214 documents on engine `072b500a4f61de28`, was killed at its time limit,
and `.stamp` still read `f4ce54f257d15f1c`. Three documents were then collected and written as

    "engine": "f4ce54f257d15f1c"     <- what .stamp said

on `.docx` that engine `f4ce54f257d15f1c` never produced. `regress.py` compares the **table's** stamp with
the tree, so a verdict stamped with a stale build **passes the gate** while describing an engine that no
longer exists. It is the one attribution error the gate is not built to catch, because it trusts this field.

Measured before and after on identical inputs (tree `072b500a`, `.stamp` forced to `f4ce54f2`):

| | result |
|:--|:--|
| HEAD `gverify.py` | collects `303_discharge_summary` and writes `"engine": "f4ce54f257d15f1c"` on a `.docx` built by `072b500a4f61de28` |
| patched `gverify.py` | `REFUSED: out/ was built by engine f4ce54f257d15f1c, the tree is 072b500a4f61de28`, exit **5** |

`_stamp_vs_tree()` compares the build stamp with `regress.engine_fingerprint("docx")` — the same quantity
by construction — and `collect()` refuses when they disagree, before doing any work. `regress.py --check`
PASSes with the change in: no document worse in either format, table matches the engine.

## 5. State left behind

* `app/` is at HEAD. The guarded patch is `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`; apply, run
  `pod-prep.sh`, and the corpus is on `072b500a4f61de28` again.
* `/scratch/work/p2w/out` holds `.docx` from `072b500a4f61de28` and `.stamp` says so, while the tree is
  `f4ce54f2`. That mismatch is exactly what the new refusal reports; `pod-prep.sh` reconverts on the next
  run and it resolves itself.
* No verdict written this run was kept. The three collected during the probe were restored to their
  committed state, because they were stamped with the stale build.
