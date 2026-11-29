# The s3 staging key is good for exactly ONE create call per program run

Measured 29 Nov 2026, gverify cron, engine f4ce54f257d15f1c.

`upload(path=..., tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")` stages the .docx and
returns an `s3key`. `GOOGLEDRIVE_CREATE_FILE` then reads it. What the brief does not say, and what cost
this run four batches, is that the key survives across turns but NOT across a second create in the
same `run_program`.

## What was measured

    one upload, then one create in one program                     works
    one upload, then the create retried inside that program        works (the first attempt can fail
                                                                   transiently and the second succeed)
    ten uploads, then ten creates in one program                   all ten fail
                                                                   "Failed to retrieve uploaded file content"
    two uploads, then two creates gathered with asyncio.gather     both fail
    the same key, reused minutes later in its own program          works

So the key is not short-lived and not per-turn. It is per *create call*: a program that issues more
than one create reads a staging area that is already spent. `asyncio.gather` over the creates is the
worst case, because both read it at once.

## The rule for the next run

    one run_program per document: create -> export -> gverify.py --collect

Uploads can be staged ahead of time (the keys keep), so the loop is: upload N documents one tool call
each, then N single-document programs. Parallelising the creates is what fails, not the uploads.

## What this costs

One document is two calls - the upload and the program - and that is the whole pace of the cron.
Measured this run: 214 corpus .docx built in four `corpus-slice.py` passes, then the Google count moved
from the 58 `stage.py` printed at the start to 77, and `--lo-stale` took the LibreOffice half from the
40 the matrix printed to 51 of 206 pairs.
