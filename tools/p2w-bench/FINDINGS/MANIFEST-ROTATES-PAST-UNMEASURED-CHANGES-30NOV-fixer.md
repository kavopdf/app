# `corpus-changed.py --record` reported 51 documents changed, then 0 on the next call

**30 Nov 2026, fixer slot 07:02 · engine `f4ce54f257d15f1c` · corpus converted this slot**

## What was measured, before any change

Two `--record` calls, one command apart, on an unchanged corpus and an unchanged engine:

```
$ python3 tools/p2w-bench/corpus-changed.py --record
  214 .docx recorded: 51 changed since the last record, 0 never measured, 51 to measure

$ python3 tools/p2w-bench/corpus-changed.py --record
  214 .docx recorded: 0 changed since the last record, 0 never measured, 0 to measure
  the engine did not move a single document - nothing needs re-measuring
```

The second line is false. `record()` diffs the build against `DOCX-HASHES.json` and then rotates
that manifest forward, so the second call compares the new bytes with themselves. `p2w.py
CHANGED_ONLY` reads the `DOCX-CHANGED.json` the first call wrote, so a second `--record` before the
51 are scored destroys the list the shortcut exists to consume. This is the mechanism the 29 Nov
finding (`18-DISPLACEMENT-PATCH-MOVES-BYTES-CHANGED-MANIFEST-ROTATED-PAST-THEM`) described; this
slot reproduces it in two commands.

## The change, and the measurement after it

`record()` now refuses when the changed list it is about to overwrite still holds documents with no
verdict **on the engine in the tree**. The predicate is not "does a verdict file exist" - all 214
have had one since November, so a guard built on that never fires. It reads the `engine` field of
each verdict and compares it with `regress.engine_fingerprint("docx")`.

```
$ python3 tools/p2w-bench/corpus-changed.py --record
  REFUSED to record: 1 document(s) are listed as changed and have no verdict on
  engine f4ce54f257d15f1c - their verdict, if any, is from an older engine.
  ...
exit=4
```

The first call behaves exactly as before (51 changed, and now writes its list); the second refuses
instead of printing "0 changed". `--force` restores the old behaviour for a caller that means it.

## Why this is worth a slot

The chain "record -> score nothing -> rank.py publishes the old numbers under the new engine id ->
`--stamp`" completes without a single document being measured. That is the forgery `regress.py`
exists to refuse, reached through an instrument that was not part of the gate. With this guard, the
only way to rotate the manifest is to score what it lists first.

`regress.py --check` still PASSes on all three legs with this change in the tree.
