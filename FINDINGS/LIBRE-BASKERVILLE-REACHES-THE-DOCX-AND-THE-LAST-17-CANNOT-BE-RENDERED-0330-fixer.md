# The engine rename DOES reach the .docx. What blocks the landing is the prerenderer, not the tree.

**02 Dec 2026, fixer slot 02:18– IST. Nothing deleted. Engine patch left uncommitted and reverted by the
next claim; the patches themselves are unchanged in `FINDINGS/PATCHES/`.**

## 1. The previous run's diagnosis is REFUTED, with a measurement

The 00:56 run wrote `CORPUS-BUILDS-FROM-COMMITTED-TREE-NOT-WORKING-TREE-02DEC-fixer.md`: that
`corpus-convert.py` "builds its engine from a copy of the repository refreshed from git HEAD", so an
uncommitted engine change converts with the OLD engine. **There is no `git` call anywhere in
`corpus-convert.py` or `corpus-slice.py`** (`grep -n "git \|HEAD\|copytree"` returns nothing), and the
compile is `javac ... $(find ../../app/src/main/java -name '*.java')` from the WORKING TREE
(`pod-prep.sh` step 6, staleness decided by `find -newer` against the sources' mtimes).

Measured this run, on the same pod, with only the two 01 Dec patches applied and uncommitted:

| test | before the patch | after the patch, converted, uncommitted |
|:--|:--|:--|
| `302_radiology_report.docx` `w:ascii` names | `{DejaVuSerif, DejaVuSans}` | `{Libre Baskerville, DejaVuSans}` |
| documents naming `DejaVuSerif` (of 214) | — | **0** |
| documents naming `Libre Baskerville` (of 214) | — | **37** |
| the five Google-proven docs (302/313/316/321/370) | — | all five renamed |

So the 00:56 run's `0 of 214` was not a property of the pipeline. The likely cause is that its conversion
ran before its compile, or its compile was skipped as warm: the engine fingerprint is
`sha256` over the `.java` bytes, and `pod-prep.sh` skips `javac` when `find ../../app/src/main/java
-name '*.java' -newer out/.engine-ok` is empty — a patch applied with a preserved mtime is skipped.
**Whatever the cause, the order it prescribed ("commit the patch first") is both unnecessary and
impossible: the commit gate refuses an engine commit until the corpus is re-measured.**

## 2. What actually blocks the landing: the prerender starves the last 17 documents

Corpus converted 214/214 on engine `6379559daf7bdc6b`. Scoring reached **196 of 213** and stopped there
across five separate calls (budgets 250, 210, 180, 200, 1200 and a direct `p2w.py --budget 280`).

The 18 documents with no row, all of them the expensive ones:

    041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, 324_loan_amortisation_schedule,
    412_page_labels_roman, 416_many_tiny_pages, 59_landscape_mixed_portrait, 602_bookmarked_annual_report,
    Prakashan_Print_Fidelity_Handbook, academic-paper-ieee-2col-abstract, balance-sheet-and-profit-loss,
    bank-statement-5-pages, form16-part-b, gst-invoice-multipage-item-table,
    landscape-page-inside-portrait-document, mutual-fund-statement, one-page-rotated-180-degrees,
    table-across-page-break-repeated-header, very-long-single-column-table

The evidence, from `p2w.log`, is a launch that EXITS in 5 s having written nothing, retried for the whole
budget:

    soffice gave no render in 5s for: landscape-page-inside-portrait-document.docx   (x43 in one call)
    prerender: 3s of budget left - not launching the rest; nothing recorded against them
    chunk 2: measured 196 of 213

**This is the renderer, not the documents.** The same `.docx` rendered by hand, one launch, cold profile:

    $ time soffice --headless -env:UserInstallation=file:///tmp/lotest2 --convert-to pdf \
        --outdir /tmp/lotest2 /scratch/work/p2w/out/landscape-page-inside-portrait-document.docx
    convert ... -> landscape-page-inside-portrait-document.pdf     real 0m6.1s     88,965 bytes

6.1 s against a window the tool reports as 5 s. Two orphans from earlier killed calls were also still
converting (`oosplash ... 041122-Account_Opening_Form.docx`, 18 s of CPU) and were killed before the last
attempt; the result did not change. `/tmp/p2w-lo` holds 176 profile directories and `pre/` holds 208 of
213 renders.

**The one-line question the next run should answer first:** why does `soffice_pdf()` return in 5 s with no
output when the identical command writes a PDF in 6.1 s — is it the profile sweep
(`_kill_profile_holders`) killing its own launch, or `_settled()` accepting a still-growing file as
finished? `CONV_EVIDENCE` already records `granted` and `ran` per path; read it for one of the 18 before
changing anything.

## 3. What is already proven and needs no re-measuring

`FINDINGS/DEJAVU-SERIF-RENAMED-LIBRE-BASKERVILLE-5-CLEAN-IN-GOOGLE-01DEC-fixer.md`: five documents,
41/42 → 42/42 and 46/47 → 47/47, **measured in Google Docs**, with the instrument entry in
`SAME_FACE` justified by metric measurement (Libre Baskerville is -2.92 % of DejaVu Serif on ASCII,
+0.00 % on prose). Nothing in this run contradicts it; the rename reaches every .docx that used DejaVuSerif.

**The landing sequence, once 212 are measured:**
`rank.py` → `regress.py --stamp --only docx` → `regress.py --check` → commit engine + instrument + tables
together. `rank.py` refuses below 212 measured, which is exactly where this run stopped.
