# The row rung cannot reach 341 — and the Google loop is unblocked

**03 Dec 2026, fixer slot 02:04 IST. Engine 2d7332b40254490c (HEAD) → 446151e32a916957 (patched).**

## 1. The measurement

Prediction written before the run (`/tmp/prediction.md`, committed below): dropping the `footRoom`
exemption from the pitch-bound row rung in `DocxWriter.table()` would declare 341's 25 rows at
250 tw instead of 260, cancel Google's per-row charge, and clear `18_displacement`.

| document | trHeight before | after | Google `med_dy` / `worst_dy` / runs | verdict |
|:--|:--|:--|:--|:--|
| 341_shipping_manifest | 260 x25 | 250 x25 | **2.4 / 21.4 / 304 — identical** | **REFUTED** |
| 306_clinical_protocol_synopsis | 280 x9 | 270 x9 | -0.4 / 6.6 → **-1.1 / 3.6** | improved, still FAIL |
| 342_packing_list | 310 x5 | 310 x5 | unchanged (rung already applied) | no effect, as predicted |
| two-tables-stacked-with-no-gap | 350/370/390 | same | unchanged | no effect, as predicted |

341's Google geometry is **byte-for-byte the same** before and after a 10-twip change to every one
of its 25 row declarations. That is not a small effect, it is no effect, and it needs a mechanism.

## 2. Why: the declaration is a floor, and 341's content is above it

`<w:trHeight w:hRule="atLeast">` — confirmed in the produced XML on both documents. The declared
height is a **minimum**. Where a row's content is taller than the declaration, Google lays the
content and ignores the number entirely.

- **341**: 13.00 pt of content against a 12.50 pt floor. Every row is content-bound, so 260 and 250
  are the same document to Google. The rung cannot reach `18_displacement` here at all.
- **306 table 2**: content sits *below* the floor, so the declaration binds — and the rung does move
  Google, 6.6 → 3.6 pt worst. Still short of the check's threshold, but it moved.

**The rule this yields (a method, not a class):** a `w:trHeight` construct can only change what
Google lays when the row is *floor-bound*. Before proposing any row-height change, test
`content height < declared floor` per row. On a content-bound row the edit is inert in Google no
matter what the declaration says, and measuring it costs a full round trip to learn nothing.

This also explains the previous run's puzzle: the cell-box construct rewrote `w:before`/`w:line`,
which changes the *content* height, and that is why it moved 74 — where the cell box *is* the pitch —
and could never move 341, where the content is already over the floor.

## 3. The Google loop is unblocked — pending blocker of 28 Nov, closed

`FIXER-BRIEF.md` told every run to upload with `GOOGLEDRIVE_UPLOAD_FILE(path=...)`. That signature
does not exist: the tool requires `file_to_upload: {name, mimetype, s3key}`, and the brief's block
was stale. Every run since 28 Nov therefore reported "cannot reach Drive for a new engine output"
and measured nothing in Google.

**The working path, measured end to end in this slot:**

```python
# 1. stage the local file -> the platform upload tool returns the s3key the Drive tool demands
up = upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_UPLOAD_FILE",
            path="/scratch/output/<name>.docx")
#    -> {"name": ..., "mimetype": ..., "s3key": "project_scope/ok_.../files/....docx"}

# 2. Drive upload (folder_to_upload_to is mandatory - a missing id silently lands in Drive ROOT)
r = await GOOGLEDRIVE_UPLOAD_FILE(file_to_upload=up, folder_to_upload_to=FOLDER)

# 3. convert to a Google Doc, then export Google's render as PDF
c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=n, mimeType="application/vnd.google-apps.document")
e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=c["id"], mimeType="application/pdf")
```

Measured: 2 of 2 documents uploaded, converted and exported on the first attempt; both scored with
`verify_google.py`. A full document round trip is about 40 s. This is the leg that has been missing
from the slot, and it is now a recipe, not a blocker.

## 4. What was NOT measured, and the next run's first move

The LibreOffice cost of the rung is **unmeasured**: `p2w.py` scores the whole corpus (~43 min) and
has no `--only`. Do not land the rung on the strength of section 2 — it shortens every floor-bound
ruled row, and the gate will see that.

Next run, in this order:
1. Use section 3 to take Google numbers. It works and it is cheap.
2. Apply the rung and score **306's table 2 only** — it is the one document where the construct
   demonstrably binds. 3.6 pt worst is close; find the threshold `18_displacement` uses.
3. Leave 341 alone. It is content-bound; no `w:trHeight` edit can reach it, and the honest
   conclusion is that its displacement must be fixed in the *content* geometry or not at all.
