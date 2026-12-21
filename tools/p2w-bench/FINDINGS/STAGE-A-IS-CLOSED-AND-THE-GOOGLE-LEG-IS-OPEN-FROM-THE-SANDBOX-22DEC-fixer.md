# Stage A is closed on both renderers, the Google leg runs from this sandbox, and row 1's page count is a WRAPPING blocker, not a spacing one

**22 Dec 2026, fixer (`:10` slot, claimed 01:58 IST).** Engine in the tree `bd92cc904b0c3beb`.
Every number below was produced by a tool in this run; where a number is quoted from another run it
says so.

---

## 1. Stage A is closed. Both refusal counts read ZERO.

```
$ python3 tools/p2w-bench/gverify.py --report
  243 verified | 21 pass every check offered | 222 fail at least one | 0 refused (page count)
    current against the engine in the tree (bd92cc904b0c3beb): google 243 of 243, libreoffice 244 of 244
    refused (page count), both gates: google 0 of 243, libreoffice 0 of 244
    refusals are zero on both renderers - the pending list is the work

$ python3 tools/p2w-bench/gverify.py --matrix
      LibreOffice : 70 of 244 current pairs pass every check offered
      Google Docs : 21 of 243 current pairs pass every check offered
```

The order's Stage A — "pahle google render par aur LO par refusal zero ho jaaye" — **is met**. The
run is in **STAGE B** (pending zero). Measured 10 Dec the same two numbers were Google 60 refused
and LibreOffice 10 refused, so this is a real move of 60 and 10 to 0/0.

`classpick.py` agrees and refuses new work for the right reason:

```
refused: PENDING FIRST: 40 item(s) you can close. Take them in the order pending.py gives -
         nothing new starts until that list prints zero.
```

### 1a. A shallow clone inflates the pending list by 47 rows. Clone WITHOUT `--depth`.

This run cloned `--depth 1` first (as the header block instructs) and `pending.py` printed:

```
PENDING (226) ...
  NOTE - git history is not readable in this clone, so the proxy split did not run.
         125 share5 rows are listed as work without checking whether Google lost a check.
```

After `git fetch --unshallow` (13 -> 14 161 commits) the same tool on the same tree printed
**PENDING (179)**, and the count of rows "closed by a measurement (regression-proxy)" rose to 55.
**47 of the 226 were not work at all.** Every future run should unshallow before reading
`pending.py`, or the list it works is 26 % fiction. This is a defect in the header block's own
instruction, recorded here rather than fixed in a file no run reads twice.

---

## 2. The Google leg works end to end from this sandbox. Here is the exact sequence.

This is the highest-value instrument result of the run, because `BLOCKERS.md` records runs that lost
whole slots to it: the 18 Dec row says the binding cost of a run is "the **45-minute full-corpus
Google measurement**", and the `gverify.py` header records three runs that read the upload 403 as a
missing permission and gave up on the Google after-side.

The 403 is a PATH rule, and the path that works is four calls, in this order. Verified this run on
four documents (`legal-pleading-us-01` at HEAD, plus two experimental builds and one re-collect):

```
1. cp <docx> /scratch/output/<probe>.docx                 # MUST be /scratch/output, not /scratch/work
2. upload(path="/scratch/output/<probe>.docx",
          tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")
   -> {"s3key": "project_scope/.../files/xxxx.docx"}
3. GOOGLEDRIVE_CREATE_FILE(name=<probe>,
          mimeType="application/vnd.google-apps.document",
          file_to_upload={"name":..., "mimetype":"application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                          "s3key": <from step 2>})
   -> {"id": "<fileId>"}
4. GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=<id>, mimeType="application/pdf")
   -> artifacts[0].workspace_path = /scratch/downloads/composio/<probe>.pdf
5. python3 tools/p2w-bench/gverify.py --collect <document> /scratch/downloads/composio/<probe>.pdf
```

Two things that cost the previous runs, both confirmed here:

* `upload` takes the **path** plus `tool_slug` and `toolkit`. Called with the path alone it answers
  `Invalid arguments for 'upload': missing: tool_slug, toolkit`.
* A path outside `/scratch/output`, `/scratch/input`, `/scratch/saved`, `/scratch/downloads` is
  refused **before any Drive call**, and the refusal surfaces as the Drive tool's 403. Copy first.

One document is about 25 s of wall clock through the tool calls. The Google Doc itself is deleted
after each document by `--collect`'s own rule, so nothing accumulates in the user's Drive.

---

## 3. Row 1, `041122-Account_Opening_Form` — attempt 3 of 5. REFUTED, with the mechanism named.

Row 1 at HEAD is **26 of 47** checks, failing 21 of them, and its separate `page-count:` row has
spent 30 attempts. Two attempts were already recorded. This run adds two more measured arms plus a
mechanism that explains all of them.

### 3.1 The blocker is not Google's sub-2.25 pt font floor. It reproduces in LibreOffice.

