# The table spacer's `w:line` charge in Google is ~2.4x LibreOffice's, not 21.6% of it — and the hairline ceiling still leaves +4.08 pt

**Run:** fixer, 21 Dec 2026, slot 03:53 IST. **Stage B** — Google refused **0** of 243, LibreOffice
refused **0** of 244, pending **178**. Engine in the tree `bd92cc904b0c3beb`, **unchanged by this
run**. This is a controlled three-arm measurement through Drive plus a corpus census, recorded as an
attempt that did not close its row.

## 0. Why this row and not row 1

`pending.py` row 1 (`regression:041122-Account_Opening_Form`) sits at **4 of 5** attempts. Taking it
spends the last attempt on a document failing **21** checks. The census below says where the only
single-check work in the corpus is, and it is `18_displacement`.

Measured over the **243 byte-current** records in `benchmarks/gverify/` (current = the record's
`docxml` equals the sha256 of `word/document.xml` in the .docx this build emits, `gverify.py:291`
`_record_current`):

| failing checks | documents |
|---:|---:|
| 0 (clean) | **21** |
| 1 | **47** |
| 2 | 49 |
| 3 | 44 |
| 4+ | 82 |

**All 47 of the one-check documents fail `18_displacement` and nothing else.** No other check has a
single solo document. So `18_displacement` is the only check in this corpus that can flip a document
to clean on its own, and it is `PARKED` in `ATTEMPTS.json` after **38** attempts. The 47 rows are in
the pending list only as `blocked_by_skip` (`pending.py:263`).

That is the shape of the job: Google clean 21 of 243, and the gap from 21 to 68 is one class.

## 1. The 47, split by shape (recomputed, not quoted)

From each record's `displacement.out_runs` (capped at 40 by `verify_google.py:6455`), the out-run dy
values either share one value (a rigid offset) or form a ramp (accumulation):

| shape | documents |
|---|---:|
| rigid — every out-run at one dy | 2 |
| ramp / drift | 34 |
| other (few runs, or spread < 6 pt) | 11 |

The drift majority matches `18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`
(22 of 47 class iii), and that class's carrier was **refuted in the LibreOffice leg** by
`20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX-20DEC-fixer.md` §7: Google lays the face's
typo box, LibreOffice lays its win/hhea box, and `w:before` is one number both honour 1:1, so no dose
of it can be right for both. That finding is not re-opened here.

## 2. The subset this run measured: the table spacer

28 of the 47 carry a spacer paragraph immediately before their first table, written with
`w:lineRule="exact"` and `w:line > 1`. Every one is at the same split — `SPACER_SPEND_FRAC = 0.70f`
(`DocxWriter.java:160`), i.e. 70 % of the gap in `w:before`, 30 % left in `w:line`:

| document | `w:before` | `w:line` |
|---|---:|---:|
| `73_marksheet_subject_marks_grade` | 233 | 101 |
| `purchase-order` | 243 | 105 |
| `invoice-line-items-qty-rate-amount` | 299 | 129 |
| `eway-bill` | 259 | 112 |
| `insurance-policy-schedule` | 201 | 87 |
| `mobile-bill` | 173 | 75 |
| `16_right_aligned_amounts_txtpos` | 64 | 29 |
| … 21 more, all at 0.70 / 0.30 of their own gap | | |

## 3. The three arms, one document, one render each

`73_marksheet_subject_marks_grade`, 1 source page. Its table body is laid at **dy = 0.00 pt in
LibreOffice on every data row** (measured: `/scratch/work/dyshape.py`, 64 of 64 spans matched), so
LibreOffice is the control: whatever Google does, LO already has this table where the page drew it.

Three .docx, differing only in the spacer's `w:before` / `w:line` (the sum is 334 twips in all three,
so LibreOffice is byte-identical in all three — verified: first five span baselines are
`57.4 74.4 107.9 124.2 160.9` in every arm):

| arm | `w:before` | `w:line` | LO table dy | **Google table dy** | Google − LO |
|---|---:|---:|---:|---:|---:|
| HEAD (70 % spend) | 233 | 101 | **0.00** | **+7.89** | +7.89 |
| 100 % spend | 333 | 1 | **0.00** | **+4.08** | +4.08 |
| wrong direction (line up) | 74 | 260 | **0.00** | **+17.88** | +17.88 |

Instrument: `gverify.py`'s own matcher via `dy.py`, on the real Drive export
(`gmeasure.py --drive`, export kept in `/scratch/work/exp/`). Tolerance for these 9 pt runs is
**3.15 pt**; the budget is `max(2, ceil(0.05*64))` = 4 runs out of 64.

## 4. What the three arms say, in numbers

Let `B` be Google's charge for the spacer paragraph and `L` the declared `w:line` in twips.
LibreOffice charges `before + L/20`. Solving `Google total = LO total + dy` for each arm:

