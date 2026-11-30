# 18_displacement — the guarded row-pitch patch, priced at the gate, reverted

**30 Nov 2026 · fixer run · engine HEAD `f4ce54f257d15f1c`**

Nothing under `app/` is modified at the end of this run. The corpus is rebuilt on HEAD, the gate passes,
no document moved. What follows is the cost of landing the patch that was already measured in Google, and
one construct that would cut that cost by a factor of 25.

---

## 1. What was done, in order, with the number each step produced

| step | command | result |
|:--|:--|:--|
| 1 | `git apply tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` | applies clean to HEAD, 82 lines in `DocxWriter.java` |
| 2 | `bash tools/p2w-bench/build-engine.sh` | **built in 38 s**, engine `072b500a4f61de28` — the same id the 30 Nov brief records |
| 3 | `corpus-slice.py --budget 250 -j 8` ×2 | **214 converted, 0 failed**; the last 26 took **67 s** |
| 4 | `corpus-changed.py --list \| wc -l` | **129 documents changed** |
| 5 | `regress.py --check` | **REFUSED** — see §2 |
| 6 | revert + rebuild + `regress.py --check` | **PASS** — "nothing got worse in both formats, and the table matches this engine" |

**Step 4 is an independent confirmation, not a repeat.** The 30 Nov brief records 129 documents changed by
this patch, derived in a different session from a different build. This run derived it from a fresh build
and a fresh conversion and got the same 129. The patch's byte footprint is therefore known and stable:
**129 of 214**, and the guard fires on 5 of those 78 documents the correction engages.

## 2. The gate's exact refusal

```
  ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28
             An unmeasured change is not a pass. Re-measure, then --stamp.
  ENGINE CHANGED (txt): table measured on 94a1bbbf417eb7d0, the tree is f040162ec897c9ce
  REFUSED. This commit would land a regression or an unmeasured engine.
```

The txt fingerprint moves too, because `DocxWriter.java` is inside it by design
(`regress.py:102-103`: `DocxWriter.orderStamps()` reorders `page.blocks` and `TxtWriter` walks them).

## 3. The arithmetic that decides whether this patch can ever land

`regress.py --check` compares **one** engine stamp for the whole docx table against the tree. It does not
accept a partial restamp: a table where 129 rows are on `072b…` and 85 on `f4ce…` still reads
"measured on f4ce…, the tree is 072b…". So the price of landing is **214 Google renders, not 129** —
every row has to carry the new engine, including the 85 whose bytes did not move.

Cost of the parts this run measured:

| leg | measured cost |
|:--|:--|
| patch + build | **38 s** |
| corpus conversion, 214 documents | **~9.5 min** in 3 slices, 0 failed |
| revert + rebuild | **35 s** |

The leg this run did **not** measure is the Drive half: upload → convert to Google Doc → export PDF →
`verify_google.py`, ×214. Until that number exists, "can this land in a 90-minute slot" is unanswered.

**Two tools exist for that half and neither was exercised today.** `gh-to-drive.py` uploads every `.docx`
whose verdict is not on the current engine, in one process, `--jobs 6`, from a GitHub release asset through
`GOOGLEDRIVE_UPLOAD_FROM_URL`; `refresh-google.py` is documented as "the whole Google loop in one command"
(find → copy as Google Doc → export → score). The blocker recorded on 28 Nov — *"the restamp is one
unbatchable platform `upload` call per document"* — predates `gh-to-drive.py` or does not account for it.
**That is a lead, not a fact**: it is a claim about two tools this run did not run, and the next run should
either exercise them on a 10-document slice and record the rate, or record why they do not work.

## 4. The construct that makes landing cheap — design only, not measured

The 129 is not caused by the correction. It is caused by the correction being **unconditional on every
ruled row**: `w:trHeight` is rewritten for each row whether or not the row is the one the check complains
about. The guard that already exists (`ctx.tableFollows`) narrows *where the correction is right*; nothing
narrows *where it is applied*.

A predicate that engages only where the measured defect is present would take the footprint from 129 to
the documents that fail `18_displacement`: the row's source pitch is not a multiple of Google's 0.75 pt
grid **and** the row is the first after a page break, both readable from `PdfToWord.Table` at write time.
Then the restamp is the failing documents, which is 26 solo plus a handful — one slice, not 214.

This is a design and it is unmeasured. It is written here so the next run starts from it rather than
re-deriving §3.

## 5. What this run did not do, and why

It did not land the patch. At step 5 the gate said the price is 214 Google renders and the slot had
25 minutes left; a restamp started then would have been killed mid-flight with the engine dirty, which is
worse than a clean revert. The tree is clean, the corpus is on HEAD, and `regress.py --check` PASSES.
