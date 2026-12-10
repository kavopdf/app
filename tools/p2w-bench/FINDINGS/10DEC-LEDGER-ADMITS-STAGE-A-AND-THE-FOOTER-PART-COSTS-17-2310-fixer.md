# 10 Dec 2026 (fixer, 21:56-23:10 IST) — the ledger that could not record Stage A, and the footer-part arm measured and refused

**Stage A.** At the claim: `benchmarks/gverify` 52 `page_count_refused`, `benchmarks/gverify-lo`
9. `gverify.py --report` reads 52 refused, 10 clean of 244. Both counts above zero, so the only row
kind taken was `[page-count]`. Nothing else was worked.

## 1. Landed: the ledger admits a page-count row while a refusal stands — `b51e73f61`

`skip.py --attempt page-count:406_passport_mrz_page` answered *"not one of the 59 rows the gate is
waiting on"*. The row is real, it is in `pending.py`, and HARD RULE 0 orders it.

The cause is `snapshot.py`'s frozen watermark: 59 open ids, of which 10 are `page-count`. The other
42 of the 52 refused documents could not have an attempt recorded at all, so the ledger has no
honest history of Stage A work and the 19:52 run had to reach for `--force` to write anything down.

The watermark exists to stop a run working outside the queue, which is right for a row a committed
finding added. A `page-count` row is not that: it is a document whose render drew the wrong number
of pages, and only a measurement removes it. While either refusal count is above zero, a page-count
row is admitted; nothing else is. `count_refusals()` reads both stores directly rather than a
printed count, because the printed count is what drifted before.

Proven in both directions:

    refusals=61  page-count:406_passport_mrz_page  -> admitted, attempt 1/5    (was rc=3)
    refusals=61  regression:legal-indian-court-03  -> refused, rc=3            (unchanged)
    refusals=61  regression:350_question_paper     -> attempt 1/5              (frozen row, unchanged)
    refusals=0   page-count:406_passport_mrz_page  -> refused, rc=3, ledger untouched

No document, score, refusal count or check is touched. `regress.py --check`: PASS, full corpus.

## 2. Measured and refused: the foot band as a real footer part

The last run's `[page-count]` finding named the next arm as "what Google charges for an anchored,
page-relative drawing". **That hypothesis is refuted first**, on `07_stamp_over_table` (18 anchors,
all `relativeFrom="page"`, `behindDoc="1"`, `wrapNone`), one Drive round trip each:

| variant | Google page count |
|:--|:--|
| as built | 2 (source 1) |
| all 18 anchor runs stripped | **2** — the anchors are not the charge |
| the 9 `w:trHeight atLeast=350` rows removed | **2** — the row floor is not the charge |
| the second foot pre-gap zeroed | **2** |
| the two foot lines moved into a real footer part | **2** — but see below |

What page 1 actually holds: the body's own text ends at **569.2 pt of an 842 pt sheet**, and page 2
carries **only** the two foot lines. The foot is two body paragraphs, each carrying its own
`w:before="6078"` (303.9 pt) on a 16838-tw sheet — 36 % of the paper each, and the same value on
both, so each foot line is independently bottom-anchored instead of stacking. 6078 tw below a body
that ends at 569 pt is 873 pt on an 842 pt sheet: the first line is already past the paper.

So the transform was built (`word/footer1.xml` + `footerReference` + `w:footer = pageHeight −
pageInkBottomPt`, band = a pre-gap of at least 20 % of the paper) and measured on the document the
relay proved it on:

   01_stamp_rotated_15deg_upright
     LibreOffice  share5 4.05 -> 4.05, 1 page    (identical)
     Google       refused (2 pages) -> 1 page, 36/42   (leaves the refused class)

That is a real close, and it reproduces the relay's number. **It is not landable.** Built into the
engine and converted over the full corpus, the transform fires on **114 of 244 documents** — far
wider than the 52 refused — because the footer's height is taken out of the text area, and on a
document whose body is already tall that pushes it over:

    benchmarks/gate.py --budget 240  (244 of 243 measured, engine ed3dc2ee24d53e6d)
      REGRESSION: 8 document(s) worse than baseline

    regress.py --check: docx 17 REGRESSION(S)
      63_three_column_brochure            0.00 -> 93.83
      393_spectrum_peak_table             0.01 -> 25.37
      07_stamp_over_table                 2.70 -> 79.16
      361_product_catalogue_grid          0.00 ->  2.85
      371_experience_certificate          0.00 ->  2.65
      302_radiology_report                1.75 ->  7.83
      374_org_chart                       5.82 -> 13.63
      annual-review-2col-uneven-columns  38.98 -> 48.21
      (and 9 more)

Reverted: engine restored to `807d2127417fe090`, 244 reconverted, `regress.py --check` PASS, and 0
docx carry a footer part. The change is saved as
`PATCHES/10DEC-FOOTER-PART-REGRESSES-17-DOCUMENTS.patch` with the numbers above.

