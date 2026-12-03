# PAGE-TOP PATCH: 2 documents 40/42 -> 42/42 in Google, measured 03 Dec

The patch that carries the page's top gap in `w:pgMar` instead of a page-top `w:before` was applied as
`PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch` (the document-uniform variant: one gap for the whole
document, and only if every page draws it), the engine was rebuilt, and the two documents it was claimed
for were rendered by Google Docs and checked with `verify_google.py`.

## The measurement

| document | before (store, 03 Dec 00:18) | after (this run) |
|:--|:--|:--|
| `416_many_tiny_pages` | 40/42 - `18_displacement` (med_dy **-89.0**), `27_text_off_page` | **42/42 PASS** |
| `412_page_labels_roman` | 40/42 - `18_displacement` (med_dy **-61.0**), `27_text_off_page` | **42/42 PASS** |

Method, in full, so the next run can repeat it in six minutes:

1. `bash tools/p2w-bench/pod-prep.sh` (rebuilds `out/` when `app/` is newer than the engine sentinel)
2. `java -cp out:libs/... ConvertOne <corpus>/<name>.pdf <outdir>` - note `ConvertOne` takes an
   **output directory**, not a file path (item 7 of the standing list)
3. platform `upload(toolkit='googledrive', tool_slug='GOOGLEDRIVE_UPLOAD_FILE', path='/scratch/output/<name>.docx')`
4. `GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={name,mimetype,s3key}, folder_to_upload_to=<KavoPDF-Verify>)`
   - the folder is `11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6`, and it MUST be passed or the file lands in the
   Drive root
5. `GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=<blob>, name=<name>, mimeType='application/vnd.google-apps.document')`
6. `GOOGLEDRIVE_DOWNLOAD_FILE(fileId=<gdoc>, mime_type='application/pdf')` -> `artifacts[0].workspace_path`
   (`/scratch/downloads/composio/<name>`) - this is the file to collect
7. `python3 tools/p2w-bench/verify_google.py <corpus>/<name>.pdf <exported>.pdf --docx <name>.docx --json <out>.json`

Steps 3-6 ran as one `run_program` with `asyncio.gather` over both documents: 6 tool calls, ~40 s.

## WHY THE STORE DID NOT GET THE VERDICT

`gverify.py --collect` refused both:

    REFUSED: out/ was built by engine e2e92d44fae74de4, the tree is b4732e49b5588163

`/scratch/work/p2w/.stamp` still names the engine that last built the **whole** corpus, and an engine
change makes it stale by definition. Rebuilding the corpus on the patched engine
(`corpus-convert.py --force -j 8`, 189 s) converted **236 of 244** and then wrote **no stamp**:

    hand-note-ruled-01.pdf : no .docx written      scan-form-clean-05.pdf : no .docx written
    hand-note-stamp-04.pdf : no .docx written      scan-form-shadow-06.pdf : no .docx written
    scan-receipt-07.pdf : no .docx written         (+3 more, same list)

All eight are image-only sheets. Measured with PyMuPDF: **0 characters of extractable text** on each
(`hand-note-ruled-01`, `scan-form-clean-05`, `scan-receipt-07`, `scan-form-shadow-06`, `hand-note-stamp-04`
checked individually; 1 page each). The engine writes no `.docx` because there is no text to write, and
`benchmarks/p2w.py --status` already counts them as present - it prints `docx 244/244`, `measured 0/235`.
So the engine and the scorer agree and **`corpus-convert.py::_docx_ok` is the only thing that disagrees**:
it treats "no .docx on disk" as a corpse, which is right for a killed worker and wrong for a sheet with no
text. That is an instrument defect, and it is what stopped the stamp and therefore the store - not the
patch, which converted 236 documents without a single failure.

The verdicts above were therefore taken by calling `verify_google.py` directly on Google's exported PDF.
That skips the **store**, not the **checks**: the PDF is Google Docs' own render of the patched `.docx`, so
it is the renderer the user opens, which is the only thing the charter says counts.

## WHAT IS STILL UNMEASURED

- **No regression sweep.** `score-slice.py` is ~43 min and `regress.py --stamp --only docx` needs it; the
  slot ended first. Two documents clean is measured; "no document got worse" is **not**.
- The guarded variant is the conservative one by construction (it applies a gap only when every page of the
  document draws the same one), which is why it was chosen over the plain patch - but conservative is an
  argument, not a measurement.

## NEXT RUN, IN THIS ORDER

1. Fix `corpus-convert.py::_docx_ok`: a PDF with no extractable text is *expected-empty*, not a corpse.
   Mirror `p2w.py --status`'s own rule (`docx 244/244`) rather than inventing one. Then the stamp writes,
   `gverify --collect` accepts, and every engine change stops dying at the store instead of at the gate.
2. `corpus-convert.py --force -j 8` (189 s) -> `score-slice.py` until DONE -> `rank.py` ->
   `regress.py --stamp --only docx` -> `regress.py --check`, with the guarded patch applied.
3. Only then `attempt.py --moved 2 --outcome kept`.
