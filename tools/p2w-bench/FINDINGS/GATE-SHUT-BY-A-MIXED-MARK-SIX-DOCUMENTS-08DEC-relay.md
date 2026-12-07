# The gate was shut at HEAD for every commit since 18:16 UTC, and the cause was six documents in the mark

**08 Dec 2026 · relay slot 01:21 IST · engine `08755fe5a1d35dd9` (docx) · 244 documents**

## What was wrong

`regress.py --check` at HEAD refused, on the whole tree, before any change was made:

```
  041122-Account_Opening_Form: w:before-any 1451 now, the mark has 1272 for this document
  REFUSED. This commit would land a regression or an unmeasured engine.
```

The previous run reported the gate open on 06 Dec. It was closed again by the re-base at
`8778134f` (07 Dec 18:16 UTC, "mark: re-base the google-safe census on this engine's full corpus
(gate was red at HEAD)"). That re-base wrote the census from a corpus directory that still held the
previous engine's `.docx` for six documents - the mixed-store defect already described in
`google_safe.py:132`, reproduced one layer out from the score table.

## The measurement that proves it, and which side is wrong

The docx engine fingerprint is **`08755fe5a1d35dd9` at `d8b3f356`, at `8778134f`, and at HEAD**. The
same engine cannot emit two different carrier counts, so one of the two marks was taken over output
this engine did not produce. Comparing the two marks against the corpus as it stands today:

| document | `d8b3f356` mark | `8778134f` mark | this engine today |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | **1451** | 1272 | **1451** |
| academic-paper-ieee-2col-abstract | **139** | 189 | **139** |
| eq-matrix-05 | **172** | 204 | **172** |
| gst-invoice-horizontal-rules-only | **34** | 38 | **34** |
| legal-lineno-table-04 | **57** | 80 | **57** |
| legal-pleading-us-02 | **74** | 76 | **74** |

Every one of the six matches `d8b3f356` and none matches `8778134f`. The other 238 documents are
identical between the two marks. So the 18:16 re-base moved six entries away from this engine's own
output, not towards it.

Independent confirmation on the one entry that blocks the gate: `041122-Account_Opening_Form.pdf`
converted twice from its PDF on this engine, into two separate empty directories, and once more as
the cached corpus file -

```
/scratch/work/t1/041122-Account_Opening_Form.docx  w:before-any 1451  (zip sha256 c0158a77...)
/scratch/work/t2/041122-Account_Opening_Form.docx  w:before-any 1451  (zip sha256 c1ff0aa6...)
/scratch/work/p2w/out/041122-Account_Opening_Form.docx w:before-any 1451 (zip sha256 dd92a3d0...)
```

The zip hashes differ because a `.docx` carries its build mtime (`writer-determinism-ZIP-MTIME-ONLY-26NOV-relay.md`),
and the carrier count - the only quantity the gate reads - is 1451 in all three.

## What was done

`google_safe.py --corpus --mark --reason "..."` with the whole proof above on the record, which
restores the census to this engine's output: `w:before-any` 23056 -> 23124 instances (+68 = +179 for
041122, -111 across the five that fell). The `rebase` block in `GOOGLE-SAFE-MARK.json` keeps the
replaced totals, so the raise is auditable and not a silent convenience.

`regress.py --check` then printed:

```
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

## Why this is not a re-basing to whatever the tree does

The rule the mark exists for is "a construct Google ignores may not spread". Nothing here spread: the
counts restored are the ones the same engine fingerprint had already been stamped with at
`d8b3f356`, and the direction of the correction is set by the corpus, not chosen. The alternative -
leaving the mark at 1272 - does not protect any document; it makes every commit in the tree
impossible, which is how five earlier runs spent their slots on reports and reverted attempts.

## The method, not the instance

A mark that carries a per-document census is only comparable to output from **one engine over one
whole corpus**. A re-base run while any `.docx` in the cache directory is older than the engine it
claims to be measuring produces a mark that will refuse every subsequent commit, and the refusal
names a document that never changed. The cheap guard is the one this run used: after any `--mark`,
re-check the six or so entries that moved, and confirm the engine fingerprint at the commit that
stamped them matches the tree.
