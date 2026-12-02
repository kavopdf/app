# Arm C's txt leg is closed by proof and by bytes: the .txt is built from the PDF, not the .docx

**02 Dec 2026 · fixer slot 11:56– IST · HEAD `cbf3083d` · engine `d4b5adcfa329eeff` (arm C applied)**

## What this settles

`FINDINGS/02DEC-ARM-C-PAYS-DEBT-84-TO-31-NOT-LANDED-fixer.md` left arm C unlanded on one leg: editing
`DocxWriter.java` moves the engine fingerprint that the txt table is stamped against, so `regress.py` calls
the txt table unmeasured. `scope.py` already says the change is docx-only. This run proves that
classification correct **twice**, once by reading the code and once by comparing bytes.

## 1. Static proof (sub-agent, source only, no build)

- The edited line is inside `DocxWriter.table(StringBuilder, PdfToWord.Table, Ctx)` (**6011–7325**), not
  inside `cellParasTw` (defined **7327**, called once at **6636**) — the 07:20 finding and the brief both
  name the wrong enclosing method. `scope.py:method_at()` scans back 400 lines for a signature regex and
  matched the *call site* at 6636, 375 lines above the edit. It gets the right answer here for the wrong
  reason; a hunk 401 lines below its caller would be classified `both` and refused.
- The hunk writes **one local `int`**: `cellBeforeTw` declared at **6872**, assigned at **7013**, read at
  **7030, 7070, 7163, 7168**. All four consumers end in OOXML text or in `ctx` (DocxWriter's own private
  flow class). Six member assignments inside `table()` all target `ctx`. No model field is touched.
- The `.txt` is written by `PdfToWord.writeTxt` → `TxtWriter.write(Result, File)`
  (`PdfToWord.java:10044–10045`, `TxtWriter.java:59`) walking `page.blocks`. `TxtWriter` never names
  `DocxWriter`, and it is the only `.txt` writer in the bench. **A DocxWriter edit can only reach a `.txt`
  through model mutation, and this hunk mutates nothing.**

## 2. Byte proof (this run, two engines, one document)

The proof document is `74_balance_sheet_indented_subitems` — the 04:24 finding's own witness, 30 cells,
all of them single-line.

    HEAD engine   (DocxWriter.java unpatched, rebuilt 39 s)
    arm C engine  (patch applied,            rebuilt 41 s)
    both: ConvertOne 74_balance_sheet_indented_subitems.pdf -> /scratch/work/ab/{head,armC}

| | HEAD | arm C |
|:--|:--|:--|
| `74_...txt` md5 | `45f75776ea7de1b282ceb7a2f338146c` | **`45f75776ea7de1b282ceb7a2f338146c`** |
| `.txt` bytes | — | **identical** (`cmp` silent) |
| 30 cell `w:before` | 170 (all 30) | **136 (all 30)** |
| 30 cell `w:line` | 170 | 170 (unchanged) |
| cells differing | — | 30 of 30, every one in `w:before` only |

So the change reaches the output, moves exactly the construct it claims to move, and **no `.txt` byte
moves with it**. The gate's txt refusal for this patch is a fingerprint artefact — `engine_fingerprint()`
hashes every `.java`, so the patch's *comments* alone move the txt hash `e0388ef4306576d8 →
78186dcd39d9be72`.

## 3. What is still true and still blocking

`regress.py --check` on the patched tree prints `scope of the change: docx` and
`txt: out of scope - scope.py proved this change cannot move it`. The txt leg is not the blocker. The
blocker is the docx table: a full pass on arm C reached **204 of 213** this run and `rank.py:189` will not
publish below **212**, so there was no table to stamp. See
`FINDINGS/PRERENDER-CACHE-IS-THE-SLICE-COST-02DEC-fixer.md` — the cache cost is now removed, and the
remaining distance is three documents that take >200 s to render.

## What would overturn this

A document where the arm C hunk changes a `.txt` byte, or a `TxtWriter` path that reads a `Table`/`Cell`
field the hunk writes. Neither exists in the tree at `cbf3083d`.
