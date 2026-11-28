# The Google loop, measured step by step on 28 Nov — and the one step a delegated agent cannot take

**Run:** 28 Nov 2026, 11:33–11:45 UTC (17:03–17:15 IST), one sandbox session, repo `kavopdf/app` cloned fresh.
**Engine in the tree:** fingerprint `a05b20eb05fe0fc8` (docx format) — the same engine that produced the
committed Google results.
**Verdict up front: the loop did NOT run end to end in this session, and I will not report a number I did
not take.** Every step was executed and measured except step 3 — minting the `s3key`. That step is
impossible from a delegated sub-agent, for two independent reasons given below. The pipeline's stated
blocker ("the upload call needs an s3key") is therefore **still true in this context**, and the previous
claim that it is "cheap and proven" is true only for the agent that owns `/scratch/output`.

| # | Step | Result | Wall clock |
|---|---|---|---|
| 0 | `git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS` | ok, 2012 files | not separately timed |
| 1 | Read `FIXER-BRIEF.md` § MEASURE IN PARALLEL, `TOOLBOX.md`, `GVERIFY-BRIEF.md` | ok | — |
| 2 | `bash tools/p2w-bench/build-engine.sh` (no javac on the image; fetches JDK 17 + PDFBox AAR + BouncyCastle) | ok, `ConvertAll` built | **63.0 s** (compile itself 43 s) |
| 3 | `bash tools/p2w-bench/corpus-fetch.sh` (4 release zips, 18.2 MB) | ok, **214 PDFs, 213 scored, 0 missing** | **14.1 s** |
| 4 | `java -cp … ConvertAll <shard> /scratch/work/p2w/out` on two documents | ok, 2 .docx | **3.9 s** (1 doc alone: **3.5 s**) |
| 5 | Stage + mint `s3key` with the platform `upload` tool | **FAILED — see §4** | — |
| 6 | `GOOGLEDRIVE_CREATE_FILE` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` → `GOOGLEDRIVE_DELETE_FILE` | **ok, 3/3 calls, proven with an empty Doc** | **14.0 s** for the three calls |
| 7 | `gverify.py --collect <name> <path>` | **ok, reached and enforced its guard** | inside the 7.7 s run |

Local half (build + corpus + convert): **81 s**. Drive half (3 calls, one document): **14 s**.
Total for everything I could execute: **~95 s of machine time**, plus reading.

---

## 1. The document, and why this one

Two candidates were pulled from the committed Google store `benchmarks/gverify/*.json` (214 records),
both single-failure:

| document | stored Google score | failing check | stored engine | taken |
|---|---|---|---|---|
| `380_runbook_terminal_output` | **41/42** | `47_margins` | `a05b20eb05fe0fc8` | 2026-11-27T13:36:01 |
| `302_radiology_report` | **41/42** | `60_text_column_right_edge` | `a05b20eb05fe0fc8` | 2026-11-27T12:26:52 |

**`380_runbook_terminal_output` is the document I worked on**, because it is the one whose locally built
bytes I could prove identical to the bytes Google scored:

```
sha256(word/document.xml) built here     2b668a47240fb1c12b92853a847a63b495136f67ded9dba306b51f6b36797377
benchmarks/DOCX-HASHES.json["380_…"]     2b668a47240fb1c12b92853a847a63b495136f67ded9dba306b51f6b36797377   MATCH
engine fingerprint (fmt=docx)            a05b20eb05fe0fc8   ==  the engine stamp on the stored result
```

(The manifest hashes `word/document.xml`, not the file, because a .docx is not deterministic as a file —
zip local-header timestamps differ between conversions. `tools/p2w-bench/corpus-changed.py::_sha`.)

`302_radiology_report` does **not** match: built `7ae0a69b682906d0…`, committed `a522eacd80ff2a1d…`. The
manifest is stamped 2026-11-25T03:37 and the stored verdict 2026-11-27; something moved that document's
output in between and the manifest was not re-recorded. So the stored 302 verdict describes bytes that are
**not** the bytes this engine emits today. Not investigated further — it is a separate question and I did
not want to spend the loop's budget on it.

### Per-check, before and after

| document | before (stored Google result, engine `a05b20eb05fe0fc8`) | after (this run) |
|---|---|---|
| `380_runbook_terminal_output` | 41/42, fail `47_margins`; med_dy 0.5, worst_dy 0.8, med_dx −0.6, 20 runs matched | **not measured — step 5 blocked** |
| `302_radiology_report` | 41/42, fail `60_text_column_right_edge` | **not measured — step 5 blocked** |

There is no "after" column because no `.docx` ever reached Drive. The denominator also moved: the live
instrument is now **47 checks** (`verify_google.py --list-checks | wc -l` → 47), while these two stored
records carry `total: 42`. A fresh measurement of either document would be out of 47, not 42, and the two
numbers are not comparable without the ratchet's `--recut`.

---

## 2. The exact ordered sequence, with the real argument names

Every argument name below was read from the live tool schema (`describe_tools`), not from a brief.

```bash
# 1. clone + build + corpus + convert  (all of this worked, timed above)
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/build-engine.sh                 # 63 s; fetches JDK to /scratch/work/.p2w-jdk
bash tools/p2w-bench/corpus-fetch.sh                 # 14 s; 214 PDFs into /scratch/work/p2w/corpus

export JAVA_HOME=/scratch/work/.p2w-jdk/jdk; export PATH=$JAVA_HOME/bin:$PATH
cd /scratch/work/CS/tools/engine-verify
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
mkdir -p /scratch/work/shard && ln -sf /scratch/work/p2w/corpus/<name>.pdf /scratch/work/shard/
java -cp "$CP" ConvertAll /scratch/work/shard /scratch/work/p2w/out     # -> <name>.docx + <name>.txt
```

```python
# 2. the s3key — THE STEP THAT FAILS HERE.  Correct form, for an agent that can run it:
s3 = upload(path="/scratch/output/gv/<name>.docx",      # platform tool, NOT importable
            tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")
# -> {"name": ..., "mimetype": ..., "s3key": "project_scope/.../files/xxxx.docx"}
```

```python
# 3. the Doc — schema-verified argument names
doc = await GOOGLEDRIVE_CREATE_FILE(
        name="p2w-verify-<name>",
        mimeType="application/vnd.google-apps.document",
        parents=["1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"],        # NOT parent_folder_id
        file_to_upload={"name": "<name>.docx",
                        "mimetype": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        "s3key": s3["s3key"]})
# -> doc["id"]

# 4. the render
pdf = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=doc["id"], mimeType="application/pdf")
# -> artifacts[0].workspace_path = /scratch/downloads/composio/p2w-verify-<name>.pdf

# 5. the score  (local, cheap)
# python3 tools/p2w-bench/gverify.py --collect <name> /scratch/downloads/composio/p2w-verify-<name>.pdf

# 6. clean up the Doc you made (the only Drive deletion permitted)
await GOOGLEDRIVE_DELETE_FILE(fileId=doc["id"])
```

Steps 3, 4 and 6 above **were** executed in this session — with `file_to_upload` omitted, which creates an
empty Google Doc and needs no `s3key`. That isolates the failure exactly: the Doc create, the PDF export
and the delete all work; only the byte transfer does not.

```
GOOGLEDRIVE_CREATE_FILE(name="p2w-verify-agent-28nov-emptyprobe",
                        mimeType="application/vnd.google-apps.document",
                        parents=["1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"])
  -> id 19M_jDk2mAm_kj_bsKIUA2Xuq714kzvefyJVhpSkMSy0   (in the p2w verify folder)
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=…, mimeType="application/pdf")
  -> /scratch/downloads/composio/p2w-verify-agent-28nov-emptyprobe.pdf, 8978 bytes, 1 page (PyMuPDF)
GOOGLEDRIVE_DELETE_FILE(fileId=…)   -> {}   (deleted; it was mine, made this run)
```

And step 5 was proven live too, by feeding `--collect` a deliberately wrong render:

```
$ python3 tools/p2w-bench/gverify.py --collect bank-statement-5-pages \
      /scratch/downloads/composio/p2w-verify-agent-28nov-emptyprobe.pdf
REFUSED: bank-statement-5-pages rendered to 1 page(s), the source has 5
  export kept: /scratch/work/p2w/gverify/gd/bank-statement-5-pages.refused.pdf
```

So the scoring half is reachable and it refuses a wrong render rather than scoring it. **Steps 3–5 of the
loop are sound. Step 2 — the s3key — is the wall.**

---

## 3. Where the verify folder came from (not invented)

`GOOGLEDRIVE_LIST_FILES(q="name contains 'p2w' and mimeType = 'application/vnd.google-apps.folder' and trashed = false")`
returned five folders; `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij` was **not among them by name** but appears as the
`parents[0]` of two of them (`p2w-batch`, `p2w2-batch`), which is where the id comes from. Listing its
children confirms it is live and is the p2w probe folder. **Observation the brief does not carry: it is not
empty.** It holds at least ten leftover Docs from earlier runs — `relayp-08_two_overlapping_stamps`,
`relayp-09_stamp_font_not_embedded`, `relayp-400_comic_page_speech_bubbles`, `relayp-371_experience_certificate`,
`relayp-policy-2col-spanning-section-heading`, `relayp-331_pid_diagram`, `relayp-15_stamp_on_scanned_page`,
`relayp-65_two_col_full_width_figure_caption`, `394_map_with_legend (relay tblpPr probe)`,
`probe-ladder-relay-2`. The claim "the Google Doc is deleted after each document, so the folder does not
accumulate" is not what the folder shows.

---

## 4. Every dead end, in order, with the exact error

**(a) `GOOGLEDRIVE_CREATE_FILE` will not take a local path as the s3key.**
Passing the staged file's own path:

```
file_to_upload={"name": "p2w-verify-302_radiology_report.docx",
                "mimetype": "application/vnd.openxmlformats-…wordprocessingml.document",
                "s3key": "/scratch/output/302_radiology_report.docx"}
```
```
HTTP 403: The file key does not belong to this project or session. The file with s3key
'/scratch/output/302_radiology_report.docx' belongs to another project or session; use a file
uploaded by this project.
```
This is the same 403 three earlier runs read as a permission problem. It is not: it is the file-resolution
layer refusing a path it never staged. Confirms the 26 Nov finding.

**(b) `upload` is not a tool in this session.** `tool_call(name="upload", …)` resolves only when the path is
under `/scratch/output`, and then answers with a policy refusal, not an s3key:

```
{"error": "Files in /scratch/output are returned to the agent that delegated this task when you finish;
           they cannot be sent from inside the task."}
```
With a `/scratch/work/...` path the same call returns `TOOL_NOT_FOUND — 'upload' is not available.`
So there is no argument I can give it that produces an s3key here. **This is the wall.**

**(c) `upload` cannot be reached from inside a program either.**
`from sarvam_tools import upload` imports (the stub builder makes any name), then fails at the call:

```
ToolError: 'upload' is a platform tool, not a connected-service operation, so a program cannot call it.
[PLATFORM_TOOL]
```

**(d) There is no writable "saved" location other than the one that is refused.**
The platform `upload` tool only stages already-saved files (`/scratch/output`, `/scratch/input`,
`/scratch/saved`, `/scratch/downloads`). As uid 1000:

```
$ ls -ld /scratch/downloads /scratch/saved /scratch/input
dr-xr-xr-x root sandbox /scratch/downloads
dr-xr-xr-x root sandbox /scratch/input
dr-xr-xr-x root sandbox /scratch/saved
$ mkdir /scratch/downloads/p2w
mkdir: cannot create directory '/scratch/downloads/p2w': Permission denied
$ touch /scratch/downloads/describe_tools/_wtest
touch: cannot touch '…': Permission denied
```
Only tool-written subdirectories exist there, and they are root-owned too. **`/scratch/output` is the only
writable saved location, and (b) refuses it.** There is no fallback.

**(e) Every Drive upload operation requires an s3key.** Schema-verified: `GOOGLEDRIVE_CREATE_FILE`,
`GOOGLEDRIVE_UPLOAD_FILE`, `GOOGLEDRIVE_RESUMABLE_UPLOAD`, `GOOGLEDRIVE_UPLOAD_UPDATE_FILE` all take
`file_to_upload: {name, mimetype, s3key}` with `required: ["name","mimetype","s3key"]` and
`additionalProperties: false`. The only byte path without an s3key is `GOOGLEDRIVE_UPLOAD_FROM_URL`, which
needs a **public HTTPS URL** of the file. I did not use it: producing one means publishing a corpus document
to a third-party host, which is a side effect outside what was asked for. That is the one untested route,
and it is listed under Open questions.

**(f) `parent_folder_id` is not a parameter of `GOOGLEDRIVE_CREATE_FILE`.** `GVERIFY-BRIEF.md` and today's
finding both use `parent_folder_id="1OoSHtsv-…"`. The live schema has **`parents: ["<folder id>"]`**
(exactly one id) and no `parent_folder_id`. `GOOGLEDRIVE_UPLOAD_FILE` is the one that spells it
`folder_to_upload_to`. The brief's argument is wrong even though its tool name is right.

**(g) `gverify.py --plan` and `--collect` are not read-only.** `--plan 5` rewrote four files under
`tools/p2w-bench/txt/`; `--collect` overwrote `benchmarks/gverify/bank-statement-5-pages.json` with a
refusal record. Five files came up modified in `git status` after two "inspection" commands. Restored with
`git checkout --` (tree clean again, nothing committed). Anyone who runs `--plan` to see what is left is
dirtying the committed store.

**(h) `gverify.py --stage` was not testable.** Its docstring says it writes to
`/scratch/work/p2w/gverify/stage`, which the brief says `upload` refuses. Since `upload` does not exist in
this session I could neither confirm nor refute that; I copied to `/scratch/output` myself and hit (b)
instead.

---

## 5. Can a second document be done in the same session?

**The local half: yes, and cheaply.** A second `ConvertAll` on one document took **3.5 s**, re-running it on
the first document produced a byte-identical `.docx` (`176b8622b93f1c6e…` both times), and `--collect`
scores locally with no network. Ten documents would be ~35 s of conversion.

**The Drive half: yes, at 14 s per document** for create+export+delete — that number is measured, on a
real Doc in the real folder. Three calls per document, well inside Drive's ~1000 req/100 s.

**The s3key step: no, not once and not twice.** It fails identically on the first document and would fail on
the second. So the honest answer to "can the loop be repeated for a second document in the same session" is:
every part of it except the part that is broken, and the broken part is a hard wall, not a budget question.

**What would make it work, one of two ways, neither of which I can do from here:**
1. The delegating agent runs step 2 itself — it owns `/scratch/output` and has `upload`. Everything else in
   this document is the sequence it would call.
2. `gverify.py --stage` gains a mode that writes into a location the caller can actually send from, and the
   `upload` tool gains the ability to read a file the calling agent already produced. Until one of those
   lands, "stage into /scratch/output, mint s3key with `upload`" is a procedure that only works one level
   up the call stack from where I am.

---

## 6. What is proven, precisely

- A `.docx` **is** built locally from the corpus by the repo's own engine, in this pod, in 3.5 s per
  document, and its `word/document.xml` is byte-identical (`2b668a47…`) to the bytes the committed Google
  result was taken on for `380_runbook_terminal_output`.
- A Google Doc **is** created in the p2w verify folder, exported to PDF at
  `/scratch/downloads/composio/…pdf`, and deleted again — 3 calls, 14.0 s, all `ok:true`.
- `gverify.py --collect` **is** reachable and enforces its page-count guard on a real exported PDF.
- The transfer of a locally built `.docx` **into** Drive is **not** possible from a delegated sub-agent:
  `upload` is absent, and the only writable saved path is refused by policy. Error text in §4(b), (d).
- Therefore **no Google score for either document was produced in this run**, and none is claimed.
