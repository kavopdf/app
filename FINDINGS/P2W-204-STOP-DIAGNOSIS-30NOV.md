# Why `p2w.py` stops at 204 of 213, and the nine documents that hold it there

Static reading of `kavopdf/app` at the tip cloned for this task (`git clone --depth 1`), plus local
PyMuPDF/NumPy timings of the instrument's own pixel work. **No `soffice` was run, `p2w.py` was not
run, nothing was converted, nothing was committed or pushed, no file was deleted.**

All `file:line` references are to **`benchmarks/p2w.py`** as committed at the cloned tip, *before*
the patch in `p2w-retry-fix.patch`.

---

## 0. The path in the brief does not exist — read this first

There is no `tools/p2w-bench/p2w.py` in the repository. `tools/p2w-bench/` holds about 130 helper
scripts (`rank.py`, `regress.py`, `round.py`, …) and no `p2w.py`. The measurement tool itself is

    benchmarks/p2w.py      (2023 lines; `def run()` at :1648, `def measure_doc()` at :1156)

and it is the file every other tool in `tools/p2w-bench/` calls (`tools/p2w-bench/rank.py:262` calls `p2w.rank(out_dir=tmp)`;
`p2w.py:1787-1796` says so in its own docstring). Everything below is about `benchmarks/p2w.py`.
The rest of the brief's chain is correct: `p2w.py` writes `/scratch/work/p2w/dist2/<doc>.json`,
`rank.py` turns those into `benchmarks/RANKING.csv`, and `regress.py --stamp` refuses a commit whose
table is older than the engine change.

---

## 1. What "213" is, and why 204 is exactly nine short

`corpus()` (`:1349-1368`) assembles the corpus from four release zips (`ZIPS`, `:102`), then
`benchmarks/corpus-extra/*.pdf` and `benchmarks/realworld/*.pdf` from the repository itself. The
denominator is never hard-coded: `rank()` computes

    want = len([_p for _p in glob.glob(CORPUS + "/*.pdf")
                if os.path.basename(_p)[:-4] not in _exempt])          # :1828-1830

so `want` is the number of source PDFs **minus** the documents `EXEMPT.json` excludes. The corpus
holds **214** PDFs and `tools/p2w-bench/EXEMPT.json` excludes exactly one from the .docx
measurement — `416_many_tiny_pages` ("300 pages; no per-command budget can measure it"). Therefore:

| quantity | value | where it comes from |
|---|---:|---|
| source PDFs in `CORPUS` | 214 | 213 rows of `benchmarks/RANKING.csv` + the one absent from it |
| exempt (`EXEMPT.json` → `docx`) | 1 (`416_many_tiny_pages`) | `_exempt_docx_set()` `:1635-1645` |
| `want` | **213** | `:1828-1830` |
| measured (`len(results())`) | **204** | `results()` `:1774-1785` |
| documents left in `todo` | **9** | `:1681-1684` |
| `have` needed for `complete` | 213 | `:1831-1832` |

The number in the log is printed by

    done=len(results())
    log(f"chunk {i//CHUNK+1}: measured {done} of {len(todo)+done}")     # :1772-1773

`len(todo)+done` is *this call's* todo plus the total already measured — i.e. **9 + 204 = 213**. That
is how the log line names the shortfall exactly: nine documents are in `todo` and none of them is
recorded. (The same line explains the "204 of 213, no progress at all" call in
`tools/p2w-bench/FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md`: same nine, same 204.)

`416_many_tiny_pages` is in the brief's list of ten but is **not** one of the nine: `run()` filters it
out of `todo` at `:1671-1684` (`and os.path.basename(p)[:-4] not in _exempt_docx`), and `rank()`
keeps it out of `want`. It is unmeasured **by design**, and it is not what holds the pass.

---

## 2. The nine, one row each

"Expected pages" is the page count the pipeline itself records for the document; "in corpus" says
whether the source file can be seen in the repository tree (three can: two real-world forms and one
corpus-extra document), or whether it arrives from a release zip and so cannot be verified without
downloading it.

