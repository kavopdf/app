# The debt grew by eight AFTER the 19 Dec hard rule, and the ratchet recorded it while no run read it

**Run:** fixer, 20 Dec 2026, slot 21:53 IST. **Stage B** (Google refused 0 of 244, LibreOffice refused
0 of 244, pending 185). Engine in the tree `52aee07e3fb0f26f`, unchanged by this run.

Every number below is read out of `tools/p2w-bench/DEBT-SNAPSHOT.json` at the commits named, with
`git show <c>:tools/p2w-bench/DEBT-SNAPSHOT.json`. Nothing here is estimated.

---

## 1. What the count says

`regress.py --check` prints the freeze on every run: "170 document(s) frozen in
tools/p2w-bench/DEBT-SNAPSHOT.json as worse than the 15 Nov baseline". OWNERSHIP.md 4d, written from
the user's 19 Dec instruction ("future me kisi bhi type ke regression ko support nhi Kiya jaayega yeh
hard rule hoga"), says the same file measured **162** on 19 Dec. It reads **170** now.

| commit | date | count | what it is |
|:--|:--|--:|:--|
| `2f7f5f10d` | 2026-12-17 | **162** | state: freeze the level 330_cad_drawing_sheet measures |
| `f8e22bf28` | 2026-12-19 | **169** | engine: the last-sheet spacer floor - 12 -> 11 Google pages on both Account Opening Forms |
| `50b05f463` | 2026-12-20 | **170** | engine: a cell value that just fits its cell is broken in half by Google - give it two points |

Two engine commits since the rule, and the freeze grew at each of them. `git log
2f7f5f10d..f8e22bf28` over the whole repository contains **one** engine commit - `f8e22bf28` - so the
seven joins and four deepenings below are that commit's, not a mixture.

## 2. The eight, and the five that deepened

17 Dec -> 19 Dec (`f8e22bf28`), share5 as frozen:

| document | share5 |
|:--|--:|
| 322_mutual_fund_factsheet | 7.04 |
| 66_two_col_footnotes_bottom | 78.06 |
| 69_two_col_legal_numbered_clauses | 17.71 |
| gst-invoice-horizontal-rules-only | 46.21 |
| legal-lineno-table-04 | 1.58 |
| magazine-2col-pullquote-spanning | 12.72 |
| policy-2col-spanning-section-heading | 6.38 |

| document | before -> after |
|:--|:--|
| 323_credit_card_statement | 0.09 -> **4.55** |
| eq-inline-01 | 6.16 -> **38.86** |
| script-kannada-05 | 8.47 -> 8.97 |
| script-mixed-indian-07 | 6.39 -> 13.37 |

19 Dec -> 20 Dec (`50b05f463`):

| document | before -> after |
|:--|:--|
| table-across-page-break-repeated-header | joined at **32.4** |
| Account_Opening_Form_Fillable_filled | 98.65 -> 99.02 |

## 3. Why this is a defect and not a note

OWNERSHIP.md 4d, verbatim: *"A change that makes any document worse on any check, on either renderer,
is reverted in the run that made it. It is not frozen, not justified, not paid down later, not carried
as debt... If the debt count is higher after a change than before it, the change regressed something
and comes out."*

Both commits did exactly what the rule names: they made documents worse, the ratchet froze them, and
the change stayed. `f8e22bf28` bought a page count (12 -> 11 Google pages on the two Account Opening
Forms) and paid **7 documents joining the freeze and 4 deepening, one of them 6.16 -> 38.86 - a 6.3x
worsening**. That is the trade 4d forbids in the plainest possible words.

The pipeline has no detector for this. `regress.py --check` passes because a document that joins the
freeze is *supposed* to be absorbed by it - the ratchet's job is to stop the table rising, not to
count its own rows. `report.py` self-check flags a stale gate snapshot (317 h) and never the count
going up. So the one quantity 4d names as the test is printed on every run, as a constant nobody
diffs.

