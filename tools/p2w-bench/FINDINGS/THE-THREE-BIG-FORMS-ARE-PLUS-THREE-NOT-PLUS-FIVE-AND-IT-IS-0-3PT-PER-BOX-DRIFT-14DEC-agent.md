# Why the three form/handbook documents carry surplus sheets in Google Docs

Measured 14 Dec 2026 on a clean tree (`git clone --depth 1` of kavopdf/app), engine built with
`tools/p2w-bench/build-engine.sh`, corpus PDFs taken from the clone
(`benchmarks/realworld/041122-Account_Opening_Form.pdf`,
`benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf`,
`benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf`).
No Drive upload was run (task constraint), so every Google number below is either (a) a number the
repo already measured, quoted with its date, or (b) modelled from a measured constraint and labelled
"modelled".

## 0. The premise needs one correction before the numbers mean anything

The 14 / 14 / 19 are the **store's stale `pages_previous`**, not a measurement. The three records
say so themselves:

    benchmarks/gverify/041122-Account_Opening_Form.json        pages=12  pages_previous=14  want=9
    benchmarks/gverify/Account_Opening_Form_Fillable_filled.json pages=12 pages_previous=14  want=9
    benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json  pages=13  pages_previous=19  want=10

`FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md` §"The store
disagrees with the renders on three documents" measured all three fresh on 13 Dec and got
**12 / 12 / 13**, and names the cause: `refresh-google.py` resolves an upload by name and takes
`fs[0]`, and the staging folder is never emptied, so a re-render can measure an older upload.

So the real surplus is **+3 / +3 / +3**, not +5 / +5 / +9, and every number in this report is measured
on the docx the current tree writes. Its Prakashan `word/document.xml` md5 is
`036d731247242c7f0503c8fadd123ae4` — the clean-tree hash named in the task. (The
release-cache hash `a332e480…` is not in the clone; `benchmarks/gv-auto/` holds a third artefact,
`997536d4…`, which LibreOffice renders at 11 pages, not 10 — so it is not the docx behind the
10/10/10 leg either.)

LibreOffice on the clean-tree docx reproduces the stated LO leg exactly: **10 / 10 / 10**.

## 1. What the engine's docx actually is (this decides everything below)

Identical shape for all three documents, measured from `word/document.xml`:

| property | 041122 | Fillable | Prakashan |
|:--|--:|--:|--:|
| `w:br w:type="page"` breaks in body | 8 | 8 | 9 |
| ⇒ sections (= source pages) | 9 | 9 | 10 |
| `w:pgSz` | 11906×16838 tw | 11906×16838 tw | 11906×16838 tw |
| `w:pgMar` top/right/bottom/left | 0/0/0/0 | 0/0/0/0 | 0/0/0/0 |
| footer parts (`word/footer*.xml`, `footerReference`) | **none** | **none** | **none** |
| `wp:anchor` drawings | 2653 | 2656 | 502 |
| `wp:inline` drawings | 0 | 0 | 0 |
| of those, extent > 400 pt tall (full-sheet) | 18 | 18 | 0 |
| paragraphs with `w:line="1" w:lineRule="exact"` (0.05 pt box) | 777 | 774 | 403 |
| …of which inside table cells | 568 | 563 | 9 |
| body text run size (`w:sz`) | 2 (1 pt) | 2 (1 pt) | mixed (1 pt layer + real text) |

Two consequences that the earlier finding (`00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md`) did not
have, because it measured an older docx:

1. **The writer now emits an explicit page break at every source page boundary** (it used to emit
   none). Verified: each section's text matches one source page at 73–100 % shingle overlap and no
   other (sec1→src p1 … sec9→src p9 for 041122; sec1→src p1 … sec10→src p10 for Prakashan). Every
   section's last block is that source page's own last block (the printed page number `1`…`9`, or the
   running foot `27 November 2026 ·11:42 IST`).
2. **The 2,653 "drawings" are anchored, `behindDoc="1"`, `relativeFrom="page"`, `wrapNone`** — page
   furniture, not flow objects. In LibreOffice they cost zero flow, which is why LO is 10 pages and
   not 36.
3. **The text layer is 1 pt (`w:sz w:val="2"`) sitting in paragraphs whose whole line box is
   declared `w:line="1" w:lineRule="exact"` = 0.05 pt.** Vertical position comes from
   `w:spacing w:before`, not from the line box. There are 777 / 774 / 403 of these boxes, and they
   are the only thing in the flow that can grow.

