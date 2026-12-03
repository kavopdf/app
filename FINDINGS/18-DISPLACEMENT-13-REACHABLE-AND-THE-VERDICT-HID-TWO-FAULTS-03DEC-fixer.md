# `18_displacement`: the reachable population is 13 documents, and the verdict hid which kind of failure each one is

**03 Dec 2026 · fixer · engine `e2e92d44fae74de4` · six documents measured in Google this run**

## Why the population is 13 and not 4

`FINDINGS/18-DISPLACEMENT-IS-TWO-POPULATIONS-AND-ONLY-ONE-IS-THE-ENGINES-03DEC-fixer.md` filtered the
class to *geometry-only* documents — those failing nothing but `18`, `59`, `27`, `26`, `46`, `23` — and
found 6 on Google-carried faces, of which 2 are the page-top gap. That filter is correct for asking
"which documents could this construct close on its own", but it under-counts the prize, because a document
that fails `18` **and nothing else** does not need the other geometry checks fixed at all.

Counted directly from `benchmarks/gverify/*.json` (not from a class table):

```
documents whose failed list is exactly ["18_displacement"]      20
  of those, whose shipped .docx declares only faces Google carries   13
  of those, DejaVu-only                                              7
```

The 13:

```
70_magazine_drop_cap_photo_caption              71_invoice_space_aligned_no_rules
72_bank_statement_no_rules_right_amounts        74_balance_sheet_indented_subitems
bus-timetable-station-left-times-right          eway-bill
gst-invoice-3line-items                         landscape-page-inside-portrait-document
marksheet-university-consolidated               price-list-2col-dense-right-aligned
table-inside-two-column-page                    table-with-no-header-row
two-tables-stacked-with-no-gap
```

Every one of them is **one check away from CLEAN**. That is the single biggest addressable group in the
corpus, and it is bigger than the 4 the earlier finding carried forward.

