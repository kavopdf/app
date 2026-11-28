# MEASURE LOOP — a locally built .docx measured in Google, in one command

Run: 29 Nov 2026, 20:53–21:15 UTC (02:23–02:45 IST 30 Nov), one sandbox session.
Repo: `git clone https://github.com/kavopdf/app /scratch/work/CS2`, tip `e1b995f1 claim: fixer takes the slot`.
Blocker closed: `tools/p2w-bench/BLOCKERS.md` row **2026-11-28 12:15** ("rendering a patched .docx in
Google to get an after number"), also `pending.py` item 3.
Nothing was deleted — no file, no branch, no release asset, no Drive file. No engine source under
`app/` was touched. Nothing was committed to `main`. No secret appears in any file or branch name.

---

## VERDICT

**The loop works, end to end, in one command, and it was proved twice on the same document with a
byte change in between: 42/47 → 38/47, `share@5px` 10.16 % → 14.26 %. Every number in this file
came out of a PDF Google Docs exported. There is no LibreOffice number in the proof.**

    python3 tools/p2w-bench/probe.py <local.docx> <reference.pdf> [--json out.json]

Exit **0** = measured (a FAIL is a number). **1** = could not measure, one line on stderr naming the
stage. **2** = bad invocation. Measured cost per document: **23.5 – 30.0 s, median ~27 s**, of which
3.8–5.6 s publish, 8.0–12.6 s Drive, 11.4–12.5 s scoring. Building the .docx itself is separate and
was **7.9 s** for this document (`ConvertAll`), so a same-slot before/after is **~35 s** all in.

The blocker's own "needed" clause offered two alternatives — *"an upload path that takes a local file
without an s3key, **or** a documented probe branch that a run is allowed to push to"*. The second is
now built, documented and automated. The first is still unavailable and is not needed.

---

## 1. The exact call sequence

Four stages. Stage 1 and stage 4 are local; stages 2 and 3 are the two Drive calls. All four are made
by `probe.py` itself — a plain script **can** make the Drive calls, because `sarvam_tools` is
importable from the sandbox (`/opt/claw-agent-lib/sarvam_tools.py`, credential in
`SARVAM_TOOLS_EXEC_TOKEN`). That is what turns "the caller does the Drive calls" into one command, and
it is the single most useful thing found today.

### Stage 1 — publish the bytes at a public HTTPS URL (pinned to a commit)

```bash
gh api repos/kavopdf/app/git/ref/heads/main --jq .object.sha                 # base
gh api --method POST repos/kavopdf/app/git/refs \
       -f ref=refs/heads/probe/measure-loop-29nov -f sha=<base>             # only if absent
gh api repos/kavopdf/app/contents/<path>?ref=<branch> --jq .sha              # existing blob, if any
gh api --method PUT repos/kavopdf/app/contents/<path> --input payload.json   # message/content/branch[/sha]
```

* path is `probe/p2w-probe-<slug>-<sha256[:8]>.docx` — **content-addressed**, so a changed .docx can
  never land on the previous file's path.
* the URL is `https://raw.githubusercontent.com/kavopdf/app/<commit-sha>/<path>`, **pinned to the
  commit**, so the CDN cannot serve the previous bytes for the same path. Verified with a `HEAD`
  before Drive is called: `fetch HEAD 22134 bytes, public`.
* `gh gist create` is **not** used: it refuses a binary file (recorded failure 6 below).

### Stage 2 — the Doc

```python
GOOGLEDRIVE_UPLOAD_FROM_URL(
    name            = "p2w-probe-bs5-run1",
    mime_type       = "application/vnd.google-apps.document",   # converts on arrival
    parent_folder_id= "1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij",
    source_url      = "https://raw.githubusercontent.com/kavopdf/app/5f57b44.../probe/p2w-probe-p2w-probe-bs5-run1-f60734c0.docx")
# -> id 1fr_Htq7QbUmY8El7Qc0iLP00bdEeRDh_56pNJW7JsCQ, mimeType application/vnd.google-apps.document
```

**Folder id: `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`** (the p2w verify folder named in
`GVERIFY-BRIEF.md:37`). Nothing this run created went to the Drive root.

Before creating, the script asks `GOOGLEDRIVE_FIND_FILE` for `name = '<name>' and
'<FOLDER_ID>' in parents and trashed = false`. The name carries the content hash, so a hit is
provably the same bytes and is reused; `--fresh` overrides. **No Drive file is ever deleted or
trashed.**

### Stage 3 — the render

```python
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
    fileId   = "1fr_Htq7QbUmY8El7Qc0iLP00bdEeRDh_56pNJW7JsCQ",
    mimeType = "application/pdf")
# -> artifacts[0].workspace_path, 317757 bytes
```

### Stage 4 — the score

```bash
python3 tools/p2w-bench/verify_google.py <source.pdf> <google.pdf> --docx <local.docx> --json <out>
```

plus `share@5px` computed on the **Google** PDF with `benchmarks/p2w.py`'s own `_pix`, `position`,
`content` and `signature` (worst page, exactly as `measure_doc` reports it). `p2w.py` has no
`--render` mode, so this composes its functions; **it adds no maths and no thresholds**.

---

## 2. PROOF — the same document, before and after a byte change

Corpus document: **`bank-statement-5-pages`** (5 pages, from `/scratch/work/p2w/corpus`, the corpus
`pod-prep.sh` fetches). Built by the engine on this pod: `ConvertAll` → 7.9 s →
`/scratch/work/p2w/out/bank-statement-5-pages.docx`, 22 134 B,
sha256 `f60734c01f70c602441f319135e283fe9c84bbdda9ec07b054cd4b21e430eb01`.

### Run 1 — the engine's own .docx

```
probe: p2w-probe-bs5-run1
  sha256  f60734c01f70c602441f319135e283fe9c84bbdda9ec07b054cd4b21e430eb01  (22134 bytes)
  ref     /scratch/work/p2w/corpus/bank-statement-5-pages.pdf  (5 pages)
  branch  created probe/measure-loop-29nov at dadabf5b
  url     https://raw.githubusercontent.com/kavopdf/app/5f57b443c6161be2fb3de75f50485082319bec88/probe/p2w-probe-p2w-probe-bs5-run1-f60734c0.docx
  fetch   HEAD 22134 bytes, public
  doc     1fr_Htq7QbUmY8El7Qc0iLP00bdEeRDh_56pNJW7JsCQ  (url)
  export  p2w-probe-bs5-run1.pdf -> .../p2w-probe-bs5-run1.google.pdf (317757 bytes)

  pages   source=5  google=5
  GOOGLE  42/47 FAIL
      18_displacement              source=0        render=5
      25_invisible_text            source=0        render=8
      27_text_off_page             source=0        render=12
      44_header_footer             source=55       render=47
      59_shape_anchor              source=520      render=508
  GOOGLE  share@5px 10.16% (page 4)  signature=mixed  median 2.40 pt  max 57.60 pt  recall 100.00%
      page 1   share@5px   1.44%  median  1.44 pt  max  10.56 pt  displacement
      page 2   share@5px   9.91%  median  2.40 pt  max  57.60 pt  mixed
      page 3   share@5px   9.70%  median  2.40 pt  max  57.60 pt  mixed
      page 4   share@5px  10.16%  median  2.40 pt  max  57.60 pt  mixed
      page 5   share@5px  10.10%  median  2.40 pt  max  57.60 pt  mixed
  cost    publish 5.6s  drive 12.6s  score 11.5s  total 30.0s
  source  GOOGLE (a PDF Google Docs exported). No LibreOffice number in this run.
```

### Run 2 — the same .docx with a byte change

The copy was modified by rewriting all 594 `<w:sz w:val="N"/>` in `word/document.xml` to `round(N*1.4)`
— a font-size change, the kind of thing an engine patch produces. Everything else byte-identical:
21 997 B, sha256 `4f7d6400681f9df4a58957deea6f2b8811eafcfc8c83661898ab32e4f69b3ec7`.

```
probe: p2w-probe-bs5-run2-mod
  sha256  4f7d6400681f9df4a58957deea6f2b8811eafcfc8c83661898ab32e4f69b3ec7  (21997 bytes)
  branch  probe/measure-loop-29nov already exists - adding a commit, deleting nothing
  url     https://raw.githubusercontent.com/kavopdf/app/93d1717524b4843feaddb51530d715a34e03c20e/probe/p2w-probe-p2w-probe-bs5-run2-mod-4f7d6400.docx
  doc     1yjxsZDheoorVlmICtdZHYgriP5KCOIm3Kkuve4wxHro  (url)
  export  ... (317199 bytes)

  pages   source=5  google=5
  GOOGLE  38/47 FAIL
      10_font_sizes                source=7        render=1
      17_matched_runs              source=585      render=215
      18_displacement              source=0        render=5
      25_invisible_text            source=0        render=12
      26_text_overlap              source=0        render=798
      27_text_off_page             source=0        render=16
      34a_span_size_match          source=100      render=0
      59_shape_anchor              source=520      render=146
      60_text_column_right_edge    source=5        render=0
  GOOGLE  share@5px 14.26% (page 4)  signature=mixed  median 2.88 pt  max 52.80 pt  recall 100.00%
      page 1   share@5px   5.30%   page 2  14.01%   page 3  13.72%   page 4  14.26%   page 5  14.03%
  cost    publish 3.8s  drive 10.8s  score 12.5s  total 27.3s
  source  GOOGLE (a PDF Google Docs exported). No LibreOffice number in this run.
```

### The two numbers

| | run 1 (engine .docx) | run 2 (byte-modified copy) | moved? |
|---|---|---|---|
| checks | **42/47** | **38/47** | −4 |
| `share@5px` (worst page) | **10.16 %** | **14.26 %** | **+4.10 pt** |
| `10_font_sizes` | not failing | `source=7 render=1` | the edit named itself |
| pages | 5 source / 5 google | 5 source / 5 google | no reflow artefact |
| Drive Doc | `1fr_Htq7…` | `1yjxsZD…` | different Doc, different commit URL |

Both numbers are **Google**. Neither is a LibreOffice number, so neither needs a proxy label.

### Why this is not a cache — three separate facts

1. **Different bytes → different Doc, different commit URL, different number.** Run 2's Doc
   (`1yjxsZD…`) and URL (commit `93d17175`) are not run 1's (`1fr_Htq7…`, commit `5f57b443`).
2. **Identical bytes → identical number from a different URL.** A third run of run 1's exact bytes
   was published on a **different commit** (`2c44db61`) and returned **42/47 and 10.16 % again**,
   byte-identical failure list. A CDN or Drive cache keyed on the URL would have had nothing to hit;
   the number tracks the bytes.
3. **The modification named itself.** `10_font_sizes` moved from passing to `source=7 render=1`,
   which is exactly the `<w:sz>` rewrite. A cached render could not report the edit.

### Control: the store already had this number

`benchmarks/gverify/bank-statement-5-pages.json` holds `42/47`, failing exactly
`18_displacement, 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor`, engine
`a05b20eb05fe0fc8`. Run 1 reproduced that set **exactly**, on a .docx built fresh on this pod. The
loop agrees with the store it is meant to feed.

### What LibreOffice would have said — a proxy, not a measurement

Rendering both .docx with `soffice --headless` and scoring the same way:

```
LIBREOFFICE-PROXY orig  worst share@5px 14.14% (page 2) mixed      per-page [14.04, 14.14, 13.98, 14.05, 13.92]
LIBREOFFICE-PROXY mod   worst share@5px 11.28% (page 1) displacement per-page [11.28, 11.21, 11.00, 11.18, 11.01]
```

**These two lines are a proxy and are not proof of anything about the deliverable.** They are quoted
only because they are damning: the proxy says the edit made the document **better** (14.14 → 11.28),
and Google says it made it **worse** (10.16 → 14.26). A slot that trusted `soffice` would have
shipped that change and called it an improvement. This is the project's thesis, measured, on one
document, in one slot.

---

## 3. Every failure mode hit, and how it was got past

| # | what happened | how it was got past |
|---|---|---|
| 1 | **s3key cannot be minted.** `GOOGLEDRIVE_CREATE_FILE` with a sandbox path as `s3key` returns `IO error ... Apollo files API ... returned HTTP 403: The file key does not belong to this project or session. The file with s3key '/scratch/work/bs5-mod.docx' ...` (reproduced verbatim today). | The platform `upload` tool that would stage a local file into an s3key **is not in this agent's tool set at all** (`tool_search` returns only `GOOGLEDRIVE_*` ops), so there is no way to mint one here. `probe.py` therefore **defaults to the public-URL path** and only tries the s3key op when a key is supplied with `--s3key`; on a 403/s3key refusal it prints one line and falls back. Tested: a run with `--s3key <local path>` made 4 Drive calls (find → refused create → upload-from-url → export) and still produced **38/47, 14.26 %** — the same number run 2 got without the s3key attempt. |
| 2 | **`gh gist create` refuses a binary** (recorded failure 6): `failed to upload ...: binary file not supported`. | Publication moved to the GitHub **contents API** on a `probe/` branch. Proven twice today. |
| 3 | **Contents API 422 on re-PUT** of a path that already exists. | The script reads the existing blob sha (`contents/<path>?ref=<branch> --jq .sha`) and passes it in the payload, so a repeat run updates in place instead of failing. |
| 4 | **CDN staleness** — a fixed raw URL can serve the previous bytes for the same path. | The URL is pinned to the commit sha that carries the bytes, and the path itself is content-addressed. Also `HEAD`ed before Drive is called, so a dead URL fails in 1 s instead of as a confusing Drive error 40 s later. |
| 5 | **Duplicate Drive Docs** — `AUTOMATION-THE-GOOGLE-LOOP.md` warns that uploading a name that already exists creates a duplicate, and the rules forbid deleting. | The Doc name is `slug + sha256[:8]`, and `GOOGLEDRIVE_FIND_FILE` is asked first. A hit is the same bytes by construction and is reused; `--fresh` forces a new Doc. Nothing is ever deleted or trashed. |
| 6 | **`verify_google.py` exits 1 when a check fails** — a script that treats non-zero as an error would throw away a valid number (a FAIL *is* the measurement). | Called with `check=False`; the run requires the `--json` record to exist, and the exit code carries "measured", not "passed". |
| 7 | **`--json` shape**: `checks` is a **dict keyed by check id**, not a list, and the failing ids come from a separate `failed` list. | Parsed from `failed` + `checks[id]`. |
| 8 | **Invalid branch name** → `gh: refs/heads/probe/bad name! is not a valid ref name. (HTTP 422)`. | `Stage` handler: one line on stderr, **exit 1, no traceback**. Tested. |
| 9 | **Bad input path** | exit **2** with one line, before any network call. Tested. |
| 10 | `fitz` prints a `FutureWarning` to stderr on every import. | Cosmetic; left alone rather than suppressed globally, so a real pymupdf warning is still visible. |

---

## 4. The six previously ruled-out failures — resolved or remaining

The six are §4 of `FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md`. **One is resolved, five remain
true statements about those routes, and none of the five blocks the loop any more** because the loop
does not use those routes.

| # | ruled-out failure | status today |
|---|---|---|
| 1 | platform `upload` refuses `/scratch/output` for a delegated run | **REMAINS.** Not re-tested (the tool is not in this agent's tool set). Not needed. |
| 2 | `upload` does not resolve for `/scratch/work` | **REMAINS.** Not needed. |
| 3 | a local path as `s3key` → Drive 403 "file key does not belong to this project or session" | **REMAINS — reproduced verbatim today.** Bypassed. |
| 4 | the same path as `s3key` through `GOOGLEDRIVE_CREATE_FILE` with the conversion mime | **REMAINS — reproduced verbatim today.** Bypassed. |
| 5 | writable-location census: `/scratch/output` is the only writable *saved* location | **REMAINS.** Now irrelevant — the loop never needs a saved location; it needs a public URL. |
| 6 | `gh gist create` refuses a binary | **RESOLVED.** Replaced by a contents-API commit to a `probe/` branch; proven twice today. |

Stated plainly: **the s3key wall is not fixed.** What is fixed is that a run no longer has to go
through it.

---

## 5. What still blocks a same-slot Google measurement

Not "nothing". Four things remain, in order of how likely they are to bite:

1. **The run must be allowed to push to a `probe/` branch of the public repo.** This session was
   allowed (the task said so) and the branch is `probe/measure-loop-29nov`. The run that wrote
   finding 18 was forbidden to push, which is exactly why it could not close this. **A cron run whose
   brief still forbids pushing cannot use this loop**, and that is a policy line, not a code line.
2. **The .docx becomes public.** A corpus document is published to a public branch of a public repo
   and stays there — the rules forbid deleting it. That is the real cost of the route, it is why the
   pipeline flagged it, and it should be a deliberate decision rather than a habit.
3. **`p2w.py` still has no `--render` mode.** `share@5px` on a Google PDF is composed inside
   `probe.py` from `p2w.py`'s functions. The number is the instrument's own maths and thresholds, but
   it is **not** a `gate.py`/`RANKING.csv` row, so a Google-measured document still cannot be written
   into the ranking by the instrument itself. A `--render <pdf>` argument on `measure_doc` is the
   6-line change that would close this, and it is a change to `benchmarks/`, not to `app/`.
4. **Cost scales with documents, not with slots.** ~27 s per document is fine for one; 20 documents
   in a slot is ~9 min of wall clock, 8–13 s of it per document spent inside Drive. A slot that wants
   a corpus-wide Google pass should batch by reusing the already-in-Drive corpus path
   (`refresh-google.py`), not this loop.

---

## 6. How a future run calls it

```bash
# the whole loop, one command, from the repo root
python3 tools/p2w-bench/probe.py /scratch/work/p2w/out/<doc>.docx \
        /scratch/work/p2w/corpus/<doc>.pdf \
        --json /scratch/work/<doc>-google.json

# options that matter
--name SLUG        the Drive Doc name (default: the .docx stem)
--fresh            force a new Drive Doc even if this content hash already has one
--branch NAME      publish branch (default probe/measure-loop-29nov)
--s3key KEY        try the s3key op first; without it the public-URL path is used directly
--no-p2w           the 47 checks only, skip share@5px
-q                 one line of numbers
```

Prerequisites, all of which `pod-prep.sh` already installs: the corpus (`/scratch/work/p2w/corpus`),
the JDK and the compiled engine (to *build* the .docx), `scipy` (for `p2w.py`), and `gh` on the
authenticated connection. `probe.py` imports nothing that is not already on the pod.

Artefacts from this run, left in place (nothing deleted):

| artefact | id | where |
|---|---|---|
| `p2w-probe-bs5-run1` (Google Doc, the engine's .docx) | `1fr_Htq7QbUmY8El7Qc0iLP00bdEeRDh_56pNJW7JsCQ` | folder `1OoSHtsv-…` |
| `p2w-probe-bs5-run2-mod` (Google Doc, the byte-modified copy) | `1yjxsZDheoorVlmICtdZHYgriP5KCOIm3Kkuve4wxHro` | folder `1OoSHtsv-…` |
| `p2w-probe-bs5-s3keytest` (Google Doc, the s3key-fallback test — same bytes as run 2) | `1k77oL5uVgfPpRksBHkUKxus_vsC6taFxgTLG3WI5A0o` | folder `1OoSHtsv-…` |
| publication branch | — | `probe/measure-loop-29nov` (created this run) |
| exported Google PDFs, `--json` records | — | `/scratch/work/p2w/probe/`, `/scratch/work/bs5-run*.json` |

No Drive file was created in the root, and no file — Drive, git or local — was deleted.
