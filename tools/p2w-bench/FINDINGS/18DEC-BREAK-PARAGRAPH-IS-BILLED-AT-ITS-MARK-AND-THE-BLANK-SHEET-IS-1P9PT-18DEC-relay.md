# 18 Dec relay — a page-break paragraph is billed at its MARK, not its run; and the blank sheet on 041122 is a 1.9 pt overflow, not a freed page

**Run:** relay fixer, 18 Dec 2026, 21:15 IST. Slot claimed at 21:15 on origin (`fixer claimed at 21:15`).
**Phase:** `fix`. **Stage A** — `gverify.py --report` on the tree engine `4c4ab5349244b4f2`:

    244 verified | 13 pass every check offered | 228 fail at least one | 3 refused (page count)
    refused (page count), both gates: google 3 of 244, libreoffice 0 of 244

So the only legal row was `[page-count]`, as `classpick.py` said in its own words.

Every Google number below is a Drive round trip on released bytes through `gpage-local.py`, control
and arm in the same pass. Every LibreOffice number is `soffice --headless` on the same bytes.

---

## 0. The three refusal numbers, re-measured by this run rather than quoted

| document | source | this run, own Drive render |
|---|---:|---:|
| 041122-Account_Opening_Form | 9 | **12** |
| Account_Opening_Form_Fillable_filled | 9 | **12** |
| Prakashan_Print_Fidelity_Handbook | 10 | **11** |

`gverify.py --report` and the live renderer agree on all three, and the control render of 041122
reproduced the store's 12 with last-page ink bottom 11.2 pt.

## 1. Attempt 184 — the page-break run's own size. REFUTED in both renderers.

`DocxWriter` writes each declared page break as its own paragraph whose **mark** declares `sz=2` and
`line=1 exact`, but whose **run** carries no `<w:rPr>`:

    <w:p><w:pPr>…<w:spacing w:line="1" w:lineRule="exact"/>…<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>
         <w:r><w:br w:type="page"/></w:r></w:p>

The run therefore inherits `docDefaults` (Calibri 11 pt). That is the identical shape to the anchor
carrier defect — a run that inherits 11 pt inside a paragraph that declares 1 pt — which Google was
measured to bill at 13.44 pt per paragraph (`FINDINGS/18DEC-EQ-MATRIX-SECOND-SHEET-agent.md`).

`FINDINGS/patches/charge-break-runs-REFUTED-18DEC-relay.py` gives that run the mark's own `sz`.
It touches **18 documents, 47 paragraphs** in the corpus (8 on 041122, 8 on Fillable, 9 on Prakashan).

    document                                  Google HEAD   Google arm   LibreOffice HEAD / arm
    041122-Account_Opening_Form                   12           12             9 / 9
    Account_Opening_Form_Fillable_filled          12           12             9 / 9
    Prakashan_Print_Fidelity_Handbook             11           11            10 / 10

**Nothing moved, in either renderer.** So the 13.44 pt per carrier does **not** transfer to a
`w:br` run: Google bills a break-only paragraph at its **paragraph mark**, which already declares
1 pt. The eight breaks on 041122 cost it nothing and are not a lever. This is a refutation that
saves the next run an hour.

## 2. Attempt 185 — the anchor charge plus the break charge. 12 → 11, and the census names what is left.

Rebuilt the reverted `7b38fcc0f` construct as a post-write pass (sz=2 on all 2 653 anchor runs of
041122 / 2 656 of Fillable) **on top of** the break charge. Control 12 pages in the same pass:

    041122-Account_Opening_Form            12 -> 11    lastpage_ink_bottom 769.7 pt
    Account_Opening_Form_Fillable_filled   12 -> 11    lastpage_ink_bottom 769.7 pt

This reproduces the reverted arm exactly, which is the point: the construct is real and repeatable.

### The census of the 11-page export (PyMuPDF, Google's own export)

    041122                        words  ink_bottom  images  drawings
    p1                              681      639.2      647       186
    p2                              595      651.6      559        43
    p3                               99      368.4      419        28
    p4                              577      621.9      232        45
    p5                             1812      264.4       55         1
    p6                             1635      216.5       26         1
    p7                              483      686.6        0        28
    p8                              523      478.9       26         8
    p9                              579      843.9        9        45   <- 842.0 pt sheet, 1.9 pt OVER
    p10                               0       11.2        0         1   <- BLANK
    p11                             125      769.7      680       142   <- the panel, whole

**Page 9 misses the sheet by 1.9 pt.** It overflows, so the break-only paragraph that ends it is
stranded on p10, the break then pushes the panel to p11, and p10 is left with nothing on it. That is
the "blank sheet the arm created" the 18 Dec row-bucket finding named as the next arm on this pair —
and it is not a freed page at all, it is **19 twips of overflow** on one page. A construct that
takes 2 pt off page 9's flow collapses p10 and puts the panel on p10: 10 pages.

### What this run tried to take that 2 pt with, and why it did not

`FINDINGS/patches/`-adjacent probe: fold each page-anchored `wrapNone` `behindDoc` carrier paragraph
into an adjacent text paragraph, since a page-anchored shape takes no room in the flow and its host
paragraph is an artefact of the writer. Measured on the document's own XML: **1 carrier per document
has a text-bearing neighbour** — the rest sit beside `w:tbl` blocks, so the fold reaches 1.2 pt of
the 1.9 pt needed and is not worth a Drive round trip. Not measured in Google for that reason.

## 3. Why the 11-page arm still does not land — and it is not the page count

Two independent blockers, both measured, neither of them new but both confirmed here:

1. **It buys 11, and the source is 9.** Two sheets remain, and §2 names only one of them.
2. **The anchor charge costs 8 documents one check each** (`59_shape_anchor` on
   `312_affidavit_stamp_paper`, `333_datasheet_spec_tables`, `342_packing_list`,
   `373_leave_application_form`, `390_wide_data_appendix`; `46_text_crossing_rule` on
   `44_coloured_underlined_hyperlinks`; `44_header_footer` on `59_landscape_mixed_portrait`;
   `25_invisible_text` on `script-devanagari-heavy-08`), measured 18 Dec on `7b38fcc0f`.

`regress.py --check`'s rule is that no document may get worse, so a construct that clears nothing and
costs eight documents cannot land. **The anchor charge is therefore not a route to Stage A at all**,
and the next run should not re-derive it: it is measured, it is repeatable, and it is unlandable.

## 4. What would prove this wrong

1. A Google render of the §2 arm on a document whose page 9 is 5 pt UNDER the sheet and still yields
   a blank page — that would mean the blank sheet is not the 1.9 pt overflow.
2. A Google render of 041122 at 10 pages with page 9 still at 843.9 pt — that would mean the panel
   sheet and the blank sheet are the same sheet and the arithmetic above is off by one.

## 5. Where the three refusals stand at the end of this run

    document                                  source  Google  LibreOffice   best measured
    041122-Account_Opening_Form                  9      12        9           11  (anchor charge)
    Account_Opening_Form_Fillable_filled         9      12        9           11  (anchor charge)
    Prakashan_Print_Fidelity_Handbook           10      11       10           11  (no lever)

Google refused **3**, LibreOffice refused **0** — unchanged. Two attempts recorded (184, 185), both
`reverted`, both with a measured reason.
