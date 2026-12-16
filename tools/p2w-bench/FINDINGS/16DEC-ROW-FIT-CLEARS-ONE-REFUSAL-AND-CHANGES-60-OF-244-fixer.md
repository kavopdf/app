# THE ROW-FIT CLEARS ONE GOOGLE REFUSAL, COSTS NO LIBREOFFICE PAGE, AND CHANGES 60 OF 244 — NOT LANDED

16 Dec 2026, fixer slot claimed 13:55 IST. **Stage A.** At the claim, from the tools:

    gverify.py --report  -> 244 verified | 13 pass every check offered | 222 fail at least one
                            | 9 refused (page count)
                            refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
    pending.py           -> PENDING (160)
    classpick.py         -> 00_page_count, "STAGE A: google 9 refused, libreoffice 0 refused"

Engine in the tree `19282927258e6ed6`; all 244 Google rows current on it by `word/document.xml`
(the currency rule landed 16 Dec 10:39). The nine refused documents are
`041122-Account_Opening_Form` 12→9, `Account_Opening_Form_Fillable_filled` 12→9,
`Prakashan_Print_Fidelity_Handbook` 12→10, and six documents at 2→1:
`300_prescription_rx`, `330_cad_drawing_sheet`, `eq-matrix-05`,
`itr-computation-with-slab-table`, `price-list-right-aligned-amounts`,
`script-devanagari-heavy-08`.

## 1. What was already refuted, before this run spent a minute

`ATTEMPTS.json` holds 23 attempts on `page-count:300_prescription_rx` (PARKED 16 Dec 04:26),
11 on `price-list-right-aligned-amounts`, 7 on `eq-matrix-05`. Read in full, they close these arms:

* `w:trHeight hRule="exact"` — closed on both renderers
  (`FINDINGS/ROW-HEIGHT-EXACT-16DEC-fixer.md`): Google lays a declared height at the bucket above
  the declaration, so no declaration reproduces the drawn pitch; blanket `exact` also clips.
* the `auto` construct, `pitchinline`, the pitch-box, `w:before` clamps, the crossing-gap clamp,
  the judged-overrun shave — every one of them **clears refusals and rewrites a large share of the
  corpus**, which is the trade the gate refuses.
* a global `w:before` shave (`FINDINGS/15DEC-W-BEFORE-SHAVE-...`): 6 of 9 clear, but the dose costs
  the ink, and no threshold on the model's headroom separates a page Google breaks from one it does
  not — 45 correct documents sit nearer the paper than four of the nine refused.

So the question this run asked is narrower than "how do we shorten the page": **is there a place
where the writer lays more height than the page it copied drew, that can be taken back without
moving anything else?**

## 2. The measurement that found it

`price-list-right-aligned-amounts`, source PDF, page 1, the code column's 38 rows:

    source row pitch   129.0 - 113.4 = 15.6 pt      144.6 - 129.0 = 15.6 pt

The writer declares `w:trHeight w:val="312"` = **15.6 pt** — the declaration is exactly the pitch
the page drew. But the cell's own content lays **17.85 pt** (357 tw, counted from the emitted
`word/document.xml`: `w:before` + `max(w:line, 1.18 em)`), so the row is `atLeast` and grows past
its declaration on every row. 37 rows × 3.35 pt = **124 pt of table height the source never drew**.

That is a general construct, not a property of one document: **a row written `hRule="atLeast"`
whose cell content outgrows the row's own declaration grows, and every row below it starts lower
than the page drew it.** It is also the one term in the writer that is 1:1 for Word, LibreOffice
and Google, because the repair is a smaller integer in an existing `w:spacing` element — nothing
is added, no `w:trHeight` is edited.

Tool written for it: `tools/p2w-bench/rowfit.py` (`--census`, `--from-store`, `--out`).

## 3. Measured, both renderers, before and after

Google, this run, through Drive, one unique tag per arm (`gpage-local.py`), HEAD page counts from
the store (current on `word/document.xml`):

