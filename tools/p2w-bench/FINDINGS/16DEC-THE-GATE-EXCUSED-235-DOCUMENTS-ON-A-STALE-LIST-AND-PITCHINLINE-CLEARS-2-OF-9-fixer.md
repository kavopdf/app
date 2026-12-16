# 16 DEC (fixer, 08:00 IST) — THE REGRESSION GATE EXCUSED 235 DOCUMENTS ON A LIST FROM A DIFFERENT CHANGE, AND `pitchinline` CLEARS 2 OF THE 9 GOOGLE REFUSALS

**Stage:** A. **Engine in the tree:** `7cef7b3b4a2da27c`, 244 of 244 measured on it.
At the claim, read from the tools and copied, not remembered:

```
gverify.py --report : 244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
                      refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
pending.py          : PENDING (211)
classpick.py        : suggest 00_page_count - STAGE A
```

Google is primary and refuses 9; LibreOffice refuses 0. `[page-count]` was the only row taken.

---

## 1. THE DEFECT IN THE GATE — and this one is the pipeline's, not a document's

`regress.py --check` on the full corpus returned **PASS** for a build that changed **all 244**
documents. The gate said so in its own words:

```
  docx bytes : 234 of 243 .docx unchanged in this build (engine 7cef7b3b4a2da27c, 9 of 244 moved)
  docx: no document got worse, and no new one joined the debt
  PASS - nothing got worse in the .docx only, and the table matches this engine.
```

**234 unchanged is false.** Hashing every `.docx` of the build against the HEAD build:

```
head docs: 244  pi docs: 244  changed: 244
```

The cause is `benchmarks/DOCX-CHANGED.json`, and it is **committed**:

```json
{"changed": 9, "of": 244, "engine": "7cef7b3b4a2da27c", "at": "2026-12-15T15:45Z",
 "why": "the in-cell wrap arm: a cell's depth is its WRAPPED line count ..."}
```

`git log` names it: commit `88337c44c`, 15 Dec, **a different arm**. `unchanged_bytes_set()` has a
guard meant to stop exactly this — its own docstring says *"A stale `DOCX-CHANGED.json` excuses
nothing; the gate says so"* — and the guard reads:

```python
was = str(d.get("engine") or "")
now = engine_fingerprint("docx")
if was != now: return None, "... describes engine %s, the tree is %s ..."
```

`engine_fingerprint("docx")` hashes the engine's `.java` files. **A build flag is not a `.java`.**
So a build with `P2W_PROPS="-Dp2w.pitchinline=1"` hashes to the same `7cef7b3b4a2da27c` as HEAD, the
guard passes, and a list written by a 15 Dec commit is used to excuse 235 documents from the table
clauses for a build it has never seen. The file being committed is what makes it reach a later run at
all.

`corpus-convert.py` already knew the flag is part of the engine — its own comment says *"THE FLAG IS
PART OF THE ENGINE"* and its cache key includes `P2W_PROPS` (`cached for engine e7da12a2bd498a6b`).
`regress.py` did not, and the two tools disagreed about the engine in the same run:
`engine fingerprint : 4eb78a7ef9be2417`, `docx bytes ... engine 7cef7b3b4a2da27c`,
`txt ... measured on (d4a98ed8996f9fa1)`, corpus cache `e7da12a2bd498a6b` — four ids, one tree.

### The fix, and why it is the safe direction

A changed-list is a statement about ONE build. The only quantity that separates "this run wrote it"
from "a commit wrote it" is whether the file differs from HEAD. `regress.py` now refuses the list
unless the working tree modifies it, and refusing the list means **every table clause runs**, which
is the behaviour that existed before the rule:

```python
def _docx_changed_is_this_build():
    r = subprocess.run(["git", "-C", ROOT, "diff", "--quiet", "HEAD", "--",
                        os.path.relpath(DOCX_CHANGED, ROOT)], ...)
    if r.returncode == 0: return False   # identical to HEAD: an earlier commit wrote it
    if r.returncode == 1: return True    # modified in the working tree: this run wrote it
    return False                         # anything unreadable -> strict path
```

Measured after the fix, on the same tree:

```
  docx bytes : no usable changed-list (DOCX-CHANGED.json is committed and unmodified,
               so it describes the change that wrote it, not this build)
  docx: no document got worse, and no new one joined the debt
  PASS
```

`unchanged_bytes_set()` now returns `(None, 'DOCX-CHANGED.json is committed and unmodified, ...')`
and the run says so out loud instead of quoting a number it did not measure. Nothing is loosened: a
run that writes its own list still gets its excuse, a run that does not is judged on every row.

**What this means for the recent history:** any PASS in the last day that came with
`docx bytes : ... unchanged in this build` was reached with 235 documents excluded from the table on
the authority of the 15 Dec in-cell wrap list. Those PASSes are not evidence. This run does not
rewrite them; it stops the next one.

---

## 2. THE ARM: `pitchinline=1`, put in front of Google on the six single-page refusals

