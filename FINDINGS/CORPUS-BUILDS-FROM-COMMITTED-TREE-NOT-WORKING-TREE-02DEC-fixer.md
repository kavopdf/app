# The corpus is built from the COMMITTED tree, and the fingerprint is taken from the WORKING tree

**02 Dec 2026, fixer slot 00:56– IST. Nothing deleted. Engine reverted to `22a2e86f`.**

---

## The defect, in one sentence

`corpus-convert.py` builds its engine from a **copy of the repository that is refreshed from git HEAD**, while
`regress.py` computes the engine fingerprint from the **working tree**. An uncommitted `app/` change therefore
converts the corpus with the OLD engine and stamps it with the NEW engine's id — and every downstream number
(`benchmarks/RANKING.csv`, `STATE.json`, `regress.py --stamp`) then attests a measurement of code that was
never run.

## The measurement

1. 01 Dec 21:52 slot measured `dejavuserif → Libre Baskerville` in Google: five documents 41/42 → 42/42,
   46/47 → 47/47 (`FINDINGS/DEJAVU-SERIF-RENAMED-LIBRE-BASKERVILLE-5-CLEAN-IN-GOOGLE-01DEC-fixer.md`).
   Its patches are `FINDINGS/PATCHES/dejavuserif-librebaskerville-{engine,instrument}-01DEC.patch`.
   It could not land because the full re-score did not fit its slot.

2. This run applied both patches to the working tree at 19:31 UTC, **uncommitted**, and converted the corpus
   (`corpus-slice.py`, 214/214, 3 slices, stamp `6379559daf7bdc6b` — the id of the patched tree).

3. The converted output does not carry the change:

   | test | result |
   |:--|:--|
   | `word/document.xml` of `302/313/316/321/370` names `Libre Baskerville` | **0 occurrences** |
   | the same files still name `DejaVuSerif` | 18 / 90 / 81 / 102 / 54 occurrences |
   | all 214 converted `.docx` naming `Libre Baskerville` | **0** (the 01 Dec finding measured **37** on its own tree) |
   | the build's own source copy `/scratch/work/p2w/repo/app/.../DocxWriter.java` (mtime 19:42, i.e. written *during* the conversion) | **0 occurrences** — 1,797 bytes smaller than the working tree's file |
   | `grep -ral "Libre Baskerville"` over `p2w/repo/tools/engine-verify/out` (the compiled classes) | **none** |

   So the engine that produced all 214 `.docx` is the pre-patch engine, and the stamp on them says otherwise.

4. `score-slice.py` then scored 213/213 on that output, `rank.py` published 213 rows with
   `STATE.json` = "OK: no regressions against baseline", the `.txt` re-scored 211 clean, and
   `regress.py --check` **PASSED both legs** — on a corpus that does not contain the change. The gate has no
   way to see this: it compares a fingerprint of the tree with a stamp that was written from the same
   fingerprint.

## Why this is the mechanical reason this patch has now failed to land twice

The two habits in the brief are "commit before you measure" and "measure before you build". The pipeline
inverts them for the corpus: the **build** only sees committed code, so the order must be

    commit the engine change  ->  convert  ->  score  ->  rank  ->  stamp  ->  amend/commit the tables

and the brief's order (build → convert → measure → commit) converts the old engine. A run that follows the
brief's wording measures nothing and is told it measured everything.

## What this run did with it

The commit `b66d1cba` carried the change plus a stamp earned on the old engine. **It was reverted
(`49afd2ea`) rather than kept**: an engine change whose docx numbers were measured on the previous engine is
exactly the "unmeasured change is not a pass" the charter refuses, and leaving it in the ledger would have
handed the next run a false green.

## The exact sequence that will land it (next run, ~45 min)

    # 1. apply the two patches and COMMIT THEM FIRST, before any conversion
    git apply FINDINGS/PATCHES/dejavuserif-librebaskerville-engine-01DEC.patch
    git apply FINDINGS/PATCHES/dejavuserif-librebaskerville-instrument-01DEC.patch
    # 2. Libre Baskerville must be installed on the pod BEFORE the build, or LibreOffice renders
    #    every serif document in a sans and regress refuses a change that is correct in Google:
    #      curl fonts.googleapis.com/css2?family=Libre+Baskerville -> the three gstatic TTFs -> ~/.fonts
    #      fc-cache -f ; fc-match "Libre Baskerville"   # must print "Libre Baskerville", not Noto Sans
    # 3. build + convert, and PROVE the build picked the patch up before spending a score on it:
    #      python3 tools/p2w-bench/corpus-slice.py            # repeat to DONE
    #      unzip -p /scratch/work/p2w/out/302_radiology_report.docx word/document.xml \
    #        | grep -c "Libre Baskerville"                    # MUST be > 0; if 0, stop - the build is stale
    # 4. only then: score-slice.py x8 -> rank.py -> txt_rank.py --all -> regress.py --stamp --only docx
    #    -> --stamp --only txt -> --check -> commit the tables

**Step 3's grep is the check that was missing.** It costs one second and it is the difference between a
measurement and a fiction.

## What would overturn this finding

A run that converts an uncommitted `app/` change and finds the change present in the output — that would mean
the copy is refreshed from the working tree and this run's staleness had another cause. The evidence here is
three independent measurements (source copy, compiled classes, 214 outputs), all agreeing.
