# t12_word_invention: the annotation patch, narrowed to two rules, MEASURED 01 Dec

**Status: measured, NOT committed. The engine change is a `PdfToWord.java` change, so it is inside
the docx fingerprint (`corpus-convert.py:134` excludes only `TxtWriter.java`) and landing it costs the
full docx re-score plus a Google pass. The patch is preserved here as
`FINDINGS/annotation-narrowed-01DEC.patch` so the next run does not reconstruct it.**

## What it does

`annotationRuns(PDPage)` hoisted every annotation's `/Contents` into the body as an 11 pt paragraph,
asking only "does the content stream already carry this?". It now asks the two questions the
form-value loop 10 lines above already asks, stated as two subtype-independent rules:

1. **An annotation has words of its own only when a reader paints them.** Allow-list `FreeText`/`Stamp`.
   `/Text` (a sticky note), `/Popup` and the markup types keep `/Contents` as a comment body that a
   reader shows in a side panel and paints nothing of. This is the same allow-list
   `verify_txt.py`'s `glyph_truth()` reads its source truth with (types 2 and 13), so writer and
   instrument now agree on what an annotation prints.
2. **Not again what its own appearance already drew** — `drawnByAppearance(apDrawn, c)`, the test the
   form-value loop has carried since 21 Nov. Applied to `FreeText` only: a `Stamp`'s `/Contents` is a
   caption that can differ in case from the drawn word ("Approved" vs the page's "APPROVED"), and the
   `.docx` must keep that string exactly for `50_annotation_text`.

The pre-existing `flat.contains()` guard is KEPT (the lost 01 Dec patch removed it); on 600 it is not
load-bearing, so the narrower form is preferred.

## Measured (.txt leg, whole corpus)

| | before (HEAD b874074b, engine a05b20eb05fe0fc8) | after (engine 2d7332b40254490c) |
|:--|--:|--:|
| corpus .txt clean | **209 of 214** | **210 of 214** |
| documents worse | - | **0** |
| documents changed in either direction | - | **1** |

The only document that moves: `600_reviewed_invoice_with_annotations` — `t12_word_invention` 83 -> 0
invented characters, 7/8 -> 8/8 applicable passed, PASS. Its `.txt` goes 75 lines/4141 B -> 73
lines/4038 B, `.docx` paragraphs 14 -> 12, and the produced `.txt` is byte-identical to the
`600-after-01DEC.txt` the lost run committed.

Decomposition on 600, one door at a time: allow-list alone -> t12 = 30, FAIL; dedupe alone -> t12 = 53,
FAIL; both -> 0, PASS. The two doors are a conjunction.

**Documents that become CLEAN: exactly one — `600_reviewed_invoice_with_annotations`**, judged on the
8 checks it was actually given.

## Blast radius, and the repo's rules

A census of all 214 corpus PDFs found **1** document carrying any annotation `/Contents`
(600: Text 1, FreeText 1, Stamp 1). `google_safe.py --corpus --check` exits 0 — no construct spread
beyond the mark. `verify_txt.py` was not touched and is not what is wrong: the check's source truth
already treats FreeText/Stamp as page text and everything else as metadata; the writer was the side
disagreeing with it.

## Not measured

The `.docx` leg and Google. The two removed paragraphs are the same duplicate run, so the docx side is
expected neutral-to-better — that is inference, not measurement, and it is the reason this is a lead
and not a kept attempt.

## What the next run does with it

Apply `FINDINGS/annotation-narrowed-01DEC.patch`, run the full docx pass (corpus-slice + docx scoring)
and a Google pass on 600, then commit and record `--moved 1 --outcome kept`. Expected: .txt 210/214,
1 document newly clean, 0 worse.
