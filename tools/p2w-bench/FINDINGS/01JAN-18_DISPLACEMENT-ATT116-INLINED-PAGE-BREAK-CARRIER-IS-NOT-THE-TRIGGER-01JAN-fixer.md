# 18_displacement, attempt 116 — the inlined page-break carrier is NOT the trigger of the page-start `w:before` loss

1 Jan 2027 · fixer run (slot 14:54 IST) · Stage C (Google refused 0, LO refused 0, snapshot CLEAR)
· engine unchanged `84eaae32edcc7944`, post-pass change measured and **reverted**

## 1. The lead, and the post-pass attempt 115 left unidentified

Attempt 115 refuted the heading-style hypothesis and left one discriminator open: *"the corpus build
inlines the break carrier into the last text paragraph of the page… the post-pass that does it was
not identified in this run (not `_merge_carriers`, not `page-fit.py`)."*

**The post-pass is `_merge_baselines` → `merge-baseline-paragraphs.py::merge_docx()`.** It folds
consecutive collapsed-line paragraphs into the first of the group, moving every run of the 2nd..Nth
into the head and deleting the emptied paragraphs. The engine's deliberate page-break carrier
(`DocxWriter.breakPage`, `<w:p>…w:line="1" exact…<w:r><w:br w:type="page"/></w:r></w:p>`, `sz=2`)
passes every same-baseline gate:

* `_collapsed_line`: `line=1 < 0.5 × natural` (natural = `(2/2)*20*1.2 = 24` tw) → **True**
* `_continues`: `before + line = 1 < 0.75 × 24 = 18` → **True**

So the carrier was folded into the previous text paragraph and the break became a run *inside* it.

Measured (raw `ConvertAll` output vs the corpus build, 417):

| | break structure |
|---|---|
| raw engine (`/scratch/work/out417`, `ConvertAll`) | **separate** `<w:p>…<w:r><w:br w:type="page"/></w:r></w:p>` carrier |
| corpus build (`/scratch/work/p2w/out`) | `<w:r><w:br w:type="page"/></w:r>` **inline** in the last text paragraph |

`HEAD`'s `merge_docx` on the raw 417 docx returns **1 merge** (inlines the break); the patched one
returns **0** (keeps the carrier).

