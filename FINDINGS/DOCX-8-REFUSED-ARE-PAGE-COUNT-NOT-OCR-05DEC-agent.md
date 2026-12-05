# The 8 refused .docx are NOT the 8 OCR scans - zero overlap, and the cause is page count

The assumption was that the .docx side has the same OCR problem. Verified, and it does not.

## The two sets, side by side

**The 8 that had no `.txt` (the OCR problem, now fixed):**

    hand-note-mixed-03      hand-note-plain-02      hand-note-ruled-01
    hand-note-stamp-04      scan-form-clean-05      scan-form-shadow-06
    scan-receipt-07         scan-tilted-08

**The 8 that are `page_count_refused` in `benchmarks/gverify` (the .docx problem):**

    041122-Account_Opening_Form              got 11 pages  want  9
    05_round_company_seal_curved_text        got  2 pages  want  1
    350_question_paper                       got  2 pages  want  1
    401_trifold_brochure                     got  2 pages  want  1
    60_page_border                           got  2 pages  want  1
    Account_Opening_Form_Fillable_filled     got 11 pages  want  9
    Prakashan_Print_Fidelity_Handbook        got 11 pages  want 10
    itr-computation-with-slab-table          got  2 pages  want  1

**OVERLAP: 0.** Not one document appears in both sets.

## What `page_count_refused` actually means

`gverify.py:511` writes it when Google renders the `.docx` onto a different number of pages than the
PDF has. Its own comment at line 214 calls it "a refusal, not a result" - a pixel score against the
wrong page count means nothing, so the document is not scored.

That is why it looked like the OCR case: both are 8 documents, both are "not measured". But the causes
are unrelated.

## And it is the defect the user named first

Every one of the 8 has Google producing MORE pages than the PDF:

    +2 pages   on 041122-Account_Opening_Form (9 -> 11)
    +2 pages   on Account_Opening_Form_Fillable_filled (9 -> 11)
    +1 page    on Prakashan_Print_Fidelity_Handbook (10 -> 11)
    +1 page    on each of the five 1-page documents (1 -> 2)

This is exactly "original pdf me kai me sirf 1 page hai jabki docs me 2 page hai". It is a LAYOUT
defect - content that fits on one page is being pushed onto a second - not a text-recognition defect.

## So the OCR work does not touch these

The Tesseract switch changed how text is READ from pages with no text layer. All 8 `page_count_refused`
documents have a text layer, so they never reach OCR at all. Fixing OCR cannot move their page count.

## What would actually fix them

The page count is decided by how much vertical space the `.docx` content occupies in Google's renderer.
That is the row-height / paragraph-spacing work already in the fixer's queue:

    `w:trHeight` is snapped to a 0.75 pt grid by Google
    a row's own rule is charged ON TOP of `w:trHeight`
    an exact line box is charged 23/24 of its height
    `w:before` is charged 1:1 and is dropped at page top after a hard break

Any of those being slightly generous across 40 rows is a whole extra page. That is the mechanism, and
it is measured - it is not an OCR question.

## Status

Verification only. Nothing changed. The 8 are recorded as a LAYOUT defect with their page deltas, and
they belong to the fixer's existing row-height work, not to the OCR path.