| # | document | source file in the repo tree? | expected pages | where the page count comes from |
|---|---|---|---:|---|
| 1 | `041122-Account_Opening_Form` | **yes** — `benchmarks/realworld/041122-Account_Opening_Form.pdf` | **9** | `RANKING.csv` `pages=9`; re-read here with PyMuPDF: 9 |
| 2 | `Account_Opening_Form_Fillable_filled` | **yes** — `benchmarks/realworld/…_filled.pdf` | **9** | `RANKING.csv` `pages=9`; re-read here: 9 |
| 3 | `Prakashan_Print_Fidelity_Handbook` | **yes** — `benchmarks/corpus-extra/Prakashan_…_Handbook.pdf` | **10** | `RANKING.csv` `pages=10`; re-read here: 10 |
| 4 | `324_loan_amortisation_schedule` | no — release zip (`ZIPS`, `:102`) | 7 | `RANKING.csv` `pages=7` |
| 5 | `412_page_labels_roman` | no — release zip | 5 | `RANKING.csv` `pages=5` |
| 6 | `bank-statement-5-pages` | no — release zip | 5 | `RANKING.csv` `pages=5` |
| 7 | `gst-invoice-multipage-item-table` | no — release zip | 4 | `RANKING.csv` `pages=4` |
| 8 | `table-across-page-break-repeated-header` | no — release zip | 3 | `RANKING.csv` `pages=3` |
| 9 | `very-long-single-column-table` | no — release zip | 3 | `RANKING.csv` `pages=3` |

