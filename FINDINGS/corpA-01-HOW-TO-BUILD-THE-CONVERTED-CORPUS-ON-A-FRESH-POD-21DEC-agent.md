# corpA-01 — how to build the converted corpus on a fresh pod, with measured durations

**21 Dec 2026 · agent corpA-01 (Explore) · read-only investigation, verified end to end on a pod.**

A fresh pod has **0 corpus PDFs and 0 cached `.docx`**, and `gverify.py --report` then says
`NOT BUILT HERE: 244 of 244 verdict(s)`. Nothing about the corpus is true until this is done, so it
is the first work of any run on a cold pod. Four commands, 244 s in total:

```
bash tools/p2w-bench/corpus-fetch.sh              # 6.9 s
bash tools/p2w-bench/build-engine.sh              # 12.2 s cold (JDK 319 MB + jars 21 MB + 7 s compile)
python3 tools/p2w-bench/corpus-convert.py --ensure -j 2   # 211 s for all 244, writes the stamp
python3 tools/p2w-bench/gverify.py --report | head -4     # NOT BUILT HERE is gone
```

`corpus-convert.py --ensure` calls `build-engine.sh` itself, so steps 2 and 3 can be one command.

## Measured on 21 Dec, this pod

| step | result | failure looks like |
|:--|:--|:--|
| fetch | `corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing` | `!! could not fetch <z>.zip - the corpus will be short`, then `M missing` + `DO NOT MEASURE`, exit 1. `gh` errors are swallowed by `\|\| true`. |
| build | `engine built - ConvertAll ready (7s)` | `still no javac - cannot build`, or javac `cannot find symbol` with no libs |
| convert | `244 converted in 3.5 min (2 workers)` | `no corpus PDFs found in ...` exit 3; any failed document -> `M FAILED ... no stamp written`, exit 1 |
| report | `google 235 of 235, libreoffice 244 of 244` current, 0 refused | the `NOT BUILT HERE` paragraph is still there |

## Three things that cost a run if you do not know them

1. **`-j 2`, not `-j 4`.** The pod is 1 vCPU / 1607 MiB. Four workers buy nothing and risk the
   memory limit; the docstring's "~10 min at 4 workers" is for a bigger box.
2. **The 300 s foreground cap bites.** 244 documents do not fit in one call. Re-running the same
   `--ensure` **resumes per document** (`.keys`), so a killed build is not restarted from zero -
   measured here: 132 cached after the first killed call, 244 after the second.
3. **`grestamp.py` cannot run on a fresh pod.** It needs the previous engine's `out/` directory to
   prove the bytes did not move, and a fresh pod has none: `the proof describes a252139c6eb989ca,
   the tree is 52aee07e3fb0f26f - re-prove, do not guess`, exit 1. It is not needed - `gverify.py
   --report` already counts a row current when its `word/document.xml` is the hash this build emits.

## Network

All allowlisted here; a refusal reads `CONNECT tunnel failed, response 403`.
`corpus-fetch.sh`: `api.github.com`, `github.com`, `release-assets.githubusercontent.com`.
`build-engine.sh`: `api.adoptium.net` (JDK 17), `repo1.maven.org` (pdfbox-android 2.0.27.0 AAR,
bcprov/bcpkix/bcutil 1.72). It uses plain `javac` - **gradle is not used** despite `build.gradle`.

## Known silent gap

`tesserocr` is absent, so the 7 image-only scans get no `.ocr.json` sidecar (`ensure_sidecar` is
called `quiet=True` from the corpus path) and share one empty body hash `2578c1fe...`, silently.
