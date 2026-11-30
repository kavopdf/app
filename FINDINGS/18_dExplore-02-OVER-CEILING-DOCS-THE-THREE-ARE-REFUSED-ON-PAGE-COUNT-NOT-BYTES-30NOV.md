# The three over-ceiling .docx: every mechanism the repo has, priced

Investigated on a fresh pod, 30 Nov. Repo `kavopdf/app` at `20719be` (read-only clone).
No Google Drive call was made. Nothing was deleted.

## 0. The files, measured

Built here with the engine as the repo builds it (`pod-prep.sh` -> `ConvertOne`, the same
classpath `corpus-convert.py` uses). Sizes are `os.path.getsize`, not estimates.

| document | source PDF | .docx | over 120 KiB (122,880 B) by |
|---|---|---|---|
| `041122-Account_Opening_Form` | 230,348 B | **154,267 B** | +31,387 B (+25.5%) |
| `Account_Opening_Form_Fillable_filled` | 488,906 B | **154,354 B** | +31,474 B (+25.6%) |
| `Prakashan_Print_Fidelity_Handbook` | 3,079,884 B | **4,283,372 B** | +4,160,492 B (34.9x) |

Conversion cost, measured: 20 s and 25 s for the two 154 KB documents (Prakashan built during
`pod-prep.sh`). Of the 109 documents built in this run, **exactly 3** exceed 120 KiB - the claim in
`FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:45-47` is exact for this
build. (All 214 were not built here; see "What was not measured".)

## 1. The ceiling: what the repo says, and what it measured

**There is no ceiling constant in the code.** No `MAX_BYTES`, no size filter in `gverify.py` - the
planner's "already filters those out" (`GVERIFY-BRIEF.md:104`) does not exist as code: `plan()` is
`[x for x in _names() if x not in _done()]`, no size term. The ceiling exists only as prose, and the
prose contradicts itself:

* `GVERIFY-BRIEF.md:104` - "the platform upload tool fails on files over **~120 KB**; the planner
  already filters those out".
* `GVERIFY-BRIEF.md:44` and `:80` - "**The upload also has a 5 MB ceiling per file.**"
* The bound tool's own schema, `GOOGLEDRIVE_UPLOAD_FILE`, `file_to_upload`:
  *"File to upload to Google Drive (**max 5MB**)."*
* `BLOCKERS.md:210` - measured 22 Nov: *"the platform upload tool accepted a **1.5 MB** .docx, so
  the '~120 KB' limit is wrong"*.
* `BLOCKERS.md:1629` - measured 27 Nov: *"The three documents the brief calls too large to upload
  (`Prakashan_Print_Fidelity_Handbook`, `magazine-2col-pullquote-spanning`,
  `newspaper-2col-fullwidth-headline`) uploaded and measured without error, so the size limit in
  `GVERIFY-BRIEF.md` is stale."*

So the only figure with a measurement behind it is **5 MB**, from the tool schema, with 1.5 MB
accepted and 4.28 MB accepted. **~120 KB is prose that two separate BLOCKERS rows already refute.**
I could not re-measure it: the platform `upload` tool is not bound to this sandbox
(`FINDINGS/PROBE-DOCX-LOCAL-DOCX-SCORED-IN-GOOGLE-29NOV.md` §2 records it returning
`TOOL_NOT_FOUND`), and this run was told not to call Drive.

**And the store already contradicts "cannot be measured by this path at all":** all three have
Google results, produced by the release-asset route in `refresh-all.sh`:

| document | status | engine | pages vs source |
|---|---|---|---|
| `041122-Account_Opening_Form` | `page_count_refused` | `f4ce54f257d15f1c` (current) | 11 vs 9 |
| `Prakashan_Print_Fidelity_Handbook` | `page_count_refused` | `f4ce54f257d15f1c` (current) | 11 vs 10 |
| `Account_Opening_Form_Fillable_filled` | `page_count_refused` | `a4d8fca469bba636` (one engine behind) | 11 vs 9 |

