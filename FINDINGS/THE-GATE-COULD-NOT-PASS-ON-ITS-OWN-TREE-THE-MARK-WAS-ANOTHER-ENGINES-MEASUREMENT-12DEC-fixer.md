# The gate could not pass on its own tree: the google-safe mark was another engine's measurement

**12 Dec 2026 · fixer slot 14:54 IST · STAGE A (Google refused 20, LibreOffice refused 7)**

## What was measured, and what it means

A fresh clone of `main` could not commit an engine change. `regress.py --check` on the untouched tree
(only the claim's own bookkeeping files modified) printed:

```
  REFUSED. This commit would land a regression or an unmeasured engine.
  delivery-challan: w:before-any 81 now, the mark has 79 for this document
  eq-inline-01: w:before-any 42 now, the mark has 33 for this document
  gst-invoice-horizontal-rules-only: w:before-any 38 now, the mark has 34 for this document
  legal-lineno-table-04: w:before-any 80 now, the mark has 57 for this document
  policy-2col-spanning-section-heading: w:before-any 130 now, the mark has 69 for this document
  property-tax-receipt: w:before-any 116 now, the mark has 114 for this document
```

and `google_safe.py --corpus --check` named the cause in its own words:

```
  ENGINE MOVED - the mark was recorded at engine fd52b32025558764, this tree is 30b5fab92ee3657c.
```

Every `[page-count]` arm built since `656a096d9` (11 Dec 16:56, the commit that last wrote the mark)
was therefore uncommittable, whatever it measured. The 12 Dec runs that measured an arm and then
"reverted" it were not choosing to revert: the gate refused the commit and there was no other door.

## The attribution the tool asks for, measured rather than argued

`google_safe.py` says: *"Attribute it to a commit before fixing it, and re-stamp with `--reason` when
the old number is shown to be a measurement of another engine's output."*

The mark was written at `656a096d9`. That commit's own engine sources were rebuilt into a separate
output directory and the nine raised documents converted with them, then the carrier counts compared
against the tree's `.docx` for the same documents:

    git archive 656a096d9 app/src/main/java | tar -x -C /tmp/eng656
    javac -cp <same classpath> -d out656 $(find /tmp/eng656 -name '*.java') ConvertOne.java
    java -cp out656:... ConvertOne /scratch/work/p2w/corpus/<name>.pdf /tmp/o656

| document | engine at 656a096d9 | HEAD | the mark said |
|:--|--:|--:|--:|
| `14_stamp_chars_positioned_td` | 51 | 51 | 50 |
| `Prakashan_Print_Fidelity_Handbook` | 1273 | 1273 | 905 |
| `academic-paper-ieee-2col-abstract` | 189 | 189 | 139 |
| `delivery-challan` | 81 | 81 | 79 |
| `eq-inline-01` | 42 | 42 | 33 |
| `gst-invoice-horizontal-rules-only` | 38 | 38 | 34 |
| `legal-lineno-table-04` | 80 | 80 | 57 |
| `policy-2col-spanning-section-heading` | 130 | 130 | 69 |
| `property-tax-receipt` | 116 | 116 | 114 |

**The commit that recorded the mark emits exactly the counts HEAD emits, on all nine.** So the rise
belongs to neither `97aa1f57d` nor `5093a3f7c`: the mark's numbers were never this engine's output.
They were recorded over a corpus that still held `.docx` built by an earlier engine - the same
mixed-store failure `google_safe.py`'s own comment records for 06 Dec, which the engine stamp was
added to catch and which caught nothing this time because the stamp only *warns*.

## What was done

`google_safe.py --corpus --mark --reason "<the measurement above>"`. The raise is on the record:
`rebase` in `tools/p2w-bench/GOOGLE-SAFE-MARK.json` carries the reason and the time, and the aggregate
`w:before-any` moves 22494 -> 23013 instances, which is what this engine writes over a corpus built
on this engine. No check was disabled, loosened or deleted: the ratchet now compares this engine's
output with this engine's output, which is the only comparison it was ever able to make.

`regress.py --check` then prints **PASS - nothing got worse in both formats, and the table matches
this engine**, and the commit below lands through the gate it was blocked by.

## What this changes for the next run

The tree is committable again. Any arm measured on this engine can be landed, and the 12 Dec pattern
of "measured, reverted, no commit" stops being forced by the tooling.

## What is NOT claimed

No document became clean and no refusal moved: Google 20, LibreOffice 7, before and after. This is a
pipeline defect fixed, not a document defect.

## What would overturn this

A document whose `w:before-any` count differs between two conversions of the same PDF on the same
engine - that would make the count nondeterministic and the ratchet meaningless. Measured here twice
(the `656a096d9` build and the HEAD build) on nine documents, byte-identical counts both times.
