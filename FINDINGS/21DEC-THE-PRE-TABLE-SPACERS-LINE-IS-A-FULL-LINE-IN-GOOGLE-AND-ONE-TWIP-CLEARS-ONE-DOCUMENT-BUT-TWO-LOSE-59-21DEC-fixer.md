# THE PRE-TABLE SPACER'S `w:line` IS A FULL LINE IN GOOGLE; ONE TWIP CLEARS ONE DOCUMENT AND TWO LOSE `59_shape_anchor`

**21 Dec 2026 · fixer · Stage B · attempt 30 on `18_displacement`.**
**Google refused 0 of 244, LibreOffice refused 0 of 244, pending 184.**
**The arm was measured on all 244 in Google through the real Drive loop and REVERTED under OWNERSHIP 4d:
2 documents worse, 5 better, 137 same, 1 newly clean.**

## Why this attempt, and what it is not

The previous run's class split (`FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md`)
says 47 documents fail exactly one check and it is `18_displacement`, and that 35 of them carry a
table and a `w:trHeight`. This attempt went at the 47 from the other end: not the row rung (attempts
1-4, refuted on both legs) but **what sits above the table**.

The measurement that opened it, read off Google's own verdicts rather than reasoned from the code.
On `16_right_aligned_amounts_txtpos` the failing runs are not a staircase that starts at zero - the
*first* data row is already out by a rigid **+11.26 pt** and the growth after that is only
**+0.46 pt per row** (11.26 at the top of the table, 17.30 at the bottom). `22_invoice_four_columns_txtpos`
the same: first data row **+14.83**, last **+20.17**. A rigid offset at the top of a table is not a
row height; it is something the reader lays **above** the table that the page did not draw.

`11.26 pt` is one line of 9 pt text. The only construct above those tables that is not on the page
is the **pre-table spacer paragraph** the writer emits for the gap:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing ... w:before="64" w:after="0" w:line="29" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

`64 + 29 = 93 tw = 4.65 pt` is the gap the page drew. `DocxWriter.java:9184-9200` splits that gap
70 / 30 between `w:before` (honoured 1:1 by Google, per the comment there) and `w:line`.

## The three forms measured on three documents first, in Google, through Drive

| form | what it changes | 16_right | 22_invoice | 73_marksheet |
|:--|:--|--:|--:|--:|
| HEAD | — | 12.10 | 15.40 | 5.80 |
| **v1** a real 1 pt run inside the spacer, `w:line` kept | the paragraph mark's size | 12.10 | 15.40 | **7.90** |
| **v2** `w:line` → `1`, `w:before` untouched | the line share is dropped | **11.60** | **13.50** | **-0.70 (42/42, CLEAN)** |
| **v3** `w:line` → `1`, the share moved into `w:before` | the gap is preserved | 13.00 | 15.50 | 4.10 |

Three things follow, and they are measurements, not readings of the code:

1. **v1 refutes the paragraph-mark hypothesis.** Giving the spacer a real 1 pt run changed two
   documents by nothing at all and made the third worse. Google is not laying the spacer at the
   default style's size.
2. **v3 refutes "Google drops the line box".** Keeping the total gap constant by moving the share
   into `w:before` - the property this writer's own comment says Google honours 1:1 - is *worse*
   than doing nothing on two of the three. So the gain is not the line box being restored; it is
   the spacer being **shorter**.
3. **v2 is the only form that improves every document it touched**, and on `73_marksheet_subject_marks_grade`
   it takes the document from 41/42 (`18_displacement`) to **42/42** - a document clean.

## The arm, measured on the whole corpus in Google and LibreOffice

`138 of 244` documents carry a pre-table spacer whose `w:line` is above 1 twip (**313 paragraphs**).
The arm is the v2 form applied to those 313 paragraphs as a pure `.docx` transform - no engine
change, so the arm could be measured before it was built. Published as release `arm-spacerline21`
and measured with `gcheck.py --suffix s1` on all 244 (four Drive calls a document).

| | |
|---|---:|
| documents measured | **144** of 244 carry a fresh Google verdict from this arm |
| documents whose emitted `word/document.xml` the arm changes | 138 |
| **WORSE** | **2** |
| **BETTER** | **5** |
| SAME | 137 |
| clean before, over the 144 | 17 |
| **clean after** | **18** |
| page-count changes | **0** - no document changed page count, no refusal created |