Each refusal carries a census of the extra sheets (e.g. Prakashan page 11: 170 words, 851 chars,
27 drawings, 41 images) - evidence of a real render, not a stub. **The real exclusion is page
count, not bytes.** That is the same class as the other 20 refusals in `UNMEASURED-GOOGLE.json`
(23 of 213).

## 2. Candidate A - `GOOGLEDRIVE_RESUMABLE_UPLOAD`

Schema as bound (quoted):

```json
{"name":"GOOGLEDRIVE_RESUMABLE_UPLOAD",
 "required":["file_to_upload"],
 "properties":{
  "file_to_upload":{"required":["name","mimetype","s3key"],
    "properties":{"name":{...},"s3key":{"type":"string","description":"The S3 key of a publicly
      accessible file, typically returned from a previous download action that stored the file in S3."},
      "mimetype":{...}},
    "description":"File to upload to Google Drive via resumable upload."},
  "chunkSize":{"type":"integer","default":262144,"minimum":262144,
    "description":"Chunk size in bytes; must be a multiple of 256 KB."},
  "metadata":{"description":"JSON metadata for the Drive File resource ... To convert to a Google Doc
    MIME type, set metadata.mimeType to the target Docs type but send the real file MIME type as the
    upload content type"},
  "folder_to_upload_to":{...}}}
```

* **Can it produce a Google Doc render?** Yes in principle - `metadata.mimeType =
  application/vnd.google-apps.document` with docx content type converts on arrival.
* **Does it lift the ceiling?** **No.** It takes the *same* `file_to_upload{name,mimetype,s3key}` as
  `GOOGLEDRIVE_UPLOAD_FILE`. The s3key is minted by the platform `upload` tool, and a local path is
  refused: `403 ... The file key does not belong to this project or session` (probe finding §2,
  measured twice, on both `UPLOAD_FILE` and `CREATE_FILE`). Chunking the transfer does not help a
  file that cannot be *handed* to the transfer.
* **It is also moot on size:** `chunkSize` has `minimum: 262144` (256 KB). A 154,267 B file is
  smaller than one minimum chunk, so the resumable path degenerates to a single request.
* **Code that would change:** `gverify.py` `stage()`/STEP 1 of `GVERIFY-BRIEF.md` (the platform
  `upload` call) - replaced by one call. The ceiling does not move, because the `upload` call it
  removes is the only thing that was refusing.
* **Cost:** identical to today - 1 platform call + 1 Drive call per document. **No saving, no gain.**

## 3. Candidate B - `GOOGLEDRIVE_UPLOAD_FROM_URL`

Schema as bound (quoted, abridged):

```json
{"name":"GOOGLEDRIVE_UPLOAD_FROM_URL","required":["source_url","name"],
 "properties":{
  "source_url":{"type":"string","description":"HTTPS URL of the file to download and upload to Google
     Drive. Must be publicly accessible or include necessary authentication in source_headers."},
  "name":{"type":"string","description":"Name for the file in Google Drive, including extension"},
  "mime_type":{"type":"string","examples":["application/pdf","application/vnd.google-apps.document",...],
    "description":"... Google Workspace MIME types (application/vnd.google-apps.*) trigger automatic
     conversion from compatible source formats: google-apps.document converts Word/ODT/HTML/RTF/TXT/PDF/images (OCR)"},
  "parent_folder_id":{"type":"string","description":"If not specified, the file will be uploaded to the
     root of My Drive."},
  "source_headers":{...},"verify_ssl":{...},"supports_all_drives":{...}}}
```

**No size limit appears anywhere in this schema.** The fetch is server-side.

* **Can it produce a Google Doc render?** Yes, and it is the only route in this sandbox that can.
  Already proven on this corpus: `refresh-all.sh` publishes `*.docx` as release assets and calls
  `gh-to-drive.py`, whose header records *"Measured: UPLOAD_FROM_URL with
  mime_type=application/vnd.google-apps.document fetches a release asset and creates a converted
  Google Doc in one call"* and *"Measured 25 Nov: 213 assets, 213 uploads, 213 renders, 212 scored,
  1 refused"* - including the 4.28 MB document.
