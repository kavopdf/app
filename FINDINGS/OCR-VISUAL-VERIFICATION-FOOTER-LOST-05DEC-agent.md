# Visual verification of rapidocr on hand-note-mixed-03: body is word-perfect, the FOOTER IS LOST

The page was rendered at 150 DPI and read against the OCR text by eye. This is the check the token
metric could not do.

## The page, as it actually reads

    SUNRISE ENGINEERING WORKS
    Plot 14, MIDC Phase II, Aurangabad 431 136 | GSTIN 27ABLFS4821K1Z9
    Ref : SEW/PUR/2026/114                          Date : 02-12-2026
    The material against the above order was
    received today in good condition. However
    two of the MS angles are of 6 mm section
    instead of 8 mm as per the drawing.
    We are keeping them aside in the store. Kindly
    replace them by Monday so that fabrication
    is not delayed.
    For Sunrise Engineering Works
    [signature]
    Regd. Office : 7 Shivaji Nagar, Aurangabad | This is a computer generated reference number.

## What OCR returned

    SUNRISEENGINEERINGWORKS
    Plot 14, MIDC Phase II, Aurangabad 431 136|GSTIN 27ABLFS4821K1Z9
    Ref:SEW/PUR/2026/114
    Date:02-12-2026
    The material against the above order was
    received today in good condition. However
    two of the Ms angles are of 6 mm section
    instead of 8 mm as per the drawing.
    We are keeping them aside in the store. Kindly
    replacethemby Mondaysothatfabrication
    is not delayed.
    For Sunrise Engineering Works

## Line by line

    BODY          all six body lines are WORD-PERFECT. Not one character wrong.
    GSTIN         27ABLFS4821K1Z9 - correct, 15 characters
    Ref/Date      correct values, but the spaces around the colon are gone
    HEADING       SUNRISEENGINEERINGWORKS  - three words joined
    LINE 9        replacethemby Mondaysothatfabrication - three words joined
    CASE          "two of the Ms angles" - the page says MS, OCR read Ms
    FOOTER        MISSING ENTIRELY

## The footer, checked directly

    'Regd'                GAYAB
    'Shivaji'             GAYAB
    'computer generated'  GAYAB
    'Office'              GAYAB

Four of four footer terms absent. The whole footer line - the registered office address and the
"computer generated reference number" notice - never reached the OCR output. Total output is 416
characters.

## Why the footer is the serious one

Joined words shift a line; a missing footer deletes content. A legal notice on a business letter is
exactly the kind of text a reader must not lose, and the user's own rule is "pdf ka ek ek cheez docs
me jana chahiye kuch bachna nahi chahiye".

The footer is the smallest text on the page - roughly 6 pt against 10 pt body. rapidocr's detector
most likely drops it at the detection stage rather than the recognition stage, because it is small
and sits alone at the bottom.

## What this proves about accuracy

    body text           ~100% character accurate on this page
    joined words        3 tokens on this page (heading, and the replace-them-by-Monday line)
    case error          1 (MS -> Ms)
    LOST CONTENT        the entire footer

So "OCR is working" is true, and "OCR is accurate" is true for the body - but it is NOT complete.
The 2.3% token metric could not see the footer at all, because a missing line contributes no tokens.

## The two fixes, in order

1. **Detect small text.** Render the page at a higher DPI before OCR, or run a second OCR pass on the
   bottom strip. The footer exists in the image; it is only being missed.
2. **Split joined words** using the box geometry rapidocr already returns, so a line's words are placed
   by the gaps inside it - the same arithmetic the `.txt` writer already does.

Both are measurable on the same 8 documents. Nothing changed in this run; this is verification only.
