# The .docx is not reproducible: every entry carries the wall clock

**30 Nov 2026, fixer slot 10:05 IST. Measured, not inferred.**

## What was measured

The same PDF, converted twice by the same engine, on the same machine, four seconds
apart:

    java -cp out:libs/... ConvertAll /scratch/work/sh1 /scratch/work/det1
    java -cp out:libs/... ConvertAll /scratch/work/sh2 /scratch/work/det2
    cmp det1/303_discharge_summary.docx det2/303_discharge_summary.docx
    -> differ: byte 11, line 1

Both files are 15251 bytes. Unzipped and compared entry by entry:

| | |
|---|---|
| entries | 11, identical name set |
| entries whose **payload** differs | **0** |
| entries whose **zip timestamp** differs | **11 of 11** |
| payload digest, both files | `bdde6b09a33263e1` |

So the documents are identical and the archives are not. `DocxWriter` writes every
entry with `new ZipEntry(name)` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:773`,
and the image loop at `:764`), which stamps each entry with the current time. Byte 11
of the local file header is the DOS modification time.

## Why it matters

Every byte-level instrument in `tools/p2w-bench` reads this noise as change.

The changed-bytes shortcut that decides what an engine change must re-measure cannot
tell a document the change moved from one it did not, so it reports the whole corpus
as moved. That is why **one** construct is recorded at **three** different sizes:

| reach of the guarded row-pitch correction | where it comes from |
|---|---|
| 34 documents | `w:trHeight` diff (the real effect) |
| 78 documents | the patch's own comment: "5 of the 78 documents the correction engages" |
| 129 documents | byte diff of the generated `.docx` |

The 34 is the measurement. The other two are the timestamp.

And it is why every engine change forces a full 213-document restamp: nothing can be
shown to be unchanged, because nothing is byte-identical twice.

## The fix, and why it is not landed

`PATCHES/DETERMINISTIC-ZIP-TIME-30NOV.patch` stamps every entry with one constant
(`315532800000L`, 1980-01-01T00:00:00Z, the earliest instant the DOS field holds).

Measured after the change, same two conversions:

    cmp det3/303_discharge_summary.docx det4/303_discharge_summary.docx
    -> BYTES_IDENTICAL

and the payload digest is still `bdde6b09a33263e1`, so no document's content moved.

It is not landed because the gate cannot be satisfied, and the reason is measured
below, not assumed.

## The wall: the LibreOffice leg cannot reach 213/213

`regress.py --stamp --only docx` refuses:

    docx: benchmarks/RANKING.csv is older than the last engine change

`benchmarks/RANKING.csv` has one producer, `rank.py`, which refuses until
`benchmarks/p2w.py` has measured the corpus in LibreOffice. On this slot, on this
engine, `p2w.py` was run to exhaustion in seven calls:

| call | measured |
|---|---|
| 1 | 48 |
| 2 | 86 |
| 3 | 110 |
| 4 | 156 |
| 5 | 192 |
| 6 | 204 |
| 7 (170 s) | **204** - no progress at all |

It resumes correctly between calls (`dist2` keeps its results), so this is not the
"restarts from scratch" bug in `BLOCKERS.md`. It stops at 204 of 213 and the last
call spent its whole budget without measuring one more document.

The 9 that never arrive:

    041122-Account_Opening_Form
    Account_Opening_Form_Fillable_filled
    Prakashan_Print_Fidelity_Handbook
    324_loan_amortisation_schedule
    412_page_labels_roman
    416_many_tiny_pages
    bank-statement-5-pages
    gst-invoice-multipage-item-table
    table-across-page-break-repeated-header
    very-long-single-column-table

Three of them are the documents `GVERIFY-BRIEF.md` calls over the "120 KB ceiling"
(there is no such ceiling in code - see `FINDING-UPLOAD-CEILING.md`, measured the same
slot: `gverify.py`'s planner has no size test at all, and the brief contradicts itself,
5 MB at `:44` and `:80` against "~120 KB" at `:104`). The other seven are long
multi-page tables and multi-page statements: the shapes soffice is slowest on.

So the third leg has a producer, and the producer has a wall: ten documents that the
LibreOffice harness will not render inside one call. Until that is either fixed or
ruled an exemption, **no engine change can be stamped, and therefore none can land** -
including one that provably changes no document's bytes.

## What would overturn this

* A `p2w.py` run that measures all 213 in one slot (a faster render path, or a
  per-document timeout that records a failure instead of retrying it forever).
* A ruling that the docx stamp may be earned from the converted corpus plus the two
  content legs, which the 29 Nov measurement in `pending.py` item 3 already found
  passes.
* Or: land the deterministic-zip patch first by whatever route the stamp allows, after
  which only genuinely-changed documents need re-measuring at all, and the wall stops
  mattering for every change that follows.

## Files

* `PATCHES/DETERMINISTIC-ZIP-TIME-30NOV.patch` - the change, applied, built, measured,
  reverted. Not applied in this commit.
* `/scratch/work/p2w/dist2` - the 204 documents measured on engine `e6826d5cc34380a8`.
  Left in place: the next run resumes from it rather than starting again.
* `/scratch/work/p2w/out` - the corpus converted on `e6826d5cc34380a8`, 214 documents,
  0 failed, stamp written.
