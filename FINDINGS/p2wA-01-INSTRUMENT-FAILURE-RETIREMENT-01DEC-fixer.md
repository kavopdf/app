# The instrument could not close the corpus once any document failed deterministically

**01 Dec 2026 · fixer slot 15:05 · `benchmarks/p2w.py`, committed as `7059f34c`.**

## The defect

`_reusable()` answers "is the stored result a measurement of these bytes" - correctly, a failure is
not one. But `run()` built its queue from `_reusable()` alone, so a document that failed
deterministically was re-measured at the head of **every** pass, and `status()` counted only
`_reusable()` results, so `remaining` could never reach 0. `score-slice.py` reads exactly that
number to decide DONE, so a corpus with one permanent failure could never close.

`rank()` meanwhile already published those same files: `have = len(seen) + len(errs)`, one
MEASURE-ERROR row each. The table and the status line disagreed about the same documents.

## Before and after, measured

Twelve real corpus documents from `/scratch/work/p2w`, three of them given an `error` result, old
file `git show HEAD:benchmarks/p2w.py` against the new one:

| | status line | re-queued next pass |
|:--|:--|--:|
| before | `measured 9/12  remaining 3` | 3 of 12, for ever |
| after | `measured 9/12  remaining 0  failed 3` | 0 of 12 |

`measured` stays measurements only - the three failures are named on the line and published as
MEASURE-ERROR rows, so nothing is hidden and nothing is retried blindly.

## One retry, then retirement

A failure is recorded with a try count. The first failure is retried once (a hung prerender or a
300 s kill is not a property of the bytes); the second identical failure retires the document until
its `.docx`, its source or the instrument changes - the same key `_reusable()` uses.

| recorded | `_failed()` | in the queue |
|:--|:--|:--|
| `tries=1` | False | yes |
| `tries=2` | True | no |

## What it bought, on the corpus, this slot

The same run then measured the whole corpus on a cold pod: **213 of 213, remaining 0**, no failures,
`rank.py` published 213 rows, `regress.py --check` PASS. The status line and the published table now
agree, and `score-slice.py` can report DONE on a corpus that has a document it cannot measure.
