# End to end: 8 of 8 scans convert, and the footer is IN the .txt

The last open item was whether the switch survives the full path - sidecar, ConvertAll, engine,
`.txt`. It does.

## The run

    java -cp "out:libs/*.jar:libs/aar/classes.jar" ConvertAll /tmp/scans /tmp/ocrout
    done: 8 files, 0 failed

    hand-note-mixed-03      528 chars   footer present
    hand-note-plain-02      505 chars
    hand-note-ruled-01      437 chars
    hand-note-stamp-04      222 chars
    scan-form-clean-05      684 chars
    scan-form-shadow-06     477 chars
    scan-receipt-07         909 chars
    scan-tilted-08          741 chars

Eight of eight, no failures, no empty files.

## The footer, in the .txt

    Regd. Office : 7 Shivaji Nagar, Aurangabad | This is @ computer generated reference number.

That line was **completely absent** under rapidocr. It is the registered-office address and the
"computer generated reference number" notice on a business letter - exactly the content the tool must
never lose.

## The head of the same .txt

    SUNRISE ENGINEERING WORKS
    Plot 14, MIDC Phase Il, Aurangabad 431 136 | GSTIN 27ABLFS4821K1Z9
    Ref : SEW/PUR/2026/114 Date : 02-12-2026
    The material against the above order was received today in good condition, However two of
    We are keeping them aside in the store. Kindly replace them by Monday so that fabrication
    For Sunrise Engineering Works

Compare with what rapidocr produced:

    SUNRISEENGINEERINGWORKS
    ...|GSTIN 27ABLFS4821K1Z9
    Ref:SEW/PUR/2026/114
    Date:02-12-2026

The heading is three words again, the colons have their spaces back, and the footer exists.

## The remaining errors, recorded not hidden

    "Phase Il"      capital I read as lowercase l
    "This is @"     the article "a" read as @
    "condition,"    a full stop read as a comma
    "oa" / "Tt"     two stray lines where the signature squiggle is - the OCR reading a drawing as text

The last one is new information: Tesseract tries to read the hand-drawn signature and emits two junk
lines. rapidocr skipped it silently. Neither is right; the drawn-path work (#3 in the queue) is what
should decide whether a stroke is a signature or a character.

## A build note that cost time and is worth recording

`ConvertAll` needs `libs/aar/classes.jar` on the classpath as well as `libs/*.jar`. With only
`libs/*.jar` it dies with `NoClassDefFoundError` before converting anything. The working classpath is:

    out:$(ls libs/*.jar libs/aar/*.jar | tr '\n' ':')

## Status

The OCR switch is complete and verified end to end. Nothing else changed in this run.

What remains on the OCR path: the four errors above, and the 9 joined tokens on scan-receipt-07 -
all small, all measurable, none of them lost content.
