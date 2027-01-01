# 18_displacement, attempt 115 — the page-start `w:before` loss is NOT the heading style

1 Jan 2027 · fixer run (slot 13:52 IST) · Stage C (Google refused 0, LO refused 0, snapshot CLEAR)
· engine `fcb675ddbcd045a5` built and measured, **reverted**

## 1. The lead

`417_rotate180_and_mirrored` fails `18_displacement` and nothing else (41/42). Its two pages carry
byte-identical spacing in `word/document.xml` — `w:before` 1227 / 787 / 347 / 347, `w:line` 13
`exact` — and differ only in `w:ind` (1120 on page 1, 7597 on page 2). Yet the page-2 title sits
**exactly 61.35 pt (1227 tw = its whole `w:before`) above the page-1 title**:

| page | dy, lines 1..4 (pt) |
|---|---|
| 1 | +14.42, +27.48, +39.48, +51.47 |
| 2 | -46.93, -33.87, -21.87, -9.88 |

Page 2 = page 1 − 61.35 exactly, for all four lines. The same shape appears on `412_page_labels_roman`
(4 page-starts at dy −48.81), `416_many_tiny_pages` (299), `602_bookmarked_annual_report` (2),
`57_centred_title_page_left_body_pages` (1, −58.4).

The control is `legal-pleading-us-01` — clean at 42/42, `med_dy` −1.2 — whose page-2 first paragraph
is a **plain** paragraph with `w:before` 1296. And every one of the losers' page-start paragraphs is
a `w:pStyle HeadingN` paragraph (412 Heading3, 416 Heading1, 417 Heading2, 602/57 heading). So the
hypothesis was: **Google drops `w:before` on a heading-styled paragraph that starts a page.**

## 2. What was built and measured

One change in `DocxWriter.flowFromBox`: `ctx.newPage` is read before it is cleared, and a paragraph
that is a page start (`pageStart && ctx.pageNo > 1`) with `p.heading > 0` is written **without**
`w:pStyle` — `<w:outlineLvl w:val="N-1"/>` instead, so the outline level is kept and the runs already
carry `w:b` and `w:sz` the style gave them. Every other paragraph is byte-identical to HEAD.

Engine `fcb675ddbcd045a5`, 244/244 converted, **11 of 244 `word/document.xml` moved**, all 11
measured in Google (release `p2w-att115-headingpage-01jan`, suffix `att115`, 11 of 11 scored):

| document | before | after |
|---|---|---|
| `417_rotate180_and_mirrored` | 41/42, worst 51.5, n_out 8 | **41/42, worst 51.5, n_out 8 — identical** |
| `412_page_labels_roman` | 39/42, worst 48.8, n_out 15 | 39/42, identical |
| `416_many_tiny_pages` | 39/42, worst 75.0 | 39/42, identical |
| `602_bookmarked_annual_report` | 39/42, worst 57.8 | 39/42, identical |
| `57_centred_title_page_left_body_pages` | 40/42, worst 58.4 | 40/42, worst 58.9 |
| `59_landscape_mixed_portrait` | 40/42, n_out 38, med 6.1 | 40/42, n_out 32, med 4.9 (still fails 18+59) |
| `324_loan_amortisation_schedule` | 45/47, n_out 1427 | 45/47, n_out 1386 |
| `balance-sheet-and-profit-loss` | 46/47, med −11.9, worst 40.0 | 46/47, med **−17.4**, worst **45.6** |
| `legal-indian-court-03` | 40/42, med −53.1 | 40/42, med −55.3 |
| `12_stamp_across_page_break`, `323_credit_card_statement` | — | unchanged in the failed list |

**Google clean 47 → 47. 0 documents gained a check, 0 became clean.** Two got slightly worse.

## 3. What it proves

**The heading style is not the trigger.** Removing `w:pStyle` from the page-start paragraph changed
the Google render of `417` by nothing at all (worst 51.5, n_out 8, med 2.3 — the same three numbers
to the decimal). So the dropped `w:before` on those five documents has another cause.

## 4. What is left, measured

* The two pages of `417` differ in `w:ind` (1120 vs 7597) **and** in what precedes them: page 1 is the
  document's first paragraph, page 2 follows a page break.
* **The corpus build inlines the break carrier into the last text paragraph of the page**:
  `ConvertOne` emits a separate one-twip carrier paragraph
  (`<w:p>…w:line="1" exact…<w:r><w:br w:type="page"/></w:r></w:p>`), the corpus build emits the same
  `<w:br w:type="page"/>` as a run **inside the last text paragraph**. The post-pass that does it was
  not identified in this run (not `_merge_carriers`, which only folds drawing-only carriers; not
  `page-fit.py`).
* `legal-pleading-us-01` — the only clean two-page document — keeps a **separate carrier paragraph**
  and keeps its `w:before` (1296). `57_centred_title_page_left_body_pages` and
  `balance-sheet-and-profit-loss` use a separate carrier and still fail `18_displacement`, but on
  other clauses (`57`'s `ABSTRACT` is −58.4 and it also fails `44_header_footer`).

**The next attempt should find the post-pass that inlines the break carrier and stop it, then measure
`417`/`412`/`416`/`602` in Google.** That is the one discriminator this run's refutation leaves.

## 5. State after the revert

`DocxWriter.java` restored from git, engine `84eaae32edcc7944` rebuilt, 244/244 reconverted (1.8 min),
both stores restored from git, `regress.py --check` PASS. Attempt recorded in `ATTEMPTS.json` under
`18_displacement` as `reverted`.
