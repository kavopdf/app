# The Tesseract sidecar writes the same format ConvertAll already reads - verified

The switch changed the OCR engine. It must not change the contract with the harness, or every scan
would convert to an empty file again - silently, exactly the way it did before.

## The contract

`ConvertAll.java:39` - `sidecarHook(File pdf)`:

    looks for `<name>.ocr.json` beside the PDF
    finds the first `[` and the last `]` in the file
    parses the array as JSON strings, handling escapes
    a null entry means "no text for this page", so an unreadable page is still reported rather than
    silently invented

So the file must be `{"pages": ["text of page 1", ...]}` with newlines escaped as `\n`.

## What the patched sidecar actually wrote

    raw starts:  {"pages": ["SUNRISE ENGINEERING WORKS\n\n
    json.load:   1 page, page 0 = 536 chars
    newlines:    22 preserved
    escaped:     True

Same key, same array-of-strings, escapes correct. **The contract is unchanged** - only the engine that
produces the text changed.

## Why this matters more than it looks

`ConvertAll.java` carries a comment about a bug here that was already fixed once:

    A JSON ESCAPE IS NOT THE LETTER AFTER THE BACKSLASH. This appended `c` verbatim, so
    "Dear Sir,\nI am writing" arrived as "Dear Sir,nI am writing" - measured 03 Dec on
    hand-note-ruled-01 ... Every newline the OCR produced became a literal `n`, which turns a
    paragraph into one line of noise.

Tesseract produces MORE newlines than rapidocr did (it returns line-separated text), so this contract
is now exercised harder, not less. The check above confirms the escapes are correct in the file the
patched sidecar writes.

## Status

Verification only, nothing changed in this run. The full chain is now:

    ocr-sidecar.py      Tesseract 150 dpi + 300 dpi fallback    630142d
    pod-prep.sh         installs tesserocr, fetches traineddata  981d3ad
    sidecar format      {"pages": [...]} unchanged, verified here
    ConvertAll          reads it, engine untouched

Still open: run the 8 documents through ConvertAll once the engine jars are available, and confirm the
`.txt` comes out with the footer present.
