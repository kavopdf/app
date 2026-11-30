# The .docx was not a function of its input, and every "did it change?" question was answered by the clock

**30 Nov 2026 · fixer run (slot 11:16 IST) · engine b6b1f881 + the patch in
`FINDINGS/docx-zip-clock-reproducibility-30NOV.patch`**

## The measurement

One PDF, `01_stamp_rotated_15deg_upright.pdf`, converted twice, two seconds apart, on the engine as
it stood at `b6b1f881`:

| artefact | run 1 | run 2 | same? |
|:--|:--|:--|:--|
| `.docx` sha256 | `adff1f74ed032112275fee40488faaeff932961fa8cd6415d9d83fd4bf06de11` | `e61430ccc84ecc7bf2bffafb5a21392fcaf63601faa5d205dfe7f232f2666f5b` | **no** |
| `.txt` sha256 | `0c1ba36a1526f186dc401c53f13968c34df6504abe0432d3cde8659f34e1444f` | `0c1ba36a1526f186dc401c53f13968c34df6504abe0432d3cde8659f34e1444f` | yes |

The `.txt` agrees with itself and the `.docx` does not, so the difference is not in the conversion:
it is in the package. `unzip -l` on both archives shows every entry dated the wall clock of the run
(`2026-11-30 06:38`) - `DocxWriter` puts a bare `new ZipEntry(name)` for each part and for each
`word/media/imageN.png`, and Java's `ZipEntry` defaults its DOS time field to `System.currentTimeMillis()`.

This is the finding the 11:16 run recorded as `lead` on the instrument ("the .docx is not
reproducible - 11/11 zip entries carry the wall clock, payload identical, digest bdde6b09a33263e1").
This run confirms it at the level of the package and names the line.

## Why it is worth a run

It is not a fidelity defect - Google does not read a zip timestamp - and that is exactly why it has
survived: nothing in the pipeline looks at it. But every cheap "what moved?" question in the bench is
a byte question:

* the changed-bytes shortcut in the bench compares `.docx` digests, so it reports **all 214 documents
  changed** on every engine build, whether or not one did. The 11:16 run measured exactly this and
  could not get past it: a 129-document "change" that was one clock.
* a probe re-run (build the same document twice, diff) cannot tell a real edit from a no-op.
* `git diff` on a committed `.docx` is unreadable, and a diff of one document before and after a
  patch is the habit the brief asks for.

A document that is a function of its input turns all three into a single `cmp`.

## The patch, and the proof that it cannot move a document

`FINDINGS/docx-zip-clock-reproducibility-30NOV.patch` (46 lines): one constant
`FIXED_ZIP_TIME = 315532800000L` (1980-01-01T00:00:00Z, the earliest a DOS field holds), one
`entry(name)` helper that sets it, used by `put()` and by the media loop. Nothing else.

Measured after the patch, same PDF, two runs three seconds apart:

| | |
|:--|:--|
| `.docx` sha256, run 1 | `08c511e25adcaa2c969cf8ca1f1c15f526572e8c19c592e4d2ba334320866a7d` |
| `.docx` sha256, run 2 | `08c511e25adcaa2c969cf8ca1f1c15f526572e8c19c592e4d2ba334320866a7d` |
| unzipped payload vs the pre-patch build (`diff -r`) | **no difference in any part** |
| entry dates | `1980-01-01 00:00` on every part |

The third row is the one that matters and it is the independent check, not the tool I edited: the
archives were unpacked and compared file by file with `diff -r`, and every XML part, every image and
every relationship is byte-identical to what the unpatched engine wrote. **The patch changes zip
metadata only.** It cannot reach a construct, a number or a Google render.

Corpus-wide, on the patched engine: **214 of 214 documents converted, 0 failed** (two
`corpus-slice.py` calls, 181 s + 111 s), stamp `735cad80b2b2777f`.

## Why it is not committed

The gate's third leg. `regress.py --stamp` refuses unless `benchmarks/RANKING.csv` was committed
after the engine change, and the only producer of that table is a full corpus score -
`score-slice.py`, ~43 min of measured work. This run had 21 minutes left when the conversion
finished, and scored **79 of 213** before the slot ran out (rate ~34 documents per 4.5-minute slice,
134 remaining, ~4 more slices). So the patch is written, measured and parked, not landed.

**What would land it, in this order, and nothing else is needed:**

    git apply FINDINGS/docx-zip-clock-reproducibility-30NOV.patch
    bash tools/p2w-bench/pod-prep.sh                 # rebuild + reconvert (3 slices, ~9 min)
    python3 tools/p2w-bench/score-slice.py           # repeat until DONE (~43 min)
    python3 tools/p2w-bench/rank.py                  # publishes RANKING.csv + STATE.json
    python3 tools/p2w-bench/regress.py --stamp --only docx && python3 tools/p2w-bench/regress.py --check

**The expected result, written before it is run:** the docx table's numbers do not move, because the
payload is byte-identical. If any document's share@5 changes, the patch is not what this finding
says it is, and the explanation is wrong - not the table.

## What it does not fix

The 166 documents that are not clean. It fixes the instrument's ability to say *which* of them a
change touched, cheaply, which is the difference between four attempts a run and one.

## Related

* `FINDINGS/gapcap-latch-census-01-GAPCAP-LATCH-CENSUS-25NOV.md` - the anchored-box population, for
  the size correction in `FIXER-BRIEF.md`.
* The 11:16 run's `lead`: "measured the byte-level instrument itself ... the changed-bytes shortcut
  reports 129". Same defect, now with the line number and the patch.
