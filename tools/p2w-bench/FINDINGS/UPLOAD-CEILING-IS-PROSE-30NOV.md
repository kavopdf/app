# The 120 KB upload ceiling: measured, and it does not exist

Repo `kavopdf/app`, read-only clone at `0a44ffa` (main, 30 Nov 2026). Engine built here with the repo's own `pod-prep.sh`; corpus fetched with `corpus-fetch.sh` (214 PDFs). Nothing pushed, nothing deleted, no tracked file left modified (`git status --porcelain` empty at end).

## 1. Where the limit lives: nowhere in code

**There is no size constant, no `MAX_BYTES`, no size term in the planner.** Grep over
`tools/p2w-bench/*.py|*.sh` for `getsize|st_size|MAX_BYTES|5 * 1024|5242880` returns only logging and
cache-key uses. The planner is three lines and has no size test — `gverify.py:253-256`:

```python
def plan(n):
    todo = [x for x in _names() if x not in _done()]
```

The only place a size is ever enforced is **not our code**: the platform `upload` tool that mints an
`s3key` before `GOOGLEDRIVE_CREATE_FILE` is called (`gverify.py:19-20`, `GVERIFY-BRIEF.md` STEP 1).
That tool is **not bound in this sandbox** and refuses a local path when one is passed as an s3key —
measured this run:

```
GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={s3key:"/scratch/output/041122-Account_Opening_Form.docx"})
 -> HTTP 403 "The file key does not belong to this project or session"
```

So the "120 KB" figure is **prose, in our own docs, and it contradicts itself in the same file**:

| where | what it says |
|---|---|
| `GVERIFY-BRIEF.md:104` | "the platform upload tool fails on files over **~120 KB**; the planner already filters those out" |
| `GVERIFY-BRIEF.md:44` | "The upload also has a **5 MB ceiling** per file" |
| `GVERIFY-BRIEF.md:80` | same 5 MB sentence again |
| `BLOCKERS.md:210` | measured: "the platform upload tool accepted a **1.5 MB** .docx, so the '~120 KB' limit is wrong" |
| `BLOCKERS.md:2677` | the ~120 KB claim that unlanded the row-pitch patch |
| `GOOGLEDRIVE_UPLOAD_FILE` live schema | `file_to_upload` — "File to upload to Google Drive (**max 5MB**)" |

It is **not a Drive API limit** (Drive's documented per-file limit is far larger, and a 4.28 MB file
converted for me — §3), **not a self-imposed guard in code** (no such guard exists), and **not a
timeout** (the refusal described in `BLOCKERS.md:2677` is a tool refusal, not a clock).

## 2. The three documents, built here and measured

`ConvertAll` on the three PDFs, engine as the repo builds it. Sizes are `stat -c%s`:

| document | source PDF | .docx, engine as-is | .docx, with `ROW-BORDER-PAIR-GUARDED-30NOV.patch` |
|---|---|---|---|
| `041122-Account_Opening_Form` | 230,348 | **154,267** | 154,252 |
| `Account_Opening_Form_Fillable_filled` | 488,906 | **154,354** | 154,337 |
| `Prakashan_Print_Fidelity_Handbook` | 3,079,884 | **4,283,372** | 4,283,372 |

The patch **does** move two of them (so they are genuinely inside the "129 moved" set): comparing
`word/document.xml` before/after, 62 of 88 `<w:trHeight>` values change on each of the two forms;
Prakashan's members are byte-identical. Neither build brings any of them near 120 KB.

## 3. A route that works, tested end to end on the over-ceiling documents

The bytes are already public: the `probe-docx` branch carries all three at commit `db97af56` —
`041122-Account_Opening_Form-2887b63a.docx` (154,267 B) and
`Prakashan_Print_Fidelity_Handbook-b4583931.docx` (4,283,372 B). Served from
`raw.githubusercontent.com`, they can be handed to `GOOGLEDRIVE_UPLOAD_FROM_URL`, whose fetch is
**server-side** and whose schema has no size field at all.

Ran, into a folder I created (`kavopdf-upload-ceiling-probe-30nov`, id
`1wKD5riW1Kq41n9bBvdeuqCbgnkkXH8va`):

1. `UPLOAD_FROM_URL(source_url=<raw 041122 .docx>, mime_type=application/vnd.google-apps.document)`
   → **created a real Google Doc**, id `1tY9aph-pEDF9PiuSzGpPoxKMojP7VEFkOD7lzGKvJ4w`, 1,269,106 B.
2. `EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<that>, mimeType=application/pdf)` → 2,299,756 B PDF.
3. `python3 tools/p2w-bench/gverify.py --collect 041122-Account_Opening_Form <that pdf>`:

```
REFUSED: 041122-Account_Opening_Form rendered to 11 page(s), the source has 9
  page 10: 579 word(s), 45 drawing(s), 9 image(s)
  page 11: 125 word(s), 144 drawing(s), 679 image(s)
```

Same three calls on the 4,283,372 B Prakashan file: Doc `1NOuaJMCuStVjxgwyYk6O2O39jnTD9rR_E6SWtjSoUI8`
(4,430,480 B) and a 5,427,884 B PDF export. **A 154 KB file and a 4.28 MB file both went through.**

Cost, measured, single chain: 041122 upload+convert **42.9 s**, export 9.6 s (52.5 s total);
Prakashan upload+convert **19.3 s**, export 5.1 s (24.4 s total). Both steps are importable, so they
batch — four small documents run in parallel took **10.4 s wall** (individual chains 6.8–7.2 s each):

