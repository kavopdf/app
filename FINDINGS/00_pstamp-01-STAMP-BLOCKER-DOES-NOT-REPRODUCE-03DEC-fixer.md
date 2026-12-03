# The 08:49 stamp blocker does not reproduce: 244 of 244 stamped on a cold pod

Agent A1, fixer slot 15:50. Cold pod, fresh clone at HEAD.

    bash tools/p2w-bench/pod-prep.sh
      corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing
      [8/6] 90 to go, 90 this slice -> 90 converted, 0 failed in 199 s
      DONE - 244 documents converted, stamp written for engine e2e92d44fae74de4
    cat /scratch/work/p2w/.stamp
      {"engine": "e2e92d44fae74de4", "txt_engine": "6c932780c45671c4", "documents": 244,
       "at": "2026-12-03T10:57:54"}

BLOCKERS.md's 08:49 entry said this pass writes no stamp, because `_docx_ok` reads "no .docx on disk"
for the eight image-only documents, and that `gverify.py --collect` therefore refuses every verdict.

## Why the diagnosis was wrong

The eight are not missing from `out/`. Each is a real 7-8 MB `.docx` carrying `word/media/image1.png`
and a 0-byte `.txt`, which `_docx_ok`'s existing empty-`.txt` + `word/media/` branch accepts:

    hand-note-ruled-01.docx -> (True, "ok - empty .txt, the page is an image")   x8

The converter, the scorer (`p2w.py --status` prints `docx 244/244`) and the engine agree. The stamp was
never blocked by `_docx_ok`.

The misleading string was `convert_shard()`'s `"no .docx written"`, printed for **every** kind of refusal.
It was read as a diagnosis of the engine, and it became the blocker.

## The proposed repair would have been a regression

`p2w.py --status` counts names by glob only (`benchmarks/p2w.py:2156`). Mirroring it means
`os.path.exists`, which accepts a truncated 1.5 KB corpse from a killed writer, a 0-byte `.docx`, and a
`.docx` with no `word/document.xml` - the three cases `_docx_ok` exists to catch. It was refused.

## Where the real refusal came from

The 08:49 message names engine `b4732e49b5588163`; this tree stamps `e2e92d44fae74de4`.
`gverify.py --collect` compares **the engine in the stamp against the tree**. That run saw an engine
disagreement and reported it as a missing stamp.

## Landed

BLOCKERS.md carries this as its leading entry, with both rules quoted. No code change: the guard was
already right, and the change proposed for it would have deleted it.
