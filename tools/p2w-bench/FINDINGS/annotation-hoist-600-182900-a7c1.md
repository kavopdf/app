# The annotation hoist invents 83 characters on the one document that has annotations

**Run:** 30 Nov 2026, relay slot 17:23-18:53. **Status:** MEASURED, not landed - the engine change
is in `annotation-hoist-600-182900-a7c1.patch` beside this file, because the docx half of the gate
needs a full `benchmarks/p2w.py` pass (~55-60 min at 1.05 cores) that does not fit the slot it was
found in. **Next run: apply the patch at minute 5, then start the pass.**

## The defect

`PdfToWord.java` hoists every annotation's `/Contents` into the page's blocks as a body paragraph at
`top = 0`, so it prints at the top of the page:

    for (Run ar : annotationRuns(pdPage)) { ... page.blocks.add(p); }

Three things are wrong with that, and each one is measured on
`600_reviewed_invoice_with_annotations` - **the only document in the corpus that carries annotation
`/Contents` at all** (a PyMuPDF scan of all 214 corpus PDFs: 1 document, 6 non-widget annotations).

| annotation | `/Contents` | what its `/AP` draws | what the hoist did |
|:--|:--|:--|:--|
| `/Text` (sticky note) | "Rate for HSN 8536 confirmed with PO." | a note **icon**, no words | put 34 chars on page 1 the page never drew |
| `/FreeText` | "Checked against PO 4471. Quantity on line 3 raised from 20 to 25." | the words, in place | printed them a second time, at the top |
| `/Stamp` | "Approved" | "APPROVED", in place | printed them a second time - `drawnByAppearance()` compares case-sensitively, so "Approved" vs "APPROVED" read as different words |

`.txt` before (first three lines are the annotations, then the invoice):

    Rate for HSN 8536 confirmed with PO.
    Checked against PO 4471. Quantity on line 3 raised from 20 to 25.
    Approved
              TAX INVOICE
    ...

## The measurement

Instrument: `verify_txt.py` (the check, untouched by this patch - it is independent of the engine
change, so this is not the tool grading itself). Same machine, same corpus, engine rebuilt twice from
HEAD, only the patch differing.

| document | unpatched | patched |
|:--|:--|:--|
| `600_reviewed_invoice_with_annotations` | 7/8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | **8/8 applicable, PASS** |
| `01_stamp_rotated_15deg_upright` | - | `.txt` byte-identical, PASS 10/10 |
| `601_fillable_admission_form` | - | `.txt` byte-identical |
| `041122-Account_Opening_Form` | - | `.txt` byte-identical |
| `Account_Opening_Form_Fillable_filled` | - | `.txt` byte-identical |
| `Prakashan_Print_Fidelity_Handbook` | - | `.txt` byte-identical |

**Blast radius is one document.** The corpus scan says no other PDF has a non-widget annotation, and
`drawnByAppearance()` returns false immediately when `apDrawn` is empty - which is every document
without one. The four form documents were converted and compared byte for byte to prove it rather
than argue it.

## The patch

Three edits, all in `PdfToWord.java`:

1. `annotationRuns()` - skip `/Text` (a sticky note's words are a comment; its appearance is an icon).
2. the hoist loop - `if (drawnByAppearance(apDrawn, ar.text)) continue;` - do not print what the
   appearance already put in the right place.
3. `drawnByAppearance()` - fold case before the `contains`, so "Approved" matches "APPROVED".

Builds clean in 27 s. Converts 600 in 3.8 s.

## What is NOT proven, and what would prove it

**The docx side is unmeasured.** The hoist also writes three stray paragraphs at the top of page 1 of
the `.docx`, which push the invoice down by their own height - the fix should *raise* `share5` on 600.
That is an expectation, not a measurement, and the gate will not take it as one: `PdfToWord.java` is
in both fingerprints, so `regress.py --check` refuses until `benchmarks/RANKING.csv` has been written
by a pass on the patched engine.

What would overturn this finding: a `p2w.py` pass on the patched engine where 600's `share5` falls,
or any document other than 600 moving at all.

## Why it did not land in this slot

Not the gate, and not a missing script: `benchmarks/p2w.py` writes `RANKING.csv`, and its own note
measures the cost - "~39 min of conversion at 11 s/document sustained plus ~15-20 min of
measurement", on a pod capped at 1.05 cores where parallelism was measured at 1.10x. That is 55-60
minutes that must start at minute 5 of a 90-minute slot. This run spent its first 30 minutes
reading the handoff and diagnosing, so it had 20 left. The patch is ready; the pass is the work.