**Why it helps one document and wrecks others.** Moving the foot out of the body removes its
pre-gap from the flow, which is what closes `01_stamp_rotated_15deg_upright`. But the section's
footer band is then subtracted from the text area, and the engine writes `w:pgMar` with **zero**
margins, so the footer band is taken out of a text area that was already the whole page. The next
attempt must set the section's bottom margin to at least the footer's own height when it takes the
foot out, or scope the transform to the documents where the body plus the band still fits — and
measure that guard on the full corpus, not on the one document it was proved on.

## 3. What remains, unchanged

Google 52 refused, LibreOffice 9. 47 of the 52 are Google-only: LibreOffice renders them as one
page. On `07_stamp_over_table` the footer-part arm does not close the refusal even in principle —
page 2 is empty except the repeated foot — so the residual charge there is the **cell line drift**
the relay quantified (`w:before + natural line` laid by Google inside a cell, the hairline charged
by the model), which no footer construct addresses.

## 4. Attempt 5 — the guard that would have scoped it. REFUTED.

The obvious scope is "only where the page has no room left for the foot", so the 62 documents the
transform was not needed for are left alone:

```java
Foot foot = ctx.flowTw >= ctx.budgetTw ? footPart(...) : null;
```

Built, 244 converted, and **0 of 244 documents carry a footer part**. The guard never fires: the
writer shaves the flow with `shaveToFit` before `write()` is called, so `flowTw` has already been
brought to the budget on every page and the test is true of nothing.

So the model cannot tell you which pages overflow in Google, because the model is what says they
fit. That is the same fact from the other side: `spacingTw` excludes cell lines, so the writer's
sum is short of the paper's real content and the page it calls full is the page Google turns. Any
guard for this class has to be a source measurement (`pageInkBottomPt` against the foot band), not
the writer's own total - and it has to be measured on the full corpus before it is trusted.

Reverted. Engine `807d2127417fe090`, 244 reconverted, `regress.py --check` PASS, 0 docx carry a
footer part.

## 5. Attempt 6 — the cell-gap fold. Costs LibreOffice fidelity, and its Google number could not be taken.

The relay's second lever, quantified on `07_stamp_over_table`: **64 cell paragraphs carry
`w:before="278" w:line="12" w:lineRule="exact"`**. Google lays `before + natural line` inside a cell
and ignores `lineRule="exact"` there (278 tw = 13.9 pt, plus ~9.7 pt natural = 23.6 pt a paragraph);
LibreOffice lays `before + 12 tw` (14.5 pt). 64 paragraphs × ~9 pt is ~576 pt of height Google
charges that the model does not - which is the overrun.

The construct tried: fold the gap into the exact line, `w:before="0" w:line="290"
w:lineRule="exact"`, which is arithmetically identical for a renderer that honours `exact`
(278 + 12 = 290) and removes the `before` Google double-charges.

Measured in LibreOffice, full page, against the source:

    original    share5 4.05   share10 2.33   1 page
    cell-fold   share5 6.21   share10 2.65   1 page

**Not identical.** 4.05 -> 6.21 is a real loss of fidelity, so the fold is not a free change and
cannot be the answer on its own. The Google number could not be taken at all: `probe-docx.sh` fails
at its publish step (`gh api contents PUT` -> "unexpected end of JSON input") on both the existing
`probe-docx` branch and a freshly created one, while `gh api` itself is healthy (4320 of 5000 calls
left). That is a blocked measurement path, not a result - recorded as such, and the next run should
re-test the publish before reading anything into it.

What this leaves: the cell drift is real and is the residual charge, the fold is not free, and no
construct for it has yet been measured that keeps LibreOffice where it is.

## 6. The measurement path was closed, and it is now open

`probe-docx.sh` publishes the .docx on a public branch and has Drive fetch it by raw URL. The publish
step used `gh api --method PUT repos/.../contents/...`, and that call is broken here:

    gh api --method PUT .../contents/probe-docx/test2.txt --input <small json>   -> unexpected end of JSON input
    gh api --method PUT .../contents/probe-docx/test3.txt -f message -f content  -> unexpected end of JSON input

a 40-byte file and a 7 KB one alike, through `--input` and through `-f`, on three branches including
two created seconds earlier — while the same token POSTs a ref successfully and `gh api rate_limit`
reads 4320 of 5000 left. An empty response body is what gh cannot parse, so this is the route, not
the token.

Every Google measurement in the slot was closed by it. Fixed by publishing with `git push` instead:
a throwaway worktree on the probe branch, the file committed there, the raw URL pinned to the commit
sha exactly as before, the worktree removed. Nothing deleted, nothing force-pushed, main untouched.

Measured working on the next run of the same probe:

    commit 13c5d349...  url https://raw.githubusercontent.com/kavopdf/app/13c5d349.../probe-docx/...docx
    fetch  HEAD 7534 bytes, public
    GOOGLE 31/42 FAIL   01_page_count source=1 render=2

That also settles attempt 6: **the cell-gap fold does not close the refusal either.** Google still
renders 2 pages of 1, and LibreOffice reads 4.05 -> 6.21. Refuted on both renderers.
