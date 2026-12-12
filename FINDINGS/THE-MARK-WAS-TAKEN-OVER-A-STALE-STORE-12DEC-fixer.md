# The mark was taken over a stale store: four documents recorded numbers this engine does not emit

**12 Dec 2026 · fixer slot 16:00 IST · STAGE A (Google refused 20, LibreOffice refused 7)**

## The refusal, again, one layer down

`26b838ff8` re-stamped the google-safe mark for two documents and `regress.py --check` passed. The
next `--mark` this run took (to record the tree after a fresh corpus conversion) then **lowered**
four documents that `26b838ff8` had just put right:

| document | mark at 16:5x | fresh conversion, tree engine |
|:--|--:|--:|
| `gst-invoice-horizontal-rules-only` | 34 | 38 |
| `magazine-2col-pullquote-spanning` | 44 | 81 |
| `eq-matrix-05` | 172 | 204 |
| `table-with-rotated-header` | 159 | 169 |

`26b838ff8` had already proved `gst-invoice-horizontal-rules-only` emits 38 on this engine, so a mark
of 34 taken twenty minutes later on the same engine cannot be this engine's output.

## What was measured before re-stamping

The same PDF converted four times, two engine builds (`ConvertAll` and `ConvertOne`), the HEAD tree
and a modified tree:

```
magazine-2col-pullquote-spanning   det1 81   det2 81   ConvertAll 81   ConvertAll(modified) 81
                                   word/document.xml identical in all four (84f24c915f45...)
```

Conversion is deterministic for this document, so the file the earlier `--mark` scanned was not this
engine's. It was the `pod-prep.sh` output directory, which is not rebuilt when the engine fingerprint
is unchanged and which this run inherited holding `.docx` from an earlier engine — the same
mixed-store defect `649433daf` and `26b838ff8` each recorded, still present.

## What was done

The store was rebuilt with a full fresh conversion of all 244 PDFs on the tree engine, and the mark
re-recorded from it with the measurement above as the reason (`rebase` in `GOOGLE-SAFE-MARK.json`).
Aggregate `w:before-any` 23191 -> 23878 instances. No check was disabled or loosened.

`regress.py --check` after it:

```
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

## The rule this is an instance of

A mark is only comparable with output from the engine it was taken on, and the store is the only
place that output exists. `pod-prep.sh` must reconvert the corpus whenever the engine's *classes*
change, not only when the fingerprint the tables are stamped with changes — otherwise every run that
measures on a warm pod measures a mixed store. That is the defect this run found and did not fix;
what it fixed is the mark the mixed store produced.

## What would prove this wrong

A conversion of `magazine-2col-pullquote-spanning` on this engine that yields 44 `w:before-any`, or a
commit in the tree that lowers it from 81 to 44 while leaving the other 243 unchanged.
