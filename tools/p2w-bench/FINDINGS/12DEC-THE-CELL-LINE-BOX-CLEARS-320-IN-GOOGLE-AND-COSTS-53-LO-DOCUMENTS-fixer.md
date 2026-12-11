# The cell line box: two arms measured, one clears a Google refusal, both pay the LibreOffice corpus

**12 Dec 2026 · fixer slot 22:55 IST · STAGE A · `[page-count]`**

## The numbers this run started on, read from the tools

```
gverify.py --report  : 124 verified | 5 pass every check | 112 fail | 7 refused (page count)
gverify.py --matrix  : LibreOffice 66 of 221 pass | Google 13 of 221
pending.py           : PENDING (234) - 190 closeable by a patch, 38 blocked on a Google measurement
classpick.py         : PENDING FIRST: 56 item(s)
LibreOffice refusals : 7  (benchmarks/gverify-lo/*.json, status page_count_refused, engine fd52b320)
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.

**The 7 Google refusals, all on the tree engine `fd52b32025558764`** (`pages` rendered / `want`
in the source):

| document | render / source |
|:--|--:|
| `041122-Account_Opening_Form` | 12 / 9 |
| `Account_Opening_Form_Fillable_filled` | 12 / 9 |
| `Prakashan_Print_Fidelity_Handbook` | 13 / 10 |
| `59_landscape_mixed_portrait` | 3 / 2 |
| `300_prescription_rx` | 2 / 1 |
| `320_balance_sheet_statutory` | 2 / 1 |
| `330_cad_drawing_sheet` | 2 / 1 |

The 7 LibreOffice refusals are a different set: `newspaper-2col-fullwidth-headline`,
`legal-indian-court-03`, `newsletter-3col-header-footer`, `78_mixed_english_devanagari_line`,
`script-tamil-01`, plus the two `Account_Opening_Form` documents. Only two documents are refused
by both renderers.

## What was already known

`11DEC-THE-CELL-LINE-BOX-CLEARS-5-OF-13-GOOGLE-REFUSALS-AND-COSTS-24-LO-DOCUMENTS-agent.md` measured
that the cell line box is the mechanism and that every form of the transform tried that day paid in
LibreOffice. This run asked the question that finding left open: **can the same Google saving be had
without moving the LibreOffice leg at all**, by changing only what Google reads.

## The measurement that decides it, before any code

`-Dp2w.debugBudget=1` on `300_prescription_rx`, engine `fd52b320`:

```
BUDGET written=16002 flow=16071 extra=2751 pinned=927 cellGrow=1535 budget=16836
300_prescription_rx	pages=1	paragraphs=13
```

16002 + 2751 + 927 = 19680 against a 16836 budget, so the page rewrite fires. Confirmed in the bytes:
the FLOW paragraphs on that page are `w:line="240" w:lineRule="auto"` (the construct that landed as
`656a096d9`) and **every CELL paragraph is still `w:line="10" w:lineRule="exact"`** - the hairline.
The cell is the unpaid term, exactly as the 11 Dec finding said, and it is unpaid because the two
cell call sites read `autoCellBoxes()` (a document-wide `-Dp2w.lineRule=auto` switch) and not
`ctx.autoPage` (this page overruns).

## Arm A - the auto box, scoped to the rewritten page. REFUTED on the LibreOffice leg.

`spacing(cellBefore, cellBox, size, autoCellBoxes() || ctx.autoPage, false)` at `DocxWriter.java:9121`
and the same flag threaded into `cellParaXml` at `:9426`. This is the 11 Dec arm 1 construct, now
scoped to the page the rewrite touches instead of the whole document.

Live LibreOffice page counts, source vs arm, on all 7 Google-refused documents (LibreOffice render of
the arm's own `.docx`, `soffice --convert-to pdf`):

| document | source | HEAD | arm A |
|:--|--:|--:|--:|
| `300_prescription_rx` | 1 | 1 | **2** |
| `041122-Account_Opening_Form` | 9 | 10 | 10 |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | 10 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | **11** |

Two documents that were **not** refused in LibreOffice become refused, and two already-refused ones
go one page further from their source. Scoping the construct to the page does not rescue it: the
cell's box is also the cell's fill against its row, so a natural box eats the row's spare height and
the page grows.

A spacer cell makes it worse and is worth recording: `300_prescription_rx` carries cells with
`w:before="0" w:line="1"`, one-twip spacers. The auto construct replaces each with a full 1.15 em box
- 9.2 pt on an 8 pt run - and the auto branch's floor at zero is what does it. Guarding that
(`if before + line - box < 0 keep exact`) took the LibreOffice render from 2 pages back to... 2 pages,
so the spacers were 4 of the cells and the rest of the growth is real.

## Arm B - the pitch in `w:line`, `w:before` at zero. Clears a Google refusal, costs 53 LO documents.

The same two call sites, but the construct is the one the engine already carries as
`-Dp2w.pitchinline=1`: `w:before="0" w:line="<before+line>" w:lineRule="exact"`. LibreOffice honours
`exact`, so its advance is `before' + line'` = the pitch the page drew. Google ignores `exact` and
charges `before'` plus its own line box, and `before'` is now zero - the pitch it cannot see is the
pitch it cannot charge.

**LibreOffice page counts, all 7 documents, arm B against HEAD - identical on every one:**

| document | source | HEAD | arm B |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | 9 | 10 | 10 |
| `300_prescription_rx` | 1 | 1 | 1 |
| `320_balance_sheet_statutory` | 1 | 1 | 1 |
| `330_cad_drawing_sheet` | 1 | 1 | 1 |
| `59_landscape_mixed_portrait` | 2 | 2 | 2 |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | 10 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 10 |

**Google, measured live through Drive** (upload -> `GOOGLEDRIVE_CREATE_FILE` with
`mimeType=application/vnd.google-apps.document` -> export PDF -> count pages), on the three
one-page-source refusals:

| document | source | HEAD (recorded) | arm B (live render) |
|:--|--:|--:|--:|
| `320_balance_sheet_statutory` | 1 | 2 refused | **1 - CLEARED** |
| `300_prescription_rx` | 1 | 2 refused | 2 - still refused |
| `330_cad_drawing_sheet` | 1 | 2 refused | 2 - still refused |

So the arm clears a real Google refusal and leaves every LibreOffice page count where it was. On the
two legs that STAGE A is about, it is the first cell construct in this repository that does that.

**And then the gate refuses it, correctly.** Full corpus, 244 converted, 243 scored on engine
`00b124ac15d6e611`:

```
rank.py           : REGRESSION: 19 document(s) worse than baseline
                    electricity-bill 28.83 -> 49.59, mutual-fund-statement 19.50 -> 39.26,
                    mobile-bill 29.56 -> 47.14, purchase-order 18.44 -> 32.73, ...
