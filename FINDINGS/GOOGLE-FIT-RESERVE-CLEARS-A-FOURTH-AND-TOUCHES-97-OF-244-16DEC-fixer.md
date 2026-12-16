# THE GOOGLE-FIT RESERVE CLEARS A FOURTH SINGLE-SHEET REFUSAL ON DRIVE, AND CANNOT LAND: IT TOUCHES 97 OF 244

**16 Dec 2026, fixer slot 16:59 → 19:15 IST. Stage A. Google refused 9, LibreOffice refused 0, both
read live off `gverify.py --report` on engine `19282927258e6ed6` with 244 of 244 rows current.**

Every number below was taken this run on this pod. The engine change is reverted; `word/document.xml`
is byte-identical to a clean HEAD build on **244 of 244** (measured, not assumed - see "Reverted").

---

## 0. First: the measurement had to catch up, and it did

The slot opened on a fresh pod. `gverify.py --report` read

    8 verified | 0 pass every check offered | 8 fail at least one | 0 refused (page count)

and `report.py` printed `Documents clean in Google: 0` over a store holding **244** rows, 13 of them
clean. Nothing was wrong with the corpus: `/scratch/work/p2w/out` did not exist, so `_docxml_sha()`
returned None for every record and the 16 Dec currency rule (a verdict is current when the
`word/document.xml` it measured is the one this build emits) could not compare anything.

    bash tools/p2w-bench/corpus-fetch.sh                       # 244 PDFs, 0 missing
    bash tools/p2w-bench/build-engine.sh                        # JDK fetched, engine built, 8 s
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 4     # 244 converted in 1.6 min

    gverify.py --report : 244 verified | 13 pass every check offered | 222 fail | 9 refused
                          current against the engine in the tree: google 244 of 244,
                          libreoffice 244 of 244
    refused, both gates : google 9 of 244, libreoffice 0 of 244

Proof that the 236 older rows really do describe today's bytes, measured rather than argued: their
`docxml` equals the hash of the document this build emits on **236 of 236**, and the eight rows that
carry no `docxml` are the eight stamped with the tree's own engine. That is why the report now reads
244 of 244 and why no re-measure through Drive was needed.

**Landed as a patch, `1ef365ae5`**: both reports now name this state instead of printing a zero.
`gverify.py --report` prints `NOT BUILT HERE: 236 of 244 verdict(s) carry a word/document.xml hash
whose .docx is not on this pod` and the command that settles it; `report.py` adds the row
`Clean, but the .docx is NOT BUILT on this pod | 13 - the comparison could not be made, which is not a
zero`. Both legs measured on the same store by hiding and restoring the build.

---

## 1. The arm: pay a page's Google excess out of its last gap

`DocxWriter.java` already computes `googleExtraTwSeen`, its own charge for what Google lays taller
than the writer charges. It is spent by the REWRITE and by the autoSlack shave, and by nothing else,
so a page whose construct is not the hairline pitch carries the charge and never pays it. Measured
this run with `-Dp2w.debugBudget=1`, one page each:

| document | written | extra | budget | written+extra-budget |
|---|---:|---:|---:|---:|
| `300_prescription_rx` | 16002 | 2751 | 16836 | **+1917** |
| `price-list-right-aligned-amounts` | 16056 | 1077 | 16836 | **+297** |
| `itr-computation-with-slab-table` | 16773 | 866 | 16836 | **+803** |
| `330_cad_drawing_sheet` | 11339 | 766 | 11904 | **+201** |
| `script-devanagari-heavy-08` | 12791 | 2717 | 16836 | -1328 |
| `eq-matrix-05` | 8447 | 4560 | 16836 | -3829 |

None of the six reaches the existing `shaveToFit` block, which is why `-Dp2w.debugFlow=1` prints no
SHAVE line on any of them: the model's own written height is inside the budget.

The arm: `want = written + extra + reserve - budget`, paid by `shaveLastNonZeroGap()` - the same
subject and the same refusal as `shaveLastGap()`, except that it skips a trailing run of
`w:before="0"`, which is what made the first build of this arm a no-op on four of the six
(`300_prescription_rx` carries 56 gaps and its last is 0).

## 2. What it proves, through Drive, with a control on the same route

    control  price-list__control__16dec   the tree build, unmodified      2 pages
    arm      price-list__gfit800__16dec   reserve 800, one integer moved   1 page

Both uploaded from `/scratch/output`, created as `application/vnd.google-apps.document` in the
staging folder, exported to PDF and counted. **`price-list-right-aligned-amounts` is 1 page in Google
for a 1-page source.** The construct is now proven on a fourth document (the 16 Dec relay proved
three: `300_prescription_rx`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`).

## 3. Why it cannot land

| build | documents whose `word/document.xml` changed | of which NOT refused in Google |
|---|---:|---:|
| reserve 800, any page | **97 of 244** | **92** |
| reserve 800, only where `written+extra > budget` | **93 of 244** | 88 |

The reserve is applied against the paper, so it fires on **every page that comes within 800 tw of
it**, and `googleExtraTwSeen` puts most of the corpus over the paper on at least one page: 93
documents carry such a page while only 9 are refused. Each of those 93 loses up to 40 pt of a
positioning gap and moves ink the user can see. That is the family of arms the brief already records
as refuted, and it is exactly what "no document gets worse" exists to stop. Under the rule the arm is
refuted whatever it clears.

**What the next run should build instead**: the payer must be the ONE gap that crosses the sheet
bottom, not the last gap on a page that is merely near it. The signal that separates the 9 from the
93 is not in the writer yet - `googleExtraTwSeen` is a charge, not a verdict - and building it is the
work, not widening the reserve.

---

## Reverted

    git checkout -- app/            # engine and the arm's property removed
    build-engine.sh                 # rebuilt
    corpus-convert.py --force -j 4  # 244 converted in 1.7 min, stamp back on 19282927258e6ed6
    documents differing from the HEAD build's word/document.xml: 0 of 244

Attempt recorded as #13 on `page-count:price-list-right-aligned-amounts`, outcome `reverted`,
moved 0 of 1. No document got worse and no document got better: the tree is where the slot found it.

Drive: the two staging copies are named `price-list__control__16dec` and
`price-list__gfit800__16dec` and are left where they were made - the staging folder
`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`, never the Drive root. They are NOT deleted: OWNERSHIP §5
forbids deleting a Drive file, and this run does not delete what it did not have to. A later run can
re-render either name and get the same two page counts, which is the point of the unique suffix.