| arm | `L` | LO line charge | **Google line charge** |
|---|---:|---:|---:|
| HEAD | 101 | 5.05 pt | **12.94 pt** (2.56x) |
| 100 % | 1 | 0.05 pt | **4.13 pt** (82x) |
| line up | 260 | 13.00 pt | **30.88 pt** (2.38x) |

So the charge is **not proportional to `L`**: there is a **fixed ~4.1 pt** on this paragraph whatever
`w:line` says, plus a slope of about **0.088 pt per twip** (vs LibreOffice's 0.05).

**This contradicts the law the code is written against.** `DocxWriter.java:9164-9168` states Google
lays `w:line` exact on an sz=2 mark at `2.5873 * max(L/240, 0.06)` pt — slope **0.0108** pt/twip,
"21.6 % of what is asked". Measured slope is **8.1x** that, and the direction is the opposite one:
Google charges *more* than LibreOffice, not a fifth. The 22 Nov observation the comment quotes
("144 pt arrives as 30.2") is not the same construct as a table spacer on an sz=2 mark, and the
comment generalises it to one.

**That is why `SPACER_SPEND 1.00` measured "3 better / 7 worse" on 131 documents** (ATTEMPTS.json,
`table-across-page-break` attempt 4): the arm's dose was chosen against a law off by an order of
magnitude, and the 30 % left in `w:line` is not the 30 % of the gap the arithmetic assumes.

## 5. Why the row does not close

The best arm (100 % spend, `w:line = 1`) still leaves the table at **+4.08 pt** against a **3.15 pt**
tolerance, with 56 of 64 runs out. The residual is not the spacer — it is **~4.1 pt of fixed Google
charge that no value of `w:line` removes** (§4), plus the table's own first-row box: the header row
sits **+8.03** against a body at **+4.08**, and LibreOffice shows the same ~+2.9 pt header offset,
so that second term is a cell-top construct in both renderers, not a Google-only one.

`w:before` cannot pay the residual: it is honoured 1:1 by both renderers, so taking 4 pt out of it
moves LibreOffice's table off its own page by the same 4 pt — the same shared-carrier wall that
`20DEC-...-TYPO-BOX` §7 hit from the other side.

**No document became clean in this run.** The 100 % arm is a real −3.81 pt in Google on this document
and a **strict no-op in LibreOffice on every document** (sum preserved, verified three ways), but it
does not close a row, and it was already measured net-negative corpus-wide. It is not landed.

## 6. What the next run should do with this

1. **Find the ~4.1 pt fixed charge.** It is on the spacer paragraph, it is independent of `w:line`,
   and 28 of the 47 one-check documents carry that paragraph. One measurement that isolates it
   decides the class: a spacer written as `w:before=0 w:line=1` on a document whose table the page
   draws at the very top. If the ~4.1 pt survives that, it is not the paragraph's line box at all.
2. **Do not tune `SPACER_SPEND_FRAC` again** until (1) is answered. Every dose of it is being spent
   against the wrong law; the fact that 0.70 beats 1.00 is evidence the law is wrong, not that 0.70
   is the right dose.
3. **`18_displacement` should be un-parked.** 38 attempts have been recorded against it and 47
   documents fail nothing else. A parked class that is the sole blocker on 47 of 243 documents is a
   state file disagreeing with the corpus — the defect `OWNERSHIP.md` §4.1 names.
4. Row 1 of the pending list (`regression:041122-Account_Opening_Form`, 4 of 5 attempts, 21 checks
   failing) is not the best use of an attempt while the above is open.

## 7. Trying to prove this wrong

* **The LO column could be a local-render artefact.** It is not the disputed number: it is the
  control that shows the three arms are the same document to LibreOffice. If LO differed between arms
  the sums would differ, and they do not.
* **The Google column could be a matcher artefact.** It comes from `dy.py`, which reuses
  `verify_google.py`'s own matcher, and the same export read by `gmeasure.py` reports the page's ink
  extent at 47.2..805.9 against the source's 48.4..807.6 — a 1.2 pt page-level difference, so the
  +7.89 is not a whole-page shift.
* **Two arms are not a law.** Correct: `L = 1`, `101`, `260` give three points and they do not lie on
  one line, which is exactly why §4 reports a fixed term plus a slope rather than a coefficient. The
  slope itself carries ±15 % between the two pairwise estimates (0.088 and 0.113). The fixed ~4.1 pt
  is the firmer of the two numbers: it is what survives at `L = 1`, where the declared box is
  one twip.
* **The 47-document census could be stale.** It is computed here from the 243 records whose `docxml`
  matches the .docx this build emits, not from `DISP-TABLE.csv` (whose `google_fail_18` column
  `18_dcensus-01` records as disagreeing with the store on 39 of 213 rows).