| document | HEAD | arm | page-2 ink before → after |
|---|---:|---:|---|
| price-list-right-aligned-amounts | 2 | **1** | — (cleared) |
| 300_prescription_rx | 2 | 2 | 104.4 pt → 41.8 pt |
| eq-matrix-05 | 2 | 2 | — |
| itr-computation-with-slab-table | 2 | 2 | — |
| Account_Opening_Form_Fillable_filled | 12 | 12 | — |
| Prakashan_Print_Fidelity_Handbook | 12 | 12 | — |

LibreOffice, `soffice` on this pod, the same nine documents: **page count identical on all nine**
(1,1,1,1,1,1,9,9,10). So the arm costs the second gate nothing on the refused set.

**One Google refusal clears. Google refused 9 before the arm and 8 under it.**

## 4. Why it is not landed

The rule changes **60 of 244 documents** (`rowfit.py --census`). One of them,
`324_loan_amortisation_schedule`, changes 246 rows and 787 pt. The pixel leg of those 60 has not
been measured, and the corpus-wide history of this class is that an arm which clears refusals and
rewrites a quarter of the corpus is reverted by the gate — correctly.

And it is not the fidelity correction it looked like. Measured on the arm's own Google export, the
code column's pitch is **17.0 pt**, not the 15.6 pt the declaration asks for, and the table's last
row lands at **720.8** against the source's **690.6** — still 30 pt low. So the fit shortens the
table by about 30 pt and clears the refusal, but Google adds roughly 1.4 pt per row beyond the
content the writer charges, and `1.18 em` is not that term.

## 5. The narrow form the evidence supports, and what it needs

Apply the fit to the documents the **Google store records as `page_count_refused`** — a predicate
over a measurement, not a rule about a document. `rowfit.py --from-store` is that list, and it
changes 6 of the 9 today.

It is not landed because the pipeline has no post-conversion step the gate measures: a `.docx`
written outside the engine is a document the gate cannot score, so "landed" would be a claim the
gate does not cover. That is the piece of work this finding hands on, and it is specified:
`regress.py --check` must build the corpus through the same step that writes the repaired bytes.

## 6. What would overturn this finding

* A pixel measurement of the 60 changed documents showing the fit improves share@5 on the table
  documents and moves nothing else — then the rule is landable unconditionally.
* A measurement of Google's per-row charge beyond the cell content (the ~1.4 pt/row residual): if
  it is a table cell margin (`w:tblCellMar`) the writer does not charge, that is a second, separate
  term and it is the one that would make the fit a true correction.

## 7. The falsification this run ran on itself, and what it found

The residual in §4 was measured as ~1.4 pt a row, so the obvious next hypothesis is: *Google
charges the row's cell padding on top of its content, so declare the content 28 tw shorter.*
`rowfit.py --pad-tw 28` builds that arm; it was uploaded under its own tag
(`rowfitpad16dec-price-list-right-aligned-amounts`) and rendered through Drive this run.

**It is byte-for-byte the same render.** Same page count (1), same first row (120.4), same pitch
(17.0, 17.0, 17.0, 17.0), same last row (720.8). The hypothesis is refuted: the extra 28 tw does
nothing.

The reason is in the fitted row itself. After the fit, the row is

    w:trHeight w:val="312" w:hRule="atLeast"
    cell paragraph: w:before="156" w:line="156" w:lineRule="exact", w:sz 14 (7 pt)

so the writer's own content is 156 + max(156, 1.18 x 7 x 20) = 321 tw = 16.05 pt against a 15.6 pt
declaration, and the cell's `w:before` is already down to the point where a further 28 tw has
nowhere to come from - the shave is capped at the `w:before` that exists. Google lays the row at
**17.0 pt**, i.e. about 0.95 pt more than the content the writer charges and 1.4 pt more than the
declaration.

**That residual is not reachable by a `w:before` shave.** It is either the reader's own cell padding
or its line box for the cell's face, and both are the same wall the `w:trHeight hRule` family hit on
16 Dec: the writer cannot declare a height the reader lays, because the reader adds a term the
writer does not write.

