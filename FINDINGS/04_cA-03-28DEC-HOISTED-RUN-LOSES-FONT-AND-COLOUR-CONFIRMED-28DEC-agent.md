# 04_cA-03 - does the hoisted Run lose its face and colour?

**28 Dec 2026 · sub-agent 04_cA-03 · read-only, from DocxWriter.java, the v2 patch and verify_google.py**

1. **Confirmed.** `hoistTxbx` builds `new PdfToWord.Run(text, false, false, size)`; the 4-arg
   constructor delegates to `this(text,bold,italic,sizePt,"",-1)` (PdfToWord.java:91-93), and
   `runXml` writes `w:rFonts` only when `run.font` is non-empty and `w:color` only when
   `run.color >= 0`. So the hoisted run emits neither.
   `53_embedded_faces` reads the .docx faces (`docx_faces`, verify_google.py:5187) and fails a
   family whose share falls below SHARE_FLOOR 0.25 (:2253) - the hoisted characters move to the
   default face, which is exactly what it measures. `34b_span_colour_match` (:3616) compares each
   source span's colour with its Google render; a hoisted run at Automatic black fails wherever the
   box text was coloured.
2. **The fix:** read `<w:rFonts w:ascii="X">` and `<w:color w:val="XXXXXX">` from the box's own
   `inner` XML and build the Run with `(text, false, false, size, face, colour)`.
   `inner` is built by `lineParagraph` (DocxWriter.java:6567) via `runXml`, so it carries them only
   when the source declared them - an undeclared face/colour stays absent, which is the
   HEAD-equivalent behaviour.
3. **Would it restore the checks?** Probably: the share comes back to HEAD's. Risk: `inner` may hold
   several `w:r` of different faces/colours and `txbxText` flattens them into one string, so one of
   the two is still lost on a mixed line.

**Measured after this answer (fixer, v3):** the change was built and the two documents re-measured
in Google - 400_comic_page_speech_bubbles 35/42 -> 35/42 (the two losses gone) and
legal-lineno-table-04 39/47 -> 39/47 (the loss gone). Confirmed.