* **Can a URL be produced from the sandbox?** Yes: `github.com` and `raw.githubusercontent.com` are
  on the egress allowlist (verified), and `probe-docx.sh` pins the URL to a **commit sha**, never a
  branch name, so a CDN lag cannot serve the previous bytes.
* **Code that would change:** **none.** Two callers already exist:
  `refresh-all.sh` (whole corpus: release create -> bulk `gh release upload` -> `gh-to-drive.py` ->
  `refresh-google.py` -> release delete) and `probe-docx.sh` (one document: build, publish, upload,
  export, score, 20 s cold / 16 s warm).
* **Cost per document:** one Drive call, plus amortised publishing (one `gh release create` and one
  bulk `gh release upload` for N documents) and the export + download already in the loop. At
  `--jobs 6` that is well under a second of call time per document - against the platform `upload`
  tool's one *unbatchable, non-importable* call per document, which `GVERIFY-BRIEF.md` names as the
  real pace-setter ("That is the only step that is not automatable").
* **The real cost is exposure, not bytes:** the corpus is public for the life of the release.
  `refresh-all.sh` deletes it at the end; `probe-docx.sh` never deletes and leaves one .docx per
  content hash on the `probe-docx` branch.

## 4. Candidate C - shrink the .docx below the ceiling

Measured, on the three files (all deflate, all re-zipped from the same bytes):

| treatment | 041122 | Fillable | Prakashan |
|---|---|---|---|
| as written | 154,267 | 154,354 | 4,283,372 |
| recompress level 9, all members | 147,471 (-4.4%) | 147,552 (-4.4%) | 4,280,106 (-0.1%) |
| + drop `docProps/core.xml`, `docProps/app.xml`, `word/theme/theme1.xml`, `word/settings.xml` | 145,833 (-5.5%) | 145,919 (-5.5%) | 4,278,511 (-0.1%) |
| XML whitespace minified (`>\s+<` -> `><`) | 176 B raw / 11 B compressed saved | - | - |
| `word/document.xml` alone, level 9 | **120,814** | - | 54,449 |

Why it cannot work:

* **The two 154 KB forms are one member.** `word/document.xml` is 4,028,561 B raw and already
  compresses to 120,682 B - a 33:1 ratio. There is nothing left to squeeze: level 9 buys 4.4%, and
  the target is 20%. Even a package containing **nothing but** `document.xml` at level 9 is
  **120,814 B** - over 120,000, and that file has no image, no styles, no content types and no
  relationships, i.e. it is not a .docx and Google would refuse it.
* **Prakashan is 98.5% pictures.** 4,220,726 of 4,283,372 B is `word/media/*.png`, 42 members.
  Deflate cannot touch a PNG: recompression saves 3,266 B, 0.08%. Shrinking it means re-encoding
  the images - which changes the pixels Google lays out and breaks `verify_google.py`'s own
  image-DPI check (check 54) and every colour/tone share.
* **Does dropping members change a byte Google reads?** Recompression does **not** - it changes only
  the zip container; the XML and the media are byte-identical after inflation, and Google reads the
  inflated parts. **Dropping members does.** Each member has a `[Content_Types].xml` Override and a
  `word/_rels/document.xml.rels` Relationship; `theme1.xml` is reachable as `rIdTheme`. Drop the
  part and keep the declarations and the package is invalid - Google's importer may refuse or
  substitute. For these files the *layout* risk is small (`styles.xml` contains no `asciiTheme`, no
  `themeColor`; `document.xml` has 0 `themeColor` references and 1,238 explicit `w:ascii=`), and
  `docProps/*` are metadata only - but it is a package edit that must be proved in Google, and it
  buys 1,638 B.
* **Code that would change:** a pre-upload transform in `gverify.py` `stage()`. It would also break
  provenance: `verify_google.py` reads the `.docx` **from disk** for checks 50 (flat), 53 (faces),
  54 (image DPI) and 35 (rot anchors), so the document scored must be the document the engine wrote.