So the row-fit is exactly what it measured as - one refusal cleared, no LibreOffice page moved, a
quarter of the corpus rewritten for it - and **it cannot be extended into the correction it looked
like.** The line of enquiry this closes is: *the remaining surplus on these tables is not spacing the
writer controls.*

## 8. What this run hands on, in priority order

1. **The 8 remaining refusals need a mechanism that is not a `w:before` shave and not a row height.**
   Both have now been measured to their wall on the same nine documents.
2. `rowfit.py --from-store` is a working, measured repair for 1 of 9 at zero LibreOffice cost. It
   becomes landable the day the pipeline has a post-conversion step the gate itself builds - until
   then it is an arm, and calling it landed would be a claim the gate does not cover.
3. The `+0.95 pt a row` residual is a *reader* term. Measuring it on a document with one row and one
   line would settle whether it is cell padding or line box, and that number is the one any future
   row-height arm needs before it is built.

## 9. A second refutation, on the three multi-sheet refusals

`041122-Account_Opening_Form` (12 -> 9), `Account_Opening_Form_Fillable_filled` (12 -> 9) and
`Prakashan_Print_Fidelity_Handbook` (12 -> 10) do not respond to any shave: the 15 Dec dose table
has them plateau at 11 sheets and 480 pt buys nothing over 240. They are a different defect, so this
run looked at what they are made of.

`041122` carries **2653 `wp:anchor` drawings**, every one `behindDoc="1"`, every one
`relativeFrom="page"` in both axes, and every one inside a single sheet (max page-relative y
835.7 pt of 841.9). **17 of them declare `wp:extent` 7559993 x 10692003 EMU - the whole A4 page -
for a `custGeom` that draws a line or a box.** That is a page-sized declaration on a shape that is
not a page, and it is a candidate for "Google lays 12 sheets where the source has 9".

Clamped those 17 extents (and their matching `a:ext`) to 1 EMU and rendered it:

    Google       12 -> 12    (gpage-local.py, tag extent16dec, this run)
    LibreOffice   9 ->  9

**Refuted.** The page-sized declaration is not what makes Google lay 12 sheets for 9. Recorded as
attempt 6 on `page-count:041122-Account_Opening_Form`.

## 10. The instrument document: what a reader charges a declared row

To name the residual instead of guessing it, a synthetic three-table document was built and rendered
through Google this run (`gpage-local-pitchprobe16dec.pdf`, one page). Each table has four rows, one
short 7 pt line per cell, and nothing else.

| table | declared `w:trHeight` | cell `w:before` | Google row pitch |
|---|---:|---:|---:|
| A | 312 tw = 15.6 pt | 0 | **19.44 pt** |
| B | 400 tw = 20.0 pt | 0 | **20.25 pt** |
| C | 312 tw = 15.6 pt | 200 tw = 10.0 pt | **29.44 pt** |

What it establishes, read as differences rather than absolutes:

* **A cell's `w:before` is charged 1:1.** C - A = 10.00 pt for a 200 tw declaration, exactly. That is
  the assumption every `w:before` arm in this class rests on, and it holds.
* **A row is laid at `max(declaration, content)`, plus a small reader constant.** B (declaration-bound)
  sits 0.25 pt above its declaration; A (content-bound, because the probe's paragraph carries the
  template's own `w:after`) sits 3.84 pt above its declaration. So the constant is **~0.25 pt a row**,
  not 0.95, and the rest of the residual in §7 is *content the writer's model does not count* - in the
  probe, the paragraph's space-after.

So the target for a future arm is now a specific one: **the terms inside a cell that the writer
charges as neither `w:before` nor `w:line`.** That is a smaller and better-defined question than
"the reader adds something".

The probe is not a substitute for the corpus: it is a synthetic document with the template's default
paragraph style, and its absolutes are not the corpus's. The two differences above are what it was
built to measure.