## 2. Per-document page tables

`ink end` = lowest **text** ink on that sheet (drawings excluded — a full-sheet border sits at the
paper edge on every page of 041122 and Prakashan and would read 841.9 for everything).
`room` = 841.9 − ink end. Source room is negative where the printed page number sits below the sheet.

### 2.1 041122-Account_Opening_Form — source 9, LO 10, Google 12

| sheet | source page: ink end (room) | docx section: body paras / table rows / anchors | LO sheet, ink end (room) | block that ends the sheet | 0.05 pt boxes on it |
|--:|:--|:--|:--|:--|--:|
| 1 | p1 843.4 (−1.5) | sec1 83 p / 7 r / 647 a (2 full-sheet) | LO p1 260.3 (581.7) | page number `1`, 1 pt | 166 |
| 2 | p2 843.4 (−1.5) | sec2 55 / 5 / 559 (2) | LO p2 338.5 (503.5) | page number `2` | 28 |
| 3 | p3 843.4 (−1.5) | sec3 135 / 6 / 419 (1) | LO p3 **839.1 (2.9)** | `c) Master` + page number `3` | **157** |
| 4 | p4 843.4 (−1.5) | sec4 63 / 4 / 232 (2) | LO p4 641.7 (200.3) | page number `4` | 36 |
| 5 | p5 843.4 (−1.5) | sec5 92 / 0 / 55 (2) | LO p5 120.7 (721.3) | page number `5` | 1 |
| 6 | p6 843.4 (−1.3) | sec6 77 / 0 / 26 (2) | LO p6 102.5 (739.5) | page number `6` | 1 |
| 7 | p7 843.4 (−1.3) | sec7 3 / **24** / 26 (3) | LO p7 747.1 (94.9) **and** p8 325.6 (516.4) | 24-row table tail, then page number `7` | 43 |
| 8 | p8 843.4 (−1.3) | sec8 5 / **33** / 9 (2) | LO p9 800.4 (**41.6**) | page number `8` | **152** |
| 9 | p9 843.4 (−1.3) | sec9 69 / 9 / 680 (2) | LO p10 **839.1 (2.9)** | `Tax Identification number…` + page number `9` | **193** |
| 10 | — | sec7 second sheet (already in LO) | LO p8 | — | — |
| 11, 12 | — | modelled: second sheets of sec3, sec8, sec9 | — | — | — |

Google's own measurement of this document: **12 sheets**, and the last sheet carries **1.1 pt of
text** (`Gtot 9262.0 = 11×841.9 + 1.1`, from the 13 Dec refusal map). One 1 pt text line = 1.1 pt.
So Google's 12th sheet holds one 1 pt line and nothing else.

### 2.2 Account_Opening_Form_Fillable_filled — source 9, LO 10, Google 12

Same 9 sections, same anchors (2,656), same table structure; the differences from 041122 are sec1's
12 table rows instead of 7 (its 1 pt layer reaches 408.5 instead of 260.3) and 163 boxes instead of
166. Every other sheet is identical to 2.1 to 0.1 pt.

| sheet | source | docx section | LO sheet, ink end (room) | block that ends it | 0.05 pt boxes |
|--:|:--|:--|:--|:--|--:|
| 1 | p1 843.4 (−1.5) | sec1 79 p / 12 r / 650 a | LO p1 408.5 (433.5) | page number `1` | 163 |
| 2 | p2 | sec2 55 / 5 / 559 | LO p2 338.5 (503.5) | `2` | 28 |
| 3 | p3 | sec3 135 / 6 / 419 | LO p3 **839.1 (2.9)** | `c) Master` + `3` | **157** |
| 4 | p4 | sec4 63 / 4 / 232 | LO p4 641.7 (200.3) | `4` | 36 |
| 5 | p5 | sec5 92 / 0 / 55 | LO p5 120.7 (721.3) | `5` | 1 |
| 6 | p6 | sec6 77 / 0 / 26 | LO p6 102.5 (739.5) | `6` | 1 |
| 7 | p7 | sec7 3 / 24 / 26 | LO p7 747.1 (94.9) + p8 325.6 | table tail + `7` | 43 |
| 8 | p8 | sec8 5 / 33 / 9 | LO p9 800.4 (**41.6**) | `8` | **152** |
| 9 | p9 | sec9 69 / 9 / 680 | LO p10 **839.1 (2.9)** | tax block + `9` | **193** |
| 10 | — | sec7 second sheet | LO p8 | — | — |
| 11, 12 | — | modelled: second sheets of sec3, sec8, sec9 | — | — | — |

