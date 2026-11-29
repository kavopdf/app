# Can a locally-built .docx reach Google Docs render + the 42 checks without an s3key?

**Answer: YES — conditionally.** No `s3key` appears anywhere on the render path the repo uses today.
The key is only demanded by one upload shape (`file_to_upload={...s3key}`), and the repo has two routes
that avoid it. One of them is proven end to end on 29 Nov 2026. The condition is that the run may
publish the .docx bytes at a public HTTPS URL (a commit-pinned `probe-docx` branch) — the only thing
that route costs.

Repo at time of reading: `git clone --depth 1 https://github.com/kavopdf/app`, engine fingerprint not
re-derived (no build run; this was a read-only audit).

## The four steps, with the tool names the repo actually calls

Route B — probe branch + server-side fetch (`tools/p2w-bench/probe-docx.sh`, committed on `main`):

1. **Upload/stage.** `gh api --method PUT repos/<repo>/contents/probe-docx/<name>-<content8>.docx`
   — `probe-docx.sh:177`; URL pinned to the *commit* sha, never the branch — `probe-docx.sh:180`.
   Then `GOOGLEDRIVE_UPLOAD_FROM_URL(name=…, mime_type="application/vnd.google-apps.document",
   parent_folder_id=…, source_url=…)` — `probe-docx.sh:244-245`, same call in `gh-to-drive.py:59-63`.
   Folder checked first with `GOOGLEDRIVE_GET_FILE_METADATA` — `probe-docx.sh:222`.
2. **Convert.** Not a separate call: `mime_type=application/vnd.google-apps.document` converts on
   arrival (`probe-docx.sh:244`; `gh-to-drive.py:62`). On the s3key route the equivalent is
   `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document")` — `gverify.py:29-30`.
3. **Export.** `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<doc id>,
   mimeType="application/pdf")` — `probe-docx.sh:254`, `gverify.py:31`.
4. **Download.** No separate call: the export returns `artifacts[0].workspace_path`, already on disk —
   copied at `probe-docx.sh:259-262`; parsed by `gverify.py:325` (`download_source()`, which accepts a
   local path, an s3url, or the whole JSON result). Then `verify_google.py <src.pdf> <render.pdf>
   --docx <local .docx> --json <out>` — `probe-docx.sh:277`, `gverify.py:473-474`.

Route A — no upload at all, when the bytes are already in Drive: `GOOGLEDRIVE_FIND_FILE` →
`GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=…, mimeType="application/vnd.google-apps.document")` →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` — `refresh-google.py:53-54, 81, 91, 99`. This converts a
.docx already in the Drive folder; it renders *those* bytes, not the ones you just built.

## Where the s3key requirement actually comes from

It is one argument on one upload shape, not a property of Drive:

    gverify.py:30   parents=[<folder>], file_to_upload={name,mimetype,s3key})
    gverify.py:19-20  upload(path="/scratch/output/<probe>.docx",
                              tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")

The `s3key` is minted by the **platform** `upload` tool (`gverify.py:18-20`), which stages a *saved*
path (`/scratch/output`), not a `/scratch/work` file; a raw local path in `file_to_upload.s3key` fails
`The file key does not belong to this project or session` (`gh-to-drive.py:5-6`;
`AUTOMATION-THE-GOOGLE-LOOP.md:42-48`). `refresh-google.py:20-22` states the same rule and lists
`UPLOAD_FROM_URL` as the automatic alternative.

**`verify_google.py` itself never uploads anything.** `--docx` is parsed as a plain local path —
`verify_google.py:6691-6692` — and the file is read from disk by the docx-side checks; the module
contains no Drive call. So the s3key requirement is confined to step 1, and step 1 has an alternative.

## Cheapest working path, and the evidence it works

`bash tools/p2w-bench/pod-prep.sh` once, then `bash tools/p2w-bench/probe-docx.sh <name>` (or
`--docx <path>` to score a file you already built). Five steps, one command, no s3key, no human.
Measured 29 Nov on `320_balance_sheet_statutory`: published at commit `eb8700dd…`, converted by
`GOOGLEDRIVE_UPLOAD_FROM_URL`, exported, scored **46/47 in Google in 20 s cold / 16 s warm**, and the
result reproduced the stored corpus record to the digit — `FINDINGS/PROBE-DOCX-LOCAL-DOCX-SCORED-IN-GOOGLE-29NOV.md`
§3-4. The `probe-docx` branch exists and holds 85 content-addressed probe .docx (read via `gh api`,
latest commit 2026-11-29T11:30Z), so the route has been exercised, not just written down.
Where the local build reproduces the committed bytes (`benchmarks/DOCX-HASHES.json` over
`word/document.xml`), Route A is one call shorter and creates nothing — but it only measures the Drive
copy, and `FINDINGS/60_tB-01-…-28NOV` found one of two documents *not* matching its manifest.

## What is unproven

- **The denominator is 47, not 42.** `python3 verify_google.py --list-checks | wc -l` = 47 on this tree;
  the stored corpus rows carry `total: 42`. A fresh "after" number is out of 47 and is not comparable to
  the 42-check store without the ratchet's `--recut` (`FINDINGS/60_tB-01-…-28NOV` §1).
- **>5 MB .docx through `UPLOAD_FROM_URL`** is not measured — no corpus document that large was tried
  (`FINDINGS/PROBE-DOCX-LOCAL-DOCX-SCORED-IN-GOOGLE-29NOV.md` §8).
- **`upload(path=/scratch/output)` from a delegated run** is documented but not reachable from a
  sub-agent (`tool_call(name="upload")` → `TOOL_NOT_FOUND`, `probe-docx.sh:16-18`); only the parent that
  owns `/scratch/output` can use Route A-with-s3key.
- **Exposure:** the probe route publishes one corpus .docx per measurement on a public branch — the
  cost `BLOCKERS.md:30` recorded, unchanged.
- **Not re-measured here.** This audit ran no build, no Drive call and no push; every number above is
  quoted from a repo record, and the route's proof is that record, not a run of mine.
