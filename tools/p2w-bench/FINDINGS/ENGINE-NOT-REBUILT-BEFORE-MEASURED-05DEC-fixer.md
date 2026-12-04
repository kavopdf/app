# THE ENGINE IS NOT REBUILT BEFORE IT IS MEASURED, AND `--force` DOES NOT FORCE

05 Dec 2026 · fixer · found while landing the t12 ZapfDingbats tick

## What happened, in order

   22:25  install-gate.sh starts; it compiles the engine into tools/engine-verify/out (classes 22:26)
   22:29  install-gate.sh is killed by the 300 s call ceiling, part way through its own work
   22:53  the t12 patch is applied to app/.../PdfToWord.java
   22:58  regress.py --check runs
   23:00  regress.py --check finishes, converts all 244 documents and writes
          /scratch/work/p2w/.stamp with engine 80af8cbfd6c3df35 - the PATCHED fingerprint
   23:01  restamp_txt.py --run scores those 244 .txt: "0 documents newly clean"
   23:02  the class file is inspected: PdfToWord.class mtime 22:26, source mtime 22:53
   23:09  after build-engine.sh + a real re-conversion: "2 documents newly clean, 0 newly failing"

Every one of the 244 documents converted at 23:00 was the output of the binary compiled at
22:26, before the patch, and the stamp written over them said it was the patched engine's work.
`601_fillable_admission_form.txt` still read `3 Class X marksheet` at 23:01 and reads
`Class X marksheet` at 23:09.

## Why it happens

`corpus-convert.doc_fresh()` answers "is this .docx this engine's output?" from
`engine_now()`, which hashes the engine **source text**. A hash of text is not a hash of the
binary. Edit the source, skip the compile, and the fingerprint moves while the .docx do not:
`doc_fresh()` returns False, the corpus is re-converted - **with the previous binary** - and
`write_stamp()` records the new fingerprint over it.

Nothing in the chain rebuilds. `regress.py`, `corpus-slice.py`, `corpus-convert.py` and
`benchmarks/gate.py` all call `javac` zero times (grep). The only builder is
`build-engine.sh`, and the only caller of that is `pod-prep.sh` / `install-gate.sh`. On this
pod `install-gate.sh` was killed at the 300 s ceiling before it finished, so the tree was
left with classes from a partially-completed setup and nothing that notices.

**This is the mechanical shape of "nothing ever moves".** A fixer edits the engine, asks the
gate to measure, the gate converts with the old binary and stamps it with the new
fingerprint, the fixer reports that its patch did nothing, and the next run inherits a stamp
that claims a measurement nobody took. It is also invisible from outside: the run looks
correctly blocked.

## The fix, landed this run

`corpus-convert.py` gains `engine_classes_stale()` and `ensure_engine_built()`. The newest
`.class` under `tools/engine-verify/out` is compared with the newest `.java` under
`app/src/main/java/com/kavopdf/app/engine`; if the classes are older, `build-engine.sh` runs
(34 s on this pod) and the conversion proceeds only if it succeeds and the classes really are
newer afterwards. It is called at the top of `corpus-convert.build()` and at the top of
`corpus-slice.main()`, before `--status` decides there is nothing to do.

Proved, not argued: with the guard in place and `PdfToWord.java` touched to look newer than
the classes, `corpus-slice.py --budget 0` printed

    engine classes are older than the engine source - rebuilding before converting
    ...
    engine rebuilt

and then found nothing to convert, because the rebuild restored the same binary.

## The second defect, same family: `--force` does not force

`corpus-convert.main()` has `--force`, "rebuild regardless". It called `build(jobs, quiet)`,
and `build()` computed

    todo = [p for p in pdfs if not doc_fresh(...)]

whatever the flag said. So `--force` and `--ensure` did exactly the same thing. Measured:

    $ python3 tools/p2w-bench/corpus-convert.py --force
        243/244 already converted on engine 80af8cbfd6c3df35 - resuming
        244/244  11 s elapsed
      244 converted in 0.2 min - cached for engine 80af8cbfd6c3df35

Eleven seconds for 244 documents, and it announced success. `build()` now takes `force=` and
`main()` passes it, so `--force` re-converts every document.

## What this cost this run, stated plainly

The first measurement of the t12 patch was made on a corpus that was not the patch's output,
and it was reported as a real number by the tooling. It was caught only because the .txt of
the document the patch is for was read by hand. A run that trusted `restamp_txt.py --report`
would have recorded "0 moved" and written the patch off as refuted.

## Still open

* `install-gate.sh` runs past the 300 s call ceiling, so on a cold pod it is killed mid-setup
  and leaves a tree with classes of unknown vintage. The guard above makes that harmless for
  measurement, but the kill is still there.
* `restamp_txt.py --apply` writes `STATE-TXT.json` but not `tools/p2w-bench/txt/ENGINE-STAMP.json`,
  which is the file `regress.py` reads. After a full, honest re-measure of all 244 .txt on
  engine d9851b5a, `regress.py --check` still printed "table measured on 6a6b1c4d50da1e4a".
  The stamp is earned only by `regress.py --stamp`, which refuses while any format in scope is
  unmeasured - so a both-scope change can never stamp its txt half without also re-measuring
  the docx half. That is defensible, but it is not what the message says.