(`RANKING.csv`'s `pages` column is written from `pages_src` — `x['pages_src']` at `:1843` — so it is
the source document's page count as the last completed measurement read it.)

**The nine are the nine longest documents in the corpus.** Ordered by `pages` in
`benchmarks/RANKING.csv`, the top of the table is 10, 9, 9, 7, 5, 5, 4, 3, 3 — exactly these nine —
and every document below them has 3 pages or fewer, and every one of those completed. This matters
because `run()` sorts its queue by page count:

    todo.sort(key=_pages)                                               # :1684
    def _pages(nm): ... fitz.open(CORPUS+"/"+nm+".pdf") ...             # :1672-1680

so the nine are always the **tail of the queue**: they are reached only when everything cheaper is
already measured, and from that point on every call starts on them and ends on them.

### All nine share one mechanism; the document-specific trigger is not established by reading

For all nine the loop reaches the same state and takes the same path (§3). What differs per document
is *why* `soffice` will not hand back a PDF inside the window, and that is a property of the document
and of the renderer, not of this code. The repository already names the two most likely triggers:

* `p2w.py:682-685` — *"The nine-page forms and 416_many_tiny_pages were being lost to this, not to the
  renderer: a 213-document pass managed 26 documents per 250 s budget and **the two bank forms
  exceeded the per-command limit on their own**."* The two bank forms are #1 and #2 in the table.
* `p2w.py:1914-1917` — *"On the **nine-page forms** the ladder is why soffice hit the 290 s call limit
  twice and the class could not be measured at all: 'measurement cost, not engine cost, is what has
  been eating these slots'."*
* `tools/p2w-bench/FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md` — *"The other seven are long multi-page
  tables and multi-page statements: the shapes soffice is slowest on."*

So per document: **#1 and #2 are documented in this file as exceeding a whole per-command window on
their own**; **#3-#9 are documented elsewhere in the repository as the shapes the renderer is slowest
on**, and the loop's behaviour on them is identical. Which *single* document is the one that actually
wedges `soffice` (as opposed to merely being slow) is **not established by reading** — see §6.

One extra per-document note that must not be lost: `tools/p2w-bench/FINDINGS/04-chars-missing-CHECK-IS-BLIND-TO-TEXTBOXES-2110-agentB.md:83`
reports an `out/` snapshot in which **six documents have no emitted `.docx` at all**, and two of them
are #8 `table-across-page-break-repeated-header` and #9 `very-long-single-column-table`. If that also
holds in the measurement tree, then for those two the loop never even gets as far as the render: it
skips them at `:1739` (`if not (os.path.exists(p) and os.path.exists(d)): continue`) with **no record
written**. That snapshot is from a different run's `out/` directory and is **not** confirmed for
`/scratch/work/p2w/out` — `tools/p2w-bench/LAST-MESSAGE.md:238` says that directory held *"the corpus
converted on it, 214 documents, 0 failed"*. Recorded here as the one per-document difference that a
`ls /scratch/work/p2w/out/*.docx | wc -l` would settle in one second.

---

## 3. The exact reason the loop never records a result

### 3.1 The measurement loop is the only writer, and it is guarded by a deadline it does not enforce

    for i in range(0,len(todo),CHUNK):                                   # :1719
        if time.time()>=end: break                                       # :1720
        grp=todo[i:i+CHUNK]                                              # :1721
        got=prerender(grp,end)                                           # :1722
        ...
        for b in grp:                                                    # :1725
            if time.time() >= end - 25:                                  # :1730
                break
            ...
            jf=f"{DIST}/{b}.json"                                        # :1736
            if os.path.exists(jf): continue                              # :1737
            p=f"{CORPUS}/{b}.pdf"; d=f"{DOCX}/{b}.docx"                  # :1738
            if not (os.path.exists(p) and os.path.exists(d)): continue   # :1739   <-- silent, no record
            ...
            else:
                try: r=measure_doc(p,d)                                  # :1769
                except Exception as e: r=dict(doc=...,error=str(e)[:100]) # :1770
            json.dump(r,open(jf,"w"))                                    # :1771   <-- THE ONLY WRITE

**`:1771` is the only place in `run()` that writes a result**, and it is reached only if
`measure_doc` returned. There is no `finally`, no timeout, and no per-document deadline: `measure_doc`
(`:1156`) takes no deadline argument at all. `:1730` prevents *starting* a document with less than 25 s
left; it does nothing about a document that then runs past `end`. And a command is killed at the
sandbox ceiling — the file says so itself at `:1506`: *"One sandbox command is killed at 295 s"* — so a
document that overruns is not merely slow, it takes the process with it and **`json.dump` never runs**.
The next call rebuilds the same `todo` (`:1681-1684`) and starts the same document.

### 3.2 `prerender()` spends the whole window before the measurement loop gets a turn

`run()` calls `prerender(grp, end)` with **the whole remaining budget** (`:1722`), and `prerender`
(`:739-840`) is not bounded by anything except `end`:

* the batch launch is capped at `batch_end = end - min(PER_DOC, max(0.0,(end-time.time())*0.5))`
  (`:769-771`), i.e. it deliberately reserves up to `PER_DOC` = 90 s (`:102`) for the retries;
* every document the batch lost is then retried **one at a time** at `min(end, t_one+PER_DOC)` —
  90 s each (`:777-795`), for up to `CHUNK` = 12 documents;
* the only early exit is `if (end - time.time()) < SOFFICE_MIN_LAUNCH_S: break` (`:789-791`, floor 10 s).

With the nine documents in one chunk (9 < `CHUNK` = 12), `prerender` can consume **9 × 90 s = 810 s**
and stops only when the window is gone. Control then returns to `:1725`, where the first thing the
loop does is

    if time.time() >= end - 25: break                                   # :1730

— and it breaks **before measuring anything**. That is the observed signature: six calls that each
advanced (48 → 86 → 110 → 156 → 192 → 204) and then a seventh call that spent its whole window and
measured *not one more document*. Before the nine are the only thing left, this same code is harmless:
the tail chunk is only reached at the end of a call.

### 3.3 The failure is counted, and never written

When a document gives no render, `prerender` charges it in `PRE/.soffice-fail`, keyed by the `.docx`'s
own stamp:

    k=fkey(b)
    fails[k]=fails.get(k,0)+1; _fails_save(fails)                       # :817-818
    if fails[k]>=SOFFICE_FAIL_LIMIT:
        log("prerender: %s gave no render in %.0fs - SKIPPED on this and every "
            "later call (%d/%d failures recorded in PRE/.soffice-fail)"  # :819-822

and on later calls it removes them from the render list:

    _skip=[b for b in names if fails.get(fkey(b),0)>=SOFFICE_FAIL_LIMIT] # :744
    ...
    names=[b for b in names if b not in set(_skip)]                      # :748

**Skipping the render is not recording a result.** Nothing in `prerender` writes to `DIST`, so the
document stays in `todo` for ever, keeps `have` below `want` (`:1831-1832`), and `rank()` keeps writing
`RANKING.partial.csv` instead of `RANKING.csv` (`:1833-1837`) — which is exactly the state that makes
`regress.py --stamp` refuse.

### 3.4 The classification, stated plainly

* **Per-document hang/overrun — yes, this is it.** The stop is a document that cannot be rendered or
  measured inside the call's window, with no per-document bound anywhere on the path (`:1769`
  `measure_doc` has no deadline; `:793-795` gives each render retry 90 s but nothing caps the total).
  The process is killed at the sandbox ceiling and the work is lost.
* **Missing output — yes, jointly.** Even when `prerender` has *decided* the document cannot be
  rendered (`SOFFICE_FAIL_LIMIT` charges, `:819-822`) the decision never becomes a `DIST` file. Two
  further silent no-record paths exist in the same loop: `:1739` (`continue` when the `.docx` or the
  source is missing) and `:1748`/`:1757-1765` (a >80-page document that keeps a `.partial.json` and
  `continue`s). The second is *intended* resume behaviour, and it is not what is happening here.
* **Exception swallowed — no.** `measure_doc`'s failures are caught and *are* recorded
  (`:1770` → `:1771`), and `measure_doc` returns `dict(doc=..., error="no render")` at `:1176` when
  `conv()` yields nothing — `rank()` then writes it as a `MEASURE-ERROR` row (`:1850-1853`) and counts
  it in `have` (`:1831`). The mechanism works. It is simply **never reached**: the loop breaks at
  `:1730` first.
* **Resume-offset bug — no, and specifically ruled out for these nine.** The `first`/`seed` defect
  documented at `:1517-1531` is fixed in the code as it stands, and in any case that path is entered
  only for `n_pg>80` (`:1748`). All nine are ≤10 pages, so none of them touches
  `measure_doc_chunked` (`:1502`) at all. (`416_many_tiny_pages`, the one document that would, is
  exempt.)

### 3.5 What is *not* the cause (measured here, to close the obvious hypotheses)

Two plausible cost centres were timed locally on this pod, on the real source PDFs, without `soffice`:

* **`order_share()`'s `difflib` (`:1056-1088`) is not the bottleneck.** `SequenceMatcher` over the
  actual word lists: 7 664 words for `041122` → **0.16 s** (identical) / 0.25 s (fully reversed);
  4 229 words for `Prakashan` → 0.03 s / 0.06 s.
* **The per-page pixel work is not the bottleneck either.** Reproducing `measure_doc`'s per-page
  operations (two 150-DPI grayscale renders, the `position()` EDT, two RGB renders, the tone EDT and
  blur) with `scipy` present: **11.9 s for all 9 pages of `041122`**, 12.3 s for all 10 pages of
  `Prakashan` (1.1–1.6 s per page, 1755×1241 px). A whole 9-page form is therefore ~15 s of
  measurement, not 200 s — which is why the overrun is in the **render** phase (§3.2) and not in the
  scoring.

So the instrument is not too slow to score these nine. The pass is starving the scorer of the window
it needs, and then has nowhere to write down that it never got to run.

---

## 4. The patch: `p2w-retry-fix.patch`

Three edits: 37 lines added, one line replaced, no refactor, no unrelated change. Verified with
`git apply --check` at the repo root (applies clean) and `python3 -m py_compile` on the patched file.
It does not touch `rank.py`, `regress.py`, `EXEMPT.json`, any engine source, or any file outside
`benchmarks/p2w.py`.

1. **`_soffice_charges(b)`** — a four-line reader for the ledger `prerender()` already keeps, under the
   same key (`basename + "@" + stamp`), so a rebuilt `.docx` starts at zero and a document can never be
   retired on the record of a file that no longer exists.
2. **`got=prerender(grp,end)` → `got=prerender(grp, time.time() + max(0.0, end-time.time())*0.65)`**
   — rendering gets a share of the window and measurement the rest, the same rule `main()` already
   applies to conversion vs measurement (`CONVERT_SHARE`, `:1891-1894`). This alone stops the loop
   from being starved at `:1730`.
3. **A recorded failure instead of a permanent queue item** — immediately after the existence check
   (`:1739`):

       if _soffice_charges(b) >= SOFFICE_FAIL_LIMIT and not _cached_render(d):
           json.dump(dict(doc=os.path.basename(d),
                          error="no render: soffice wrote no PDF for this .docx in %d attempts of %ds (PRE/.soffice-fail)"
                                % (SOFFICE_FAIL_LIMIT, PER_DOC)), open(jf, "w"))
           log(f"{b}: soffice gave no render in {SOFFICE_FAIL_LIMIT} attempts - recorded as MEASURE-ERROR, not retried")
           continue

   A document `prerender()` has already charged twice is written to `DIST/<doc>.json` as an error
   result **with the reason**, so `results()` counts it (`:1774-1785`), `have` rises (`:1831`),
   `complete` can become true (`:1832`), `rank()` writes `RANKING.csv` with the row marked
   `MEASURE-ERROR` (`:1850-1853`), and `run()` never retries it (`:1737`).

Effect on the counts: `have` goes from 204 to 213 against `want` 213, so the pass finishes and the
table is published. It finishes on the **call after** the charges are made (the call that makes the
second charge still spends its window in `prerender`, but from then on the nine are skipped by name at
`:744-748` at no cost, the loop runs, and each is recorded in one pass).

Two honest limits of the patch:

* A document is retired on **two** failed 90 s renders. That is `SOFFICE_FAIL_LIMIT = 2` (`:700`), the
  file's existing policy — the patch only makes the policy *visible in the results*. A document that
  needs 120 s in `soffice` will be recorded as unrenderable; raising `PER_DOC` or the limit is a
  separate, deliberate decision, not something this diff changes.
* The recorded error is permanent for that `.docx`. Re-attempting means deleting
  `dist2/<doc>.json` — the ledger resets itself when the `.docx` is rebuilt, but the `DIST` row does
  not. That matches how every other `error` result in this tool behaves (`:1831`, `:1850-1853`).

---

## 5. Corroboration inside the repository

* `tools/p2w-bench/FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md` — the seven-call table (48, 86, 110, 156,
  192, 204, then **204** for a whole 170 s call) and the same list of names; the document concludes
  *"the producer has a wall: ten documents that the LibreOffice harness will not render inside one
  call."*
* `tools/p2w-bench/LAST-MESSAGE.md:232` — *"`p2w.py` should record a failure for a document it cannot
  render instead of retrying it forever: nine documents are holding the whole corpus at 204 of the
  213 it expects."* (That sentence is the brief this diagnosis answers; §3 is why it is true.)
* `tools/p2w-bench/ATTEMPTS.json:870` and `:1029` — the byte-instrument fix that *"cannot be stamped
  because benchmarks/p2w.py stops at 204 of 213 (nine documents named) and rank.py cannot write
  RANKING.csv without them."*

---

## 6. Not established by reading, and the one measurement that would settle it

**Not established by reading:** *which* of the nine is the document `soffice` genuinely wedges on, and
whether each of the nine is (a) slow — would finish in 3–5 minutes given them — or (b) wedged — never
finishes at all. The code proves the *loop* behaviour (nothing bounds a document; nothing is written
when the call dies; a charged document is skipped but never recorded) and it proves that the nine are
the nine most expensive documents. It cannot prove the renderer's timing for a specific file without
running the renderer, which this task forbids.

**The one measurement that would settle it** — per document, one conversion outside the harness:

    for d in $(cat missing.txt); do          # the nine, one per line, no extension
      /usr/bin/time -f "%e s  $d" soffice --headless --norestore \
        -env:UserInstallation=file:///tmp/lo-$$ \
        --convert-to pdf --outdir /tmp/lo-probe "/scratch/work/p2w/out/$d.docx"
    done

Read it against `PER_DOC` (90 s) and the 295 s call ceiling: a document under 90 s is slow and the
patch's `0.65` share plus a larger `PER_DOC` would measure it; a document that never returns is
wedged, and recording it as unrenderable is the correct answer. (A second, cheaper measurement that
settles the §2 side-question: `ls /scratch/work/p2w/out/*.docx | wc -l` — 214 means no document is
being skipped at `:1739`; fewer means the two table documents named in §2 are skipped for want of a
`.docx`, and `:1739` needs the same treatment — record the reason, do not skip silently.)
