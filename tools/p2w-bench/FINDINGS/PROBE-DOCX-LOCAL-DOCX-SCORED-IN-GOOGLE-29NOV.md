# A locally built .docx CAN be scored in Google, in the slot, in about 20 seconds

**Answer to pending row 7 / BLOCKERS.md "2026-11-28 12:15": YES.** A .docx the engine has just written
can be put through Google Docs and scored in the same slot it was built, with no s3key, no human step and
no LibreOffice anywhere in the path. Measured end to end on `320_balance_sheet_statutory` on 29 Nov:
**46/47 in Google, 20 s cold / 16 s warm**, and the number reproduces the stored corpus record exactly.

The route is `tools/p2w-bench/probe-docx.sh`. One command:

    bash tools/p2w-bench/probe-docx.sh 320_balance_sheet_statutory

---

## 1. Where the s3key actually is - read from the code, not guessed

**`verify_google.py --docx` never uploads anything.** It parses the argument as a plain local path

    tools/p2w-bench/verify_google.py:6691    if "--docx" in argv:
    tools/p2w-bench/verify_google.py:6692        docx_path = argv[argv.index("--docx") + 1]

and the path is read locally by `docx_image_dpi` (:1410, check 54), `docx_rot_anchors` (:1479, check 35),
`docx_faces` (:2154, check 53) and `docx_flat` (:1731, check 50). The file contains no Drive call at all -
`grep -n "GOOGLEDRIVE\|drive\|upload" verify_google.py` returns nothing. The PDF it scores is the one
Google exported; the .docx only has to be readable on disk.

**The s3key is one step upstream, in staging.** `gverify.py`'s own docstring states the loop it cannot make
itself (`gverify.py:29-41`), and `stage()` is at `:263`:

    a. cp <stage output> /scratch/output/<probe>.docx          # a SAVED location, or `upload` refuses
       upload(path="/scratch/output/<probe>.docx",
              tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")   -> s3key
    b. GOOGLEDRIVE_CREATE_FILE(name=..., mimeType="application/vnd.google-apps.document",
                               parents=[<folder>], file_to_upload={name, mimetype, s3key})

So the function that needs an s3key is **`gverify.py` step (b), `GOOGLEDRIVE_CREATE_FILE`, fed by the
platform `upload` tool in step (a)**. `probe.py:drive_create()` is the other caller and tries the same
s3key op first.

## 2. A local file cannot be uploaded directly - measured, both halves

    GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={name, mimetype, s3key="/scratch/work/.../320_...docx"},
                            folder_to_upload_to=<folder>)
      -> GOOGLEDRIVE_UPLOAD_FILE: The connected-service operation returned an error: IO error occurred
         while retrieving or processing file content: Apollo files API
         /api/v3/mercury_lwglhqij/files/download returned HTTP 403: The file key does not belong to this
         project or session. The file with s3key
         '/scratch/work/p2w/probe-docx/320_balance_sheet_statutory.docx' belongs to another project or
         session; use a file uploaded by this project.

    GOOGLEDRIVE_CREATE_FILE(name=..., mimeType=google-apps.document, parents=[<folder>],
                            file_to_upload={... s3key="/scratch/work/.../320_...docx"})
      -> the identical 403.

**And the tool that would mint an s3key from a local path is not bound to this sandbox.**
`GVERIFY-BRIEF.md:29` names it: the platform `upload` tool, "a platform tool, NOT importable". Called as
`tool_call(name="upload", arguments={path, tool_slug, toolkit})` it returns

    {"name":"upload","ok":false,"error":"'upload' is not available.","error_type":"TOOL_NOT_FOUND"}

`GOOGLEDRIVE_CREATE_FILE_FROM_TEXT` exists but makes a Doc from *text*, which throws away every construct
the checks read - it is not a route to a score. **So there is no direct path from a local file to Drive in
this sandbox, and no way to mint the key the direct path would need.** That half of the blocker is real
and is now measured rather than assumed.

## 3. The probe-branch route - this is the one that works

Publish the bytes at a public URL and let Drive fetch them. `GOOGLEDRIVE_UPLOAD_FROM_URL` takes
`source_url` + `mime_type="application/vnd.google-apps.document"` and converts on arrival. No s3key
appears anywhere in the path. The exact steps `probe-docx.sh` runs:

    # 1. build the .docx with the engine (ConvertOne, the same classpath corpus-convert.py uses)
    cd tools/engine-verify
    /scratch/work/.p2w-jdk/jdk/bin/java \
      -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
      ConvertOne /scratch/work/p2w/corpus/<name>.pdf /scratch/work/p2w/probe-docx

    # 2. publish it on the dedicated public branch probe-docx (created from main's head if absent)
    gh api --method POST repos/kavopdf/app/git/refs -f ref=refs/heads/probe-docx -f sha=<main sha>
    gh api --method PUT  repos/kavopdf/app/contents/probe-docx/<name>-<content8>.docx --input payload.json
    # -> URL pinned to the COMMIT sha, never to the branch name:
    #    https://raw.githubusercontent.com/kavopdf/app/<commit>/probe-docx/<name>-<content8>.docx

    # 3. Drive fetches the URL and converts it into a Google Doc, in the verify SUBFOLDER
    GOOGLEDRIVE_UPLOAD_FROM_URL(name="<name>__probe-<content8>", mime_type="application/vnd.google-apps.document",
                                parent_folder_id="1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij",
                                source_url=<the pinned URL>)

    # 4. export the render Google actually made
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<doc id>, mimeType="application/pdf")

    # 5. score it
    python3 tools/p2w-bench/verify_google.py /scratch/work/p2w/corpus/<name>.pdf \
        /scratch/work/p2w/probe-docx/<name>.google.pdf \
        --docx /scratch/work/p2w/probe-docx/<name>.docx --json <name>.json

Three details that are load-bearing:

* **The URL is pinned to the commit sha.** A branch URL can serve the previous bytes for a path while the
  CDN catches up, and a stale render looks exactly like a layout result. The commit sha cannot.
* **The folder is verified before the upload.** `GOOGLEDRIVE_UPLOAD_FROM_URL`'s own description says an
  invalid parent "silently falls back to Drive root". The script reads the folder by ID with
  `GOOGLEDRIVE_GET_FILE_METADATA` and refuses unless `mimeType == application/vnd.google-apps.folder`.
  Measured: the verify subfolder is **`KavoPDF-Test-Outputs`, id `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`,
  whose own parent is My Drive** - so nothing this path creates is in the root, and nothing this path
  creates is outside that one folder. (A name query cannot check a folder by id: the Drive query language
  has no `id =` term, so `name = '<folder id>'` matches nothing. That cost one call to find.)
* **The Doc name carries a content hash** - `<name>__probe-<content8>` - so a probe render can never
  collide with the corpus Doc of the same name already sitting in that folder, and `refresh-google.py`
  can never be handed two files with one name.

## 4. The proof: `320_balance_sheet_statutory`, measured

    build    320_balance_sheet_statutory   pages=1  paragraphs=7
    docx     /scratch/work/p2w/probe-docx/320_balance_sheet_statutory.docx  (8446 bytes, content 7a98fb6d)
    branch   probe-docx
    commit   eb8700dd88b3ac6a0d64dd14585c0d85258fb03e
    url      https://raw.githubusercontent.com/kavopdf/app/eb8700dd.../probe-docx/320_balance_sheet_statutory-7a98fb6d.docx
    fetch    HEAD 8446 bytes, public
    folder   KavoPDF-Test-Outputs (1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij)
    doc      13qAPqr541-y-sgpoqsGEcbi7ERz4rq-PPM96RsFQ_ZI  (Google Doc, converted on arrival)
    export   /scratch/work/p2w/probe-docx/320_balance_sheet_statutory.google.pdf (139324 bytes)

      GOOGLE   46/47 FAIL
          18_displacement              source=0        render=1
    took     20s

**The control, and it is the important half.** `benchmarks/gverify/320_balance_sheet_statutory.json`
already holds the corpus measurement of the same document on the same engine (`f4ce54f257d15f1c`,
2026-11-29T01:16:39):

    "passed": 46, "total": 47, "failed": ["18_displacement"]

**Identical, to the digit.** So the probe render is not merely *a* Google number - it is the same number
the corpus Doc of that document produces, which is what makes it usable as an after-number for a patched
.docx. A second run of the script reused the same Doc and returned 46/47 again in 16 s.

## 5. A .docx is content-stable and byte-unstable - so the key is content

Two builds of one document from one engine gave `sha256 50386284…` and `a691610e…`, and
`diff -rq` on the two unpacked trees reported **no difference at all**: the .docx is a zip and the entry
mtimes move. A Doc name keyed on the file hash would therefore mint a new Doc per build and the reuse
branch would never fire. `probe-docx.sh` keys on a sha256 over the sorted unpacked entries instead
(`content8`), and prints the file hash alongside for provenance. Measured: second run printed
`doc  reusing 13qAPqr5… (this content hash already has a Doc)`.

## 6. What it leaves behind, and what it never does

* **Never deletes.** Not the branch, not the commit, not the Drive Doc. `gverify.py`'s rule is that the Doc
  is deleted after each document; this run's own rules forbid deleting anything, so the Doc is **kept** and
  its id is printed. The cost is one Doc per distinct content hash in `KavoPDF-Test-Outputs`, and one
  `.docx` per distinct content hash on `probe-docx`. Both are named for the content, so neither can be
  mistaken for a corpus file.
* **Never pushes to main, never force-pushes.** `gh api contents PUT` adds a commit to `probe-docx` and
  nothing else. If the branch is absent it is created from main's head.
* **No secrets.** The only credential is the repo's own attached git/gh authentication; nothing is written
  into the tree.
* **The 5 MB ceiling does not apply.** That is `GOOGLEDRIVE_UPLOAD_FILE`'s limit; `UPLOAD_FROM_URL` fetches
  server-side. `320` is 8446 bytes, so this is not measured on a large document - see §8.

## 7. Using it

    bash tools/p2w-bench/pod-prep.sh                       # once per pod: corpus + JDK + engine
    bash tools/p2w-bench/probe-docx.sh <name>              # build, publish, upload, export, score
    bash tools/p2w-bench/probe-docx.sh <name> --docx <path>  # score a .docx you already have

Exit 0 means *measured* - a FAIL is a number. Exit 1 is a named failing step. The per-check record lands
at `/scratch/work/p2w/probe-docx/<name>.json`.

## 8. What this file does not claim

* **The 5 MB ceiling on `UPLOAD_FROM_URL` is not measured** - no corpus document that large was tried.
* **The `share@5px` unit is not produced here.** `verify_google.py`'s 47 checks *name* a defect; they do not
  *size* one (`INSTRUMENT.md`, "Retired as a measurement"). `probe.py` adds `share@5px` on the Google PDF
  and this script does not; a run that needs the sizing unit should call `probe.py`, which now has a
  working route underneath it.
* **`upload(path=...)` from `/scratch/output` was not re-tested.** It is documented as working in a parent
  run (`GVERIFY-BRIEF.md:29`, `AUTOMATION-THE-GOOGLE-LOOP.md`), but the tool is not bound to this sandbox,
  and `/scratch/output` is not writable for a throwaway test here (`/scratch/downloads` refuses `mkdir`).
  If a future run *does* have `upload`, that route is one call shorter than this one and should be used.
* **This script and this finding are committed on `probe-docx`, not on `main`** - this run was forbidden to
  push to `main` while another run holds the fixer slot. A fixer should cherry-pick both when the slot is
  free; nothing here modifies `app/` or any fixer instrument.
