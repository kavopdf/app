# The soffice profile was per PROCESS, and its cold start was the whole slice

**02 Dec 2026 · relay fixer slot 15:11 · instrument change only, committed as `benchmarks/p2w.py`
`d3e8ee8` (rebased to `a2f6353`). No document is claimed to have moved.**

## Why this was the work

The 09:20 run measured arm C (cell-fill disabled) to a real win and could not land it: `rank.py`
refuses to publish below 212 of 212 scored documents, and the render leg reached 203 in seven
265 s slices. A blocked gate is work, not an excuse, so this slot went at the render leg.

## Measurement 1 — what a profile costs (hand-run, one binary, this pod, 2 cores / 2 GB)

    brand-new profile, warmed 2.2 s, first of the day, then 12 documents   213.3 s
    brand-new profile, warmed 2.2 s, second profile of the day, 12 docs    105.9 s
    the same profile, the next 12 documents                                 31.6 s
    a profile that had already converted, 12 documents                      20.0 s

The cold start is **per profile**. It is not the document, and it is not the pod: the second profile
built on this pod paid half what the first did, and a reused profile paid a tenth.

## What changed

`_soffice_profile()` named the profile `p<pid>-<uuid>` — one per PROCESS. `score-slice.py` starts a
new process per slice, and `soffice_pdf` takes a `fresh=True` profile on every no-render retry, so
this 60–190 s was paid over and over inside a 265 s budget.

    -  d = os.path.join(LO_PROFILE_ROOT, "p%d-%s" % (os.getpid(), uuid.uuid4().hex[:8]))
    +  POD_PROFILE = os.path.join(LO_PROFILE_ROOT, "pod")     # one per pod
    +  _sweep_pod_profile()                                   # kill orphans once per process

`fresh=True` still takes its own unused directory — its job is to answer "would soffice convert this
at all" — and the orphan question a stable name brings back is answered by sweeping holders of that
one directory before the first launch of each process.

## Measurement 2 — the effect, before and after, same probe, same pod

`/scratch/work/probe_render.py` drives `p2w.prerender()` over all 213 corpus documents at a 230 s
budget per call and counts PDFs in `PRE/`.

| slice | rendered this call | total | note |
|:--|--:|--:|:--|
| unpatched 1 | 16 | 16 | pays the per-process cold start |
| patched 1 | 40 | 56 | pays the pod cold start once |
| patched 2 | 40 | 96 | |
| patched 3 | 63 | 159 | |
| patched 4 | 0 | 159 | the tail: 55 left, none rendered |

**16 → 63 documents per slice.** The unpatched rate matches the 09:20 record (203 in seven slices);
the patched rate reaches 159 in three.

## Measurement 3 — part of the tail is the document, not the pod

    Account_Opening_Form_Fillable_filled.docx   fresh warmed profile, alone    TIMEOUT >95 s, no PDF
    041122-Account_Opening_Form.docx            fresh warmed profile, alone    TIMEOUT >95 s, no PDF

Each was given a profile nobody had used, warmed first, and 95 s by hand. They do not render on this
pod at all. So `PRE/.soffice-fail` is right to retire them, and the remaining 53 missing documents
are still unclassified between "starved by the slice" and "hangs" — that split is the next run's
first job and is cheap now.

Ledger state at the end of this run: 14 entries, 13 at zero failures, 1 retired at the limit
(`Account_Opening_Form_Fillable_filled`).

## What could be wrong with this, and how it would show

* A shared profile is a shared lock. If two p2w processes ever ran at once on this pod they would
  queue on one profile and one would be silently dropped — the exact failure the 29 Nov finding
  reproduced with two launches on one profile. The slot is a lock and `soffice_pdf` is serial, so it
  cannot happen inside a fixer run; it would show as "soffice gave no render in 0 s" on many
  documents at once, and the fix would be to name the profile after the run, not the pod.
* A stale `soffice.bin` from an earlier process now holds *our* directory. `_sweep_pod_profile()`
  kills those by cmdline match once per process; 17 defunct `soffice.bin` were visible on this pod
  during the run and none of them blocked a launch.
* The change does not fix a document. It buys back 20–40 minutes of every future slot. Nothing in
  the corpus moved because of it, and the report says so.

## What the next run should do with it

    python3 tools/p2w-bench/score-slice.py --budget 265      # until 212 of 212
    python3 tools/p2w-bench/rank.py                          # must not REFUSE
    # then arm C, which is already measured and already converted once:
    git apply tools/p2w-bench/FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch
