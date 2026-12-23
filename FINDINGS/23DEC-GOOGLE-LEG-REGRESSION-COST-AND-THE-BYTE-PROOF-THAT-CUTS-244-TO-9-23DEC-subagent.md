# What it costs to regression-check a Google-only engine change, end to end

Repo: `kavopdf/app`, cloned to `/scratch/work/CS` (fresh clone, `--depth 1`, 23 Dec 2026).
Nothing in the clone was modified. Every number below is either (a) printed by a command run in
this sandbox, or (b) quoted from a named line of a file in the clone. Where neither is available
it says **not determined without a Drive call**.

Two standing facts this file takes as given and then re-verified from the committed stores:

| fact | how it was checked here |
|---|---|
| 208 of 244 documents fail `18_displacement` in Google | counted from `benchmarks/gverify/*.json` (see §0) |
| 413/414/415 pass all checks in LibreOffice, fail `18_displacement` in Google | read out of both stores (see §0) |

---

## 0. The two measurements the rest of the file rests on

### 0.1 The Google store, counted from the committed JSON

```
$ python3 - <<'EOF'   # over benchmarks/gverify/*.json
... count records, refused, 18_displacement failures, fully clean ...
EOF
records 244 refused 0 18 fail 208 fully clean 27
```

and the three documents named in the brief, from the two stores:

```
$ python3 - <<'EOF'   # benchmarks/gverify/ and benchmarks/gverify-lo/
EOF
413_tagged_pdf_actualtext LO ok= True med_dy= 0.1   | Google 41/42 failed ['18_displacement'] med_dy 15.8
414_transparency_softmask LO ok= True med_dy= 0.1   | Google 41/42 failed ['18_displacement'] med_dy 15.8
415_inline_images         LO ok= True med_dy= 0.1   | Google 41/42 failed ['18_displacement'] med_dy 15.8
```

**How big the blind spot is, measured over the whole corpus** (both committed stores, one pass):

```
google 18 fails 208   lo 18 fails 148   both 144   google-only (LO blind) 64
of those, LO clean 42/42: 46
google fully clean: 27
```

So **64 documents pass `18_displacement` in LibreOffice and fail it in Google, and 46 of those are
`42/42` clean in LibreOffice** — a document the secondary renderer calls perfect and the primary one
calls displaced. That is the population `regress.py --check` structurally cannot see.

### 0.2 The engine, and the report as it actually prints today

```
$ python3 -c "import sys;sys.path.insert(0,'tools/p2w-bench');import gverify;print(gverify._engine_now())"
engine in tree: 64b0ff96fafdab9b
```

```
$ python3 tools/p2w-bench/gverify.py --report | head -4        (real 1.4 s)
  244 verified | 27 pass every check offered | 217 fail at least one | 0 refused (page count)
    current against the engine in the tree (64b0ff96fafdab9b): google 244 of 244, libreoffice 235 of 244
    of those, carrying the engine stamp itself: google 244 of 244, libreoffice 235 of 244
    CLEAN on google      27 measured on THIS engine + 0 carried from older engines = 27
```

**Disagreement, resolved from the file** (OWNERSHIP §4f): the brief quotes
`243 verified | 27 pass | 216 fail`. The store holds 244 JSON records
(`ls benchmarks/gverify/*.json | wc -l` → `244`), and `--report` prints 244/27/217. The 243/216
figures are one document short; 244 is what the store contains. `--report` is the tool that owns
this number, so its line is the one quoted above.

---

## 1. Exactly how many Drive operations one document costs, and how long it takes

### 1.1 The four tools, by code

**`gcheck.py` — the full-corpus driver: 5 Drive calls per document (3 that carry information,
2 cleanup).** The whole per-document body is `measure()`:

```python
# tools/p2w-bench/gcheck.py:123
up = await GOOGLEDRIVE_UPLOAD_FROM_URL(source_url=base + stem + ".docx", name=name,
        mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
# tools/p2w-bench/gcheck.py:136
c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
# tools/p2w-bench/gcheck.py:142
e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
# tools/p2w-bench/gcheck.py:150
code = gverify.collect(stem, arts[0]["workspace_path"])
# tools/p2w-bench/gcheck.py:154-160  (finally block)
if not keep:
    for fid in made:                     # made[] holds the uploaded file id AND the Doc id
        await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
```

* `made` gets two ids (`gcheck.py:135` `made.append(fid)`, `gcheck.py:141` `made.append(did)`), so the
  cleanup loop is **two** `DELETE_FILE` calls. `--keep` (`gcheck.py:210`) suppresses both.
* Worst case is 6: if the upload returns no id, one `GOOGLEDRIVE_FIND_FILE` runs (`gcheck.py:128-132`).
* One extra non-Drive fetch per document: `gpage.fetch_asset(base + stem + ".docx")` (`gcheck.py:98`)
  pulls the release asset over HTTPS so the bytes can be parsed and hashed before any Drive call.
* `gcheck.py:18` says it in one line: *"One program, four calls per document, no per-file tool call"*
  — that is the information-bearing count plus one; the code as written makes **five** because the
  cleanup deletes both objects.

**`gpage.py` — page count only: 5 Drive calls, same shape** (`gpage.py:158` upload-from-URL,
`:171` copy, `:178` export, `:212` delete loop over `made`, which gets both ids at `:170` and `:177`).

**`gmeasure.py` — one arm, one document: 3 Drive calls, and no cleanup.**
`gmeasure.py:165` `GOOGLEDRIVE_UPLOAD_FILE`, `:178` `GOOGLEDRIVE_COPY_FILE_ADVANCED`,
`:189` `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`. Plus **one** `FIND_FILE` (or a `CREATE_FOLDER`)
for the experiment folder, once per invocation, not per document (`gmeasure.py:240-249`).
Nothing is deleted, so each arm leaves an uploaded .docx and a Google Doc behind
(`gmeasure.py:56-57` says so: *"No document in Drive is deleted"*).

**`gverify.py` — the `--plan` / `--collect` path: 3 Drive calls per document, made by the caller.**
`gverify.py:20-38` (docstring) specifies the caller's three steps: `upload` → `CREATE_FILE` with
`mimeType="application/vnd.google-apps.document"` → `EXPORT_GOOGLE_WORKSPACE_FILE`, then
`gverify.py --collect`. `gverify.py:50`: *"Google Drive allows ~1000 requests per 100 s per user and
this is three per document"*. This path is not automatable end to end: the platform `upload` tool
cannot be called from inside a program (`gcheck.py:5-7`, `gpage-local.py:20-28`).

**`refresh-google.py` — the cheap re-render of .docx already in Drive: 3 Drive calls, no upload, no delete**
(`refresh-google.py:145` resolve via `GET_FILE_METADATA`/`FIND_FILE`, `:170` copy, `:180` export).

### 1.2 So the corpus costs this many Drive calls

| driver | per document | 244 documents | of which information-bearing |
|---|---|---|---|
| `gcheck.py --jobs N` | 5 | **1 220** | 732 |
| `gpage.py --jobs N` | 5 | 1 220 | 732 |
| `gmeasure.py` (per arm) | 3 (+1 folder find per call) | 732 | 732 |
| `refresh-google.py` | 3 | 732 | 732 |

`244 × 3 = 732` (`gverify.py:505`) against the ~1000-per-100-s allowance is **73 s of quota**
(`732 / 1000 × 100`), i.e. 3–5 % of it, exactly as `gverify.py:505-506` states. Quota is not the
constraint; wall clock is.

### 1.3 How long one document takes

**What the repo measured** (its own instrument, its own words):

* `gverify.py:503-505`: *"Measured 22 Dec from this file's own timestamps: a Google round-trip is
  5.5-9.1 seconds per document (median 9.1, best session 46 documents in 4.1 minutes)."*
  46 documents / 246 s = **5.3 s per document** in the best session.
* `FIXER-BRIEF.md:40-41`: *"`gcheck.py --tag <tag> --suffix <label> --stems-from <chunk> --jobs 4`,
  four Drive calls a document, **~6 s each at jobs 4**"*.
* `corpus-changed.py:4` and `google-needed.py:4`: a full Google restamp is **~54 minutes**
  (≈13.3 s/document).

**What I measured here** (read-only, 3 Drive calls, no write of any kind):

```
$ run_program: GOOGLEDRIVE_FIND_FILE ×3, timed
call 0 ok files= 96 1.75s
call 1 ok files= 96 1.56s
call 2 ok files= 96 1.50s
median latency 1.56s
```

So one Drive round trip from this sandbox is **~1.56 s**, which is a *floor* for each of the five
calls `gcheck` makes (an upload-from-URL makes Drive fetch and import the file; an export makes Drive
lay the document out — both are slower than a metadata read). At 1.56 s × 5 = **7.8 s** per document
at `--jobs 1`, before any local work.

The local half is small but not zero, and I measured it:

```
$ time python3 tools/p2w-bench/verify_google.py \
      benchmarks/realworld/041122-Account_Opening_Form.pdf (same file as the render) \
      --docx probe-docx/041122-HEAD-268e6cef.docx --json /tmp/vg.json
041122-Account_Opening_Form.pdf        43/47 FAIL
real 0m6.029s          (9-page form, 47 checks)

$ same on probes/22DEC-linebox/415_base_control.pdf (1 page)
415_base_control.pdf                   42/42 PASS
real 0m0.380s

$ time soffice --headless --convert-to pdf --outdir /tmp/lo 415_base_control.docx
real 0m1.166s
```

`gverify.collect()` runs both of those per document (`gverify.py:795-798` subprocess
`verify_google.py … timeout=280`; `gverify.py:853` then `collect_lo(name)`), so add **0.4–6 s of
scoring plus ~1.2 s of soffice** to every Google round trip.

**The per-document cost, stated three ways** (arithmetic done in a script, not in the head):

| mode | per document | 244 documents | fits one 300 s call? |
|---|---|---|---|
| `--jobs 1`, best measured round trip (5.5 s) + local | 5.5 + ~1.5 = **~7 s** | 1 342 s = **22.4 min** | no — 5 calls |
| `--jobs 1`, median round trip (9.1 s) + local | 9.1 + ~1.5 = **~10.6 s** | 2 220 s = **37.0 min** | no — 8 calls |
| `--jobs 4`, measured (~6 s/document) | **~6 s** | 1 464 s = **24.4 min** | no — 5 calls |
| the 54-minute figure (13.3 s/document) | 13.3 s | 3 245 s = **54.1 min** | no — 11 calls |

Why `--jobs 4` is only ~1.5–1.7× faster than `--jobs 1` rather than 4×: the semaphore wraps the whole
per-document coroutine, including the local `verify_google.py` subprocess and the soffice conversion
(`gcheck.py:173-178` `sem = asyncio.Semaphore(a.jobs)` … `async with sem: return await measure(...)`),
and those are CPU-bound on the pod, so they serialise. **The exact wall clock of the four Drive calls
themselves (upload-from-URL, copy, export) is not determined without a Drive call** — I measured only a
metadata read, and deliberately did not spend write calls on a cost question.

---

## 2. Does a full 244-document Google re-measure fit inside one run?

**No.** Every measured figure above is 22.4–54.1 minutes, and the limit is 300 s per foreground
command — the repo states the same ceiling in its own tools:

* `corpus-slice.py:2` — *"build the corpus cache in slices that each fit one **290 s** call"*
* `corpus-slice.py:6` — *"the platform kills a call at 290 s"*
* `corpus-convert.py:262` — *"the gate then ran past the **300 s** call limit"*
* `measure-parallel.py:129` — *"seconds of measuring this pass may use (default 245, under the 300 s cap)"*

**The resumable unit is one document.** Each document ends in `gverify.collect()` → `_write(name, rec)`
(`gverify.py:980`), which writes `benchmarks/gverify/<stem>.json` — one file per document, written
atomically at the end of that document. Nothing is held in memory between documents, and `plan()`
skips any document `_done()` already accepts (`gverify.py:354-406`), so a killed call loses at most
the document in flight. At the command level the resumable unit is a **stem list file**: `gcheck.py`
takes `--stems-from <file>` (`gcheck.py:167`) and measures exactly those, so a run can be handed
chunk 1..N.

**How many runs**: `ceil(total / 300)` from the table above —

* `--jobs 4` (~6 s/doc): 50 documents per call → **5 calls** for 244.
* `--jobs 1` (9.1 s/doc): 32 documents per call → **8 calls**.
* the 54-minute instrument (13.3 s/doc): 22 documents per call → **11 calls**.

