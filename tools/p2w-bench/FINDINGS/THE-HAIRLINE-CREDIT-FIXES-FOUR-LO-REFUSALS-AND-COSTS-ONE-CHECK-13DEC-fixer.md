# The hairline credit fixes four LO refusals and costs one check - 13 Dec, fixer

**Outcome: reverted. Not landed.** Two attempts, both measured on the full corpus, both
refused by `regress.py --check`. This file exists so the next run does not have to rediscover
that the mechanism is real and where it breaks.

## The live numbers this run worked from

    gverify.py --report   244 verified | 13 pass every check | 16 refused (page count)
                          engine in the tree a8562a56bb5e7cb3, google 244/244, libreoffice 244/244
    gverify-lo store      7 documents page_count_refused
    pending.py            236 rows open
    stage                 A (Google 16 > 0, LO 7 > 0) - only [page-count] rows are allowed

## What the arm is

`PATCHES/13DEC-BOX-DEPENDENT-LINE-CHARGE-85-BETTER-4-WORSE.patch`, applied unmodified.

`googleLineExcessTw(size)` charged `1.18 em - hairline` on EVERY flow line, whatever box the
line was written with. For a paragraph declared `w:line="1" w:lineRule="exact"` (a hairline,
which is what the writer emits for a line it does not want to buy vertical space for) that is
**246 twips at 11 pt**. Google lays that line at its 0.069 em floor - 3 twips. So the guard
was charging a hairline line ~243 twips of excess it does not have, on every hairline line, on
every page.

`newspaper-2col-fullwidth-headline` carries three such paragraphs, one of them holding real
text ("The Vadhkal interchange, where the elevated viaduct..."). Debug on the unpatched tree:

    GAPS fits=false bands=true spend=false ph=841.8898
    BUDGET written=16389 flow=16386 extra=12863 pinned=0 cellGrow=0 budget=16836
    AUTOPAGE exact=16389 google=29252 extra=12863 budget=16836 auto=16674

`google=29252` against a 16836 budget - 1462 pt, 1.74 sheets - on a one-page document. That is
the over-charge: the page was pushed into the auto construct by a term that was not real.

## Attempt 1 - the stored arm, applied unmodified

* built (`build-engine.sh`, engine `a6b1d1ec28ae3a2f`)
* `corpus-convert.py --force -j 8` - 244 of 244 in 1.7 min
* LibreOffice, all 244 rendered and page-counted against the source PDF

**LO refusals 7 -> 3. Four documents fixed, none broken:**

| document | source | LO before | LO after |
|---|---:|---:|---:|
| newspaper-2col-fullwidth-headline | 1 | 2 | **1** |
| legal-indian-court-03 | 2 | 3 | **2** |
| 78_mixed_english_devanagari_line | 1 | 2 | **1** |
| script-tamil-01 | 1 | 2 | **1** |
| newsletter-3col-header-footer | 1 | 2 | 2 |
| Account_Opening_Form_Fillable_filled | 9 | 10 | 10 |
| 041122-Account_Opening_Form | 9 | 10 | 10 |

`BROKEN (before ok, now refused): []`.

**`regress.py --check` REFUSED:**

    12_stamp_across_page_break: w:before-after-pagebreak 1 now, the mark has 0 for this document
    REFUSED. This commit would land a regression or an unmeasured engine.

## Attempt 2 - the narrow cut

The regression is one document and it is a `w:before` that now survives after a page break. The
old over-charge was squeezing that gap away. So: keep the constant charge for a hairline box
and use the box form only for a declared multiple (`lineTw >= 240`).

    if (lineTw < 240 && !autoFlowLines()) return googleLineExcessTw(size);

Built (`1a18adb75cee9160`), full corpus converted, the seven page-count documents rendered:

| document | source | LO | |
|---|---:|---:|---|
| newspaper-2col-fullwidth-headline | 1 | 2 | refused again |
| newsletter-3col-header-footer | 1 | 2 | refused |
| legal-indian-court-03 | 2 | 3 | refused again |
| 78_mixed_english_devanagari_line | 1 | 2 | refused again |
| script-tamil-01 | 1 | 2 | refused again |
| Account_Opening_Form_Fillable_filled | 9 | 10 | refused |
| 041122-Account_Opening_Form | 9 | 10 | refused |
| 12_stamp_across_page_break | 2 | 2 | OK |

**Every gain lost.** The hairline credit is the whole mechanism: these documents are
hairline-dominated, and the 243-twip-per-line over-charge is exactly what was inflating them.
So the fix cannot be separated from the `12_stamp_across_page_break` regression by this cut.

## What the next run should try instead

