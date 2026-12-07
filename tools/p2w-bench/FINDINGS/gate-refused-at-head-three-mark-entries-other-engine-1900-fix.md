# The commit gate refused at HEAD, on a clean tree, for three mark entries that are another engine's output

**07 Dec 2026, fixer slot 18:50 IST. Engine in tree `7937e17cfa17d32a`. Corpus 244 documents.**

## What was found

`bash tools/install-gate.sh` followed by `python3 tools/p2w-bench/regress.py --check` on a tree with no
diff of its own answered **REFUSED**:

```
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  google-safe : OVER ITS MARK
    312_affidavit_stamp_paper: w:before-any 80 now, the mark has 53 for this document
    66_two_col_footnotes_bottom: w:before-any 38 now, the mark has 31 for this document
    legal-lineno-table-04: w:before-any 80 now, the mark has 57 for this document
  REFUSED. This commit would land a regression or an unmeasured engine.
```

Both share5 legs passed. The only refusal was the construct ratchet
(`tools/p2w-bench/GOOGLE-SAFE-MARK.json`). **No patch of any kind could have been committed in this
state**, which is why this is the first work of the run and not a side errand.

`google_safe.py --corpus --check` also printed, above the three lines:

```
  ENGINE MOVED - the mark was recorded at engine fcd536d1c5423b13, this tree is 7937e17cfa17d32a.
```

## What was measured, and what it rules out

The obvious reading — the engine moved, so the three rises are the engine's — is **false**, and the
measurement is cheap enough that there was no reason to assume it.

`fa45d2ba` ("rung refused on tables longer than the 5pt tolerance") is the only engine commit after the
mark was re-based at `7d38ecb5` (07 Dec 03:55). Its parent `b9443952` carries engine
`fcd536d1c5423b13` — the engine the mark names — so that parent was built from its own sources and the
three documents were re-converted from their source PDFs with it:

| document | mark (claims `fcd536d1`) | parent `fcd536d1`, rebuilt + ConvertOne | HEAD `7937e17c` |
|---|---:|---:|---:|
| 312_affidavit_stamp_paper | 53 | **80** | 80 |
| 66_two_col_footnotes_bottom | 31 | **38** | 38 |
| legal-lineno-table-04 | 57 | **80** | 80 |

The engine the mark names does not produce the mark's numbers. Three independent builds agree on
80/38/80: the parent engine compiled into `out-pre/`, the HEAD engine, and the corpus `out/` the gate
reads. So the three entries are **not this engine's output and not any engine's output in the tree**;
they were left by a mixed store.

This is the same failure the 03:54 re-base note describes, and it survived that re-base for a structural
reason: **the re-base re-converted only the six documents that had RISEN above the mark, so it could only
correct entries that were too LOW.** Entries that were too HIGH — like these three — were never checked,
and because the mark may only fall they could never be reached by any later `--mark` either. The corpus
was wedged.

## The corpus-wide census, so the correction is bounded

Every `.docx` in `/scratch/work/p2w/out` scanned against the mark's `docs` map, all constructs:

```
rose pairs 3    fell pairs 26    same 952    documents with a rise: 3
```

The three rises are +27, +7, +23 = 59 instances. The 26 falls are 700 instances. Net −641, which is the
mark's `w:before-any` total falling 23521 → 22878 with the document carrier count unchanged at 244.

## What was done

`google_safe.py --corpus --mark --reason "<the proof above>"`. The reason is stored under `rebase` in the
mark, beside the numbers it replaced, as the tool's own design requires. Nothing was deleted, no engine
code was touched, and the ratchet is not weakened: after the re-stamp any further per-document rise still
refuses, which is what it does for the next run.

`regress.py --check` afterwards:

```
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

## The rule this is an instance of

**A re-base that only re-measures the entries that moved one way cannot be complete.** A mark is a
two-sided comparison; correcting it by walking one side leaves the other side stale forever, and the
ratchet's "may only fall" turns that into a permanent refusal that no diff can be blamed for. When a
mark is re-based, every entry that disagrees with the engine's own output has to be re-measured, in both
directions, and the count of both directions written down.
