# FINDING 18 DEC — box-isolation probe on eq-matrix-05

**Asked:** does removing text-bearing anchored `wps:txbx` shapes from `eq-matrix-05.docx` change how many
pages Google Docs renders? Isolate one box, then five, then all 35, and report the measured table.

**Delivered:** the LibreOffice half of the table, measured on 10 variants built from one base document.
**Not delivered: any Google Docs number.** The mandated measurement route could not be executed from this
session (the platform `upload` tool refuses files in `/scratch/output` when the work is delegated — exact
error below). Every Google cell in the table below reads NOT MEASURED. No Google number has been guessed.

---

## 1. Base document

| | |
|---|---|
| source PDF | `benchmarks/corpus-extra/eq-matrix-05.pdf` (also in the corpus release) |
| engine | repo `kavopdf/app` at `a8630bcfc58521b30a9f456a1d60d9bdefb05b78` ("report 18dec 02:53"), built with `tools/p2w-bench/build-engine.sh` |
| conversion | `java ConvertOne <pdf> <outdir>` — reported `pages=1 paragraphs=37` |
| base `.docx` | `/scratch/work/arms/base/eq-matrix-05.docx`, 8481 B, sha256 `1288eb25ae77f21e…` |
| anchored shapes | **36** `<wp:anchor>`, of which **35** carry a `<wps:txbx>` (text-bearing) and 1 does not |
| page box | `w:pgSz 11906 × 16838` twips = **595.3 × 841.9 pt**; `pgMar top=1649` (82.45 pt), bottom/left/right = 0 |
| sum of the 35 text-box heights | **419.9 pt** (29 of them are 159327 EMU = 12.55 pt, five are 116403 EMU = 9.2 pt, one is 130711 EMU = 10.3 pt) |
| lowest box bottom | 6310631 EMU = **496.9 pt** from the page top |
| last ink on page 1 (LibreOffice render) | **496.6 pt** |

The base docx is *not* byte-identical to the committed `benchmarks/gv-auto/eq-matrix-05.docx` (that one is
8259 B, sha `0e70e2cf…`, 35 `wps:txbx` / 36 anchors, recorded in `benchmarks/gverify/eq-matrix-05.json` as
Google = 2 at engine `562b4558`). The tree engine has moved since; both builds carry the same 36-anchor /
35-text-box structure, which is what this probe manipulates.

## 2. What each variant changes

One operation, applied by script, nothing else touched: **delete the `<w:r>` that contains the
`<wp:anchor>` holding the target `<wps:txbx>`.** The paragraph that held it is left in place, so a
variant differs from the base by the box and by nothing else — the same empty paragraphs remain in every
variant. `v06` is the one exception and it is labelled as such (it also deletes the paragraphs its
removals emptied).

Boxes are addressed by their document order among the **text-bearing** boxes (0 = topmost).

| variant | boxes removed | which | `wps:txbx` left | `wp:anchor` left |
|---|---|---|---|---|
| `base` | — | unmodified engine output | 35 | 36 |
| `v00_base_rewrite` | 0 | control: XML re-serialised, no box touched | 35 | 36 |
| `v01_rm1_top` | **1** | box 0, the topmost (`"a"`, bottom 204.5 pt) | 34 | 35 |
| `v02_rm1_bottom` | **1** | box 32, the lowest (`"21"`, bottom 496.9 pt) | 34 | 35 |
| `v03_rm1_widest` | **1** | box 17, the widest (`"Expanding along the rst row…"`, 3820642 EMU wide) | 34 | 35 |
| `v04_rm5_bottommost` | **5** | boxes 32, 34, 30, 31, 33 — the five lowest | 30 | 31 |
| `v05_rm35_all_text` | **35** | every text-bearing box | 0 | 1 |
| `v06_rm35_all_text_and_paras` | **35** | every text-bearing box **and** the paragraphs it emptied | 0 | 1 |
| `v07_rm1_nontxtbox_only` | 0 text-bearing | control: only the single non-text shape (319431 × 5537 EMU rule) removed | 35 | 35 |
| `v08_rm36_all_anchors` | 35 + the rule | every anchored shape | 0 | 0 |
| `v09_dup35_text_boxes` | **−35** (added) | control: each text box duplicated once, 25400 EMU lower → 70 boxes | 70 | 71 |

## 3. Measured table

LibreOffice: `soffice --headless --convert-to pdf`, page count from PyMuPDF.
Google Docs: the prescribed route — `upload(path=/scratch/output/<tag>.docx, tool_slug=GOOGLEDRIVE_UPLOAD_FILE,
toolkit=googledrive)` → s3key → `tools/p2w-bench/gpage-local.py --keys <map>`. **It could not be run** (§4).