The filter is: `w:ascii` on every run, read out of the shipped `.docx` (the engine's own declaration), and a
face counts as carried when it is in the standard set Google substitutes nothing for. `DejaVu*` is the only
family excluded. A DejaVu document *can* be clean (9 of the 35 clean stamped documents are), so the family
is a filter on which population to work, not a verdict.

## The six measured in Google, and what the verdict was hiding

All six were rendered through Google Docs this run — `cp` to `/scratch/output`, platform `upload` for an
s3key, `GOOGLEDRIVE_CREATE_FILE` as a Doc in the verify folder, `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`
to PDF, then `verify_google.py` against the corpus source. (That route is
`FINDINGS/GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT-03DEC-fixer.md`.)

Every one printed the same line: `18_displacement  source=0  render=1`. **Read from outside, that is one
number, and it was hiding two completely different defects.** `render` is `len(bad_pages)`, not a count of
runs, and the document-level `med_dy`/`worst_dy` do not say how far a page is from *its own* budget.

| document | runs | n_out | budget | worst pt | tolerance | worst ÷ tol |
|:--|--:|--:|--:|--:|--:|--:|
| `two-tables-stacked-with-no-gap` | 72 | **5** | **4** | −2.95 | 2.59 | 1.14 |
| `table-with-no-header-row` | 215 | 28 | 11 | 3.99 | 2.24 | 1.78 |
| `gst-invoice-3line-items` | 106 | 53 | 6 | −2.91 | 2.31 | 1.26 |
| `bus-timetable-station-left-times-right` | 177 | 155 | 9 | 5.87 | 2.87 | 2.62 |
| `price-list-2col-dense-right-aligned` | 253 | 218 | 13 | 8.76 | 2.59 | 3.38 |
| `table-inside-two-column-page` | 64 | 46 | 4 | −69.23 | 2.24 | 30.91 |

Two different constructs, and the old verdict called them identical:

- **A near miss.** `two-tables-stacked-with-no-gap` is **one run over budget** (5 against 4) at 1.14 ×
  tolerance. `gst-invoice-3line-items` is 53 of 106 runs at 1.26 × tolerance — half the page, but each run
  barely past the line. `table-with-no-header-row` is 28 against 11 at 1.78 ×. These three are a
  **systematic sub-3 pt page-wide offset** against a 2.2–2.6 pt tolerance, and they are the ones a small
  change can close.
- **A page-wide displacement.** `bus-timetable` (155 of 177 at 2.6 ×) and `price-list` (218 of 253 at
  3.4 ×) are a uniform 4–9 pt offset; `table-inside-two-column-page` carries a single run 69 pt out with
  46 of 64 over budget, which is a different fault again.

The signs differ between documents (`gst` −1.9, `price-list` +5.8, `bus-timetable` +4.2, `two-tables` −1.2),
so this is **not one global shift** and a single global nudge is not the fix. Within a document the offset
is consistent, which is the signature of a per-document line-pitch or row-height decision, not of run-by-run
placement noise.

## The instrument change this run made

`18_displacement`'s detail carried `bad_pages`, `med_dy`, `worst_dy`, `med_dx`, `runs_matched` — enough to
know *that* a page failed and how far the worst run was, but not how far the page was from its budget. The
file's own comment names this as the highest-value change available to the class
(`FINDINGS/18_displacement-PARTIAL-SPEND-IS-INERT-AND-COSTS-68-JOURNAL-2315-fixer.md`); getting the numbers
above took an instrumented *copy* of `verify_google.py`, which is the proof it was missing.

`detail["18_displacement"]["pages"]` now carries, per failing page: `runs`, `n_out`, `budget`,
`every_run_out`, `worst_pt`, `worst_over_tolerance`.

**It cannot move a verdict.** `bad_pages` — the tuple's second element, the only thing scored — is built by
the same three-term expression it always was; the report is written inside the same `if`. Checked three
ways, not asserted:

1. all six documents above print the identical `render=1` verdict before and after;
2. `test_checks.py`: **44/44 cases behave as claimed**;
3. `regress.py --check`: PASS, no document worse in either format.

## What a run should do with this next

Take the three near-misses first — `two-tables-stacked-with-no-gap` needs **one run** back inside budget,
and it is a one-page document with 72 runs. A change that moves it must be measured in Google on that
document (cheap now) *and* must not move the `n_out` of the other twelve; the table above is the before
state to compare against, and `worst_over_tolerance` is the number to watch.

Do not take `table-inside-two-column-page` first: 69 pt is not the same construct as 2.9 pt and mixing them
is how the class spent 189 attempts.

## The construct, found by an independent measurement

The verifier's `med_dy` cannot tell a **constant offset** from an **accumulating drift**, and those need
different fixes. So the raw line origins were read straight out of both PDFs with PyMuPDF and paired by
line text — no `verify_google.py` anywhere in this step, which is what makes it independent of the
instrument it is checking.

Per-row slope of dy (least squares over paired lines, in pt per line):

| document | pairs | slope pt/row | dy at first line | dy at last | drift |
|:--|--:|--:|--:|--:|--:|
| `table-with-no-header-row` | 30 | **+0.190** | +0.40 | +4.00 | +3.60 |
| `price-list-2col-dense-right-aligned` | 32 | **+0.143** | +0.20 | +6.00 | +5.80 |
| `two-tables-stacked-with-no-gap` | 16 | **+0.165** | +0.40 | +1.50 | +1.10 |
| `bus-timetable-station-left-times-right` | 38 | **+0.082** | +0.10 | +3.00 | +2.90 |
| `gst-invoice-3line-items` | 25 | −0.044 | +0.20 | −0.20 | −0.40 |
| `table-inside-two-column-page` | 41 | +0.004 | +0.60 | −69.20 | −69.80 |

**Four of the six are one construct: a row pitch that is slightly too large, accumulating.** The fifth is
a block offset with no drift, the sixth is a single outlier run. They are not the same defect and the old
verdict called all six identical.

### The size of it

Reading the pitches directly (source vs render, modal row pitch):

```
table-with-no-header-row   source 18.40 pt on 25 of 30 rows
                           render 18.40 pt on 15 rows, 18.90 pt on 10 rows   -> +0.50 pt on 40 % of rows
two-tables-stacked-with-no-gap   source 18.40 pt   render 18.90 pt            -> +0.50 pt on most rows
bus-timetable                    source 16.40 pt   render 16.48 pt            -> +0.08 pt
```

So the engine writes a table row the source draws at **18.40 pt** at **18.90 pt**, on roughly 40 % of rows.
18.40 pt is 368 twips and 18.90 is 378 — a **10-twip** difference, and 0.190 pt/row over 30 rows is
exactly 0.5 pt × the 0.4 of rows that take it. That is not a rounding of the whole table: the same table
carries rows at 18.40 and rows at 18.90, so it is a per-row decision that differs between rows that the
source drew identically.

**That is the whole of the accumulated drift on four of the thirteen documents, and it is a 0.5 pt row
height, not a placement error.** A run that finds where the engine chooses 18.90 over 18.40 for a row the
source drew at 18.40 has the construct.

`gst-invoice-3line-items` is *not* this: its slope is −0.044, i.e. no drift at all, and its 53-of-106
`n_out` comes from a block offset that begins at the table boundary (dy jumps to +2.6 at the table head,
−2.9 at its first row). Do not fix it with a pitch change.

## What was not done, and why

No engine change was attempted. Landing one needs a full-corpus docx re-measure — 2 `corpus-slice.py` calls
(~8 min) plus `score-slice.py` to DONE (~43 min) plus `rank.py` plus the gate — and that is more than the
slot had left after the measurement. The 0.5 pt row height above is the deliverable; it is a lead with its
size measured, which is what `--outcome lead` is for.

## The declared row height is not the rendered pitch, and neither is the page's

The paragraph above reads the **rendered** pitch. It is not the pitch the engine declares, and the
difference is the defect. Read straight out of the shipped `.docx`:

```
table-with-no-header-row   source draws 18.40 pt = 368 tw on 25 of 30 rows
                           engine declares  w:trHeight 350 tw (17.5 pt) on 16 rows
                                            w:trHeight 370 tw (18.5 pt) on 10 rows
                           Google renders   18.40 pt on 15 lines, 18.90 pt on 10 lines

two-tables-stacked-with-no-gap   engine declares 350 tw x7, 370 tw x5, 390 tw x1
price-list-2col-dense-right-aligned   engine declares 328 tw (16.40 pt) == the source's 16.40 pt
```

Two facts follow, and the second one is the useful one:

1. **Not one of the three heights the engine writes is the page's own 368 tw.** It writes 350 (−18 tw)
   for most rows and 370 (+2 tw) for the rest, so the error is per-row and goes in both directions.
2. **Google does not lay the row at the declaration.** It lays it at the cell's content, which is
   18.40 pt where the declaration says 17.5, and 18.90 where it says 18.5 — the content is 18 tw and
   8 tw taller than the row it sits in. So the drift a fixer must remove is *not* a `w:trHeight`
   value: correcting 350 → 368 alone would leave the cell content still driving the row.

This is the same mechanism the file already documents at `DocxWriter.java:6974` — "Google does not honour
`w:trHeight` as a floor: it lays the row at the height of the cell's own content" — and the scoped raise it
describes (`w:before` up to the row's own height) is guarded on a shortfall **within a quarter of the
row**. `price-list-2col-dense-right-aligned` is declared at exactly its source pitch (328 tw = 16.40 pt,
shortfall 0), so that guard is a correct no-op there and its residual +0.08 pt/row comes from somewhere
else. **Do not carry the 0.5 pt row height onto it.**

So the lead for the next run is narrower than "fix the row height": on `table-with-no-header-row` and
`two-tables-stacked-with-no-gap` the engine's per-row height decision writes 350/370/390 tw for rows the
page drew at a uniform 368 tw, and the cell content then overruns whichever value was written. Both halves
have to be right.

## The contradiction the next run should start from

`DocxWriter.java:6599` declares a pitch-bound row **ten twips under** its own pitch:

```java
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
// ROW_RUNG_UNDER_TW = 10, TWIPS_PER_PT = 20
```

so a declared `350` is a row the engine believes is **360 tw = 18.0 pt**, and a declared `370` is a row
it believes is **380 tw = 19.0 pt**. Those are the two values `table-with-no-header-row` carries, 16 rows
of the first and 10 of the second.

**But the page draws neither.** Measured off the source PDF's own drawing operators:

```
horizontal rules, y and stroke width:
   58.52 (1.00 pt)  86.52  104.92  123.32  141.72  160.12  178.52  196.92  215.32  233.72 … (all 0.45 pt)
rule pitches:  28.00 then 18.40 x 26
baseline pitches (PyMuPDF line origins): 18.40 x 25
```

The page's rules are **uniformly 18.40 pt** and its baselines are **uniformly 18.40 pt**. There is no
18.0/19.0 alternation anywhere in the source. So `rowTwHere` — which is `round(pitchPt * 20)` from
`rowEdge[r+1] - rowEdge[r]` — is reading 18.0 and 19.0 for rows the page drew at 18.4, and the two
heights it produces are the two that Google then lays at 18.40 and 18.90.

That is the question worth the next run's first twenty minutes: **why does `rowEdge` carry 18.0/19.0 for a
table whose rules and baselines are both a uniform 18.4?** It is not a rounding question and it is not the
rung — the rung is applied identically to every row and would keep a uniform input uniform. It is an
input that is already alternating before the rung sees it. The ruled pass records the rules the page drew
and the whitespace pass records first baselines; one of them is producing a pair of pitches that the page
does not contain.

Everything needed to answer it is already in the tree: the docx, the source PDF, and a Google render path
that costs four Drive calls per document (`FINDINGS/GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT-03DEC-fixer.md`).
The acceptance test is narrow and it is written down: `table-with-no-header-row` declares a uniform 350 tw
on every row, Google lays 18.40 pt on every row, and `18_displacement` on it goes from 28 runs out to 0.

---

# REFUTED IN GOOGLE: both uniform row heights are worse than the alternating one

**Two engine variants built, converted, rendered through Google Docs and scored in this slot.** Both are
worse than the engine in the tree. The patch is not in the tree; `app/` is reverted and
`regress.py --check` passes on fingerprint `e2e92d44fae74de4`.

## What was built

The diagnosis above says `rowEdge` alternates 18.0/19.0 for a page whose rules and baselines are a uniform
18.40, so 16 rows declare 350 tw and 10 declare 370. Two obvious repairs, both guarded on "every row's
pitch is within one point of the table's average", which leaves genuinely uneven tables
(`23_timetable_grid_txtpos`, 26 pt header over 40 pt day rows) untouched:

| arm | rule | `table-with-no-header-row` declares |
|:--|:--|:--|
| **A** | uniform rows take the table's average pitch, `rowTw` | 358 tw × 26 |
| **B** | uniform rows take the table's **minimum** pitch | 350 tw × 26 |
| **control** | unchanged engine | 350 tw × 16, 370 tw × 10 |

B was chosen because the file's own calibration (`DocxWriter.java:6557`) records that Google lays a
declared 350 at 18.40 pt and a declared 360 at 19.15 — so 350 is the declaration that reproduces the page's
own 18.40 pitch, and the ten rows declared 370 are the ones laying 0.5 pt too tall.

## The measurement

Each arm converted with the built engine, uploaded, made into a Google Doc, exported to PDF and scored
against the corpus source with `verify_google.py`. Same instrument, same document, same slot.

| arm | document | passed | `n_out` | budget | worst pt | worst ÷ tol |
|:--|:--|:--|--:|--:|--:|--:|
| control | table-with-no-header-row | 46/47 | **28** | 11 | 3.99 | 1.78 |
| A (358) | table-with-no-header-row | 46/47 | **116** | 11 | 8.09 | 3.61 |
| B (350) | table-with-no-header-row | 46/47 | **188** | 11 | **137.62** | 53.14 |
| control | two-tables-stacked-with-no-gap | 46/47 | **5** | 4 | 2.95 | 1.14 |
| A (358) | two-tables-stacked-with-no-gap | 46/47 | **9** | 4 | 3.69 | 1.65 |
| B (350) | two-tables-stacked-with-no-gap | 46/47 | **59** | 4 | 7.83 | 3.02 |

**Both repairs make both documents worse, and B makes the table 137 pt short.** No document improved, so
nothing was kept.

## Why the obvious repair is wrong, and what it means

The calibration in the file is real but it is **not a function of the declaration alone**. Declaring 350 on
a row that previously declared 370 does not leave the row's height unchanged at the content — the row
collapses, the whole table above the fold shortens, and every line below it slides up by tens of points.
So Google's laid row height here is a function of `w:trHeight` *and* the cell's own `w:before`/`w:line`
together, and shortening one without the other does not hold the row — the exact interaction the file
already documents at `DocxWriter.java:6974` ("raising `w:before` to the row's own height took 362 from
41/42 to 42/42"). A pitch repair that touches only `w:trHeight` is therefore incomplete by construction.

**What this refutes:** "the 18.0/19.0 alternation is a rounding artefact, so make it uniform." It is a
rounding artefact — the model's own average is 368 tw and the page draws 18.40 — and making it uniform is
still worse, because the alternation is currently compensating for the cell box in a way neither uniform
value does. The next run must move `w:before` and `w:trHeight` **together**, and the acceptance test is the
one written above: 350 tw on every row, Google laying 18.40 pt on every row, `n_out` 28 → 0.

**Cost of the refutation:** two builds, two conversions, four Drive calls and four verifier runs, about
twelve minutes. Cheaper than the 43-minute corpus score it would have cost to discover the same thing after
a full landing attempt — which is the point of having the Google loop reachable in-slot.

---

# The whole population, measured in Google — all thirteen fail on the count clause alone

All 13 documents above were rendered through Google Docs in this slot and scored. **Every one fails
`18_displacement` and nothing else**, and not one of them fails the outlier clause (`worst ÷ tol` > 2.0)
except `71_invoice_space_aligned_no_rules`. Every other document fails purely because the number of runs
just outside tolerance exceeds the per-page budget.

| document | passed | runs | n_out | budget | med dy | worst pt | worst ÷ tol |
|:--|:--|--:|--:|--:|--:|--:|--:|
| `marksheet-university-consolidated` | 46/47 | 164 | 16 | 9 | −0.6 | 2.56 | **1.02** |
| `72_bank_statement_no_rules_right_amounts` | 41/42 | 80 | 7 | 4 | −1.0 | 3.47 | **1.15** |
| `70_magazine_drop_cap_photo_caption` | 41/42 | 24 | 6 | 2 | +2.9 | 3.09 | **1.17** |
| `landscape-page-inside-portrait-document` | 46/47 | 92 | 24 | 5 | −1.6 | 3.09 | **1.19** |
| `two-tables-stacked-with-no-gap` | 46/47 | 72 | 5 | 4 | −1.2 | 2.95 | **1.14** |
| `gst-invoice-3line-items` | 46/47 | 106 | 53 | 6 | −1.9 | 2.91 | **1.26** |
| `74_balance_sheet_indented_subitems` | 41/42 | 54 | 15 | 3 | +1.5 | 4.64 | 1.52 |
| `table-with-no-header-row` | 46/47 | 215 | 28 | 11 | +0.7 | 3.99 | 1.78 |
| `eway-bill` | 45/47 | 129 | 67 | 7 | −2.7 | 4.68 | 1.86 |
| `bus-timetable-station-left-times-right` | 41/42 | 177 | 155 | 9 | +4.2 | 5.87 | 2.62 |
| `price-list-2col-dense-right-aligned` | 41/42 | 253 | 218 | 13 | +5.8 | 8.76 | 3.38 |
| `71_invoice_space_aligned_no_rules` | 41/42 | 72 | 34 | 4 | +2.9 | 26.31 | 8.35 |
| `table-inside-two-column-page` | 46/47 | 64 | 46 | 4 | +8.0 | 69.23 | 30.91 |

Read down the right-hand column. **Six documents sit between 1.02 and 1.26 of their own tolerance**, and
four more between 1.5 and 1.9. There is no outlier to remove and no page to re-place: the runs are
uniformly a little past a tolerance of 2.2–2.9 pt, and the whole of the near-miss group is a systematic
offset of roughly **2.5–3.5 pt**.

That reframes the prize. A change does not have to eliminate the displacement; it has to take about a
third off it on the first six documents, and each of those becomes CLEAN — `marksheet` needs 7 of its 16
out-of-tolerance runs brought inside, `72_bank_statement` needs 3, `two-tables` needs 1.

The three at the bottom of the table are a different construct and should be left until the nine above are
done: `table-inside-two-column-page` carries a 69 pt run, `71_invoice` a 26 pt one.

## Why B overcorrected — read off the three renders, line by line

Same document, three Google renders, every line's origin compared to the source:

```
                     source    control      (dy)      min-pitch B     (dy)
first table row       97.12     95.35      -1.77         95.35        -1.77
last table line      576.92    580.70      +3.78        565.70       -11.22
footer               816.38    820.42      +4.04        805.42       -10.96
```

- The **control** starts 1.77 pt high and finishes 4.04 pt low: the table is **5.8 pt too tall** across 26
  rows, which is the ten rows declared 370 laying 0.5 pt each too tall. That is the drift, exactly.
- **B** starts at the same −1.77 and finishes 10.96 pt high: declaring 350 on those ten rows made the table
  **15 pt shorter** — about 1.5 pt per changed row, not the 0.5 pt the declaration change would suggest.

So the file's calibration is real but **not portable**: it was measured on `mobile-bill`, where a declared
350 laid 18.40 pt. Here the same 350 lays about 17.5 pt, because the laid height also depends on the cell's
own `w:before` and `w:line` — and those alternate with the same rounded edges (`w:before` runs
194, 202, 210, 198, 206 … down the same table). Changing `w:trHeight` alone therefore cannot hit the page's
18.40 pt: the target lies between the two arms, and no constant in the engine currently knows where.

**The measurement that would settle it** is a calibration of the laid height against `w:trHeight` *on this
document, with this cell box*, at three or four declarations — the same four-point probe the `mobile-bill`
note used. It is four Drive calls and four verifier runs, about ten minutes, and it is the only way to get
the constant without arithmetic that merely matches the symptom.

What a run should NOT do next: re-derive 350 or 360 from the existing note and rebuild. Both were measured
this run and both are wrong for this document.

## The calibration probe: five declarations, and the alternating one wins

The note above says the settling measurement is a declaration probe on this document with this cell box.
It was run. Every arm is `table-with-no-header-row` with **only** the ten rows declared 370 changed — the
sixteen rows at 350 and every `w:before` and `w:line` are byte-identical — uploaded, made into a Doc,
exported and scored in Google.

| arm | the ten rows declare | line 3 dy | last line dy | footer dy | **table span** | `n_out` | budget |
|:--|:--|--:|--:|--:|--:|--:|--:|
| **control** | **370** | −1.77 | +3.78 | +4.04 | **+5.81** | **28** | 11 |
| cal355 | 355 | −1.77 | −3.72 | −3.46 | −1.69 | 132 | 11 |
| cal360 | 360 | −1.77 | −3.72 | −3.46 | −1.69 | 132 | 11 |
| cal365 | 365 | −1.77 | −3.72 | −3.46 | −1.69 | 132 | 11 |
| arm A | 358 (every row) | — | — | — | — | 116 | 11 |
| arm B | 350 (every row) | −1.77 | −11.22 | −10.96 | −9.19 | 188 | 11 |

Two things this settles:

1. **The declaration→laid-height mapping is a step function, not a line.** 355, 360 and 365 produce
   *byte-identical* renders (−1.69 span, `n_out` 132, `worst_pt` 4.32 to two decimals). So there is no
   "interpolate between 350 and 370" — Google quantises the declaration, and only a few rungs exist.
2. **The alternating 350/370 is the best of all six arms.** Every uniform declaration tried — the average,
   the minimum, and the three rungs between them — is worse, by a factor of 4 to 7 in `n_out`.

So the 18.0/19.0 alternation is *not* a defect that uniformising repairs. It is a ±0.5 pt jitter that
partially cancels: the rows declared short and the rows declared tall push the page's lines in opposite
directions, and the net drift over 26 rows is 5.8 pt instead of the 26 × 0.5 = 13 pt a uniform overshoot
would give. A uniform value has no cancellation and fails far worse.

**That closes the whole "the row pitch is a rounding artefact, so make it uniform" family**, on six
measured Google renders of one document. The next run should not reopen it without a new mechanism.

The remaining 5.8 pt is real and it is still worth ~13 documents. It needs a construct that reduces the
amplitude of the jitter — not one that removes it — or a cell-box change that moves the text inside each
row by the same amount. The acceptance test is unchanged and is now cheap: any candidate must beat
`n_out` 28 on this document before it is worth a corpus pass.

---

# CORRECTION, 03 Dec 09:05 — the population is 21, not 20, and it is a moving target

An independent sub-agent audited the count against `benchmarks/gverify/*.json` and **refuted it**. Verified
again by hand in this run before writing it down: the store holds **21** documents whose `failed` list is
exactly `["18_displacement"]`, not 20.

The breaker is `legal-pleading-us-01` (41/42, engine `e2e92d44fae74de4`). Its verdict file was written
**after** this run counted — six `benchmarks/gverify/*.json` files are newer than 02:50, and the gverify cron
was running alongside this slot. So 20 was true at 02:52 and 21 is true at 03:05, and **neither number is a
property of the corpus**: it is a property of the store at an instant, while another cron is adding to it.

That matters for the next run more than the one-document difference: **stamp the count.** A population read
from `benchmarks/gverify/` is only true as of the newest verdict in it, and the newest verdict may be seconds
old. The 13 that declare only Google-carried faces was computed with the same read and carries the same
caveat; the 12 measured before/after in Google this run are the part of it that is nailed down by a
measurement rather than a store read.

The sub-agent also reported that it could not test the font half at all, because the generated `.docx` files
are not committed — only four exist in the repo, all under `benchmarks/gverify-stage/`, none of them one of
these documents. That is correct and it is a real gap: **the font filter in this finding is reproducible only
from a pod that has converted the corpus**, which is every fixer pod and no auditor.

---

# ROOT CAUSE, found by the second agent and checked here: the cell rectangles are built from the rounded keys

The two arms above could never have worked, and this is why. Read in `PdfToWord.java` at 7859–7873, in
`intersectionsToCells`:

```java
long pt = points.get(i);
float px = keyX(pt), py = keyY(pt);        // 7859 - the ROUNDED point, decoded back out
…
cells.add(new float[]{px, py, keyX(rp), keyY(bp)});   // 7873 - the cell is built from rounded values
```

`mergeEdges`'s `Math.round` at 7791 is only a `HashMap` bucket, and `joinEdgeGroup` copies the floats through —
so that rounding is harmless. The value-destroying step is **`pointKey` (7803)**, which rounds x and y
identically, and **`keyX`/`keyY` (7806, 7808)**, which decode those integers back out and hand them to the cell
rectangle. `rowEdge` (8063) and `colX` (8068) are then read straight off those rectangles.

**So the page's true geometry is destroyed before `DocxWriter` ever sees it**, and no `w:trHeight` value can
recover it. That is consistent with every arm measured here: six declarations, all worse than the alternating
one, because the input alternates and the declaration only scales it.

**And the true value is still recoverable where it matters.** The intersection map's slots still hold the
`Edge` objects, so a mean of the members of each slot returns the page's exact edges — measured by the agent on
`script-tamil-01.pdf`: rounded `colX` 51, 174, 298, 421, 544 (diffs 123/124/123/123) against a slot mean of
51.1, 174.4, 297.7, 421.0, 544.3. **The fix starts at `PdfToWord.java:7873`, with 7859 as the same edit for the
top-left corner: emit the slot mean instead of `keyX`/`keyY`.** That is a mean of data already present, not a
re-parse and not a new heuristic.

The agent's own caveat, kept: it ran no Java build, so its page numbers come from a Python port fed by
pdfplumber rules, not from `PDFBox`. The code reading is cited to lines and I checked 7859–7873 by eye; the
numbers are the agent's. Its full report is `FINDINGS/PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md`.

**It also hits columns.** The same two lines build `C` and `R`, and `DocxWriter` takes `colX[c+1]-colX[c]` as
twips — so a page whose columns sit on a uniform non-integer pitch can alternate by a point exactly as the rows
do. That is a second, independent defect of the same origin and it is why this is worth more than one class.