Google measured 13 Dec: **12 sheets, last sheet 1.1 pt of text** — the same shape as 041122.

### 2.3 Prakashan_Print_Fidelity_Handbook — source 10, LO 10, Google 13

| sheet | source page: ink end (room) | docx section: paras / rows / anchors | LO sheet, ink end (room) | block that ends the sheet | 0.05 pt boxes |
|--:|:--|:--|:--|:--|--:|
| 1 | p1 759.7 (82.2) | sec1 44 / 4 / 56 | LO p1 759.0 (**83.0**) | `PFS-2026-ED1 · 10 pages · Edition 1.0` | 35 |
| 2 | p2 828.2 (13.7) | sec2 121 / 2 / 123 | LO p2 827.4 (**14.6**) | foot `27 November 2026 ·11:42 IST` | **116** |
| 3 | p3 828.2 (13.7) | sec3 89 / 0 / 97 | LO p3 827.4 (**14.6**) | foot | **80** |
| 4 | p4 828.2 (13.7) | sec4 30 / 5 / 37 | LO p4 827.4 (**14.6**) | foot | 24 |
| 5 | p5 828.2 (13.7) | sec5 26 / 24 / 30 | LO p5 827.4 (**14.6**) | `Carried forward ₹ 1,24,80,600` + foot | 23 |
| 6 | p6 828.2 (13.7) | sec6 73 / 0 / 81 | LO p6 827.4 (**14.6**) | foot | **68** |
| 7 | p7 828.2 (13.7) | sec7 48 / 3 / 17 | LO p7 811.6 (30.4) | `7 / 10 27 November…` | 12 |
| 8 | p8 828.2 (13.7) | sec8 12 / 15 / 9 | LO p8 790.3 (51.7) | `8 / 10 27 November…` | 1 |
| 9 | p9 828.2 (13.7) | sec9 19 / 1 / 11 | LO p9 655.9 (186.1) | `9 / 10 27 November…` | 7 |
| 10 | p10 828.2 (13.7) | sec10 45 / 18 / 41 | LO p10 827.4 (**14.6**) | `10 / 10 27 November…` | **37** |
| 11, 12, 13 | — | modelled: second sheets of sec2, sec3, sec6 | — | — | — |

Google measured 13 Dec: **13 sheets, last sheet 46.4 pt of text** (`Gtot 10149.2 = 12×841.9 + 46.4`)
— about three lines of 8 pt foot text, not one 1 pt line. Note every one of the ten sections ends
within **14.6 pt** of the paper, so *any* per-line charge overflows *some* section; the question is
only how many.

## 3. The mechanism, one candidate at a time, each killed or kept by a measurement

I ran five renders of the same docx through LibreOffice, changing one construct at a time. LO is the
only renderer here that honours `w:lineRule="exact"`, so a change that moves LO's page count is a
change in the construct that carries the surplus.

| build | 041122 | Fillable | Prakashan |
|:--|--:|--:|--:|
| docx as the engine writes it | 10 | 10 | 10 |
| **(e) emulation**: every `exact` box < 12 pt rewritten to `auto` 240 — this is what Google does in its own re-export of the file | **10** | **10** | **13** |
| **(b) test**: all 25 / 27 / 13 empty body paragraphs **and** all 4 / 4 / 1 empty table rows deleted | 10 | 10 | 10 |
| **(c) test**: all 2 653 / 2 656 / 502 anchors converted to `wp:inline` | **36** | — | 13 |
| **(c) test**: only the 18 full-sheet anchors converted to inline (041122) | **27** | — | — |
| **(c) test**: one full-sheet anchor converted to inline (041122) | **12** | — | — |

### (a) a hard page break landing in the wrong place — REFUTED
The writer emits 8 / 8 / 9 breaks and they sit exactly on the source page boundaries: each of the
9 / 9 / 10 sections matches exactly one source page (73–100 % shingle overlap, no second match), and
each section's last block is that source page's own last block — the printed page number `1`…`9` on
041122, the running foot `n / 10 27 November 2026 ·11:42 IST` on Prakashan. A misplaced break would
show as content on the wrong sheet; LibreOffice's sheets map 1:1 onto the source pages instead. The
surplus sheets are *inside* a section, not between two of them.