| variant | boxes removed | **Google pages** | **LibreOffice pages** | LO last-page ink bottom |
|---|---|---|---|---|
| `base` | — | NOT MEASURED | **1** | 496.6 pt |
| `v00_base_rewrite` | 0 (control) | NOT MEASURED | **1** | 496.6 pt |
| `v01_rm1_top` | 1 | NOT MEASURED | **1** | 496.6 pt |
| `v02_rm1_bottom` | 1 | NOT MEASURED | **1** | 496.6 pt |
| `v03_rm1_widest` | 1 | NOT MEASURED | **1** | 496.6 pt |
| `v04_rm5_bottommost` | 5 | NOT MEASURED | **1** | 491.7 pt |
| `v05_rm35_all_text` | 35 | NOT MEASURED | **1** | 491.7 pt |
| `v06_rm35_all_text_and_paras` | 35 + paragraphs | NOT MEASURED | **1** | 490.8 pt |
| `v07_rm1_nontxtbox_only` | 0 text-bearing | NOT MEASURED | **1** | 496.6 pt |
| `v08_rm36_all_anchors` | 36 | NOT MEASURED | **1** | 491.7 pt |
| `v09_dup35_text_boxes` | −35 (70 boxes) | NOT MEASURED | **1** | 498.6 pt |

LibreOffice renders **1 page for all eleven variants**, including the one with twice as many boxes and the
one with none. So this half of the table is flat and carries no discriminating signal: **the LibreOffice
column cannot separate the variants, and therefore cannot speak to Google's behaviour at all.** `v09` is
the control that proves the flatness is a property of the renderer and not of the documents: adding 35
more text boxes (another 419.9 pt of nominal box height) still renders one page, because LibreOffice does
not charge anchored-box height to text flow.

## 4. Why there is no Google column

The prescribed route requires the platform `upload` tool to stage a `/scratch/output` file into an s3key
that `GOOGLEDRIVE_UPLOAD_FILE` will accept. In this session that tool exists but refuses the only files it
would accept from here:

```
upload(path="/scratch/output/eqb18-base.docx",
       tool_slug="GOOGLEDRIVE_UPLOAD_FILE", toolkit="googledrive")
-> error: "Files in /scratch/output are returned to the agent that delegated this task when you
   finish; they cannot be sent from inside the task."
```

with `path` anywhere else (`/scratch/work/...`) the tool is not reachable at all (`TOOL_NOT_FOUND`), and
`/scratch/input` and `/scratch/saved` are read-only. The direct call was also tried and refused for the
same reason the repo records from 28 Nov:

```
GOOGLEDRIVE_UPLOAD_FILE(file_to_upload={..., s3key: "/scratch/output/eqb18-base.docx"})
-> HTTP 403 "The file key does not belong to this project or session"
```

The only alternative that reaches Drive with local bytes is `GOOGLEDRIVE_UPLOAD_FROM_URL`, which needs a
public URL — that means committing the variants to a branch, which this task forbids, and the route is
itself recorded as giving wrong page counts. Every file-paste host in the sandbox egress allowlist
(`transfer.sh`, `0x0.st`, `gist.github.com`, `catbox.moe`, …) is explicitly blocked, so no other public URL
exists. No Google number is reported rather than one obtained by a route already measured to be wrong.

## 5. Mechanism

**The data does not support naming a mechanism.** The only mechanism sentence the measurements support is
about LibreOffice: it does not charge anchored text-box height to flow, so removing boxes (or doubling
them) leaves its page count at 1 and its last-ink bottom within 8 pt. Whether Google Docs does charge them
is exactly the question the missing column would have answered, and it remains open — the arithmetic that
would make the naive model predict two pages (419.9 pt of box height against 345.3 pt of clear space below
the last ink on an 841.9 pt page) is the arithmetic the already-refuted "Google stacks text-box heights in
flow" rule rests on, and nothing here re-tests it.

## 6. Finishing the Google leg (one step, needs a non-delegated session)

The eleven variants are delivered alongside this file under `arms18dec/`, each as
`arms18dec/eqb18-<tag>.docx` with a unique tag. From a session that can stage `/scratch/output` files:

```
# for each tag: upload(path=/scratch/output/arms18dec/eqb18-<tag>.docx,
#                      tool_slug=GOOGLEDRIVE_UPLOAD_FILE, toolkit=googledrive)  -> s3key
# write {"eqb18_<tag>": "<s3key>", ...} to /scratch/work/keys18dec.json   (never reuse a tag)
python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys18dec.json
```

Read `base` first: if it does not read 2, the instrument and the document disagree and no variant number
from that run should be used. Then `v01`–`v03` answer the single-box question, `v04` the five-box question,
`v05`/`v06`/`v08` the all-boxes question, and `v07`/`v09` are the controls that say whether any movement is
about text boxes at all.

## 7. Reproduce the LibreOffice half

```
git clone https://github.com/kavopdf/app && cd app
bash tools/p2w-bench/build-engine.sh
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertOne ../../benchmarks/corpus-extra/eq-matrix-05.pdf /scratch/work/arms/base
# variants: delete the <w:r> containing each target <wp:anchor>/<wps:txbx>, then
soffice --headless --norestore --convert-to pdf --outdir <out> <variant>/eq-matrix-05.docx
```

No engine source was modified. Nothing was committed.
