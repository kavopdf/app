# THE NINE GOOGLE PAGE-COUNT REFUSALS, RE-MEASURED ON THE ENGINE IN THE TREE (17 DEC, relay)

Stage A. Google refused 9 of 244, LibreOffice refused 0 of 244. Both refusal counts are now measured
on **`19282927258e6ed6`**, the engine in the tree. They were not before this run.

## 1. What was stale, and why it mattered

`gverify.py --report` said "google 244 of 244 current" before this run, and that sentence was true of
the *store's docxml hashes* and false of the nine refusals. All nine carried

    "engine": "7cef7b3b4a2da27c"     measured 2026-12-15T16:01 .. 16:22

and the tree hashes `19282927258e6ed6`. Two engine commits landed after 15 Dec 16:22
(`aa50d6120`, `88337c44c`), and a `page_count_refused` record carries no `checks`, so no docxml hash
— the "current" test had nothing to compare and let them through. OWNERSHIP §4b: a number is only
true for the engine it was measured on. Every stage-A decision this run would have rested on a
number from a dead engine.

## 2. The measurement

Corpus rebuilt at the tree engine (`corpus-convert.py --ensure`, 244 of 244, engine
`19282927258e6ed6`). Each of the nine `.docx` uploaded once through the platform `upload` tool
(`GOOGLEDRIVE_UPLOAD_FILE`), rendered by Drive, exported, and the export fed back through
`gverify.py --collect` so the refusal is recorded by the tool that owns the number — with the engine
stamp, the docxml hash, and the extra-page census.

**All nine still refuse, at the same page counts as 15 Dec.** The count did not move; what moved is
that it is now a fact about the tree.

| document | want | got | extra page(s) hold |
|---|---:|---:|---|
| 041122-Account_Opening_Form | 9 | 12 | p10 143 words · p11 125 words, 142 drawings, **665 images** · **p12 0 words, 1 drawing, 15 images** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | identical census to 041122 |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | p11 170 words · **p12 0 words, 1 drawing, 22 images** |
| 300_prescription_rx | 1 | 2 | 23 words |
| 330_cad_drawing_sheet | 1 | 2 | 14 words, 11 drawings |
| eq-matrix-05 | 1 | 2 | 49 words, 17 images |
| itr-computation-with-slab-table | 1 | 2 | 24 words, 7 drawings |
| price-list-right-aligned-amounts | 1 | 2 | 24 words |
| script-devanagari-heavy-08 | 1 | 2 | 13 words |

Machine-readable beside this file: `tools/p2w-bench/PAGE-COUNT-REFUSALS.json`.

## 3. Two things this census settles, and one it re-opens

**(a) The three multi-sheet forms' surplus sheet is TEXT-FREE.**
`16DEC-THE-TWO-SURPLUS-SHEETS-ARE-TABLE-BAND-OVERRUNS-NOT-EMPTY-SHEETS-fixer.md` says 330's and
itr's surplus sheets carry real content, and the shortlist used that to close the empty-surplus-sheet
arm. That is right about 330 and itr. It is **wrong about the three forms**: their twelfth sheet
holds **0 words, 0 chars**, one drawing and 15/15/22 images. Whatever those images are, they are not
text, and a sheet with no text on it is a sheet the flow put nothing on.

**(b) 041122 and Fillable are not one defect away from 9.**
Their pages 10 and 11 hold 143 and 125 words. That is real overflow, roughly 33 % of the document's
height, not a sliver. Any arm aimed at "pull the last sliver back" cannot close these two.

**(c) 300's drift is now measured line by line, and the biggest single term is one table gap.**
Source vs the Google export, y in points:

| line | source | Google | Δ |
|---|---:|---:|---:|
| SHRIRAM MULTISPECIALITY HOSPITAL | 18.1 | 15.7 | −2.4 |
| Reg. No. KMC/44821/2009 | 67.7 | 69.5 | +1.8 |
| NAME / AGE-SEX / DATE / UHID | 90.7 | 102.3 | **+11.6** |
| ANANYA RAO … MRN-2024-00887 (wrapped `1` at 123.1) | 99.5 | 112.7 | **+13.2** |
| ADDRESS / WEIGHT | 113.4 | 133.3 | **+19.9** |
| Rx | 132.2 | 159.7 | +27.5 |
| `#` / Medicine / Strength / Dosage / Duration | 175.4 | 249.8 | **+74.4** |
| Tab. Augmentin 625 | 192.4 | 267.8 | +75.4 |
| Advice: | 266.5 | 343.8 | +77.3 |
| Dr. Meera Krishnan (signature) | 699.8 | 778.9 | **+79.1** |
| footer | 787.0 | p2 11.5 | **overflows** |

The `Rx` → medicine-table gap is **90.1 pt in Google against the source's 43.2 pt: +46.9 pt**, and it
is one gap, not an accumulated pitch error. The earlier write-up measured the same gap at 80.1 in
LibreOffice and 90.1 in Google; today's Google export reproduces the 90.1 exactly. It is 59 % of the
79.1 pt that pushes the footer onto page 2.

What the engine emits there, in order: paragraph `Rx` with
`w:before="0" w:line="477" w:lineRule="auto"`, then an empty spacer paragraph with
`w:before="249" w:line="108" w:lineRule="exact"` (already carrying the `<w:rPr><w:sz w:val="2"/></w:rPr>`
small mark), then the table. The small-mark half of the old defect 2 is therefore **already in the
tree** and 300 still refuses: the remaining Google-only height on this document is not the paragraph
mark.

**(d) The per-page rewrite already fires on 300 and is not enough.**
`-Dp2w.debugFlow=1`, one conversion of the tree engine on 300:

    FLOW page=1 flowTw=16071 budgetTw=16836 overTw=-765
    AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836
    FOOTERGAP grow=1535 gave=0
    AUTOPAGE-FINAL spacing=16400
    FLOWDOC 300_prescription_rx.docx fitted=0 broke=0

So the exact model believes the page fits with 765 tw (38 pt) to spare, Google is judged at
**2751 tw (137.6 pt) over**, the rewrite runs (16002 < 18753, so the abandon test keeps it), and the
footer shave declines to give back its 1535 tw because `cellGrowPinnedTw` is 0 — correctly, by the
375_attendance_register rule. The rewrite is doing its job and the page still spills by 79 pt.

## 4. What this run did NOT do, and why

No engine change was built. Every arm the notes name as open was checked against the notes before
anything was written:

* **reader-side same-baseline fragment merge** — live target is `eq-matrix-05`'s 38 `w:line="13" exact`
  boxes (confirmed in the built docx) and `script-devanagari-heavy-08`'s 32. Its own spec leaves the
  blast radius open, and the merge must preserve a fragment's `w:ind` (eq-matrix's bracket pair sits
  at `w:ind w:left="5671"`), which a plain paragraph merge does not. Not a one-build change.
* **body-level anchored box as a run (C1)** — dead on a census, not on reasoning: the built corpus has
  **0 anchor-only paragraphs in all nine** (041122: 1263 paragraphs, 2653 drawings, 0 anchor-only).
  `corpus-convert.py:457 _merge_carriers` already folded them.
* **`p2w.pitchinline` (A5)** — the construct sets `w:before="0"` and moves the whole pitch into
  `w:line`. Where `w:before` *is* the pitch — a hairline box under a large gap — Google then lays one
  natural line where the page drew 34 pt. Census of the corpus: 72 documents carry a hairline line box
  under a `before` above 200 tw, 900 such paragraphs in `416_many_tiny_pages` alone. Unscoped it is
  not a tightening, it is a collapse.
* **the empty-surplus-sheet arm** — see §3(a): it is not empty for 330 and itr, and for the forms the
  surplus is two content pages plus one text-free page, which no "empty sheet" rule can address.
