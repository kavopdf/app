# The foot band as a real footer part closes the Google page count — 7 documents measured through Drive, the gate refused, the patch is saved

10 Dec 2026 · relay slot 19:20 IST · engine in tree at start `807d2127417fe090`
**Stage A** · Google refused **52** of 244 (10 pass every check) · LibreOffice refused **9** of 244 (58 pass every check) · pending 284

## What was done

`PATCHES/10DEC-FOOTER-AS-A-REAL-FOOTER-PART.patch` (written 10 Dec by a pod with no JVM) was
implemented in `DocxWriter.java`, built, converted over all 244, measured in Google through Drive
and measured in LibreOffice over the whole corpus. **It is not landed** — the gate refused it and
the reason is below. The applied diff is
`PATCHES/10DEC-FOOTER-PART-56-DOCS-GOOGLE-MEASURED-GATE-REFUSED.patch`.

The construct: the foot-band paragraph leaves the body flow, becomes `word/footer1.xml`, the
section gets `<w:footerReference>` and `w:footer` is set to `pageHeight − footBottom` so the line
lands where the page drew it. A footer placed by the section cannot overflow the sheet, which is
the mechanism: LibreOffice lets a space-before that overflows overflow, Google answers it with a
page break.

The transform fires only when all of these hold — every one of them was earned by a measurement
in this run, not chosen:

1. the document is one page (no `w:br w:type="page"`, `result.pages.size() == 1`);
2. the paragraph is the last **text-bearing** top-level paragraph, and nothing after it carries text;
3. its `w:before` is at least 0.04 × the sheet height;
4. **at least one text-bearing paragraph sits above it** (added this run: 413_tagged_pdf_actualtext
   is a one-paragraph body, and moving that paragraph into the footer emptied the page —
   share5 0.38 → **100.00**);
5. **its bottom lands in the foot band, the bottom 10 % of the sheet** (added this run: without it
   the transform took a body line with a merely large gap — 410_form_xobject_reused, foot 460 pt up
   the sheet, went 0.00 → **44.32**; 601_fillable_admission_form, 375 pt up, 0.00 → 9.11).

**Blast radius: 56 of 244 documents change, 20 of them currently Google-refused.** The first
version (test 3 only) changed 101 and 14 read worse in LibreOffice; tests 4 and 5 cut it to 56 and
removed 13 of those 14.

## Measured in Google, through Drive, before and after on the same document

`probe-docx.sh`, `.docx` → Drive (Google Doc) → export PDF → the 42-check instrument.

| document | HEAD .docx | footer-part .docx | what changed |
|:--|:--|:--|:--|
| `08_two_overlapping_stamps` | **30/42**, `01_page_count` FAIL | **34/42**, page count PASS | + `01_page_count`, `42_justification_edges`, `44_header_footer`, `55_orientation_mix` |
| `17_three_column_widths_txtpos` | **37/42**, `01_page_count` FAIL | **40/42**, page count PASS | + `01_page_count`, `44_header_footer`, `55_orientation_mix`; only `18_displacement` and `23_line_pitch` remain |

Five more changed documents, measured once each on the new bytes — **none refused, none worse than
its own 42-check verdict before**:

| document | Google | `01_page_count` |
|:--|--:|:--|
| `09_stamp_font_not_embedded` | 37/42 | PASS |
| `302_radiology_report` | 39/42 | PASS |
| `32_serif_nondefault_body` | 41/42 | PASS |
| `47_grey_body_black_headings` | 41/42 | PASS |
| `61_two_col_abstract_spanning` | 41/42 | PASS |

7 documents measured in Google: **2 refusals closed, 0 new refusals, 0 documents worse.**

## Measured in LibreOffice, whole corpus, on the new engine

`p2w.py --force` over all 244, then compared document by document with the committed
`RANKING.csv`:

    11 documents read worse, 1 better, 231 identical.

**All 11 worse documents are byte-identical to HEAD's output.** The changed set (56) and the worse
set (11) do not intersect: `changed ∩ worse = ∅`. The rise is therefore not this change — it is
the instrument and the pod, and it is large:

| document | RANKING.csv | this run | .docx |
|:--|--:|--:|:--|
| `374_org_chart` | 5.82 | **15.51** | identical to HEAD |
| `76_devanagari_table` | 8.10 | 12.47 | identical to HEAD |
| `script-kannada-05` | 5.23 | 8.47 | identical to HEAD |
| `two-tables-stacked-with-no-gap` | 0.77 | 2.80 | identical to HEAD |
| `326_itr_computation` | 4.03 | 4.61 | identical to HEAD |