## 4. What this run did and did not do

**Did not revert.** Stated as a decision, with its reason: reverting `f8e22bf28` wholesale returns
both Account Opening Forms to 12 Google pages against an 11-page source, i.e. it re-creates two
page-count **refusals** - and the final order's Stage A makes refusals zero the first and only work.
A blind revert therefore trades a 4d violation for a Stage A violation. The rule set cannot be
satisfied by reverting; it can only be satisfied by a narrow form that keeps the page count AND does
not deepen any row.

**Did record it** so the next run cannot read the freeze as a constant:

* the freeze is **170**, not the 162 OWNERSHIP.md 4d quotes - the number in the rule's own text is
  stale by eight;
* the two commits named above are the only ones that moved it since 17 Dec;
* `eq-inline-01` 6.16 -> 38.86 is the single worst row and the first thing a narrow revert should
  be measured against.

## 5. What would overturn this finding

* A run that shows `DEBT-SNAPSHOT.json` did **not** grow at `f8e22bf28` or `50b05f463` - i.e. that
  the seven joins and five deepenings were instrument drift between two pods, not those builds.
  Testable: rebuild the two commits' engines, convert, score, and compare the same eleven documents.
  The 6.16 -> 38.86 row is the one that decides it; drift measured on this pod this run was
  0.06-0.35 share5 (`scan-form-shadow-06` 0.84 -> 0.90, `hand-note-ruled-01` 13.88 -> 14.23), an
  order of magnitude smaller.
* A narrow form of `f8e22bf28` that keeps 11 pages on both Account Opening Forms and deepens no row.
  That is the arm to build, and it is the one thing that would make the freeze legal again under 4d.

## 6. One more number, found on the way and worth its own line

`table-across-page-break-repeated-header` joined the freeze at 32.4 on 20 Dec. This run's build
scored it **2.01** - a 30-point swing on the same document, and `corpus-changed.py --record` says its
`word/document.xml` changed in this build with **no engine change**. So that row's frozen value is not
a property of the engine; it is a property of one conversion. A debt row whose value moves 32.4 ->
2.01 across two builds of the same code is evidence about the writer's determinism, not about the
document, and it should not be allowed to hold a freeze row.

### 6b. Measured after the finding was first written: the conversion is deterministic NOW, which is worse, not better

`measure1.py table-across-page-break-repeated-header`, three times on the tree engine, same source,
same instrument:

    share5 2.01   share10 0.49   median 1.44   max 12.00   displacement/content-present-partly-displaced
    share5 2.01   share10 0.49   median 1.44   max 12.00   displacement/content-present-partly-displaced
    share5 2.01   share10 0.49   median 1.44   max 12.00   displacement/content-present-partly-displaced

So the writer does not swing on every run - it swung ONCE, between the build that wrote the 20 Dec
freeze row (32.4, which is also the value in `benchmarks/RANKING.csv` at HEAD) and this pod's build of
the same engine fingerprint (`2.01`, whose `word/document.xml` differs). A reproducible defect can be
bisected; a rare one cannot, and this is the rarer and worse kind: **the same code, the same source
and the same instrument produced two documents 30 share5 apart, and the one that got frozen is the
bad one.**

Two consequences worth acting on, both cheap:

1. **The freeze row is false and should be dropped, not paid down.** A row that reads 32.4 when the
   document measures 2.01 cannot hold a freeze. This is the one row in the eight where the evidence
   is already in hand.
2. **`corpus-changed.py --record` IS the nondeterminism detector, and until this run nothing called
   it on a build.** Its "N changed since the last record" on a rebuild at an unchanged engine is
   exactly the set of documents the writer does not reproduce - here 1 of 244. This run made
   `pod-prep.sh` call it after every complete conversion (commit `9e0f94875`), so from now on a build
   that cannot reproduce a document says so at build time instead of turning up as an unexplained
   score swing weeks later.
