# The crossing-gap clamp cannot pay a page debt, and the auto rewrite's height is not its target

**16 Dec 2026 · fixer · slot claimed 14:55 IST · repo `CS` (kavopdf/app @ `60da6d48c`), engine in the
tree `19282927258e6ed6`.** Every number below was printed by a tool named beside it in this run.
Two arms were built, converted over all 244 documents, measured and reverted. Nothing is landed:
`git diff --stat` on the engine is empty and 0 of 244 `word/document.xml` differ from HEAD.

---

## 0. What was asked, and what the order allows

`gverify.py --report` at the start of the slot:

```
  244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
  refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
```

LibreOffice is at 0, Google at 9, so this is STAGE A and the only legal row is `[page-count]`. All
nine Google rows are `SKIPPED` at 5/5 attempts and `00_page_count` is `PARKED`, so this is a
re-opened look at the class, which is what the three earlier runs today were doing too.

The nine, read off `benchmarks/gverify/*.json` (`status == "page_count_refused"`):

| document | source | Google | LibreOffice (measured here) |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | 9 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 9 |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | 10 |
| 300_prescription_rx | 1 | 2 | 1 |
| 330_cad_drawing_sheet | 1 | 2 | 1 |
| eq-matrix-05 | 1 | 2 | 1 |
| itr-computation-with-slab-table | 1 | 2 | 1 |
| price-list-right-aligned-amounts | 1 | 2 | 1 |
| script-devanagari-heavy-08 | 1 | 2 | 1 |

The LibreOffice column is this run's own measurement (`soffice --headless --convert-to pdf` on the
tree's `.docx`, page count by PyMuPDF), not a store read. Six of the nine are one-page documents
that spill to a second sheet in Google only.

---

## 1. Arm 1 - the crossing-gap clamp. Built, measured, refuted.

**The arm.** In the rewrite pass, after `googleExtraTwSeen` is known: if
`writtenTw + googleExtraTwSeen > pageBudgetTw`, find the page's LAST **top-level** `w:p` (the scan
tracks `w:tbl` depth so a cell paragraph is never taken), reduce its `w:before` by at most the page's
own debt, and charge the reduction to `writtenTw` and `ctx.flowTw`. The subtraction is made on `pg`
itself, which is what `writtenTw = spacingTw(pg)` reads, so the two numbers cannot disagree.

**Why the last gap, and why not the model.** The block that crosses a flow page's sheet is normally
its last one, and it crosses by the page's own Google debt. Doing it on the XML rather than on the
writer's model is deliberate: `FINDINGS/SPACINGTW-DISAGREES-WITH-ITS-OWN-BYTES-16DEC-agent.md`
(today, earlier) measured four documents where the model's number and the bytes it wrote part
company at exactly this point.

**What the engine printed** (`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`, ConvertAll on each PDF):

```
300_prescription_rx              GAPCLAMP debt=1917 cut=0 written=16002 extra=2751 budget=16836
itr-computation-with-slab-table  GAPCLAMP debt= 803 cut=0 written=16773 extra= 866 budget=16836
330_cad_drawing_sheet            GAPCLAMP debt= 201 cut=0 written=11339 extra= 766 budget=11904
```

`cut=0` on all three. The reason is the page's own structure, read off the produced `.docx`:

```
300_prescription_rx top-level blocks: 5
   para  before=0      line=240    'SHRIRAM MULTISPECIALITY HOSPITAL...'
   para  before=0      line=240    'SHRIRAM MULTISPECIALITY HOSPITAL...'
   para  before=0      line=477    'Rx'
   TABLE
   para  before=168    line=240    'Advice:• Warm saline gargle thrice a day'
```

**The last top-level `w:before` on the page is 168 tw (8.4 pt). The page's debt is 1917 tw (95.85 pt).**
A clamp on the last gap can therefore pay 8.8 % of it, and the page is still over. The same holds on
`itr-computation-with-slab-table` (last gap 165 tw, debt 803) and `330_cad_drawing_sheet` (last gap 0,
debt 201). The claim the arm rests on - that the crossing amount IS one gap - is false on every
one-page refusal in the corpus.

**The full-payment rule.** Because a partial payment changes bytes and buys nothing, the clamp was
made to take only a gap that pays the debt whole (`clampCrossingGap(pg, debt, false)` prices it,
`true` takes it). Under that rule:

| measurement | value | tool |
|---|---|---|
| documents whose `word/document.xml` changed | **17 of 244** | sha256 over both builds |
| of the 9 Google refusals, how many changed | **0** | the same diff |
| LibreOffice page counts moved | **0 of 17** | `soffice` + PyMuPDF, source vs both legs |
| new LibreOffice refusals | **0** | the same |

The 17 are documents that already render at their source page count, so the clamp shaves a gap on
pages that were never over. Bytes change, no page moves, no refusal clears: a pure cost. Reverted.

---

## 2. Arm 2 - aim the auto rewrite one line inside the sheet. Refuted by the engine's own print.

**Where this came from.** On `300_prescription_rx` the auto rewrite lands the page and the model calls
it paid:

```
AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
AUTOPAGE-FINAL spacing=16400
```

16400 tw against a 16836 tw budget is **436 tw (21.8 pt) of slack**, and Google still renders two
pages. So the hypothesis was that the rewrite aims at the sheet's edge while Google charges one more
line box than the model, and that aiming one line inside (`googleLineExcessTw(9.5) = 211 tw`) would
clear it.

**The measurement kills it.** Same document, same build, with the reserve subtracted from
`ctx.budgetTw` in the auto construct:

```
AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
```

`auto=16664` — **identical, to the twip.** The auto construct's `pageBody()` does not shorten its
lines against `ctx.budgetTw`; the rewritten page's height is its own geometry. No target handed to
that call can move it, so the arm cannot exist in this form. 21 of 244 documents changed under it and
0 of the 9 refusals cleared. Reverted.

---

## 3. What the two refutations leave behind, as a number

Google's own export of the tree's `300_prescription_rx.docx`, measured this run through Drive
(upload → copy to Google Doc → export PDF → PyMuPDF), engine bytes identical to HEAD
(`sha256(word/document.xml)` compared, `True`):

```
google pages: 2
page 1  h=842.00  textchars=795  blocks=18  lowest_text=801.43  lowest_draw=803.41
page 2  h=842.00  textchars=146  blocks=2   lowest_text= 41.79
        page 2 text: 'Not valid for medico-legal purposes. Please carry this prescription to the
        pharmacy along with a photo ID. Medicines once sold are not returnable.'
```

The engine's model says the finished page is **16400 tw = 820.00 pt**. Google's page 1 ends its text
at **801.43 pt** and puts a two-line footer on page 2. So on this page:

* the model's final height (820.00 pt) is **inside** the 841.80 pt budget, with 21.8 pt to spare;
* Google needs the footer, which does not fit in the 40.57 pt left after 801.43 pt;
* the model is short by **at least 21.8 pt, and at least one line box (187.6 tw at 8.5 pt)** of what
  Google actually lays.

And the term that would have caught it is switched off before the page is judged: the auto construct
runs `ctx.googleExtraTw = 0;` and the `AUTOPAGE-FINAL` line is printed from that zeroed model. **The
rewritten page is measured by a model that has stopped counting the very excess it was rewritten
for.** That is why `AUTOPAGE-FINAL` can read 436 tw of slack on a page Google spills, and it is the
next arm this class needs: re-charge the rewritten page's Google excess from the string that is
actually written, before the page is called paid.

Stated as a falsifiable prediction, so the next run can refute it cheaply: if that re-charge is added,
`300_prescription_rx` should print an `AUTOPAGE-FINAL` above 16836 and go to the squeeze ladder, and
its Google page count should be measured to move from 2 to 1 or the arm should be dropped.

---

## 4. Not landed, and why that is the honest outcome

No patch was in hand that improves Google, so nothing was committed to the engine. The corpus was
converted three times (HEAD, arm 1, arm 1+2) and is back on the tree engine with 0 of 244
`word/document.xml` differing from HEAD. `regress.py --check` and the txt gate were not needed for a
change that does not exist, and no number in this file comes from a store read that this run did not
re-measure.

Google 9 refused, LibreOffice 0 refused, before and after. Stage A, unchanged.

---

## 5. Addendum - the crossing block on `300_prescription_rx` is located, and it is a `w:before`

Measured after the report was written, same run, same files.

The source page ends with a two-line footer drawn at a 9 pt pitch:

```
source p1  bottom=793.45  'Not valid for medico-legal purposes. Please carry this prescription to'
source p1  bottom=802.45  'pharmacy along with a photo ID. Medicines once sold are not returnable'
```

Google keeps those same two lines together and puts **both** on page 2, so the block that crosses is
this footer. In the tree's `.docx` its first line is one paragraph:

```
w:line=240  lineRule=auto  before=1371  sz=13 (6.5 pt)
text: 'Not valid for medico-legal purposes. Please carry this prescription to the'
```

`w:before="1371"` is **68.55 pt of space-before on the paragraph that crosses the sheet**, and Google
charges `w:before` **on top of** the line box rather than inside it - which is this engine's own
documented reader difference, written at `DocxWriter.spacing()`:

> THE PITCH BELONGS IN w:line, NOT IN w:before - GOOGLE CHARGES BOTH. ... Google Docs does not
> implement exact: it lays its own full line height and charges before on top, so the pitch becomes
> before + r*size.

So the named cause for this document is not a missing height term at all: **68.55 pt of the page's
height sits in a `w:before` on the block that crosses, and the page was not written in the
pitch-in-line construct.** That is the arm to measure next, and it is the same construct as the
`p2w.lineRule=auto` family already in the tree - scoped, this time, to the single page whose own model
says it is over, which is the scope the 15 Dec run did not have and the reason its document-wide form
was refused.

Prediction, so the next run can refute it in one render: converting that one paragraph's
`w:before="1371"` into its line box should take `300_prescription_rx` from 2 Google pages to 1, and
should move no LibreOffice page count, because LibreOffice already treats before as part of the pitch.
