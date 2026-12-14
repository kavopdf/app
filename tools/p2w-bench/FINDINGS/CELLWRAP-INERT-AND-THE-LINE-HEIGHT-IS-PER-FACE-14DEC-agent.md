# TWO PAGE-COUNT ARMS MEASURED, BOTH REFUTED - AND THE CACHE WAS WARM OVER A 0-BYTE DOCUMENT

**14 Dec 2026 · fixer slot 21:52 IST · `Onyx-Node`.** Stage A only: **Google refused 15, LibreOffice
refused 6** when the run opened, and both were still 15 and 6 when it closed. No engine change
landed. One tool change did: the warm-cache test counted a 0-byte `.docx` as a converted document.

Everything below was measured on this pod, on the engine in the tree (`ee5a5b45773ee07f`). No number
here is copied from an earlier finding.

---

## 1. The arm the last run named - `cellWrapLines` in the row model - is inert, then pointless

`ebbaeda15` named this as the next arm: `cellWrapLines` is a wrap estimator that no code calls, while
the row model charges a cell one line per **explicit** break. The wiring was specified by a sub-agent
and both hunks are in `PATCHES/CELLWRAP-ROW-LINES-14DEC.patch` and
`PATCHES/CELLWRAP-CP-STACK-14DEC.patch`. It compiles (one cast was needed at the cp-stack call site,
`(float) ((cp.right - cp.x) * TWIPS_PER_PT)` - `TWIPS_PER_PT` is a `double`).

Measured, corpus of 244, arm vs a HEAD build made by the same driver in the same session, comparing
`word/document.xml` (not the file: a `.docx` is not deterministic as a file, which is why
`corpus-changed.py:_sha` hashes `document.xml`):

| gate (`-Dp2w.wrapgate`) | documents whose bytes changed | refusals touched |
|---|---:|---:|
| 3.0 (HEAD default) | **0 of 244** | 0 of 15 |
| 2.0 | 0 of 244 | 0 of 15 |
| 1.0 | 12 of 244 | 0 of 15 |
| 0.5 | 33 of 244 | **1** (`59_landscape_mixed_portrait`) |
| 0.001 | 33 of 244 | **1** |

**Why it is inert at HEAD's own gate.** The row loop passes `textR` - the cell's own measured text
extent - as the analogue of `b.right - b.x`. That extent is, by construction, the width of text the
cell already holds, so `textW <= avail` always, and the gate `textW > avail * 3.0` can never open.
The box form was different: `b.right - b.x` was the width of the **first span on the line**, a lower
bound, and the character-count estimate drove the count. In the row loop the character estimate is
the only honest term, so the extent must be passed as 0 - which is what the sweep above does
implicitly (any gate below 1 lets the estimate through).

**It is not a page-count strategy at any gate.** Fourteen of the fifteen Google refusals are
unreachable at every value, including a gate of 0.001. The one it reaches costs 32 other documents'
Google renders to verify, for one refusal.

**But it has a property nothing else this month has had.** It is invisible to LibreOffice. Measured
with `benchmarks/p2w.py`'s own `measure_doc()`, HEAD docx vs arm docx:

| document | HEAD share@5 | arm share@5 |
|---|---:|---:|
| 02_stamp_rotated_15deg_upleft | 0.17 | 0.17 |
| 16_right_aligned_amounts_txtpos | 0.03 | 0.03 |
| 320_balance_sheet_statutory | 5.04 | 5.04 |
| electricity-bill | 28.83 | 28.83 |

Identical to the digit on all four, while the bytes moved. That is the profile a Google-only fix
needs - a construct the second renderer does not read - and it is worth keeping in the file even
though this arm does not close the class.

## 2. The engine's own pitch arm, `-Dp2w.lineRule=auto`, is refuted on the pixel leg

`corpus-convert.py`'s docstring records that auto "takes 8 of 10 refused documents from two pages to
one and breaks none of 4 that already pass", measured 08 Dec on 10 documents, and that the result
"could not be checked at corpus scale for want of this line". The line exists now, so this run
checked it at corpus scale.

    -Dp2w.lineRule=auto, corpus of 244:  181 documents changed, 14 of the 15 refusals touched

Fourteen of fifteen is the best reach of anything measured since 10 Dec. It is also unlandable:

| document | HEAD | auto |
|---|---:|---:|
| 300_prescription_rx | 4.76 | **6.54** |
| eq-matrix-05 | 23.87 | **32.62** |
| 350_question_paper | 58.96 | 52.38 |
| table-with-no-header-row | 0.72 | **1.13** |
| script-tamil-01 | 75.64 | 75.64 |
| mobile-bill | 29.56 | **44.44** |

Four worse, one better, one identical - and `table-with-no-header-row` at 0.72 is a **clean**
document that the arm makes dirty. `regress.py --check` would refuse it, correctly.

## 3. Why it is worse, and the arm that follows from it: the constant is wrong, and it is a constant

`AUTO_LINE_EM` is `1.15` - one number for every face in the corpus. The transform is
`before' = before + line - AUTO_LINE_EM*size`, so the whole placement depends on that number being
the reader's own single line height for the substituted face. Swept on the LibreOffice leg:

| `-Dp2w.autoEm` | table-with-no-header-row (HEAD 0.72) | mobile-bill (HEAD 29.56) | 300_prescription_rx (HEAD 4.76) |
|---|---:|---:|---:|
| 1.00 | 19.13 | **1.40** | 7.88 |
| 1.10 | **0.60** | 27.34 | 6.68 |
| 1.15 (HEAD default) | 1.13 | 44.44 | 6.54 |
| 1.20 | 23.50 | 58.57 | 7.09 |
| 1.30 | 71.86 | 66.36 | 7.13 |

The layout is chaotic in it, and no single value serves two documents: `mobile-bill` wants 1.00
(29.56 -> 1.40, a 20x improvement) while `table-with-no-header-row` wants 1.10 and is destroyed by
1.00. Two documents, two different line-height ratios, because they carry different faces.

**That is the finding.** The reader's own line height is a property of the face, and the engine
already loads AFM metrics for every Standard-14 face (`Standard14Fonts`, and `libs/aar/assets`
exists for exactly this reason). The next arm is not another constant: it is `(ascent + descent +
lineGap) / upem` read from the face the paragraph is written with, so `before' + readerLine` is the
page's pitch by construction for every face instead of for one. Until that exists, every sweep of
`autoEm` is a curve fit to the corpus, which is why 08 Dec's 8-of-10 and today's 4-worse-both-true
numbers can both be right.

## 4. The defect that was landed: the cache was WARM over a corpse

`corpus-convert.py --status` on this pod, before the change:

    .docx cached: 244  in /scratch/work/p2w/out
    state       : WARM - a run can gate immediately

`341_shipping_manifest.docx` was **0 bytes**, and `zipfile.ZipFile()` raised `BadZipFile` on it. A
call killed at the 290 s limit kills the JVM mid-write, so the output name exists and
`have_docx()` - which counted `f.endswith(".docx")` - counted it. `_docx_ok()` was written for
precisely this fault on 03 Dec and is called by the slice path, the resume path and the `.txt` half;
the one function that decides whether the corpus is warm never called it.

Fixed in this run: `have_valid_docx()` counts the `.docx` that open and hold `word/document.xml`, and
`ensure()`, its refusal message and `status()` all use it. Measured after:

    readable    : 243 of 244  (1 corpse(s) a killed conversion left behind)
    state       : COLD - the next --ensure continues from what is on disk, it does not start over

`--ensure` then reconverted the corpus in 0.7 min and `status` reads WARM with 244 readable.
`regress.py --check`: PASS.

## 5. Two traps walked into, written down so the next run does not

**A `.docx` is not comparable as a file.** Two conversions of the same PDF by the same engine give
different file hashes; every part inside them is identical (zip local-header timestamps). This run
read "244 of 244 changed" from a file-hash comparison before switching to `document.xml`. Any
comparison of two builds must hash `word/document.xml`.

**`/scratch/work/p2w/out` is not a HEAD baseline until it is rebuilt.** It held documents whose
`document.xml` differs from a fresh HEAD build - extra empty 0.1 pt spacer paragraphs. Cause
measured: `corpus-convert.py` runs `ocr-sidecar.py` before each conversion and 8 `.ocr.json` files
sit beside the corpus PDFs, so the official build is not the same output as a driver that skips the
OCR step. An arm built by a side harness is a valid A/B against another arm from the same harness,
and is **not** a valid A/B against the warm cache.

## What this run did not do

Both refusal counts are still **15 Google, 6 LibreOffice**. Neither arm closed a document, and
neither proved the class impossible - what they proved is where the class is not. The stage is still
A, the only row kind that may be taken is `[page-count]`, and the next arm is named in section 3.

---

## 6. The second renderer's refusals had no row at all - and three of them are one page

`pending.py` builds every row from `benchmarks/gverify`, the **Google** store. A document LibreOffice
refuses while Google renders it correctly was in no row of the only list a run works from, so no run
would ever touch it - the same "documents nobody can see" fault the file already names for the
Google half. Measured this run: 6 LibreOffice refusals, **3 of them Google-clean**.

Re-measured locally on the corpus this run built, with `soffice` and page counts from the rendered
PDF (so these are this engine's numbers, not the store's):

| document | LibreOffice pages | source pages | what the surplus page carries |
|---|---:|---:|---|
| `78_mixed_english_devanagari_line` | 2 | 1 | **one line**, 44 chars - the Kannada/Devanagari header |
| `script-tamil-01` | 2 | 1 | 129 chars - the closing total and note |
| `legal-indian-court-03` | 3 | 2 | 674 chars - the whole prayer section |

All three overflow by exactly one page, and all three are Indic-script pages. That is a different
arm from the Google class: LibreOffice honours `w:lineRule="exact"`, so its pitch is the writer's own
`w:before + w:line` and the defect is a height the writer charges that the source page did not - not
the Google line-box problem.

Landed: `pending.py` now appends these as `page-count-lo` rows (skipped where the document already
has a Google `page-count` row, because that is one document and Google is primary), and `skip.py`
admits `page-count-lo` under the same "a refusal stands" branch as `page-count` - a row the recorder
refuses is a row no run can work. Pending went 227 -> **230**; the three new rows are the work, not a
number moving for its own sake.