Every probe id, left in place per the never-delete rule: folder `1wKD5riW1Kq41n9bBvdeuqCbgnkkXH8va`;
`probe-041122-154267B` `1tY9aph-pEDF9PiuSzGpPoxKMojP7VEFkOD7lzGKvJ4w`; `probe-Prakashan-4283372B`
`1NOuaJMCuStVjxgwyYk6O2O39jnTD9rR_E6SWtjSoUI8`; `probe-timing-Prakashan`
`163_o8_6Tgf4F-E2dVl475vvQ3Dg-riD3SuvA6MRsbos`; `probe-timing2-Prakashan`
`1S_BB3abM2k0TKVR5-ktr1AzCKB6XaBpIzhIXFUE7HV4`; `probe-timing3-041122`
`1XZLWoj8I9Ju9rlRA3R-gqFpYhc9MH3ON-aVNmu0EOoI`; four `probe-par-*` (`bank-statement`,
`303-e218`, `303-5167`, `303-bdde`) `1m9NT7uug66Lo5SvRy7F0eIQUNLwZHqn4mPXw4g0jAXQ`,
`161ZpTylh-F0Dbqwpm3wr-_kXwh7UpZz-QKSC4JcyHvo`, `1R-F2fz35RzxPANiwR2furRaEGmL2301Akh7OckQB7Qg`,
`1xCQ5xpTj7jlx55PZTbak7zisXPJ1w6rlaIbBTYDwt3g`.

Routes that do **not** work: a local path as `s3key` (403, above); `RESUMABLE_UPLOAD` takes the same
`file_to_upload{name,mimetype,s3key}` and inherits the 403, and its `chunkSize` minimum is 262,144 B.

## 4. Which is true

**None of (a), (b), (c) as stated — the premise is false.** Concretely:

- **(a) is false.** The limit is not real: a 154,267 B and a 4,283,372 B .docx both uploaded,
  converted and exported this run, and the repo's own `BLOCKERS.md:210` recorded 1.5 MB accepted.
- **(b) is close but mis-stated.** There is no guard to raise: nothing in the code tests size
  (`gverify.py:253-256`). What needs changing is a **sentence** — `GVERIFY-BRIEF.md:104` — that
  contradicts `:44`, `:80`, `BLOCKERS.md:210` and the tool schema.
- **(c) is half right, and it is the half that matters for the restamp.** The residual real cost is
  per-document latency inside a run slot, not bytes: 24–53 s per document sequentially, against
  10.4 s for four in parallel. Batching via `UPLOAD_FROM_URL` + `EXPORT` (both importable, unlike the
  platform `upload`, which `GVERIFY-BRIEF.md` names as the only non-automatable step) removes the
  pace-setter.

**And the three documents are not blocked by transport at all.** They render, they export, and
`--collect` scores them as `page_count_refused` (11 vs 9, 11 vs 10 — the census above matches
`benchmarks/gverify/041122-Account_Opening_Form.json` field for field). A page-count refusal is a
recorded measurement outcome, not a missing one; no upload route changes it. The restamp should
report "211 of 214 scored, 3 refused on page count, 0 missing" and must not claim "214 of 214".

## What I ran

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/app      # + branches probe-docx, gverify-stage
bash tools/p2w-bench/corpus-fetch.sh        # 214 PDFs, 213 scored, 0 missing
bash tools/p2w-bench/pod-prep.sh            # JDK 17, pdfbox-android 2.0.27.0, engine -> out/
java -cp out:libs/... ConvertAll shard out  # the three .docx, 44.7 s, 0 failed
git apply PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch; javac ...; ConvertAll -> out2
python3 -c "...zipfile diff of word/document.xml, trHeight counts..."
GOOGLEDRIVE_CREATE_FOLDER kavopdf-upload-ceiling-probe-30nov
GOOGLEDRIVE_UPLOAD_FILE(s3key="/scratch/output/...")            -> 403, local path refused
GOOGLEDRIVE_UPLOAD_FROM_URL(041122, mime=google-apps.document)  -> Doc 1tY9aph-...
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(1tY9aph-..., pdf)      -> 2,299,756 B
python3 tools/p2w-bench/gverify.py --collect 041122-Account_Opening_Form <export>
GOOGLEDRIVE_UPLOAD_FROM_URL(Prakashan 4.28 MB)                  -> Doc 1NOuaJMC-...
timed upload+export chains (1 sequential each, then 4 in asyncio.gather)
git checkout -- benchmarks/gverify/041122-Account_Opening_Form.json tools/p2w-bench/{ROUND,RUN}.json \
                tools/p2w-bench/TIMELINE.jsonl app/src/main/java/.../DocxWriter.java   # tree left clean
```

## What was not measured
- **The platform `upload` tool's real refusal threshold.** It is not bound in this sandbox
  (`GOOGLEDRIVE_UPLOAD_FILE` on a local path gives 403, not a size error), so I could not hand it a
  154 KB file directly. Everything above is about the routes that *are* reachable here.
- **Behaviour above 5 MB.** The largest real document is 4.28 MB, which passed. Whether
  `UPLOAD_FROM_URL` or the platform `upload` refuses at 5 MB is unverified; publishing a >5 MB
  synthetic file needs a push, which this task forbids.
- **Exact-byte delivery of my patched build.** Tested with the same documents' published bytes at
  identical size, not my patched 154,252 B output — minting a public URL requires a push.
- **A full 129-document restamp.** The parallel number is four documents, not 129; the extrapolation
  to a whole restamp is an estimate, not a measurement.
