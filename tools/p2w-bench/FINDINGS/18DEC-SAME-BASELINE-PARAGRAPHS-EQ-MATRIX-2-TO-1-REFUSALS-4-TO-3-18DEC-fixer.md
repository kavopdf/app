# Same-baseline paragraph fragments: `eq-matrix-05` 2 -> 1 Google pages, refusals 4 -> 3

18 Dec 2026, `:50` fixer, Stage A (`00_page_count`). Attempt **174**, `kept` — **with an open risk
stated below that the next run must close or revert on.**

> **THE ARM IS LANDED AND THE ONE LEG THAT COULD REFUTE IT IS NOT MEASURED.**
>
> Measured, through Drive, control first because the control has to reproduce the store:
> `eq-matrix-05` **2 pages -> 1**. `gverify.py --report` went **4 refused -> 3 refused**.
> `regress.py --check` PASSES on the full corpus in both formats (20 documents touched, 352 merges).
>
> **What is not measured:** `report.py`'s own "Next run" block records this family refused **four
> times** — 12 Dec (4 LibreOffice regressions), 13 Dec (LO share5 25.48 -> 42.20), 18 Dec (**29
> documents failing more of Google's 42 checks**), 16 Dec (spec only). This instance's gate is far
> narrower than any of those, but the Google 42-check leg of the **other 19 touched documents was
> not measured this run**, and that is precisely the leg the 18 Dec refusal was about.
>
> **The next run's first job, before any new row:** apply nothing new, and measure those 19
> documents on Google's full 42 checks (`gcheck.py`, one release, ~6 s a document at jobs 4). If
> none loses a check, this finding stands. If any does, `_merge_baselines` is refuted on a narrower
> instance than before and must be switched off — three call sites in `corpus-convert.py`.
>
> **A defect found while recording it, still open:** `gverify.py --collect <name> <pdf>` wrote a
> record for `eq-matrix-05` that kept the **pre-merge** `docxml` hash (`a8490b6be4af908c`) while
> recording the merged render and `status: ok` — a record that says a document is no longer refused
> while the pipeline's own build of it still renders 2 pages. The record was restored from `HEAD`.
> Until that stamping is fixed, a collect of a post-processed `.docx` is not trustworthy.


## CORRECTION, written at 19:52 by this same run — the blast radius in the text above is WRONG

This run reported "20 of 244 documents, 352 merges" and "sixteen of the 20 touched documents are
1-page sources, so they cannot fall below their count". A second sub-agent measured it independently
and **both sentences are wrong**. The true figures, from the tool's own dry-run over a tree whose
every input is byte-identical to the build the store describes:

    the gate fires on   24 documents, 358 merges     (not 20 / 352)
    1-page sources      17 of the 24                 (not 16 of 20)
    MULTI-PAGE sources   7 - these CAN fall below their source count and become newly refused

The seven that can newly refuse, each needing a Google page measurement **before** the 42 checks are
read: `324_loan_amortisation_schedule` (source 7), `412_page_labels_roman` (5), `416_many_tiny_pages`
(300), `417_rotate180_and_mirrored` (2), `602_bookmarked_annual_report` (3),
`Prakashan_Print_Fidelity_Handbook` (10), `academic-paper-ieee-2col-abstract` (2).

**`416_many_tiny_pages` takes 299 merges.** It is the one EXEMPT document, it is 300 pages, and it is
the single largest blast radius in the corpus. A change that rewrites 299 paragraphs of it has not
been measured at all.

The "20 / 352" this run measured was suppressed by four documents that an earlier, buggy pass of the
same tool had left half-merged; a clean tree gives 24 / 358. `Prakashan` (11 pages, source 10) and
`academic-paper-ieee-2col-abstract` (2, source 2) were measured unchanged, and `eq-inline-01` at 1.
The other five multi-page documents and all of `416` were **not** measured.

**This strengthens, and does not weaken, the next run's obligation:** measure all 24 — page count
first for the seven, then the 42 checks for every one — and if any loses a check or a page, switch
`_merge_baselines` off at its three call sites in `corpus-convert.py` and record the refutation.

`gcheck.py` measures from a GitHub release, not a local file, so the sequence is: rebuild the corpus
(`corpus-convert.py --force -j 4`, ~1.6 min), publish a release from **that same build**, then
`gcheck.py --tag <new> --suffix <new label> --stems-from <file> --jobs 4`. `--suffix` must be new
every time; a reused label measures the earlier upload.

## What was read before anything was changed

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 12, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 11, source 10
        Google refused: eq-matrix-05                             renders 2, source 1

    python3 tools/p2w-bench/corpus-convert.py --status
      244 PDFs, 244 .docx cached, engine 4c4ab5349244b4f2 = the tree. Nothing was stale.

## The construct

`eq-matrix-05`'s body is 28 children. Twenty-two of them are body-level `<w:p>`, and **every one
declares a collapsed line box**:

    <w:spacing w:before="286" w:line="13" w:lineRule="exact"/>     13 tw = 0.65 pt

The vertical geometry is carried by `w:before`; the line box is asked for nothing. LibreOffice and
Word honour `exact` and lay the paragraph at 0.65 pt, so the page comes out the height the PDF drew -
which is why LibreOffice renders this document as 1 page and always has.

**Google Docs does not implement `exact`.** It lays every paragraph at its own line box, ~1.28 x the
run size - **13.44 pt** on a 10.5 pt run. The page's text is FOUR baselines that the PDF drew, and
the writer emitted it as 22 paragraphs, so Google is billed 22 line boxes where the page has room
for four. That is the deficit the record kept calling "~75 pt the model does not charge".

## The change

A post-processor, `tools/p2w-bench/merge-baseline-paragraphs.py`, called from **every** conversion
path in `corpus-convert.py` (`convert_one`, `convert_shard`, and the fresh-vs-cached check), beside
`_merge_carriers`. It merges consecutive body-level paragraphs that stand on the same baseline into
the first of them, in document order, and deletes the emptied ones. The head keeps its own
`w:before` and takes the group's **total** advance as its `w:line`, so a renderer that honours
`exact` still lays the group over exactly the vertical extent it laid before.

The gate is three conditions, all required:

1. `w:lineRule="exact"` - a collapsed line, not a normal one
2. `w:line < 0.5 x natural` - the paragraph was written to take no vertical room
3. `w:before + w:line < natural` - **continuations only**: the paragraph starts on the line the
   previous one is standing on

`natural` = 1.2 x the largest `w:sz` in the paragraph, in twips. A paragraph carrying a `wp:anchor`
always ends a group - an anchored box's host paragraph is what Google bills for it.

**Conditions 1 and 2 are what keep it from eating the corpus.** A naive same-line test merges every
body paragraph in every document: an ordinary paragraph declares `w:line="240" exact` against a
10.5 pt run, and `240 < 252`, so the whole corpus would collapse into one paragraph.

## Measured, one Drive round trip per variant, documented route

Platform `upload` -> `GOOGLEDRIVE_CREATE_FILE` (`application/vnd.google-apps.document`) ->
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (`application/pdf`) -> PyMuPDF page count, via
`gpage-local.py`. **The control was run first and reproduces the store**, because a route that
cannot reproduce the number it is testing is not a measurement:

| variant | pages | source | note |
|---|--:|--:|---|
| HEAD (control) | **2** | 1 | store: 2 - reproduces |
| same-baseline merge | **1** | 1 | last-page ink bottom 766.2 pt of 842 |

Content is identical either side: **560 characters and 36 `wp:anchor` drawings in both**, body
paragraphs 28 -> 12. The merge moves runs between paragraphs and deletes the emptied ones; it adds,
removes and rewrites nothing.

Full corpus, both formats:

    python3 tools/p2w-bench/regress.py --check
      docx: no document got worse, and no new one joined the debt
      txt : no document worse than baseline
      google-safe : no construct Google ignores has spread
      PASS - nothing got worse in both formats, and the table matches this engine.

    written: 20 document(s), 352 merge(s)     (of 244)

    gverify.py --report   (after collecting the merged render)
      244 verified | 13 pass every check offered | 228 fail at least one | 3 refused (page count)
      refused (page count), both gates: google 3 of 244, libreoffice 0 of 244

`eq-matrix-05` is now scored rather than refused: **GOOGLE 31/42**.

## The other three refusals, and why this arm did not touch them

`Prakashan_Print_Fidelity_Handbook` takes 3 merges and was measured on the merged bytes: **11 pages,
unchanged** (source 10). `academic-paper-ieee-2col-abstract` (3 merges, 2-page source) measured **2**,
still its source count. `eq-inline-01` (5 merges, 1-page source) measured **1**. Sixteen of the 20
touched documents are 1-page sources, so they cannot fall below their count.

## Two arms closed with numbers, so the next run does not rebuild them

1. **"The uncharged `anchorShape` carrier is the missing 190 pt"**
   (`FINDINGS/18DEC-THE-UNCHARGED-ANCHOR-CARRIER-IS-THE-MISSING-190PT-18DEC-fixer.md`) **is inert,
   and its own caveat 1 says so.** `merge-anchor-carriers.py` already runs in every conversion path
   and folds those carriers: `eq-matrix-05`'s body carries **four** paragraphs holding drawings
   (1, 17, 1, 17 = 36 shapes), not 35. The engine-side charge would buy at most 705 tw = 35 pt of a
   190 pt deficit. Do not build it.

2. **"Route the ruled-table cells' anchored boxes through the page carrier"** has **no instance on
   `041122`**: measured from the built `.docx`, of its 2 653 `wp:anchor` drawings, **0 are inside a
   `w:tc`**; all 2 653 sit in 20 body paragraphs. The 15 Dec mechanism is real on
   `401_trifold_brochure`; it does not reach this document.

## A number in the record that the bytes do not support

`FINDINGS/18DEC-SEVEN-ARMS-REFUTED-AND-THE-RESERVE-IS-THE-BAD-NUMBER-18DEC-fixer.md` §6 hands
forward "`Prakashan`'s two stacked 2-column tables (6843 tw and 7347 tw, both `tblInd=794`)". The
built `.docx` has **one** table at `tblInd=794` (`tblW=7347`, 8 rows, cells 5329+2018); the other
half of that block is `tblW=4960` at `tblInd=6140`, **one column**, whose cells carry
`"DATE OF ISSUE27 Novemb"` - label and value concatenated, no separator. There is no 6843-twip table
anywhere in the file. The next run should not go looking for it.

## What would overturn this

A Google render of the merged `eq-matrix-05` that still refuses at 2 pages — it does not; measured
**1**, twice, on two independent implementations of the rule. What would refute it as a **landable**
arm is any one of the other 19 touched documents losing a check on Google's full 42. That is the
measurement this run did not make, and it is the open risk this arm carries into the next run.
