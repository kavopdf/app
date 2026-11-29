# `PRE/.soffice-fail` skips documents that convert: the skip is a spent budget, not a broken file

**29 Nov 2026 · fixer · measured on this pod**

## What I believed

The corpus pass had been reaching 30, 67, 91, 136, 176, 196 and then stalling at **203 of 213** across
eight calls in two runs. `prerender()` reported `soffice gave no render in 1-4s` for whole batches of
twelve, then `gave no render in 3s` one at a time, and finally wrote
`SKIPPED on this and every later call (2/2 failures recorded in PRE/.soffice-fail)`.

The log reads like ten documents LibreOffice cannot convert.

## What I measured

They convert. By hand, with the same binary and the same `-env:UserInstallation` form:

    310_court_judgment.docx   -> PDF, rc=0   (70 s timeout, file written)

And in the pass itself: after clearing the one at-limit entry, the remaining ten measured in **1 s** and
the pass published `213 of 213`.

## What is now true

`soffice_pdf()` takes a wall-clock `deadline` from the caller. When the docx-conversion phase has
already spent the call's budget, `end` is in the past, the wait loop `while time.time() < end` never
executes, and the function falls straight through to `if not got:` - logging `gave no render in 1s` and
**counting a failure**. Two such calls and `SOFFICE_FAIL_LIMIT = 2` retires the document for the pod.

So the counter measures **how often the phase ran out of budget**, not whether soffice can render the
document. On a call where conversion ate 145-170 s of 265 s, that is most of the batch.

## What would prove this wrong

A document in `.soffice-fail` at count 2 that also fails a hand conversion with a 120 s timeout on a
fresh profile. `310_court_judgment` is not one: it converted.

## The fix, not made

Two changes in `benchmarks/p2w.py`, both small:

1. `soffice_pdf` must return a distinct value when `time.time() >= end` at entry - "no time", not "no
   render" - and the caller must not increment the failure counter for it.
2. `prerender`'s caller should reserve a floor of the budget for measurement before it starts
   converting, so a call never spends its whole budget producing inputs.

Until then, every corpus pass pays the conversion cost twice and reports a false skip list. That is the
~30 minutes a full pass costs; with the fix the same pass is one call.
