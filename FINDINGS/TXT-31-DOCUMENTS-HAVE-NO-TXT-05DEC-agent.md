# 31 of 244 documents have no .txt at all - so the structure scan covers 213, not 244

Measured 05 Dec on a fresh corpus fetch.

    PDFs in the corpus   244
    .txt files present   213
    missing               31

Every number this pipeline prints for the .txt leg - the 219 clean, the 44 structure failures, the
row integrity percentage - is over 213 documents, not 244. Nothing anywhere says so.

## The 31, by name

    Prakashan_Print_Fidelity_Handbook      the 300-page handbook
    checkbox-acroform-08  checkbox-blank-05  checkbox-mixed-07  checkbox-ticked-06
    eq-display-02
    ... and 25 more, full list in the file this came from

## Why it matters

`txt-fresh.py --check` reported "the .txt corpus is current on engine f6dc0e8e - 244 documents".
It said 244. Only 213 exist. So the freshness check is counting the corpus, not the files.

`txt-structure.py --corpus` prints "213 measured, 33 fail". A reader sees 33 and assumes it is out
of 244. It is out of 213, and 31 documents were never asked.

## What has to happen

A .txt leg that cannot see 31 documents is not a measurement of the corpus. Either those 31 are
converted - and if a document cannot be converted, that is itself a defect to name - or the tools
must print "213 of 244" so nobody quotes a denominator they did not measure.

The two known cases that are NOT defects: Prakashan is the exempted 300-page document. The rest
need to be checked one by one before anyone claims they are unmeasurable.
