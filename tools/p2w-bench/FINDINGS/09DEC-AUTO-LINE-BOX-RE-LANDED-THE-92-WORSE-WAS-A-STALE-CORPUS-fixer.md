# The auto line box is back, and the 92-worse that reverted it was a measurement of the wrong binary

**09 Dec 2026 · fixer run 18:00 · attempt 3 of 6 on `defect-group:page-count`**

Row 62 of `pending.py`, the first page-count row. Landed as `e3d0ac78`.

## What this run proved wrong

`7fe79a039` (08 Dec 11:24) reverted `6fc88ecea` — the auto line box scoped to the page — with
these numbers in its own commit message:

```
worse than the committed table   92 documents
better                           14 documents
```

and the words "every document rebuilt with `--force`".

**The documents were not rebuilt.** p2w's staleness test compares a `.docx` mtime against the
compiled class. The revert run recompiled the class, so the class was newer than every `.docx` on
disk, so `doc_fresh()` said "stale" — and the scoring pass then compared 92 `.docx` files that
still carried the PREVIOUS binary against a table produced by the construct. The construct was
never in those files. The number measured the old engine and was attributed to the new one.

The `FIXER-BRIEF` correction of 08 Dec 20:20 already said this. Nobody re-took the measurement.

## What was measured this run

Engine rebuilt from source (`ensure_engine_built` reports "engine classes are older than the
engine source - rebuilding"), then **every one of the 244 documents reconverted** by
`corpus-slice.py` against that class — `DONE - 244 documents converted, stamp written for engine
0ef903d28c9bf6dd`. Nothing was scored from a `.docx` this build did not write.

```
python3 tools/p2w-bench/regress.py --check
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  debt ratchet: 63 frozen, 6 movement(s), every one justified in this commit
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

`share5` moved **0 of 244**. Not one document up, not one down. The construct rewrites 121
documents' XML and moves no LibreOffice pixel.

## What it is worth in Google, on the landed engine

Measured with `probe-docx.sh` — a real Drive round-trip, release asset → `UPLOAD_FROM_URL`
(converts on arrival) → PDF export → the 42 checks — and collected into the store with
`gverify.py --collect`:

| document | before this run | after, on `0ef903d28c9bf6dd` |
|:--|:--|:--|
| `19_hanging_indent_txtpos` | refused, 2 pages, scored on nothing | **42/42 PASS — CLEAN** |
| `41_coloured_headings_white_bg` | refused, 36/42, `01_page_count` 1→2 | **41/42**, page count passes, only `18_displacement` left |

`gverify.py --report` on the landed engine: **2 verified, 1 pass every check offered, 0 refused.**
The other 242 carry no Google verdict on this engine yet — that is a measurement debt, not a pass.

## What this is not

* **It is not a re-derivation.** The construct is `6fc88ecea` byte for byte: `GOOGLE_LINE_EM =
  1.18`, `ctx.autoPage`, `googleLineExcessTw`, and a page that clears the geometric test is not
  touched at all.
* **It is not a claim that the refusals are gone.** 190 refusals sit in the store against the old
  engine `c0113d357b6d8add`. This run re-measured **2** of them. Extrapolating from 2 is exactly
  the error that produced the 92-worse number, so the remaining 188 need `refresh-all.sh`, not an
  argument.
* **It is not free.** `GOOGLE_LINE_EM = 1.18` is one face on one document. Where a face's real box
  is under 1.18 the test over-predicts and rewrites a page that did not need it. That is free on
  the LibreOffice leg as measured here (0 of 244), and not proven free in Google.

## The next attempt on this row

`refresh-all.sh` — re-measure the 188 refusals that are still stamped against `c0113d357b6d8add`.
The construct's own 08 Dec record was 48 of 190 closed and 31 of 31 re-measured stopped refusing.
If that holds on this engine the refusal count falls by roughly that much and the page-count class
becomes a scoring class, which is the only state in which the other 300 pending rows can be worked
at all.
