# The gate can tell a document it did not touch — and until today it could not

**11 Dec 2026 · fixer slot · infrastructure · landed**

## The defect, in one measurement

`FINDINGS/11DEC-ONE-GOOGLE-REFUSAL-CLEARED-BY-A-GAP-AND-THE-GATE-REFUSES-ON-UNCHANGED-BYTES-relay.md`
records it exactly: the cell-gap arm was built, converted 244/244, and `regress.py --check` refused
it on four documents —

```
scan-tilted-08        0.17 -> 0.23
scan-form-shadow-06   0.84 -> 0.90
scan-form-clean-05    1.06 -> 1.39
hand-note-ruled-01   13.88 -> 14.23
```

— whose zip entries were byte-identical between the HEAD build and the arm's build. `diff -rq` over
the unpacked parts printed nothing. A document whose bytes this change did not touch cannot have been
made worse by this change; the movement is the instrument between two LibreOffice runs.

`benchmarks/DOCX-CHANGED.json` is the artefact that would have said so, and it was from 29 Nov
(129 changed of 214) with no engine stamp on it. A stale list cannot be trusted, so there was nothing
the gate could use, and the rule it needed did not exist.

## What changed, in three files

**1. `docx-content-changed.py --write` now stamps the list with the engine that made the build.**

The stamp is read from `/scratch/work/p2w/.stamp` — the conversion's own record of which engine
produced `out/` — and NOT from the tree's fingerprint. Reading the tree would stamp a STALE build
with the NEW engine's hash, and the gate would then trust a list describing documents this engine
never wrote. The write is refused outright when the build engine and the tree engine disagree.

It also refuses to write an all-unchanged list. `--record` must capture the PREVIOUS build; a run
that records and then writes on the same build gets `pre == h`, every document reads unchanged, and
the gate would excuse the whole corpus from the table clauses. That is the largest hole this
artefact could open, and nothing needs excusing when nothing moved.

**2. `regress.py` has one new rule, and it is narrow.**

    a document is excused from the two TABLE clauses only when this build produced a .docx whose
    content hash equals the previous build's

Three things keep it from becoming a licence:

* the list must carry the engine stamp of the build it describes, and it must equal the engine in
  the tree — a stale artefact excuses nothing, and the gate prints that it cannot use it;
* it excuses the two TABLE clauses and nothing else. **A new Google refusal is never excused.** A
  refusal is a page the reader cannot open, and this rule was not written to trade one for a number;
* every excused row is PRINTED, with both numbers and the word `UNCHANGED-BYTES`. An unchanged
  document that moves is evidence about the instrument and it stays visible; the point is only that
  it cannot block a change it cannot have caused.

## Falsified before it was trusted

**A — a list with no engine stamp is refused, and the gate behaves exactly as before.**

```
  docx bytes : no usable changed-list (DOCX-CHANGED.json carries no engine stamp, so it cannot
               say which build it describes)
               a rise is judged as a regression, as before
  PASS - nothing got worse in both formats, and the table matches this engine.
```

This ran on the 29 Nov file that was in the tree, which is the real stale artefact.

**B — the rule fires only where the build says the bytes did not move.** Both arms measured this run
(`932ff8e1c888addc`, 165 of 244 moved; `6acb035943ed34f3`) were refused on 24 and 38 documents, every
one of which IS in their changed list. So the rule did not rescue a real regression, which is the
falsification that matters: a rule that excuses everything is the defect, not the fix.

```
  docx bytes : 243 of 243 .docx unchanged in this build (engine 318146e030145fdf, 0 of 244 moved)
  PASS - nothing got worse in both formats, and the table matches this engine.
```

**C — the list cannot be faked by recording on the build being judged.** `--record` then `--write`
on one build exits with "every document is unchanged since the snapshot - --record captured THIS
build, not the previous one".

## What this unlocks, and what it does not

It removes one whole class of false refusal from the gate: an instrument that moves a byte-identical
document can no longer block a change. It does NOT make any arm landable on its own — the two
cell-line-box arms were refused on real movement, and they are reverted.

## The Google measurement loop, which now has a written path

Every previous run that needed a Google verdict on a NEW build hit the same wall: `refresh-google.py`
converts what is already in the Drive folder, and nothing in the record said how a `.docx` gets
there. It does, and it is three calls:

```
upload(path=/scratch/output/<name>.docx, toolkit="googledrive",
       tool_slug="GOOGLEDRIVE_UPLOAD_FILE")            -> {"s3key": ...}
GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={name, mimetype, s3key}, folder_to_upload_to=<folder>)
GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=<that id>, name=<name>, mimeType="application/vnd.google-apps.document")
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<copy id>, mimeType="application/pdf")
```

Measured this run on 13 documents in one batch. Two constraints: the platform `upload` step takes a
path under `/scratch/output` (not `/scratch/work`), and the folder must be given or the file lands in
the Drive root. The scratch folder used is `p2w-measure-11dec`
(`1mU2YeAw9fccBKK2ebIt-92PVlHSRJQGP`) inside the verify folder — nothing was written to the root.
