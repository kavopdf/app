# The scorer was retiring documents for a window it never gave them — measured 20 Dec

**Commit: `fffc0fd77` — `benchmarks/p2w.py`. Outcome: kept. Google clean unchanged at 13 of 244, and
that is correct: this changes no emitted byte. It stops the scorer destroying measurements.**

## The defect, in the file's own words

`benchmarks/p2w.py`, `_never_ran()` (was line 983):

```python
return ev.get("granted", 0.0) < SOFFICE_MIN_LAUNCH_S or ev.get("ran", 0.0) < SOFFICE_MIN_LAUNCH_S
```

with `SOFFICE_MIN_LAUNCH_S = 10.0` (:968).

Its own docstring says:

> A conversion that was granted **its full window** AND ran for it and still wrote no PDF is
> evidence about the document, and the caller charges it.

The full window this file gives a document is `PER_DOC` — 90 s, applied at :1058 as
`soffice_pdf([f], PRE, deadline=min(end, t_one+PER_DOC))`. The code tested 10 s. **The docstring and
the implementation disagreed, and the implementation was the one charging documents.**

## Why it matters: the charge is permanent

`prerender()`'s isolated-retry loop charges a silent launch to the document:

```python
fails[k] = fails.get(k, 0) + 1; _fails_save(fails)
if fails[k] >= SOFFICE_FAIL_LIMIT:      # SOFFICE_FAIL_LIMIT = 2 (:964)
    log("... SKIPPED on this and every later call ...")
```

`_skip` at :1007 then drops the document from every later `prerender()` call. So **two starved
launches remove a document from scoring for good, and it never gets a score at all.** That is not a
document that is hard to render; that is a document the instrument has thrown away.

## The measurement (this pod, 20 Dec, one soffice launch each)

| document | render time | pages | 10 s floor verdict |
|---|---:|---:|---|
| `041122-Account_Opening_Form.docx` | **24.6 s** | 9 | charged as a document failure |
| `Account_Opening_Form_Fillable_filled.docx` | **24.8 s** | 9 | charged as a document failure |
| `Prakashan_Print_Fidelity_Handbook.docx` | 3.6 s | 10 | not charged |

Both of the first two were handed **12–13 s** by a slice running out of budget, and both were
recorded as `soffice gave no render in 12s ... retried next call (1/2)`. A 24.6 s render cannot
finish in 12 s. The charge was true of the budget and false of the document.

## The fix (two hunks, both in the scheduler)

1. `_never_ran()` — the "granted" half now tests `PER_DOC` (90 s), the window the retry is actually
   given and the window the docstring names. The "ran" half **stays** on `SOFFICE_MIN_LAUNCH_S`, so
   the wedged-renderer case (a launch that returns in 0.2 s having written nothing) is still not
   charged to the document.
2. `prerender()` — the isolated retry only launches when at least `PER_DOC` is left, so it can never
   again be given a window smaller than the one it is judged by. Not launching records nothing and
   leaves the render uncached, so the next slice reaches the chunk with a full budget. The deferral
   is self-correcting.

## Proof, as unit cases rather than argument

```
granted=90.0 ran=90.0 -> never_ran=False -> CHARGED      (a real failure is still detected)
granted=90.0 ran= 0.2 -> never_ran=True  -> not charged   (wedged launch)
granted=12.0 ran=12.0 -> never_ran=True  -> not charged   (the measured starvation)
granted=24.0 ran=24.0 -> never_ran=True  -> not charged   (under a 24.6 s render)
```

**No detector was silenced.** The first line is the one that matters: a document that is given its
full window and still writes no PDF is still charged, and still retires at two.

## Gates

```
regress.py --check   PASS - nothing got worse in both formats, and the table matches this engine
                     244 docs, debt ratchet 169 frozen, no document joined or deepened
txt-gate             PASS - 244 documents compared against 244
```

Both hunks are in `prerender()` / `_never_ran()`. Neither touches `measure_doc()`, `position()`,
`content()`, `invention()`, `tone_share()` or any emitted byte, so no document can change score.
That is why the Google clean count is unchanged and why that is not a failure of the change.

## What this unblocks, and the trap to avoid

The starvation is the reason `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch` — screened
8 measured / 8 same / 0 worse — cannot land: the scorer starves on exactly the ten documents it
touches. It is also why the 07 Dec `CHUNK 12 -> 3` workaround failed.

**`_instrument_key()` hashes `p2w.py`'s own bytes**, so this commit rotates the key and invalidates
every stored score. That is unavoidable and is why the fix is worth doing once, at the start of a
scoring pass — **never between slices**, which is exactly how the 07 Dec `CHUNK 3` attempt threw its
pass away.

## What would prove this finding wrong

A slice that reaches its tail chunk with `PER_DOC` seconds left, hands a document its full 90 s
window, and records it charged anyway. That would mean the floor was not the cause. The first
scoring pass after this commit is the test: the line to watch is whether
`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` appear in
`PRE/.soffice-fail`, or in `dist2/` with a score.