`-Dp2w.pitchinline=1` folds a paragraph's whole pitch into `w:line` and leaves `w:before` at zero —
"Tighter, so content fits; never looser" (`DocxWriter.java:285`). The ledger records its price
(101 of 243 lost on the LibreOffice pixel leg) and records that it **was never put in front of
Google**. It has been now.

Six conversions, six Drive round trips, one unique upload tag per arm, exports kept on disk:

| document | source | HEAD (store) | pitchinline=1 in Google | LO pages HEAD -> arm |
|---|---:|---:|---:|---|
| `price-list-right-aligned-amounts` | 1 | 2 | **1** | 1 -> 1 |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | 1 -> 1 |
| `300_prescription_rx` | 1 | 2 | 2 | 1 -> 1 |
| `330_cad_drawing_sheet` | 1 | 2 | 2 | 1 -> 1 |
| `eq-matrix-05` | 1 | 2 | 2 | 1 -> 1 |
| `itr-computation-with-slab-table` | 1 | 2 | 2 | 1 -> 1 |

**2 of 6 clear, and the LibreOffice page count does not move on any of the six.** Measured with
`gpage-local.py` (platform `upload` -> Drive -> copy-to-Google-Doc -> export -> PyMuPDF), tags
`pi16dec_*`.

The three multi-page refusals were also converted with the flag: LibreOffice page counts go
`041122-Account_Opening_Form 9 -> 10`, `Account_Opening_Form_Fillable_filled 9 -> 10`,
`Prakashan_Print_Fidelity_Handbook 10 -> 10`. The first two would be **new LibreOffice refusals**, so
the flag cannot be document-wide in any case.

### Why it is not landed

The refusal it clears is real and measured, and the LO page count is safe — but the **LO pixel cost
is not measured by this run**. `regress.py --check` compares the score table, and the table's
`share@5` numbers are the ones measured on the *previous* build; re-scoring the corpus with the flag
is `score-slice.py`, ~43 minutes, and was not run. The ledger's 101-of-243 is the standing evidence
against it, and I have not measured it away. Landing it on an unmeasured pixel leg is the trade
OWNERSHIP.md §5 forbids, so the arm is recorded as measured-and-not-landed, not as a fix.

**The next run's cheapest question, fully specified:** build the corpus with
`P2W_PROPS="-Dp2w.pitchinline=1"` (1.5 min, 6 workers), run `score-slice.py` to completion (~43 min),
then `regress.py --check --only docx`. If the pixel leg holds, the flag clears 2 of 9 Google
refusals for free. If it does not, the scoping that is left to try is *per page*: apply the fold only
on a page whose `written + extra + pinned` crosses `pageBudgetTw`, which is the predicate the writer
already computes and prints under `-Dp2w.debugBudget=1`.

---

## 3. What else was measured and refuted this run

**`-Dp2w.keepauto=0` on `041122-Account_Opening_Form`: Google 12 -> 19 pages.** The flag is a debug
switch that stops a rewritten page's auto flag leaking into the pages after it; with it off the
writer honestly measures every page and rewrites far more of them. Refuted as a fix, with the number.

**The engine's own model of `041122`, page by page** (`-Dp2w.debugBudget=1`, keepauto=0):

```
p1 written=16742 extra=5925      p5 written=16728 extra=7189
p2 written=16778 extra=3871      p6 written=16716 extra=6004
p3 written= 6363 extra= 632      p7 written=16922 extra=   0 pinned=1335
p4 written=16807 extra=4345      p9 written=12392
```

Page 3 is 38% full while pages 1, 2, 4, 5 and 6 carry 3871-7189 twips of Google excess each. The
source page 5 holds **125 text lines on 78 distinct baselines**; the writer emits **91 paragraphs at
`w:line="240" exact`** — 1092 pt of pitch for a 842 pt sheet. That is the "the writer lays a page's
flow 1.5-1.8x taller than the source drew it" sentence from the 15 Dec finding, now with the
per-page arithmetic behind it: the pitch is rounded up to a whole 12 pt box and some baselines are
split into two paragraphs. Row-grouping by baseline is the real fix and it is an engine change
larger than this slot.

**`FOOTER_SHAVE_MIN_TW = 1500`** is why a larger reserve cannot pay a 200-600 twip debt
(`shaveGapThatCanPay()` refuses every gap below it). Confirmed by reading, consistent with
15 Dec's `fitreserve=300` measurement of zero cleared.

---

## 4. What this run did not do

* It did not land a page-count fix. Google still refuses 9 and LibreOffice 0.
* It did not re-score the corpus, so no `share@5` number in this finding is about a new build.
* It did not touch `PROGRESS.md`, `EXEMPT.json`, the corpus, or any past row.

## 5. The verdict, in one line

The gate has been reading a changed-list from a 15 Dec arm as if it described the build in front of
it — 235 documents excused, a PASS printed over 244 changed files — and that is fixed and committed;
`pitchinline=1` clears 2 of the 9 Google refusals with the LibreOffice page count untouched, and it
stays unlanded until its pixel leg is scored.