The 7 documents whose corpus `.docx` carries an inline page break:
`041122-Account_Opening_Form`, `412_page_labels_roman`, `416_many_tiny_pages`,
`417_rotate180_and_mirrored`, `602_bookmarked_annual_report`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`.

## 2. The change

`tools/p2w-bench/merge-baseline-paragraphs.py`:

* new `_has_page_break(p)` — true when the paragraph contains `<w:br w:type="page"/>`
* `merge_docx()` treats a page-break paragraph as a barrier, exactly like `_has_anchor`:
  it is never a head and nothing is merged into it.

## 3. What was built and measured

`244/244` reconverted on engine `84eaae32edcc7944` (3.6 min, 4 workers). **7 of 244
`word/document.xml` moved** — the 7 documents above, and no others.

All 7 measured in **Google** (release `p2w-att116-breakcarrier-01jan`, suffix `att116`, 7/7 scored;
the store record's `docxml` is the new hash) and in **LibreOffice** (`gverify.py --lo`, 7/7):

| document | Google before → after | LO before → after |
|---|---|---|
| `417_rotate180_and_mirrored` | 41/42 → **41/42** (same: fails 18_displacement) | 42/42 → 42/42 |
| `412_page_labels_roman` | 39/42 → **39/42** | 42/42 → 42/42 |
| `416_many_tiny_pages` | 39/42 → **39/42** | 42/42 → 42/42 |
| `602_bookmarked_annual_report` | 39/42 → **39/42** | 41/42 → 41/42 |
| `041122-Account_Opening_Form` | 26/47 → **26/47** | 29/47 → 29/47 |
| `Account_Opening_Form_Fillable_filled` | 24/47 → **24/47** | 28/47 → 28/47 |
| `Prakashan_Print_Fidelity_Handbook` | 30/47 → **30/47** | 31/47 → 31/47 |

**Google clean 47 → 47. LO clean 81 → 81. 0 documents gained a check, 0 lost, 0 refused.**
The failed-check lists are identical document by document, before and after.

`regress.py --check` PASS on the measured change.

## 4. What it proves

**The inlined page-break carrier is not why the paragraph after a break loses its `w:before` in
Google.** Separating the carrier changed Google's render of `417` by nothing at all: it still fails
`18_displacement` alone at 41/42, with the same page-2 title sitting 61.35 pt (1227 tw) above
page-1's. And `legal-pleading-us-01` — the clean control — has a separate carrier and keeps its
`w:before`, so the carrier alone is not the discriminator either.

## 5. What is left

* `417`'s two pages differ in `w:ind` (1120 vs 7597) and in what precedes them (page 1 is the
  document's first paragraph; page 2 follows the break). With the carrier now ruled out, the
  remaining candidate is `w:ind` / the paragraph's position in the body, not the break form.
* `57_centred_title_page_left_body_pages` and `balance-sheet-and-profit-loss` fail on other
  clauses (`57`'s `ABSTRACT` is −58.4 and it also fails `44_header_footer`).

## 6. State after the revert

`merge-baseline-paragraphs.py` restored from git; corpus restored to HEAD bytes (the 7 documents
carry the inline break again); both stores (`benchmarks/gverify`, `benchmarks/gverify-lo`) restored
from git; `regress.py --check` PASS. Attempt recorded in `ATTEMPTS.json` under `18_displacement`
as `reverted` (attempt 114 of the tally, limit 10).

## 7. Sub-agents (2 this run)

**Agent A — what discriminates the page-start w:before loss from the clean control.**
The only clean separator: in every failing document the paragraph after the break is a **direct child
of `w:body`**; in the clean control `legal-pleading-us-01` the page starts with a **`<w:tbl>`** and the
`w:before` (1296) is on a paragraph inside a table cell. Failing page-start paragraphs:
417 `w:before=1227` `w:ind left=7597`; 412 `1227` `left=1120`; 416 `1790` `left=1120`; 602 `1390`
`left=960`; 57 `1127` `left=1120`; balance-sheet `777` `left=4249`. Everything else is identical
across the seven files (`w:right=0 w:firstLine=0`, no pageBreakBefore/keepNext/outlineLvl, identical
sectPr with zero margins and docGrid, identical styles.xml). `w:ind`, the line rule and the magnitude
of `w:before` do **not** separate. Caveat: the control is degenerate (its page 2 starts with a
table), so it cannot separate "Google drops w:before on a body-level page start" from "Google always
honours w:before inside a table cell". Suggested workaround: carry the top-of-page offset in a
zero-text spacer paragraph (`w:line = before`, exact) and set the page-start paragraph's `w:before`
to 0, or wrap the page content in a borderless 1-cell table.

**Agent B — the same discriminator across all 244 documents** (`/scratch/work/corpus-pagestart-features.csv`).
20 documents have a body-level page-start paragraph with `w:before > 0`; **all 20 fail
`18_displacement` in Google** (precision 100%, no counterexample). **7 of the 20 pass it in
LibreOffice** (`324`, `412`, `416`, `417`, `57`, `58`, `602`) — the same file, a different renderer —
which corroborates that this is a Google-only drop of a body-level page-start `w:before`.
It is NOT the whole class: 168 of the other 224 documents fail `18_displacement` with no such
paragraph (167 have no page break at all). **2 of the 20 fail ONLY `18_displacement` in Google**
(`417_rotate180_and_mirrored`, `balance-sheet-and-profit-loss`) — those two would become clean if
this sub-class were fixed; the other 18 carry 1–22 other failing checks.
