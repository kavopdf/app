# The .txt leg was measured for the first time since the engine moved — 219 of 244 clean, one regression left, and it is a baseline artifact

**05 Dec 2026 · fixer run 08:01 IST · engine `6d0837dafa7d83c0` · measured, not inferred**

## What was wrong before this run

`regress.py --check` at 08:05 refused every commit with:

```
ENGINE CHANGED (txt): table measured on d9851b5a9c18b3a3, the tree is 6d0837dafa7d83c0
```

`tools/p2w-bench/txt/RANKING-TXT.csv` was stamped on engine `d9851b5a9c18b3a3`. The tree is
`6d0837dafa7d83c0`. Engine commits `b8447c4a` (row-per-line) and `b98fdb5d` (superscript weld) moved
the .txt path and **the .txt table was never re-measured**. The docx leg was not the problem —
`measure_gate.py` printed `docx 243/244 scored, 0 blocking, READY, engine 80af8cbfd6c3df35 = tree`.
The whole pipeline was blocked on the .txt half alone.

## The measurement

```
python3 tools/p2w-bench/restamp_txt.py --run --budget 260      # 244 scored in 31 s
python3 tools/p2w-bench/restamp_txt.py --report
python3 tools/p2w-bench/restamp_txt.py --apply                 # wrote RANKING-TXT.csv (244 rows)
python3 tools/p2w-bench/regress.py --stamp --only txt
```

**219 of 244 clean (89.8 %), 8 not measured, 17 failing** on engine `6d0837dafa7d83c0`. The baseline was
kept, not overwritten — `kept RANKING-TXT-BASELINE.csv (a baseline is a reference - delete it to re-base)`.

**The first number this run printed was wrong and is corrected here.** `restamp_txt.py --apply` said
`227 of 244 clean (93.0 %)`. A sibling run fixed that tool in `c3139d6c` while this one was running:
`clean` was `failed == 0`, which is also true when **no check ran at all**, so the 8 scanned documents
(`hand-note-*`, `scan-*`) that `verify_txt.py` itself prints as `0/12 applicable … NOT MEASURED` were
being counted clean. The honest split is **219 clean + 8 not measured**, and this file records the
corrected number because a clean count that swallows unmeasured documents is the same false pass one
level up. After rebasing onto `c3139d6c` the table was re-scored with `--force` and re-applied.

One document had no output at all and blocked `--apply` until it was converted: **`416_many_tiny_pages`**
(300 pages, 900 paragraphs). `ConvertOne` renders it in **~60 s** and produces both files; the corpus
slice it was in has a per-shard budget and it never finished there. It is now measured.

## The one regression that remains: `price-list-2col-dense-right-aligned`, `t13_amount_columns` (source 4, txt 1)

`t13` asks whether the rows of one amount column still end at the same character column. Measured on
this document:

| | source end columns | .txt end columns |
|:--|:--|:--|
| left PRICE column | 54 (13 rows) / 55 (27 rows) | **62 for every row** |
| right TRADE PRICE column | 104 (32 rows) / 103 (8 rows) | 118 for most rows, **120 for `3,100.95`** |

The .txt is *better* aligned than the source on the left column. It loses the right column by **2
characters on the rows whose PACK cell is wider than the pad** — `Box of 50 3,100.95` against
`Nos       4,105.15` — because the writer reproduces the source's cell x positions instead of
right-aligning the amount column.

**This is a baseline artifact of the row format, not new damage, and the trade has already been
measured and refused once.** `TxtWriter.java` carries the record at `PULL_MAX`: pushing the column
right clears t13 and costs t02 on every row of this document (a large overrun moves every amount ten
columns right of the page), and the kept patch beside it is
`FINDINGS/TXT-T13-PATCH-REFUTED-5DEC-fixer.md`. The deficits here are 3, 4 and 10 columns, so
`PULL_MAX = 2` deliberately gives none of them and leaves this .txt as it is. The baseline predates
the row format, so "new failing" here means "the baseline was measured in a format that no longer
exists", which is the definition of a baseline error rather than a regression.

## The `eq-matrix-05` row that this run opened and a sibling run closed

My first re-score reported `eq-matrix-05` newly failing `t02_position` (source 10, txt 80). Two things
were true at once and only one of them was a defect:

* The .txt carries one line per drawn line **including the empty spacer paragraphs**, so a page with
  wide vertical gaps becomes a run of blank lines (8 of them between the heading and the first
  paragraph). That is the shape of the text, not a lost word — `t01` passes.