regress.py --check: 53 document(s) move the debt and are NOT justified in this commit
                    03_stamp_vertical_90deg     22.80 -> 27.50
                    23_timetable_grid_txtpos    10.51 -> 23.16
                    10_stamp_as_image           15.76 -> 22.87
                    29_dot_leaders_txtpos        0.00 -> 4.76   JOINED
                    ... and 49 more
```

The reason is arithmetic and it is the same term the 11 Dec finding named: LibreOffice places the
baseline at `before + 0.8 * line` (the engine's own `LINE_BASE`, `DocxWriter.java:364`). Moving the
pitch into `line` and zeroing `before` keeps the ADVANCE and moves the BASELINE by `0.8 * before` -
7.6 pt on a 9.5 pt gap. The page count survives; the pixels do not.

**Both arms are reverted. The patch is preserved as
`PATCHES/12DEC-CELL-INLINE-ARM-REFUTED-ON-THE-LO-LEG.patch`** - 84 lines, builds, and the numbers
above are its own.

## What is now true, and what the next arm must satisfy

* The cell line box is the unpaid term on the rewritten page, and it is unpaid because the two cell
  call sites read a document-wide switch instead of the page flag. That is verified, not reasoned.
* Under LibreOffice's exact model, `(before, line)` is the ONLY freedom a paragraph has: advance =
  `before + line`, baseline = `before + 0.8 * line`. Any construct that keeps the advance and moves
  the baseline is a pixel cost on every document the arm touches; any construct that keeps the
  baseline is the identity. **There is no third option inside the paragraph.** That is why both arms
  fail, and it rules out the whole family of "rewrite the cell's spacing" attempts.
* What is left is a construct that changes the pitch LO and Google disagree about WITHOUT touching
  the paragraph: the row. `w:trHeight hRule="exact"` is honoured by both readers and clips what a row
  cannot hold; `hRule="atLeast"` (what the engine writes) lets Google's taller box push the row and
  the page. **That is the next arm, and it is the only one left that can clear a Google refusal
  without moving a LibreOffice baseline.** It must be measured against the same 7 documents and the
  same 53-document debt list.
* A second, separate defect is visible in the same renders and is not the cell box: on
  `300_prescription_rx` the Google surplus page holds exactly the two-line disclaimer footer, and the
  LibreOffice render of the same bytes has that footer at y=822.6 with 20 pt to spare. The
  paragraph's position is carried by `w:before`, so the two renderers disagree by the height of the
  block above it, not by the cell pitch.

## What would prove this wrong

A construct that keeps `before + 0.8 * line` identical for every paragraph AND makes Google lay less
than `before + its own line box`. If the row arm cannot do it, the refusal has to be paid by the
page: a real footer part, or a section-level scale - both of which move bytes LO reads, and both of
which must then be measured on the same 244-document corpus before anything lands.