### (b) an empty paragraph or an empty table row — REFUTED BY DELETION
There are 25 / 27 / 13 empty body paragraphs and 4 / 4 / 1 empty table rows. Deleting every one of
them leaves LibreOffice at **10 / 10 / 10** — not one sheet moves. They also cannot carry a sheet on
their own: every one of them sits in a paragraph whose line box is 0.05 pt, so the whole set of 25
is 1.25 pt of flow. On 041122 the two `zeroGapAnchored` paragraphs flagged by `ConvertAll` are also
inside sections with 581.7 and 503.5 pt of room.

### (c) anchored drawings each forcing a page — REFUTED AS THE CARRIER
This is the one the 2,653 anchors invite, and the arithmetic refuses it. There are 18 full-sheet
anchors on 041122 (2 per source page, the background rules) and 2,635 smaller ones; if each forced a
page the count would be in the hundreds. Converted to inline they produce **36** sheets (all of them)
and **27** sheets (only the 18 full-sheet ones) — 36 and 27, not 12. The constructs are also
`behindDoc="1"` `wrapNone` `relativeFrom="page"`, which is furniture: LibreOffice keeps all 2,653
floating and lands on 10 sheets with 98.7 % pixel fidelity, so they are not in the flow at all.
One caveat, honestly stated: inlining **one** full-sheet anchor gives exactly 12 sheets, and its
first two sheets are empty of text (1.3 pt and 0.0 pt) — the same shape as the old observation that
"page 1 fills 463 pt then emits two EMPTY sheets". So (c) can produce a 12, but only by an
arbitrary "exactly one anchor broke" story, and it cannot produce 12 for Fillable *and* 13 for
Prakashan from the same cause. It is not the mechanism; it is the reason the export *looks* like it
has empty sheets when a section does overflow (see §4).

### (d) a footer space-before overflowing — IMPOSSIBLE HERE
There is no footer. The three packages contain **no `word/footer*.xml`**, no `footerReference` in
`sectPr`, no `footer` in `[Content_Types].xml`, and `w:pgMar` is `top=right=bottom=left=header=footer=0`.
The running foot text is an ordinary body paragraph at the end of each section (`27 November 2026
·11:42 IST`, 1 pt or 8 pt). There is no footer band to overflow, on these three or anywhere.

### (e) accumulated line-height drift — KEPT, and it is the only candidate that fits all three
The construct: **777 / 774 / 403 paragraphs whose entire line box is declared 0.05 pt**
(`w:line="1" w:lineRule="exact"`) while their runs are 1 pt text. Word and LibreOffice honour that
box (LO clamps it to the 1 pt glyph, ~1.2 pt). Google does not implement `lineRule="exact"` — its own
re-export of a doc it was given rewrites these to `auto` (recorded in
`FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` §3) — so every one of them becomes a real
line. A per-box charge δ on a document with n boxes per page adds δ·n to that page.

The positive control is Prakashan: apply **only** that rewrite in LibreOffice and the page count goes
**10 → 13**, which is Google's measured 13 to the sheet. Nothing else was changed.

For 041122 the same rewrite is inert in LO (10 → 10) — because LO already clamps the 0.05 pt box up
to the 1 pt glyph, so the rewrite has nothing to add. That is why the LO emulation cannot certify
041122, and why the page count has to be explained arithmetically instead:

**The δ window.** A section overflows when δ·n > its LO room. Threshold δ = room / n:

| doc | section | LO room | 0.05 pt boxes n | δ that overflows it |
|:--|--:|--:|--:|--:|
| 041122 | sec3 | 2.9 | 157 | **0.018** |
| 041122 | sec9 | 2.9 | 193 | **0.015** |
| 041122 | sec8 | 41.6 | 152 | **0.274** |
| 041122 | sec1 | 581.7 | 166 | 3.50 |
| 041122 | sec4 | 200.3 | 36 | 5.56 |
| 041122 | sec7 (to take a 3rd sheet) | 516.4 | 43 | 12.0 |
| Fillable | sec3 / sec9 | 2.9 | 157 / 193 | 0.018 / 0.015 |
| Fillable | sec8 | 41.6 | 152 | **0.274** |
| Fillable | sec1 | 433.5 | 163 | 2.66 |
| Prakashan | sec2 | 14.6 | 116 | **0.126** |
| Prakashan | sec3 | 14.6 | 80 | **0.183** |
| Prakashan | sec6 | 14.6 | 68 | **0.215** |
| Prakashan | sec10 | 14.6 | 37 | 0.395 |
| Prakashan | sec4 | 14.6 | 24 | 0.61 |
| Prakashan | sec5 | 14.6 | 23 | 0.64 |
| Prakashan | sec1 | 83.0 | 35 | 2.37 |
| Prakashan | sec7 | 30.4 | 12 | 2.53 |
| Prakashan | sec9 | 186.1 | 7 | 26.6 |
| Prakashan | sec8 | 51.7 | 1 | 51.7 |