Attempt 1's `tmScale` size fix is real — it takes `10_font_sizes` FAIL -> PASS and the document
29/47 -> 30/47 — and it takes the page count 9 -> 13. The tree's own note blamed Google's ~2.25 pt
minimum font size. **That cannot be the cause: the 9 -> 13 reproduces under LibreOffice, which
honours 1 pt.** Measured on the arm-1 docx (`arm1`), `soffice` render:

| | HEAD | attempt 1 |
|---|---:|---:|
| LibreOffice pages | **9** | **13** |
| checks | 29/47 | 30/47 |
| `01_page_count` | PASS | **FAIL** |

### 3.2 Where the vertical goes, measured off `word/document.xml`

| quantity | HEAD | attempt 1 | delta |
|---|---:|---:|---:|
| paragraphs | 1243 | 1516 | **+273** |
| `Sum w:trHeight` | 36 395 tw (1819.8 pt) | 39 055 tw (1952.8 pt) | +133.0 pt |
| `Sum w:line` (exact) | 31 416 tw (**1570.8 pt**) | 110 017 tw (**5500.9 pt**) | **+3930.1 pt** |
| `Sum w:before` | 95 176 tw (**4758.8 pt**) | 70 015 tw (**3500.8 pt**) | −1258.0 pt |
| **net `before + line`** | **6329.6 pt** | **9001.7 pt** | **+2672.1 pt** |

Four extra A4 sheets is 3367 pt, so **+2672.1 pt of declared vertical is 79 % of the growth** — and
9001.7 pt is 10.7 sheets by the document's own arithmetic, so the budget says at least 11 pages
before any reader is asked. It is not a reader disagreeing with a 9-page budget; the budget itself
moved.

### 3.3 And the largest single term is the LINE COUNT, not the line box

Counted as distinct rendered baselines per page (PyMuPDF words):

| | source PDF | HEAD | attempt 1 |
|---|---:|---:|---:|
| total lines | **586** | 622 | **669** |
| total ink height | 7349.0 pt | 4518.0 pt | 7635.8 pt |

The fix lays **669 lines where the source drew 586 — +14 %**, i.e. +83 lines that the source never
had. At true size the substituted face is wider than the face the page drew, so the text re-wraps
and every extra line costs a full pitch. 273 extra paragraphs at ~5 pt each is ~1365 pt of the
2672 pt on its own.

**So the page count is a WRAPPING blocker.** No spacing construct can recover it: `w:before` and
`w:line` decide where a line sits, not how many lines there are. That is why three separate arms on
this document have all failed, and it is the number any fourth arm has to beat.

### 3.4 Two more arms tested and refuted this run

Both built on the arm-1 docx's own geometry, measured in LibreOffice (the renderer that reproduces
the effect), each converted into its own directory so no arm read another's bytes.

| arm | construct | pages | checks | verdict |
|---|---|---:|---:|---|
| HEAD | — | **9** | 29/47 | — |
| attempt 1 | `sizePt = size = getFontSize() x tmScale` | 13 | 30/47 | blocked on page count |
| **variant A** | whole pitch into `w:line`, `w:before=0` (`-Dp2w.pitchinline=1`) | **13** | 30/47 | **REFUTED** — a no-op: `before+line` is the same sum, so an exact reader lays the identical page |
| **variant B** | drop `w:before` entirely, keep the box | **11** | **26/47** | **REFUTED** — buys 2 of 4 pages and loses 4 checks *below HEAD* (`23_line_pitch`, `25_invisible_text`, `26_text_overlap`, `27_text_off_page`): deleting the gap lands text on the rules and on other text |

Variant A is the important refutation. It is the obvious "keep the size, move the pitch" idea, and it
is arithmetically guaranteed to change nothing for a reader that honours `exact` — the same total
vertical, written in a different attribute. Any future arm that re-arranges `before` against `line`
without changing their sum is dead before it is built.

### 3.5 Blast radius, and the one thing that was a real bug

Applied unconditionally, the size fix changed `word/document.xml` on **230 of 244** documents. The
cause is not the matrix: the old line sets `sizePt` from `getFontSizeInPt()`, which is **rounded to a
whole point**, and the unconditional form replaced it with the unrounded `getFontSize()` for every
glyph in every document. Gating the multiplication behind `|tmScale - 1| > 1e-4`, and keeping the
original two lines verbatim on the else-branch, makes the change inert wherever the matrix does not
scale — which the committed `SweepTm` sweep puts at 240 of 244. That gate is correct and worth
keeping in the record even though the arm it served cannot land.

**Verdict on row 1: a FINDING, not a patch.** Nothing on this document is landable this run. The
attempt is recorded at `attempts 3 of 5` with `moved 0`, `completed 0`, outcome `refuted`.

---

## 4. `18_displacement` — worth 99 clean documents, SKIPPED, and its leading proposal is now measured and refuted

