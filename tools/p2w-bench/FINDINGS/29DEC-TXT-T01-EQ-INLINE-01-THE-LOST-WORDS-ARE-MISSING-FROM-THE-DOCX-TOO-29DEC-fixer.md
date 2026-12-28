# 29 Dec — the .txt failure `eq-inline-01` is NOT a TxtWriter defect: the words are missing from the .docx too

While the slot's 18_displacement attempt was being measured, the .txt half was checked because it is
the one product at 242 of 244 and its last two failures are both `t01_word_accuracy`.

`verify_txt.py /scratch/work/p2w/corpus/eq-inline-01.pdf /scratch/work/p2w/out/eq-inline-01.txt`
reads **8/9, t01_word_accuracy source=100 txt=92.3** — 19 of 248 source words lost.

The lost words: `is, =, so, a, 3πr3, +, 1, 2at2., u2, 2as,, which, 2mv2,, s−2., sti, Us, 2kx2., m/k, er`.

**They are not in the .docx either.** `word/document.xml` of the same build carries
`...Eliminating t between the two relations gives v22convenient when the time is not measured
directly.` — the whole tail `= u2 + 2as, which is` of the source line is absent, and `which is`
appears nowhere in the document. The source line (PyMuPDF, y=167) is one line of spans:

    CMR8 '2' CMMI10 'at' CMR8 '2' F34 '. Eliminating t between the two relations gives '
    CMMI10 'v' CMR8 '2' CMR10 ' =' CMMI10 ' ' CMMI10 'u' CMR8 '2' CMR10 ' + 2'
    CMMI10 'as' F34 ', which is'

So the loss happens in `PdfToWord`'s run collection, before either writer runs — the same text is
missing from both products. `TxtWriter.Floats.splice()` does not truncate (it only inserts or
appends), so the .txt writer is not the place to fix this.

**Next run:** find where `PdfToWord` drops the tail of that line (a run boundary after the CMR8
superscript `2` on `v`), fix it in the model, and measure the FULL corpus on both renderers — a
model change moves the .docx, so the Google leg is required, not only `regress-txt-gate.sh`.
This finding was NOT built this run: no change, no measurement.
