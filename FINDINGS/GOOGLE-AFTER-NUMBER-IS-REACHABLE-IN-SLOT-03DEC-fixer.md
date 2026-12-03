# The Google "after" number IS reachable in the slot — BLOCKERS row 2026-11-28 12:15 is closed by measurement

**03 Dec 2026, fixer run 08:21 IST.** One measurement, taken end to end on a real corpus document, on this
pod, inside one slot.

## The blocker this closes

`BLOCKERS.md`, row `2026-11-28 12:15` — *"rendering a patched .docx in Google to get an after number"*:

> cannot reach drive for a NEW engine output: the upload call needs an s3key the sandbox cannot mint, so
> `GOOGLEDRIVE_UPLOAD_FILE` on `/scratch/work/*.docx` fails. […] every 'after' number for a changed engine
> is arithmetic until that is fixed.

That premise was true when it was written and is false now, and the difference is worth recording precisely:
`probe-docx.sh`'s own header records the 29 Nov measurement that `tool_call(name="upload")` returned
**TOOL_NOT_FOUND** in this sandbox, which is why the route it documents is *publish the bytes to a public
branch and let Drive fetch the URL*. **Today `upload` is bound and returns an s3key.** The blocker is not a
misunderstanding — it is a platform change, and the workaround it forced (publishing corpus documents on a
public branch) is now unnecessary.

The remaining failure is a path check, not a missing capability. `upload` refuses `/scratch/work` and its
error names the fix:

## What is actually true

The platform `upload` tool **does** mint the s3key. It refuses a file under `/scratch/work`, and the
refusal says exactly why and exactly what to do:

```
'/scratch/work/p2w/out/412_page_labels_roman.docx' is not a saved file, so it cannot be sent.
Copy it into /scratch/output first and pass that path — a file there is saved and sent this turn.
Files in /scratch/input, /scratch/saved and /scratch/downloads can be sent as they are.
```

So the "after" path is: `cp` the engine output into `/scratch/output`, then the documented three calls.
No probe branch, no public push, no `UPLOAD_FROM_URL` — and nothing of the corpus is published.

## The measurement

Run in full, on `412_page_labels_roman` — one of the two documents the refuted page-top patch was supposed
to take to 42/42, so its current score is already in the store and can be used as an independent check.

| step | call | result |
|:--|:--|:--|
| 1 | `cp /scratch/work/p2w/out/412_page_labels_roman.docx /scratch/output/probe-412_page_labels_roman.docx` | 4,358 bytes |
| 2 | `upload(path='/scratch/output/probe-412_page_labels_roman.docx', tool_slug='GOOGLEDRIVE_CREATE_FILE', toolkit='googledrive')` | **s3key returned**: `project_scope/…/files/et8gwd3tmcmx.docx` |
| 3 | `GOOGLEDRIVE_CREATE_FILE(name=…, mimeType='application/vnd.google-apps.document', file_to_upload={name, mimetype, s3key}, parent_folder_id='1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij')` | Doc id `18i72VcZo4J1aACVB_huJiy0YWCoXC85jxZov_zFV8s0` |
| 4 | `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=…, mimeType='application/pdf')` | PDF, 58,865 bytes, landed at `/scratch/downloads/composio/probe-412_page_labels_roman.pdf` |
| 5 | `python3 verify_google.py corpus/412_page_labels_roman.pdf <export>.pdf --docx out/412_page_labels_roman.docx` | **40/42 FAIL** — `18_displacement` source=0 render=4, `27_text_off_page` source=0 render=4 |

## Why step 5 is the part that matters

The export is 5 pages and the source is 5 pages, and the score is **40/42 with the same two checks the
store already holds for this document**. The independent path — a fresh Doc made from a fresh upload in
this slot — reproduces the committed Google table. That is the check that this is a measurement and not
plumbing: a path that uploads and exports but scores something else would be worse than no path at all.

## What this changes for every run after this one

- An engine change can be **measured in Google in the same slot it is built**. The cost is one `cp` per
  document, four Drive calls per document, and one local `verify_google.py`. For a 6-document A/B that is
  about a minute of Drive work, against the ~43 minutes a full corpus score costs.
- The rule "Google is the truth" is now affordable on a *sample*, not only on the whole corpus. A targeted
  before/after in Google is the cheapest honest measurement this pipeline has.
- **The one constraint to respect:** `upload` has a 5 MB ceiling per file (GVERIFY-BRIEF), and the file
  must sit in `/scratch/output`, `/scratch/input`, `/scratch/saved` or `/scratch/downloads`. A file written
  by a *program* into `/scratch/output` is also a file delivered to the user at the end of the turn, so a
  probe should be named as one (`probe-<doc>.docx`) rather than left to look like a deliverable.

## What would overturn this

One scheduled run in which `upload` on a `/scratch/output/*.docx` returns `TOOL_NOT_FOUND` again or an error
instead of an s3key, or in which the export scores differently from the store for a document whose engine has
not moved. Neither happened here.

## Follow-up this run did not do

`probe-docx.sh` should now take the direct path (steps 1, 2, 4, 5 above) instead of publishing to a public
branch. Its publish step is the only thing in this repository that puts a corpus document on a public URL, and
with `upload` bound it buys nothing. Left unchanged here because changing it needs its own before/after on a
document, which is the next run's first job, not this one's last.
