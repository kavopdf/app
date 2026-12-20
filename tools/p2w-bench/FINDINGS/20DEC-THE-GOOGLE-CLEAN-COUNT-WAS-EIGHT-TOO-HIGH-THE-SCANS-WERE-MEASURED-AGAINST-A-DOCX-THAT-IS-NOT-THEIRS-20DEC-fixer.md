# THE GOOGLE CLEAN COUNT WAS EIGHT TOO HIGH. EIGHT SCAN DOCUMENTS WERE SCORED AGAINST A `word/document.xml` THAT NO BUILD EMITS - SEVEN OF THEM THE SAME ONE.

**20 Dec 2026, fixer (`:50` slot).** Engine in the tree `a252139c6eb989ca`. No engine code was
changed by this run. Every number below is copied from the tool that owns it.

## What `gverify.py --report` said before this run

    226 verified | 13 pass every check offered | 213 fail at least one | 0 refused (page count)
    current against the engine in the tree (a252139c6eb989ca): google 226 of 226, libreoffice 244 of 244

and `--matrix` in the same state:

    LibreOffice : 70 of 244 pass every check offered
    Google Docs : 21 of 244 pass every check offered
    Google on the tree engine : 226 of 244 pairs

Two numbers, both printed, disagreeing by eight: **21 of 244** clean from `--matrix` and **13 of 226
verified** clean from `--report`. `--report` was right and `--matrix` was summing a population that
included rows whose bytes this tree does not emit. The gap was not a rounding artefact - it was the
eight documents below, recorded CLEAN on a `docxml` that `a252139c6eb989ca` never produces.

## The 18 rows, and what `_record_current` was refusing

`_record_current` requires the record's `docxml` to equal the `word/document.xml` sha this build
emits. Eighteen rows failed that test. Their engine stamp was the tree's, so the engine rule alone
would have called them current; only the docxml rule caught them.

Seven of the eighteen carried **the identical hash** `2578c1fe0dd6c0c713d928e7e5e4b3ba5856cadff993f41f640f7c9896c81e45`:

    hand-note-mixed-03, hand-note-plain-02, hand-note-ruled-01, hand-note-stamp-04,
    scan-form-clean-05, scan-receipt-07, scan-tilted-08

Seven different scanned pages, one `word/document.xml`. That is not a document, that is a skeleton -
and every one of the seven was recorded **41 of 41, clean, in Google**. `scan-form-shadow-06` carried
a different stale hash and was also 41/41.

## Measured, on the bytes this tree builds

`gcheck.py --tag fixer-20dec-stale18 --suffix fixer20dec --stems-from` the eighteen stems, four Drive
calls a document, the release asset's `word/document.xml` checked against the local build
(`_foreign_asset`, 0 refused), `--jobs 4`:

    measured 18 of 18 (0 not measured, 0 refused-or-failed)

| document | Google before | Google now | LO before | LO now |
|---|---|---|---|---|
| hand-note-mixed-03 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| hand-note-plain-02 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| hand-note-ruled-01 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| hand-note-stamp-04 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| scan-form-clean-05 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| scan-form-shadow-06 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| scan-receipt-07 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| scan-tilted-08 | 41/41 CLEAN | **38/41** | 41/41 CLEAN | **38/41** |
| 303_discharge_summary | 46/47 | 46/47 | 47/47 | 47/47 |
| 311_fir_police_form | 42/47 | 42/47 | 47/47 | 47/47 |
| 323_credit_card_statement | 36/47 | 36/47 | 45/47 | 43/47 |
| 331_pid_diagram | 33/42 | 33/42 | 42/42 | 42/42 |
| delivery-challan | 44/47 | 44/47 | 46/47 | 46/47 |
| one-page-rotated-180-degrees | 42/47 | 42/47 | 40/47 | 41/47 |
| property-tax-receipt | 44/47 | 44/47 | 46/47 | 46/47 |
| script-gujarati-04 | 38/47 | 37/47 | 45/47 | 45/47 |
| table-across-page-break-repeated-header | 44/47 | **45/47** | 45/47 | 45/47 |
| very-long-single-column-table | 45/47 | 45/47 | 45/47 | 45/47 |

**The eight scans fail the same three checks in both renderers**: `05_chars_extra`,
`13_text_colours`, `28_clipped_at_edge`.

## The honest count, and why it is not a regression

    python3 tools/p2w-bench/gverify.py --report
      244 verified | 13 pass every check offered | 231 fail at least one | 0 refused (page count)
      current against the engine in the tree (a252139c6eb989ca): google 244 of 244, libreoffice 244 of 244

    python3 tools/p2w-bench/gverify.py --matrix
      LibreOffice : 62 of 244 pass every check offered
      Google Docs : 13 of 244 pass every check offered
      measured on : the bytes this tree builds - both halves, 244 of 244 pairs

Google 21 -> **13 of 244**. LibreOffice 70 -> **62 of 244**. `regress.py --check`:

    docx: NO BASELINE hand-note-ruled-01  HEAD verdict is on engine a252139c6eb989ca /
          document.xml 2578c1fe, which this build does not emit - the new number is the first
          true one, not a regression
    docx: no document got worse, and no new one joined the debt
    google-leg : all 244 results carry the engine in the tree
    PASS - nothing got worse in both formats, and the table matches this engine.

Nothing got worse. Eight documents were never as clean as the table said. The engine did not move:
this run wrote no engine change. What moved is the *measurement*, and it moved onto the bytes the
tree actually emits.

## Why the rows went stale, and the one thing that would have prevented it

The rows carried the tree's engine stamp **and** a `docxml` from older bytes. That combination is
what `grestamp.py` exists to refuse - it carries a verdict onto the new engine only on a byte proof,
and refuses any document whose bytes moved. Run in this order at the start of this run:

    python3 tools/p2w-bench/corpus-changed.py --record   -> 57 changed since the last record
    python3 tools/p2w-bench/grestamp.py --stamp          -> would stamp 0, already there 244, refused 0

`grestamp.py` reported "already there: 244" because every row's *engine* stamp was already the tree's,
so it had nothing to stamp - and it does not inspect rows whose engine already matches for a
`docxml` that does not. That is the hole: a row that was engine-stamped by something other than a
byte proof is invisible to both the stamp rule and the engine rule, and only `_record_current`'s
docxml leg sees it. `gverify.py --report` already counts those rows correctly, which is why its 226
and `--matrix`'s 244 disagreed; the report was telling the truth and the matrix was not.

**What would overturn this finding:** a `docxml` of `2578c1fe...` being emitted by any engine this
repo has ever built. Nothing in `benchmarks/DOCX-HASHES.json` produces it for these seven stems, and
`_foreign_asset` on the release asset matched the local build for all eighteen.

## What this leaves as the work

Refusals are zero on both renderers (0 of 244 Google, 0 of 244 LibreOffice), so **STAGE B**: the
`pending.py` list is the work. It now prints **193** rows, up from 185 - the eight scans entered it
honestly for the first time, each with three named failing checks. `table-across-page-break-repeated-header`
(row 1 of that list) measured **45/47**, one better than the stale record it was quoting, failing
`18_displacement` and `44_header_footer` in both renderers.