`classpick.py --leverage` is unambiguous about where the corpus is:

```
  check                          worth, in CLEAN documents
  18_displacement                99.0
  59_shape_anchor                22.9
  23_line_pitch                  15.8
  60_text_column_right_edge      11.9
```

**99 documents — 40 % of the corpus — hang on one check, and that check is SKIPPED** at its 3-attempt
limit (`skip.py --status`). **217 of 244 documents fail it.** Every pending row that names
`18_displacement` alongside anything else cannot close while it stays open, which is what makes the
pending list of 179 mostly unlandable in its own order. This is the structural fact of Stage B and it
belongs in the record as a number, not an impression.

The 20 Dec finding `18-DISPLACEMENT-RESIDUAL-CLASSES-...` decomposes the 47 documents whose ONLY
failing check it is and predicts, for the largest class (22 of 47, "growth down the page"), that
carrying the source's measured baseline pitch in `w:spacing w:before` takes `legal-pleading-us-01`
from `n_out` 25 to **0 — a clean pass**. That document is the one case in the set where the
prediction can be stated exactly, so it is the case to test. Tested this run, on Google, 42 checks:

### 4.1 The mechanism is real and the dose law is exact

The engine's `auto` construct already writes `w:before = pitch − autoEm·size` with `w:line="240"
w:lineRule="auto"`, and Google advances by `before + r·size`. The residual per line is therefore

```
dy_per_line = (r − autoEm) · size
```

A two-point sweep on one document confirms it exactly. `autoEm` 1.15 -> 1.20 is a change of 0.05 em,
and the measured `dy` at the last line moved by −14.0 pt over 28 lines = **−0.50 pt/line**, which is
`0.05 em x 10 pt` to the digit. The law is right.

### 4.2 But 1.15 is already at the optimum, and the residual is a SPREAD, not a slope

`legal-pleading-us-01`, HEAD engine, all three builds converted with `ConvertOne` and measured
through the Drive loop in §2:

| `-Dp2w.autoEm` | Google | `med_dy` | `worst_dy` | `n_out` / 112 |
|---:|---|---:|---:|---:|
| 1.10 | 41/42 | **+4.5** | 14.3 | 63 |
| **1.15 (HEAD)** | **41/42** | **−2.4** | **7.7** | **25** |
| 1.20 | **40/42** | −10.1 | 21.7 | 100 |

`med_dy` crosses zero at `autoEm` ≈ 1.166, but **`n_out` is worst on both sides of HEAD and never
approaches 0**. At the zero-crossing the per-run spread is still ±7.7 pt against a tolerance of
3.5–4.2 pt, so no single constant clears the page: the document's displacement is a distribution
around a near-zero median, not an offset. At 1.20 the arm also newly fails `44_header_footer`, so it
is not even monotone in pass count.

**This refutes the 20 Dec prediction's arithmetic, not its observation.** The slope is real and the
law `(r − autoEm)·size` is exact; the predicted `n_out 25 -> 0` assumed the displacement was pure
slope, and it is not. The largest class in the class that is worth 99 documents therefore cannot be
closed by any value of `autoEm`, and `18_displacement` stays SKIPPED this run rather than being
re-opened onto an idea that has now been measured.

The store entry for `legal-pleading-us-01` was overwritten by the two experimental collects and has
been **re-collected from the HEAD build** to its true value (`41/42`, `med_dy −2.4`, `n_out 25`); the
experimental results are recorded only in this file.

---

## 5. What this run did not do, said plainly

* **No patch landed.** The run holds no commit to the engine, the writer or any measurement tool.
  Row 1 is refuted, not fixed; `18_displacement` is refuted, not re-opened. By the brief's own rule
  this run's product is a FINDING, and this is it.
* **The 179-row pending list is unchanged in size.** Two rows had attempts recorded against them;
  neither closed.
* **Stage C was not entered.** It requires both refusals at 0 (met) *and* `pending.py` printing zero
  (not met: 179).

## 6. What a next run should do first, in order

1. **Unshallow before reading `pending.py`** (§1a) — 47 of 226 rows were fiction.
2. **Use the Google loop in §2.** It works, it is 25 s a document, and it is the only way to see
   what the phone shows. Do not spend a slot rediscovering it.
3. **Treat `18_displacement` as the gate it is** (99 clean documents, 217 failing). It needs a
   mechanism that fixes a *distribution* of `dy`, not an offset. The measured facts to build on:
   the law is `dy_per_line = (r − autoEm)·size` and it is exact; the `auto` construct is already
   the right construct; `autoEm` 1.15 is already the optimum for a Latin document; and the residual
   is a per-run spread that a single constant cannot reach. A per-face `r` read from Google, or a
   per-paragraph solve, is where the remaining 99 documents are.
4. **Row 1 needs a wrapping fix, not a spacing fix** (§3.3). 669 lines against the source's 586 is
   the number to beat; `before` and `line` cannot produce it.