**And the Google leg is not the whole cost of an engine change.** End to end, a Google-wide change
also pays:

| leg | cost | source |
|---|---|---|
| rebuild the corpus | 244 × ~10.6–11 s = **43–45 min**, in slices (3 slices at 4 workers ≈ 10 min, sliced at 240 s) | `corpus-convert.py:13` (*"213 conversions at ~10.8 s each is 38 min in one process and about 10 min across four"*), `corpus-slice.py:5-6` |
| the LibreOffice / `.txt` / debt leg (`score-slice` → `rank` → `regress`) | **~43 min** if forced over all 244 | `score-slice.py:11` (*"A full score is ~43 minutes"*), `probe-lo.py:6` |
| `regress.py --check` itself | **12.6 s** — it compares CSVs and a fingerprint, it does not re-measure | `corpus-convert.py:9`, `postcommit-gate.sh:16` |
| the Google leg | **22.4–54.1 min** | §1.3 |

Total for a full, forced, both-renderer check of a Google-wide change: **~110–140 minutes of compute
and 14–28 foreground commands** (5–11 for Google, 9–11 for the build, 9 for the local score). That is
the honest size of "regression-check a Google-wide engine change end to end" as the tools stand.

**Note on `--restamp`:** `gverify.py --plan 0 --restamp` is the flag that measures every document on
the engine in the tree regardless of byte proof (`gverify.py:448-456`: *"a full pass on the current
engine is now one flag away, 244 documents in 22-37 minutes"*). It is `--plan 0` that means "no cap"
(`gverify.py:511`), so the whole-corpus form cannot be one call; the per-document record is still what
makes it resumable.

**A disagreement in the repo's own cost claims, stated rather than papered over:** `OWNERSHIP.md:346`
and `:422` say *"a build is 7-8 s and the 244-document conversion is about 90 s"*. Two independent
tools disagree: `corpus-convert.py:13` (~10.8 s/document → 44 min for 244) and `corpus-slice.py:5-6`
(11 s/document, 4 workers, ~10 min, sliced at 240 s). Both agree with each other and both are about
the same operation; 90 s for 244 conversions would be 0.37 s each, which neither tool has ever
measured. **I could not settle this by running it** — the clone has no `javac`
(`which java javac` → not found) and `build-engine.sh:36-40` fetches a JDK over the network, so the
corpus cannot be built here. The 43–45 min figure is the one two tools corroborate.

---

## 3. Is there any cheaper detector of a Google-side regression than re-measuring all 244?

### 3.1 A local proxy for `18_displacement` — **does not exist**

`18_displacement` is, by construction, a comparison between the source PDF's runs and the **rendered**
PDF's runs: `verify_google.py:6362-6366` builds the scored population from `s_runs` (source) and
`pairs` (source↔render), and `:6452` writes the verdict from `bad_pages`, which is computed over
`ds = [(g["roy"] - r["roy"], r["size"]) for r, g in pairs …]`. There is no render, there is no `dy`.
Nothing in the file offers a mode that runs it without a render:

* **`verify_google.py` has no proxy mode.** Its usage is `verify_google.py <source.pdf> <google-export.pdf> [--docx …]`
  (`verify_google.py:18-19`) and `main()` refuses with fewer than three arguments
  (`verify_google.py:7021-7023`: `if len(argv) < 3: print(__doc__); return 2`). The only flags are
  `--docx`, `--json`, `--detail`, `--list-checks` (`verify_google.py:7016-7040`). **Does not exist.**
* **A local Google renderer does not exist.** `grender.py:20`: *"There is no Google renderer you can
  install."* `grender.py:22-24` gives the only path: upload → copy as a Google Doc → export as PDF.
  **Does not exist.**
* **A `-Dp2w` flag that prints the flow the Google leg would see — the flag exists, the proxy does not.**
  `ENGINE-FLAGS.md` lists 30 properties, including `p2w.traceLines` (file `DocxWriter.java`),
  `p2w.census` and `p2w.debugFlow`. `-Dp2w.traceLines=<file>` writes *"One line per line written …
  which writer put it where, and what the flow's positioner did around it"* (`DocxWriter.java:6888-6893`).
  `-Dp2w.census=<file>` counts which writer placed each line and which assignments rewound the flow
  (`DocxWriter.java:2328-2346`, `ENGINE-FLAGS.md` §"The two that matter most"). `-Dp2w.debugFlow`
  prints `flowTw / budgetTw / overTw` per page. **All three report what the engine WROTE, not what
  Google LAID** — and the gap between the two is exactly the defect: the engine wrote a 0.65 pt line
  box and Google laid it at 12.66 pt (`linebox.py:20-31`). A trace of the writer cannot see a floor
  applied by the renderer after the file left the writer.
* **A tool that approximates Google's line box locally — partially, and not as a detector.**
  `linebox.py:86-87` codes Google's floor as a constant: `F_FACTOR = 11.5`, *"Google laid an 11 pt line
  box at 12.66 pt (253 twips) where the declaration was 13 twips. 1.15 × 11 × 20 = 253"*. The same
  1.15 em constant appears in `fragrow.py:70` (`LINE_FACTOR = 1.15`) and `pgcensus.py:70`
  (`box = int(round(mark / 2.0 * 1.15 * TW))`). All three use it to **predict or build a box height**;
  none computes a predicted `med_dy` for a document. `grep -ln med_dy tools/p2w-bench/*.py` →
  `18disp_rank1.py gverify.py prove_checks.py tablegap-screen.py verify_google.py`, and every one of
  those five takes a rendered PDF as an input.
* **The closest thing that exists: `tablegap-screen.py`, and its own docstring refuses the claim.**
  It renders the .docx with LibreOffice, runs `verify_google.py`'s own matcher over it, reads `med_dy`
  out of `18_displacement`'s detail, and screens on `|median per-run dy| >= 2.0 pt`
  (`tablegap-screen.py:17-30`). Its "WHAT IT DOES NOT DO" paragraph: *"It also cannot reach Google,
  which is the renderer that decides: a document this screen passes is a CANDIDATE for a Google run,
  not a result."* Measured against the corpus (§0.1) that screen is blind on **64 documents** — it is
  a screen for the LibreOffice leg, which is the leg that cannot see this class.

### 3.2 The cheaper detector that does exist: a byte proof, not a proxy

There is no way to *predict* Google's verdict, but there is a way to know which verdicts **cannot have
changed** — and that is a proof, not an approximation:

* `gverify._record_current()` (`gverify.py:291-353`): a stored row is current if the `word/document.xml`
  hash it was measured on equals the hash the tree's build emits — *"A document whose
  `word/document.xml` is unchanged cannot have a different Google verdict"* (`gverify.py:252-256`).
  **Zero Drive calls.** The report prints how many rows are current on that weaker evidence
  (`gverify.py:1408-1435`, the `CLEAN on … measured on THIS engine + … carried` lines).
* `corpus-changed.py --record` / `--list` (`corpus-changed.py:125-198`): hashes every .docx against the
  previous build and writes the changed list. Its own docstring carries the reason it exists:
  *"An attempt costs a 54-minute Google restamp of all 213 documents"* (`corpus-changed.py:4`), and an
  engine change typically touches a fraction: *"2 of 213 documents on one patch, 8 of 72 on another"*.
  `gverify.py:252-256` records a measured case: *"the engine change immediately before it had moved
  9 documents (`benchmarks/DOCX-CHANGED.json`: 'changed 9 of 244 … word/document.xml byte-identical to
  HEAD's on the other 235')"*.
* `grestamp.py --prove` / `--stamp` (`grestamp.py:14-30`): carries a verdict onto the new engine on a
  per-zip-entry content proof, *"never changes a verdict"*, and leaves `restamped_from`,
  `restamp_proof`, `restamp_at` in the row. **Zero Drive calls.** It needs two conversion directories
  (`grestamp.py:70-72`: *"--prove needs two conversion directories"*).
* `google-needed.py --need` (`google-needed.py:12-22`): *"a document LO fails is failing something
  Google also fails, and it cannot be clean"*. Run here:

  ```
  $ python3 tools/p2w-bench/google-needed.py --status
    scored in Google : 244
    rendered in LO   : 244
    LO settles       : 171  - LO fails a check Google also fails, so not clean
    need Google      : 73
    saving           : 70% of the uploads
  ```

  73 uploads instead of 244 — but this rule is one-directional (LO fail ⇒ Google fail) and therefore
  **cannot see a Google-only regression in a document that already fails in LibreOffice**. It is a
  saving on *deciding* documents, not a detector of a Google-side worsening.

**The cheapest honest detector, priced:**

| approach | Drive calls | wall clock | what it can miss |
|---|---|---|---|
| full `gcheck` over 244 | 1 220 (732 value-bearing) | 24–54 min, 5–11 calls | nothing |
| `gverify --plan 0 --restamp` over 244 | 732 (caller-made) | 22–37 min, 5–8 calls | nothing (but not automatable end to end) |
| byte proof + measure only the changed documents | 5 × N (N = changed docs, typically 5–9 → **25–45 calls**) | **~1 min**, one call | a document whose `word/document.xml` is identical but whose *other* parts moved — `p2w.py:2044-2050` names exactly this hole in `corpus-changed.py`'s manifest, which hashes `word/document.xml` only while `DocxWriter` also writes `styles.xml`, `settings.xml`, `theme1.xml`, `docProps/*` |
| LO screen (`tablegap-screen.py` / `google-needed.py`) | 0 | seconds | everything Google-only — 64 documents in this corpus |
| a single-document probe (`gmeasure.py`, 3 calls; `gpage-local.py`, 3–5) | 3–5 per document | ~10–20 s | everything except the document probed |

So: **there is no local proxy for the Google-only class, and the 46 LibreOffice-clean / Google-displaced
documents are the proof.** What exists is a byte proof that removes work, and a per-document probe that
lets a fixer see one document for 3 Drive calls instead of 244.

---

## 4. The shortest recipe: land a Google-only engine change without leaving Google lagging

Order matters: **carry the verdicts forward before you re-measure** (`OWNERSHIP.md` §4b: *"That is the
mechanical reason the Google half is permanently behind: the carry-forward exists and nobody runs it.
Order: `corpus-changed.py --record`, then `grestamp.py --stamp`, then measure."*), and **record the
attempt in the same run** (`OWNERSHIP.md` §4b: *"a change you land must be recorded in `ATTEMPTS.json`
in the same run"*).

Every command below is quoted from the tool that owns it; flags verified against the argparse in the
file named beside it.

```bash
#  1  take the slot (nothing before this counts)
python3 tools/p2w-bench/round.py --claim-fixer

#  2  keep the previous build, then rebuild in slices until it says DONE
#     (grestamp --prove needs TWO conversion directories: grestamp.py:70-72)
cp -a /scratch/work/p2w/out /scratch/work/out_prev
python3 tools/p2w-bench/corpus-slice.py            # repeat until DONE (corpus-slice.py:20-24)

#  3  which documents did the change actually touch?
python3 tools/p2w-bench/corpus-changed.py --record    # refuses if a previous list is unmeasured (corpus-changed.py:137-149)
python3 tools/p2w-bench/corpus-changed.py --list > /scratch/work/changed.txt

#  4  carry every unchanged verdict onto the new engine — 0 Drive calls
python3 tools/p2w-bench/grestamp.py --prove /scratch/work/out_prev /scratch/work/p2w/out --from <old-engine>
python3 tools/p2w-bench/grestamp.py --stamp --from <old-engine> --write

#  5  the local legs must be green BEFORE anything lands
python3 tools/p2w-bench/score-slice.py            # repeat until DONE (score-slice.py:11-25)
python3 tools/p2w-bench/rank.py
python3 tools/p2w-bench/regress.py --stamp --only docx
python3 tools/p2w-bench/regress.py --check        # must print PASS  (regress.py:12-14)

#  6  publish this build once — gcheck measures RELEASE ASSETS, not local files
gh release create p2w-arm-<label> --title "<what this arm is>"
gh release upload p2w-arm-<label> /scratch/work/p2w/out/*.docx      # gcheck.py:22

#  7  measure ONLY the changed documents in Google, ~50 stems per call
split -l 50 /scratch/work/changed.txt /scratch/work/chunk-
python3 tools/p2w-bench/gcheck.py --tag p2w-arm-<label> --suffix <new-label> \
        --stems-from /scratch/work/chunk-aa --jobs 4     # one call per chunk file
#     --suffix MUST be new for every arm (gcheck.py:26-28, :204): a reused label measures
#     whatever the earlier upload left behind.

#  8  prove the Google number is now current — this is the step that fails silently
python3 tools/p2w-bench/gverify.py --report | head -4
#     must read:  current against the engine in the tree (<tree engine>): google 244 of 244
#                 CLEAN on google  N measured on THIS engine + 0 carried from older engines

#  9  only if step 8 still shows rows on an older engine: measure them, in chunks of ~50
python3 tools/p2w-bench/gverify.py --plan 0 --restamp | tail -n +2 > /scratch/work/stale.txt
python3 tools/p2w-bench/gcheck.py --tag p2w-arm-<label> --suffix <another-new-label> \
        --stems-from /scratch/work/stale.txt --jobs 4

# 10  record what happened, in this run
python3 tools/p2w-bench/attempt.py --class 18_displacement --outcome <kept|reverted> \
        --moved <n> --completed <n> --total 244 --reason "<one line>"
```

**Why step 7 is the whole trick, priced:** a typical engine change moves 5–9 documents
(`corpus-changed.py:4`, `gverify.py:252-256`). 9 × 5 = **45 Drive calls** and ~82 s at 9.1 s/document —
one foreground command, comfortably inside 300 s. The same check run as a full corpus is 1 220 Drive
calls and 5–11 commands. The gate is not weakened: the documents that were *not* measured are the ones
whose `word/document.xml` is byte-identical, and `grestamp.py:22-26` refuses any document whose bytes
moved rather than carrying it.

**If step 4's proof cannot be produced** (no previous build kept, so only one directory exists), the
byte carry-forward still happens without it: `_record_current()` accepts a row on its `docxml` hash
alone (`gverify.py:291-353`), and `--report` will say `N measured on THIS engine + M carried from older
engines`. That state is honest but it is not the single-engine store `OWNERSHIP.md` §4o asks for; the
one-time catch-up is `gverify.py --plan 0 --restamp`, chunked, 5–8 commands.

**What is still slow no matter what:** the Google leg on the documents that *did* change, and the
corpus rebuild. A Google-wide change (one that moves every document) has no cheap path — it is the full
1 220 Drive calls and 5–11 commands, and no tool in the repo can shorten it, because
`18_displacement` is defined against a Google render (`verify_google.py:6362-6452`) and there is no
Google renderer to install (`grender.py:20`).

---

## 5. Everything measured here, with the command or line it came from

| number | value | source |
|---|---|---|
| documents in corpus | 244 | `wc -l benchmarks/corpus-manifest.txt` → 244; `ls benchmarks/gverify/*.json \| wc -l` → 244 |
| Google rows in store | 244, all engine `64b0ff96fafdab9b`, 0 refused | python count over `benchmarks/gverify/*.json` |
| engine in tree | `64b0ff96fafdab9b` | `gverify._engine_now()` |
| documents failing `18_displacement` in Google | 208 | same count |
| fully clean in Google | 27 | same count |
| LO fails `18_displacement` | 148 | count over `benchmarks/gverify-lo/*.json` |
| Google fails / LO passes (blind spot) | 64, of which 46 LO-clean 42/42 | same |
| 413/414/415 in LO | 42/42, `18_displacement` med_dy 0.1, engine `7cef7b3b4a2da27c` | both stores |
| 413/414/415 in Google | 41/42, fail `18_displacement`, med_dy 15.8 | `benchmarks/gverify/<name>.json` |
| `--report` line | `244 verified \| 27 pass every check offered \| 217 fail at least one \| 0 refused` | `gverify.py --report` |
| Drive calls per document, `gcheck` | 5 (upload, copy, export, 2 deletes) | `gcheck.py:123,136,142,150,154-160` |
| Drive calls per document, `gpage` | 5 | `gpage.py:158,171,178,212` |
| Drive calls per document, `gmeasure` | 3, no cleanup | `gmeasure.py:165,178,189` |
| Drive calls per document, `gverify --collect` | 3, caller-made | `gverify.py:20-38`, `:50` |
| full corpus, `gcheck` | 1 220 calls (732 value-bearing) | `244 × 5`, `244 × 3` |
| quota cost of 732 calls | 73 s of a 1000/100 s allowance | `gverify.py:50,505` |
| round trip per document | 5.5–9.1 s (median 9.1), best session 5.3 s | `gverify.py:503-505` |
| per document at `--jobs 4` | ~6 s | `FIXER-BRIEF.md:40-41` |
| one Drive read, this sandbox | median 1.56 s (3 calls) | `run_program` × 3 `GOOGLEDRIVE_FIND_FILE` |
| `verify_google.py`, 9-page form | 6.03 s, 47 checks | timed run |
| `verify_google.py`, 1-page probe | 0.38 s, 42 checks | timed run |
| `soffice` docx→pdf | 1.17 s | timed run |
| full corpus, `--jobs 4` | 24.4 min = 5 calls of 300 s | computed |
| full corpus, `--jobs 1` | 22.4–37.0 min = 5–8 calls | computed |
| the 54-minute figure | 54.1 min = 11 calls | `corpus-changed.py:4`, `google-needed.py:4` |
| corpus rebuild | 43–45 min (244 × ~10.6–11 s) | `corpus-convert.py:13`, `corpus-slice.py:5-6` |
| local score leg | ~43 min | `score-slice.py:11` |
| `regress.py --check` | 12.6 s | `corpus-convert.py:9`, `postcommit-gate.sh:16` |
| documents needing a Google upload | 73 of 244 (70 % saved) | `google-needed.py --status` |
| typical engine change | 5–9 documents moved | `corpus-changed.py:4`, `gverify.py:252-256` |

### Things I looked for and did not find

* A `verify_google.py` mode that scores a .docx without a render — **does not exist** (`verify_google.py:18-19`, `:7021-7023`).
* A local Google renderer — **does not exist** (`grender.py:20`).
* Any tool that computes `med_dy` / `18_displacement` from a .docx alone — **does not exist**
  (`grep -ln med_dy tools/p2w-bench/*.py` → 5 tools, all render-taking).
* A `-Dp2w` flag that prints Google's layout — **does not exist**. The flags that exist
  (`p2w.traceLines`, `p2w.census`, `p2w.debugFlow`) print the engine's own writer and flow, not the
  renderer's floor (`DocxWriter.java:6888-6893`, `:2328-2346`, `ENGINE-FLAGS.md`).
* A tool that measures only the changed documents in Google in one command, end to end —
  **does not exist as one command**: `corpus-changed.py --list` produces the list and `gcheck.py
  --stems-from` consumes it, but nothing pipes them (step 7 above is that pipe, written out).

### Not determined without spending Drive calls

* The true wall clock of `GOOGLEDRIVE_UPLOAD_FROM_URL` / `COPY_FILE_ADVANCED` /
  `EXPORT_GOOGLE_WORKSPACE_FILE` individually. I measured a metadata read (1.56 s) only, and did not
  spend write calls to time them.
* Whether `gcheck --jobs 4` on this pod actually delivers ~6 s/document. That figure is the repo's own
  measurement (`FIXER-BRIEF.md:41`), not mine.
* Whether the corpus rebuild is 90 s (`OWNERSHIP.md:346`) or 43–45 min (`corpus-convert.py:13`). No
  `javac` in this sandbox and `build-engine.sh` fetches a JDK over the network, so the build could not
  be run here.

---

## 6. One-line answer

A full Google re-measure of the corpus costs **1 220 Drive calls (732 that carry information) and
22–54 minutes — 5–11 foreground commands, because one document is the resumable unit and 300 s holds
only ~50 at `--jobs 4` / ~32 at `--jobs 1`**. There is **no cheap local proxy** for `18_displacement`
(no proxy mode in `verify_google.py`, no installable Google renderer, and the LibreOffice screen is
blind on 64 documents, 46 of them LO-clean). What does exist is a **byte proof**: carry the verdicts
forward (`corpus-changed.py --record` → `grestamp.py --stamp`), measure only the 5–9 documents whose
`word/document.xml` moved — **25–45 Drive calls, about a minute** — and finish by reading
`gverify.py --report` to prove nothing is left on an older engine.