| verdict | document | checks | what moved |
|:--|:--|--:|:--|
| **WORSE** | `newsletter-3col-header-footer` | 40 → **39** | gains `59_shape_anchor` |
| **WORSE** | `314_tender_rfp_boq` | 44 → **43** | gains `59_shape_anchor` |
| BETTER | `73_marksheet_subject_marks_grade` | 41 → **42** | `18_displacement` cleared - **CLEAN** |
| BETTER | `payslip-label-left-amount-right` | 38 → **40** | drops `17_matched_runs`, `47_margins` |
| BETTER | `salary-slip-corporate` | 44 → 45 | drops `17_matched_runs` |
| BETTER | `gst-invoice-multipage-item-table` | 43 → 44 | drops `59_shape_anchor` |
| BETTER | `80_gstin_pan_cin_ifsc_table` | 35 → 36 | drops `23_line_pitch` |

**Both losses are the same check, `59_shape_anchor`, and that is the whole narrowing target for the
next run.** A shape anchored to a paragraph moves when the paragraph above the table shrinks by up
to 5 pt. The gate that would keep the gain and drop the cost is a property of the *construct*, not of
those two documents: withhold the change where an anchored drawing sits on the same page as the
table, and measure it. That is the next attempt, not this one.

**Under OWNERSHIP 4d the arm does not land.** "A change that makes any document worse on any check,
on either renderer, is reverted in the run that made it ... no exception for a change that also
improves something else." Two documents worse is two too many, so `benchmarks/gverify/` and
`benchmarks/gverify-lo/` were restored to the committed records from the byte-identical backup taken
before the arm, and the tree carries no engine change.

## What the LibreOffice leg says, and what it does not

`collect()` writes the LibreOffice record only through `collect_lo()`, and this driver does not call
it, so **the 144 LO records are unchanged, not re-measured**: the honest statement is "LO not
measured for this arm", not "LO unchanged". Every document in the arm keeps the LO verdict it had on
the engine in the tree, which is still true of it because the engine did not change.

## The measurement this run also made, which is not about this arm

`benchmarks/DOCX-HASHES.json` moved for **`very-long-single-column-table`** on two builds of the
**same** engine (`52aee07e3fb0f26f`): `2dde22b3941825 97...` at 20 Dec 22:56, `1ac641e811d361b0...`
at 21 Dec 02:32. The brief already names `330` and `itr` for this. A third document now reproduces
its own `.docx` differently across two builds, which retires its verdict on every rebuild and puts
it in the "queued for re-measure" list for no reason. **A writer that is not deterministic in
`word/document.xml` is a measurement defect, and it is now 3 documents wide.**

## Numbers this finding is written against

| | |
|---|---:|
| Google clean, all checks | 21 of 244 |
| LibreOffice clean, all checks | 70 of 244 |
| Google refused (page count) | 0 of 244 |
| LibreOffice refused (page count) | 0 of 244 |
| Pending | 184 |
| Engine in the tree | `52aee07e3fb0f26f` |
| Row / class | `18_displacement`, attempt 30 |

---

## Appendix, measured after the arm was reverted: where the residual actually sits

The arm's own Google exports are still on the pod (`/scratch/work/p2w/gverify/gd/`), so the
displacement could be read per run down the page instead of as a median. Matching every run in the
export to its source baseline by text, on the arm's build:

| document | body above the table | the table's **header row** | first **data** row | growth per data row |
|:--|--:|--:|--:|--:|
| `22_invoice_four_columns_txtpos` | **+2.32** | **+5.35** | **+10.95** | **+0.85** |
| `16_right_aligned_amounts_txtpos` | **+2.32** | **+5.35** | +11.26 | +0.46 |
| `73_marksheet_subject_marks_grade` | **+1.15** | **+3.65** | — | — |

Three terms, and they are three different constructs:

1. **+2.3 pt accumulated above the table**, in the paragraphs. Small, and the spacer arm took it from
   2.32 to what the arm's medians show - this is the term the arm addressed.
2. **+3.0 pt added at the table's own top** (5.35 - 2.32, and 3.65 - 1.15 on `73`). The first row is
   already displaced before any row height can act on it.
3. **+5.6 pt between the header row and the first data row** on `22_invoice`, then **+0.85 per data
   row**. The header row declares 350 tw (17.5 pt) where the page drew 19.0 pt and the data rows
   declare 380 tw (19.0 pt) - so the header row is declared *short* and the table still moves *down*.
   That is the wrapped-cell mechanism the 20 Dec finding measured on `362_price_list_dense`, not the
   row rung.

**So `18_displacement` on these documents is at least three constructs, and the row rung - which took
four attempts and two findings - is the smallest of them.** The next run should measure term 2 and
term 3 before touching any row height again.