* **the `w:trHeight`/`w:lineRule`/autoslack families** — measured and closed in `FIXER-BRIEF.md`.

The next arm for **300** is §3(c): the `Rx` → medicine-table gap, 46.9 pt in Google and ~37 pt in
LibreOffice, i.e. a defect both renderers share and therefore one that cannot trade LO for Google.
Its construct is `w:line="477" w:lineRule="auto"` on the `Rx` paragraph followed by a
`before=249 line=108` spacer; the first measurement the next run should take is what the page's own
gap is charged at by `table()` versus what the two declarations above it sum to.

The next arm for **041122 / Fillable** is not a page-count arm at all until the 665 images on their
eleventh sheet are explained: a page with 125 words and 665 images is not a page one line spilled
onto.

---

## 5. CORRECTION, same run — the census counts shapes, and the images are rasterised shapes

A second agent audited the emitted bytes and the engine source after §3 was written. §3(a) and §3(b)
as written are **wrong in their reading of the numbers**, and this section supersedes them. The
census table in §2 is unchanged and still correct; what it means is not what §3 said.

* **`images` is not placements.** `gverify.py:456` counts `len(pg.get_images(full=True))` — image
  XObjects in the page's resources — and Google exports an anchored vector shape as a raster image
  (`verify_google.py:1261-1266`). Of 2653 anchors in 041122's `word/document.xml`, **2652 are
  `wps:wsp` vector shapes and exactly one is a real picture.**
* **The 665-image sheet is a whole source page, not a pile.** Each Google page carries exactly one
  source page's drawings: p1 647, p2 559, p3 419, p4 232, p5 55, p6 26, p8 26, p9 9, and
  **p11 665 + p12 15 = 680 = source page 9's whole set.** The document is not image-heavy and
  nothing collapsed.
* **The surplus sheet p12 is the tail of one welded anchor bundle.** A page's shapes are all written
  as runs at one insert point (`pageBody()`, `DocxWriter.java:3474-3476` and `:3486`), so 2653 anchors
  sit in 20 paragraphs, the largest holding 646. The bundle is indivisible, and the anchor travels
  with the paragraph that holds it — measured in this very document: source page 7's flow spilled and
  its 26 drawings are on Google's p8, not p7. p12 exists because source page 9's 680-anchor bundle
  could not fit on p11.
* **Page 3 is not broken early.** Google p3 holds 99 flow words against LibreOffice's 819 — but 720
  of those words sit inside 124 `wps:txbx` text boxes, which Google rasterises. 97 flow words + 720
  box words = 817 ≈ 819. The page is complete; only the counter sees a break.

So §3(a)'s conclusion needs restating: the forms' twelfth sheet holds **0 text-layer words because
its words are inside rasterised text boxes and its shapes are rasterised shapes**, not because the
flow put nothing on it. The empty-surplus-sheet arm is closed for 330 and itr and is not the arm for
the forms — for a different reason than §3(a) gave.

And §3(b) stands, more strongly: 041122 and Fillable are not one line away from 9. Their surplus is
three sheets, of which p10 is flow overflow (143 words, 0 images) and p11-p12 are one anchor bundle
that does not fit.

**The named next arm for the forms is therefore the one `16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md`
specified and nobody has built:** coalesce a page's text-less stroke-only shapes into **one** anchor
per page — `geom()` `:5009-5036` already writes one `<a:path>` with many sub-paths and
`anchorShape()` `:8148-8161` already takes an arbitrary `geomXml` (`stampBox()` uses it at `:8135`),
so no new construct is asked of either renderer. Its first measurement is 041122 12 → 9 with
`Prakashan_Print_Fidelity_Handbook` as the counter-example (its surplus sheet carries *more* images,
22, than the sheet before it, 19). Evidence: `041122-ANCHOR-CENSUS-EVIDENCE-17DEC-explore.md`.