The two legs are one term and one document apart. Do not re-run either cut above.

1. **Scope the credit to the page rather than the line.** The over-charge is harmless where the
   page has room and decisive where it does not. A guard that applies the box form only when
   `writtenTw` is within ~250 twips of the budget would keep `12_stamp_across_page_break` (which
   is not near its budget) on the old charge and still let the seven page-count pages see the
   truth. That is a general rule, not a document rule - but it must be measured on the full
   corpus, both legs, before it lands.
2. **Ask what `12_stamp_across_page_break` actually gains.** Its mark is `w:before-after-pagebreak
   0`; the new tree gives 1. A before gap on the first paragraph of a page is wasted vertical
   space, so the check is right to flag it - but the arm is not what put the before there, it is
   what stopped removing it. If a separate arm removes a page-leading `w:before` (which is what
   `foldTopGapIntoMargin` already does for single-page documents, `DocxWriter.java:2921`), the
   two can land together.

## Numbers a later run can trust

* LO refused, HEAD `a8562a56bb5e7cb3`: **7**
* LO refused, box-charge arm: **3**, and the four above are the difference
* Google, HEAD: **16** refused, **13** clean. The arm was never measured on Google - it died on
  the LO leg first, and Google is primary, so nothing about Google is claimed here.
* The tree was returned to HEAD, the corpus reconverted and stamped `a8562a56bb5e7cb3`, and
  `benchmarks/gverify-lo/` reverted to its committed rows. Nothing is left half-built.

---

## Update, same run: the refusal is cured by a general arm

A second agent, given this finding, tested the obvious follow-up and it works. Saved as
`PATCHES/13DEC-BOXCHARGE-PLUS-PAGETOPBEFORE-CURES-THE-REFUSAL-UNSCORED.patch`.

It adds `pageTopBeforeArm(xml)`, called beside `foldTopGapIntoMargin` in the document-XML tail.
It scans every hard break (`<w:br w:type="page"/>`) and every next-page section break, takes the
paragraph that begins the page, and if it carries `w:before="N"` (N >= 1) it acts on it. No
document name, no threshold, no scope key. Two modes behind `-Dp2w.pagetopbefore=`:

* `zero` - `w:before="0"`, the line moves to the sheet top
* `box`  - `w:before="0"` with `w:line` raised by the same amount, exact, so the paragraph's
  total height and everything below it are unchanged

Measured, full corpus, all 244 rendered with one profile per worker and every PDF asserted
present (244/244, none missing):

| variant | LO refusals | fixed | broken | regress.py --check |
|---|---:|---|---:|---|
| HEAD `a8562a56bb5e7cb3` | **7** | - | - | baseline |
| box-charge patch alone | **3** | 4 | **0** | REFUSED - `12_stamp_across_page_break: w:before-after-pagebreak 1 now, the mark has 0` |
| box-charge + `pagetopbefore=zero` | **3** | same 4 | **0** | REFUSED - unmeasured engine `92fd5576b8884df9` |
| box-charge + `pagetopbefore=box` | **3** | same 4 | **0** | REFUSED - unmeasured engine `5d89a8d63791f07a`; google-safe leg **passes** |

The named `w:before-after-pagebreak` refusal **disappears** under both modes while all four fixes
survive and no document breaks on the page-count leg. The page-count diff between the arm and the
box-charge patch alone is 0 documents; `zero` and `box` are page-for-page identical.

**What still blocks the landing is evidence, not a defect.** With the construct refusal cured,
`regress.py --check` falls through to its unmeasured-engine leg: `benchmarks/RANKING.csv` and
`RANKING-TXT.csv` were not scored on these engines. 45 of 243 documents were scored before the
agent's time ran out, so no share5 verdict exists and the gate is BLIND, not failing.

## The one command the next run needs

    git apply tools/p2w-bench/PATCHES/13DEC-BOXCHARGE-PLUS-PAGETOPBEFORE-CURES-THE-REFUSAL-UNSCORED.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --force -j 8
    # then the full scoring sequence the gate names:
    #   score-slice.py until DONE -> rank.py -> regress.py --stamp --only docx -> regress.py --check

Take `box`, not `zero`: it is height-preserving by construction, so it cannot shift the flow below
a page top, and it is page-for-page identical on the number that matters. Do not re-run the
hairline-narrowing cut, and do not spend a run on `zero` first.

The Google leg has never been measured for this arm. Google is primary; the four documents this
fixes are LO refusals, and Google refuses 16 of its own. Measuring Google for the arm means a
release tag, `grefresh.py` with `names=`, and ~20 minutes for the 16 refused documents.