Google's page counts are 12 / 12 / 13, i.e. exactly three sections overflow in each document:

* 041122 → sec3, sec8, sec9 ⇒ needs δ ∈ (0.274, 3.50)
* Fillable → sec3, sec8, sec9 ⇒ needs δ ∈ (0.274, 2.66)
* Prakashan → sec2, sec3, sec6 ⇒ needs δ ∈ (0.215, 0.395)

**The three windows intersect at δ ∈ (0.274, 0.395) pt per 0.05 pt box** — one number, about
**0.3 pt per line box**, reproduces 12 / 12 / 13 from a single construct. That is 0.3 pt of extra
line height on a 1 pt line: Google laying a 1 pt run at ~1.5 pt where LibreOffice lays it at ~1.2 pt.

It also explains the two different spill sizes: on 041122/Fillable the line that spills is a 1 pt
text line, so the surplus sheet carries **1.1 pt** of text; on Prakashan the line that spills is
real 8 pt body/foot text, so the surplus sheet carries **46.4 pt**.

And it explains why the sheets *look* empty: the visible content of a 041122 page is the anchored
furniture, and furniture travels with the paragraph it is anchored to. When a section's last flow
line crosses 842, the 1 pt line and the shapes anchored to it go to the next sheet — so the new
sheet has no text (1.1 pt) and the old one loses the tail of its drawing. That is the (c)-shaped
symptom, produced by (e).

## 4. What would refute this

Per document, one measurement each — all three are per-page text-ink bottoms of **Google's own
export**, which I could not take (no Drive uploads this run):

* **041122 / Fillable**: the export's surplus sheets must be the *second* sheets of sections 3, 8
  and 9, and sheet 12 must carry ~1 pt of text. If section 1 (581.7 / 433.5 pt of room) spills, or
  if a surplus sheet has **0.0 pt** of text and 0 flow, δ is not the carrier and (c) takes over.
* **Prakashan**: the surplus sheets must be the second sheets of sections **2, 3 and 6** — the three
  with the largest box counts — not of section 1 or 7, which are the only sections with more than
  30 pt of room. If section 1 or 7 spills, the model is wrong.
* The single strongest refutation for all three: if Google's export shows a surplus sheet whose text
  ink is 0.0 pt **and** whose page still shows the whole page's furniture (i.e. a page that is
  visually complete but textless), the flow did not overflow and the mechanism is the furniture, not
  the line boxes.

Also refuted if: re-running the exact→auto emulation in LibreOffice on a docx where the 0.05 pt boxes
have been removed still gives 13 on Prakashan. It should give 10.

## 5. Cheapest engine lever to try next

The drift is proportional to the **number of paragraphs**, not to their height. Section 3 of 041122
spends 157 paragraphs to place 157 lines of a 1 pt text layer that is not even visible (the page is
drawn by the anchored shapes). Coalesce the 1 pt text layer of each page into **one** paragraph whose
runs are separated by `<w:br/>`: n falls from 157/152/193 to 1, δ·n falls from ~47 pt to ~0.3 pt, and
the same change removes the carrier on Prakashan (403 boxes → 10). The repo already has the merge
machinery for the sibling case (`tools/p2w-bench/merge-anchor-carriers.py`).

If that is too large for one arm, the one-line version: in the writer, clamp each section's flow so
that `Σ w:before + 0.05·n ≤ 842 − 0.4·n` — a reserve of 0.4 pt per 0.05 pt box, which is the upper
end of the measured δ window and costs 63 pt on sec3, 61 pt on sec8 and 77 pt on sec9 of 041122.
That is a reserve arm, and it will not survive a δ larger than 0.4 pt; the merge will.

What I would **not** try: raising the page-fit reserve in twips as `GOOGLE_UNDERCOUNT_TW` does, or
touching the anchored furniture. The furniture is not in the flow (all-inline = 36 sheets, all
floating = 10), and 041122's page 1 has 581.7 pt of room — there is no gap on that page to pay
anything.
