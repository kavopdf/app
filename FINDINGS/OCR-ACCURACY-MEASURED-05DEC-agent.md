# rapidocr measured on the 8 scans: it runs, the content is there, 2.3% of tokens are joined

The question was whether the OCR the automation uses is actually working and accurate. Measured, not
assumed.

## What was run

    pip install rapidocr_onnxruntime
    bash tools/p2w-bench/corpus-fetch.sh            -> 244 PDFs, 0 missing
    python3 tools/p2w-bench/ocr-sidecar.py /tmp/scans
    -> ocr-sidecar: 8 written, 0 skipped

Nine documents have no text layer (text=0, one image). Eight are the hand-note and scan set. All eight
produced a sidecar.

## What the output looks like

`hand-note-mixed-03`:

    SUNRISEENGINEERINGWORKS
    Plot 14, MIDC Phase II, Aurangabad 431 136|GSTIN 27ABLFS4821K1Z9
    Ref:SEW/PUR/2026/114
    Date:02-12-2026

`hand-note-plain-02`:

    To
    The Manager,
    Sagar Traders, Nashik
    Sub : Request for extension of credit period

Every field a reader needs is there: the GSTIN is a well-formed 15-character value, the reference
number, the date, the amounts, the addressee, the subject line.

## The defect, measured

Token-level: a token of 14+ letters with no separator inside it is a joined word.

    doc                        tokens  joined    pct
    hand-note-mixed-03             61       2   3.3%
    hand-note-plain-02             93       1   1.1%
    hand-note-ruled-01             72       1   1.4%
    hand-note-stamp-04             47       1   2.1%
    scan-form-clean-05             73       2   2.7%
    scan-form-shadow-06            65       3   4.6%
    scan-receipt-07                51       0   0.0%
    scan-tilted-08                 95       3   3.2%
    TOTAL                         557      13   2.3%

    SUNRISEENGINEERINGWORKS   Mondaysothatfabrication   PrakashDeshmukh

**2.3% of tokens - 13 of 557.** Much lower than the single sample I had seen earlier suggested; that
one line was not representative.

## What this proves, and what it does not

PROVEN: the OCR runs, it is wired, it produces real content on all eight documents, and 97.7% of its
tokens are cleanly separated.

NOT PROVEN: that the recognised characters are correct. This metric counts word separation, not
character accuracy. `received on 2y November` may be `25` or `2nd` - the token metric cannot see that.
A true accuracy number needs the page images read against the text, and that has not been done.

## Why 2.3% still matters

The `.txt` is a position grid. A joined word is one token where there should be three, so every later
word on that line shifts left by the missing separators. `SUNRISEENGINEERINGWORKS` is 23 characters
where `SUNRISE ENGINEERING WORKS` is 25 - so the rest of that line lands two columns early.

So this is not cosmetic. It is the same class as the ruler defect: the content is right, the position
is not.

## The one change worth trying next

rapidocr returns boxes per recognised line. A line's own words can be split by looking for gaps inside
the returned text using the box width and the character count - the same arithmetic the `.txt` writer
already does. That would fix the 2.3% without a new dependency.

Before that, measure character accuracy against the images. Nothing changed in this run; this is a
measurement only.