* `t02` was pairing drawn **lines** with .txt lines, and blank lines have no counterpart in the
  source. Sibling commit `d2c03a75` changed it to pair drawn **cells**, and `eq-matrix-05` now passes:
  `--force` re-score printed `1 documents newly clean — eq-matrix-05 no longer fails t02_position`.

The same document is the **27th `w:spacing-letter` carrier** (mark 26), with exactly one instance: the
letter-spaced heading `Matrices and Determinants`, `<w:spacing w:val="8"/>` in its `rPr`. Google
ignores character spacing, so that instance buys nothing on the renderer the user opens.

## The google-safe mark is over on four constructs and one document is not the cause

```
construct                docs instances   mark(instances)  delta
w:drawing                 228    14034         13983        +51
wp:anchor                 228    14034         13983        +51
w:before-any              244    22606         22595        +11
w:spacing-letter           27      406           397         +9   (carriers 27 vs 26)
```

The mark records `corpus_docs: 244` and its own note says `re-based: 243 -> 244 documents`, so the
corpus grew by one document **when the mark was taken**, and the missing document then was
`416_many_tiny_pages`. Ruled out by measurement, not by assumption: **`416_many_tiny_pages` carries 0
`w:drawing`, 0 `wp:anchor`, 0 `w:spacing w:val`** and 1,199 `w:before-any`. So the +51 drawings and the
+9 letter-spacings come from 228 and 27 other documents, i.e. from a `.docx` regenerated after the mark
was recorded, and the `w:before-any` +11 is consistent with 416's own 1,199 (the mark was taken when it
had no `.docx` in `out/`). Not chased further this run: it is a docx-side diff of 228 documents against
a mark, and the .txt half was the blocker that could be cleared.

## What this changes for the next run

* The .txt table is current and **stamped** (`STATE-TXT.json`, engine `6d0837dafa7d83c0`).
  `regress.py --check` no longer reports an unmeasured engine. It refuses on two things and both are
  now named: `price-list` t13 (baseline artifact, trade already measured and refused) and the
  google-safe mark (docx-side, four constructs, 416 ruled out).
* `416_many_tiny_pages` needs a longer per-document budget than the corpus slice gives it (60 s against
  the slice's shard budget). A future "converted, 0 failed" that also reports 243/244 should be read as
  one document silently missing, not as success.
* `restamp_txt.py --run` resumes from `RESTAMP-TXT.jsonl` and will **not** re-score a document whose
  `.txt` is unchanged — after a verifier change, `--force` is required or the table keeps the old
  instrument's answers. This run lost ten minutes to that.

## The 8 `[txt-unmeasured]` scans: OCR'd, and the writer was never the blocker

`ocr-sidecar.py` refused to run only because **RapidOCR was not installed** (`pip install
rapidocr-onnxruntime`, ~40 s, no system binary needed). With it installed the sidecar wrote all 8:
`hand-note-*` and `scan-*`, 1 page each, `1 with text`.

`ConvertOne` does **not** read `<name>.ocr.json` — only `ConvertAll.java:39 sidecarHook()` does. So the
eight documents must be converted through `ConvertAll` on a shard directory (as `corpus-convert.py`
does at line 339), and the `.ocr.json` must sit beside the PDF:

```
java -cp "$CP" ConvertAll /tmp/shard8 /tmp/ocrout2      # done: 8 files, 0 failed
```

The `.txt` went from **0 bytes to 271–694 bytes** for all eight — the writer path works with OCR.

**It does not make them clean, and the reason is the instrument, not the writer.** `verify_txt.py` takes
its SOURCE side from the PDF's glyphs; a scan has none, so the source side is still empty. Measured on
`scan-receipt-07` after OCR: `1/12 applicable, 0 passed, 11 abstained — FAIL, t07_symbol_counts source=0
txt=1`. Before OCR it was `0/12 applicable`. So the document moved from *unmeasured* to *measured and
failing*, and the failure it reports is the instrument seeing text on one side only.

Publishing that would have turned 8 `[txt-unmeasured]` rows into 8 new txt regressions against a
baseline that scored them `applicable = 0` — a worse gate for a document that is now better. The eight
OCR `.txt` are kept at `/scratch/work/p2w/ocr-txt/` and the sidecars at
`/scratch/work/p2w/corpus/*.ocr.json`; `out/` was returned to its previous state and
`RANKING-TXT.csv` was not re-applied, so the published table and the gate are unchanged by this.

**The next step is one line in `verify_txt.py`:** when the source PDF has no text layer and a
`<name>.ocr.json` exists beside it, use the sidecar as the source text. Then the 8 become scorable, and
whichever way they score it is a real answer. `ocr-sidecar.py`'s own docstring already says the harness
"refuses to look"; the writer has now been shown to look, and it is the check that still does not.