`regress.py --check` already prints the cause on its own: `lo-leg : BLIND - no LibreOffice result
carries the engine in the tree (244 rows on other engines; RANKING.csv may describe an engine this
tree does not contain)`. **The committed LibreOffice table cannot answer "did this document get
worse" at the resolution this class needs, and it must be re-stamped on one engine before any
page-count patch can be certified on the LO leg.** That is a pipeline defect, not a property of
this change, and it is the single thing blocking the next run.

## Why it was not landed

`regress.py --check`, on the tree with the change applied:

    ENGINE CHANGED (docx): table measured on 807d2127417fe090, the tree is 2fc773b925a2da1b
    google-leg : BLIND - no Google result is newer than the engine source
    lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
    docx: no document got worse, and no new one joined the debt
    15_stamp_on_scanned_page: w:before-any 4 now, the mark has 3 for this document
    REFUSED

`rank.py --dry-run` refuses the same tree for a second, unrelated reason:

    REFUSED: 8 document(s) carry a score that predates the .docx it describes
             (Account_Opening_Form_Fillable_filled, table-with-rotated-header,
              academic-paper-ieee-2col-abstract, legal-pleading-us-02,
              table-inside-two-column-page, scan-tilted-08,
              041122-Account_Opening_Form, table-of-contents-dot-leaders)

Those eight .docx were re-written with identical bytes by this run's own `corpus-slice.py` passes,
so their `key` still matches their score and `p2w.py` will not re-measure them; `rank.py`'s R3 test
is mtime, so it refuses. Nothing was forged to get past it: the honest fix is a measurement, and
the slot ran out before it.

The `15_stamp_on_scanned_page` line is a construct count in `google_safe.py` that reads one higher
than the mark for that document. It is not attributed to this change in this run, and it is not
explained either — the next run must run `google_safe.py --corpus` with and without the patch and
name which construct moved.

## What the next run should do, in this order

1. Re-measure the LibreOffice leg once on one engine and `--stamp` it, so `lo-leg` stops reading
   BLIND and 11 byte-identical documents stop being reported as regressions. That is the gate's
   own defect and it blocks every page-count patch.
2. Re-measure the 8 documents `rank.py` names (delete nothing: convert them again with a fresh
   mtime, or measure them by hand and write the result), then `rank.py`.
3. Apply the saved patch, convert 244, and collect Google for the **56** changed documents into
   `benchmarks/gverify/` — 7 of 56 are measured, 49 are not.
4. Explain `15_stamp_on_scanned_page` before believing the google-safe mark.


## Correction, same slot: what actually makes `lo-leg` BLIND, and the smallest fix

A second agent read the gate's code in this slot and the cause is narrower than "the table is on
another engine" (`FINDINGS/10DEC-WHY-THE-LO-LEG-CANNOT-CERTIFY-AN-ENGINE-CHANGE-agent.md`):

* `regress.py:787-802` reads the `engine` field of every `benchmarks/gverify-lo/*.json`, and that
  field is written by `verify_google.py:6986` from the tree **at render time**, reached only through
  `gverify.py collect_lo()`. All 244 rows carry `807d2127417fe090`. **The `p2w.py --force` pass in
  this run is a different instrument (share@5 against the source PDF), not the 42-check LO store, so
  it could not clear that flag — the gate was right to stay BLIND and this run's LO number is not a
  substitute for it.**
* The 11-document rise is a key, not renderer variance: every score is against a PDF soffice made,
  and `_soffice_stamp()` is size + integer mtime of `/usr/bin/soffice`, which is a `#!/bin/sh`
  launcher and cannot tell two LibreOffice builds apart. `PRE` and `DIST` are per-pod, so the
  committed table and this run's came from renderers the pipeline cannot prove equal.
* `rank.py`'s R3 fires on its **mtime** fallback (`rank.py:197`), reached only when the record's
  `key.docx` differs from `p2w._docx_key()` — so the eight are one conversion behind, not
  byte-identical-but-stale as this finding first guessed. `corpus-slice.py` rewrites every `.docx`
  after the scoring pass and `p2w.py`'s skip test is the whole `{docx, pdf, instrument}` key.

The order a run must do this in — each step is cheap and each unblocks the next:

    # 1. digest the renderer in p2w.py's _soffice_stamp()  (one code change, one line of intent)
    python3 tools/p2w-bench/score-slice.py                # until DONE
    python3 tools/p2w-bench/gverify.py --lo-stale 244     # the 42-check LO store, not p2w.py
    python3 tools/p2w-bench/rank.py --dry-run             # then rank.py
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

## What is NOT claimed

No document became clean in this run. The Google refusal count did not move: **52 → 52**, because
the change that closes refusals is not committed. The two refusals it closes are closed *on the
patch*, not on the tree. LibreOffice refusals **9 → 9**.