**Verdict: the sound half of this candidate is worth 4.4% and the target is 20%. It cannot be done
without deleting the image and the package scaffolding, which is not a document any more.**

## 5. Candidate D - upload the source PDF instead of the .docx

* **Can it produce a Google Doc render?** Yes - `UPLOAD_FROM_URL` with `mime_type =
  application/vnd.google-apps.document` converts PDF via OCR, per the schema above.
* **Is it a measurement?** **No.** The 47 checks score Google's export against the source PDF, and
  the `.docx` is a second input (`--docx`) for checks 35/50/53/54. A Doc converted from the PDF is a
  render of the *PDF*, so the score measures Google's importer against itself and comes out
  near-perfect by construction. `gverify.py` `collect()` already refuses "a copy identical to the
  source" for exactly this reason.
* **Code that would change:** none needed - it would just be a wrong input, and every verdict it
  produced would have to be thrown away.
* **Cost:** the same one Drive call per document as Candidate B, for a number that says nothing
  about the engine. **Sound but worthless.**

## 6. The decision

**Cheapest sound way to get these three into the store: Candidate B, and it is already written.**
`bash tools/p2w-bench/refresh-all.sh` does the whole corpus with no size filter; `probe-docx.sh
<name>` does one document in about 20 s. Neither needs a code change, neither has a client-side
ceiling, and both are already measured at 213/213 including the 4.28 MB file. Cost: ~1 Drive call
per document plus one bulk publish, versus one unbatchable platform `upload` call per document
today - so it is also the *cheapest*, not merely the soundest.

**But that is not what is blocking the restamp.** All three already have Google renders in
`benchmarks/gverify/`; two of the three are on the current engine. What they do not have, and cannot
have, is a **score**: Google reflows 9 pages to 11 and 10 pages to 11, and `gverify.py:495-511`
records that as `page_count_refused` - "A REFUSAL, NOT A RESULT". So the honest statement is:

> 3 of 214 documents render at a different page count in Google, so 47-check scoring does not apply
> to them. That is a recorded, engine-stamped outcome, not a missing measurement. One of the three
> (`Account_Opening_Form_Fillable_filled`) additionally carries a stale engine stamp and needs one
> re-measure on `f4ce54f257d15f1c`.

**What the gate should do about a corpus that cannot be fully measured.** The repo already has the
right shape and one real hole:

1. *Already correct:* `regress.py:249` and `:268` skip `page_count_refused` in **both** the committed
   and the working-tree maps, so a refusal is never scored as a regression, and
   `WAIVER-GOOGLE.json` records the 23 with a reason. A restamp must report **"211 of 214 scored, 3
   refused on page count, 0 missing"** and must never print "214 of 214". `classify_gate.py:66`
   already states the rule: "AN EXEMPT DOCUMENT IS NOT A SCORED DOCUMENT, WHATEVER NUMBER IT
   CARRIES."
2. *The hole:* a document with **no** Google result at all is silently tolerated. `google_failed_now()`
   and `google_failed_committed()` only build the failed-count maps, and `regress.py:332-345` uses
   them solely to allow a LibreOffice regression; a document absent from both maps never appears and
   never fails. The gate therefore cannot tell "3 refused" from "3 never attempted". **The change to
   make:** a coverage check in `regress.py --check` that refuses when a document in
   `benchmarks/RANKING.csv` has no `benchmarks/gverify/<name>.json`, while still admitting a json
   whose `status` is `page_count_refused` as present.

## 7. What was not measured

* The platform `upload` tool's real ceiling. Not bound to this sandbox and not called this run. The
  best evidence remains `BLOCKERS.md:210` (1.5 MB accepted) and `:1629` (4.28 MB accepted).
* All 214 `.docx`: 109 were built here, 3 of which exceed 120 KiB. The other 105 were not built, so
  "exactly three in the corpus" is the brief's claim confirmed on a 109-document build, not a
  full-corpus recount.
* Whether Google accepts a package with `theme1.xml`/`settings.xml`/`docProps` dropped - that
  requires a Drive call, which this run was told not to make.
