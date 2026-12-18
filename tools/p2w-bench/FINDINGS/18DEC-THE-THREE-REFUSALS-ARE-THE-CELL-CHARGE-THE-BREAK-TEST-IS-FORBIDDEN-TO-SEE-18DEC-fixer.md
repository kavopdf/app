# The three Google refusals are the cell line charge, and the page-break test is forbidden to see it

**Fixer run, 18 Dec 2026 (23:57 claim). Engine in the tree `4c4ab5349244b4f2`. Corpus warm on that
engine (244 of 244 current).**

Stage A. `gverify.py --report` read **google 3 refused of 244, libreoffice 0 refused of 244** — so
the only legal row was `00_page_count`, and this run took `page-count:041122-Account_Opening_Form`.

Nothing was landed. Two arms were built, measured in Google and refuted with numbers. What this
file adds that no existing finding held is the **measured sheet map** for 041122 — which source page
lands on which Google sheet — and the arithmetic that says why no shave can close it.

---

## 1. The measured sheet map of 041122, taken today

Byte probe on the HEAD build (`/scratch/work/p2w/out/041122-Account_Opening_Form.docx`, docxml
`eb49bacc387c0f0b`), uploaded to Drive as a Google Doc, exported to PDF, pages counted and read
with PyMuPDF. Route: `upload` -> `GOOGLEDRIVE_CREATE_FILE` (mimeType google-apps.document) ->
`GOOGLEDRIVE_DOWNLOAD_FILE` (mimeType application/pdf) -> PyMuPDF. The Drive copies were deleted.

| renderer | pages |
|---|---|
| source PDF | 9 |
| LibreOffice (local `soffice --headless`) | **9** |
| Google Docs (today, this build) | **12** |

Sheet by sheet, from the first text block on each sheet:

| Google sheet | first block | source page |
|---|---|---|
| g1 | ACCOUNT OPENING FORM FOR RESIDENT INDIVIDUAL (PART -I) | 1 |
| g2 | C Proof of Identity/Address | 2 |
| g3 | ACCOUNT OPENING FORM FOR INDIVIDUAL (PART -II) | 3 |
| g4 | E Saving Plus Account | 4 |
| g5 | TERMS AND CONDITIONS FOR OPENING OF DEPOSITS ACCOUNTS | 5 |
| g6 | SAVINGS BANK RULES (ABRIDGED) | 6 |
| g7 | Annexure-1 Income-tax Rules, 1962 FORM NO.60 | 7 (first part) |
| g8 | Veri&not;cation I, ______ | 7 (tail) |
| g9 | Instruction: | 8 (first part) |
| g10 | (2) In case of a transaction in the name of a Minor | 8 (tail) |
| g11 | Details of Related Person (To be filled for minor) | 9 |
| g12 | **EMPTY** | 9 (overflow, carries no text) |

**Six sheets are exact. Each of source pages 7, 8 and 9 spills one tail onto a new sheet, and the
last spill carries no text at all.** That is the whole of the 12-for-9: three pages, each over by
its own small amount, not one page over by three.

Two things follow, and both contradict what the class's history assumed:

* The defect is **not** one document-wide mechanism that a single construct removes. It is three
  independent page overruns of different sizes (page 7 spills ~434 pt of content, page 8 ~119 pt,
  page 9 nothing but a line box). A construct that clears one need not clear the others, which is
  exactly the pattern the 8 previous attempts show: every arm moved one and left two.
* g12 being EMPTY is the useful clue: source page 9 overflows by less than one line. Its declared
  flow already ends at 839.1 pt of 841.9 in LibreOffice. **There is no slack on that page at all.**

---

## 2. What the writer charges, and what Google lays — the arithmetic that closes the door on shaving

`DocxWriter.java:181-192` and `:6486`:

    LINE_FACTOR     = 1.15    the writer's own line box
    GOOGLE_LINE_EM  = 1.18    what Google lays for one line
    HAIRLINE_EM     = 0.069   the declared box, clamped at 0.6485 pt by hairlinePt()

`googleLineExcessTw(size)` is the difference, per line. At 11 pt that is
`max(4, 11*1.18) - 0.6485 = 12.33 pt` **per line**, every line, on every page.

Declared page 7 of 041122 is 836.55 pt of a 841.9 pt page — **5.35 pt of headroom**. One Google
line box is 12.33 pt. **The page is short by more than two line boxes before anything is shaved**,
so no reduction of pitch, bucket, reserve or gap on that page can pay for it. That is the measured
reason the row-bucket arm, the body-scoped charge, the CELLGAP relaxation and the `autoSlack` shaves
all returned 11 or 12 instead of 9.

## 3. Why the engine does not already act on it — and the sentence that forbids it

`DocxWriter.java:1980-1990`, on `Ctx.cellGrowTw`:

> The height Google adds INSIDE table cells: one line box of 1.18 em per cell line, over the w:line
> the writer declared. Kept apart from `googleExtraTw` on purpose. **A charge that entered the
> page-break test would rewrite pages that fit today, and that is the document-wide construct this
> pipeline has measured and refused three times** (08 Dec: autoflow moves 183 of 233 documents,
> median -4.96). Measured 10 Dec: with the charge in the break test, `76_devanagari_table` went from 1...

So the pipeline **knows** Google's per-cell charge, models it exactly, and deliberately keeps it out
of the page-break decision because putting it in rewrites 183 of 233 documents that fit today.

**The three remaining refusals are precisely the documents where that charge crosses the page.**
That is not a coincidence; it is the definition of the set. The class cannot be closed by a shave,
and it cannot be closed by putting the charge into the break test without re-opening the 183.

---

## 4. The two arms measured this run, both refuted

Both are byte probes on the HEAD build — no engine change, so no rebuild and no corpus-wide
regression question. Same Drive route as §1, page count read from the exported PDF.

### Arm 1 — `sz=2` on the empty in-cell filler paragraph (attempt 9)

Every empty cell in this document is written as one paragraph with
`w:line="1" w:lineRule="exact"` and no run — 173 of them, 33 on declared page 7. The hypothesis:
Google charges an empty paragraph a line box scaled by the paragraph mark's declared size, so a
1 pt mark costs 1/11 of an 11 pt one.

**Result: Google 12 -> 12. INERT.** Zero tokens changed (4476 -> 4476 `w:t`), declared pages
unchanged at 9, so LibreOffice cannot move either.

**Refuted:** Google's empty-paragraph charge is not scaled by the paragraph mark's `w:sz`.

### Arm 2 — a real 1 pt run in the same 173 paragraphs (attempt 10)

Same 173 paragraphs, but each given
`<w:r><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr><w:t xml:space="preserve"> </w:t></w:r>`
instead of only a paragraph-mark `rPr` — the hypothesis that Google ignores the paragraph mark and
takes the smallest RUN on the line.

**Result: Google 12 -> 12. INERT, and worse inside the last sheet:** its content bottom moved
**791.6 -> 822.4 pt** — the run ADDED a line box, it did not shrink one. 173 tokens added.

**Refuted:** a 1 pt run does not lower Google's floor for an empty paragraph. The charge is a fixed
floor that neither `w:sz` nor a run can move.

### Both together

The empty in-cell filler is **not** the lever. That kills the one un-refuted suggestion carried into
this run ("merge the 568 in-cell `w:line="1"` paragraphs into the row's own line"): the paragraphs
are one per empty cell, the DOCX schema requires a block-level element in every cell, and removing
them where the cell has other content is impossible here because **172 of the 173 are the cell's only
paragraph**. There is nothing to merge.

---

## 5. The census, taken — page 7's spill is one `cantSplit` row that no longer fits

Measured directly from the HEAD bytes (page 7 carries one table, 24 rows):

    page 7 table     16 649 tw = 832.45 pt of a 841.9 pt page -> 9.45 pt of headroom
    row 23                     231.5 pt   atLeast   cantSplit
    row 24                      41.4 pt   atLeast   cantSplit
    all 24 rows                cantSplit

And from the Google render: **g7's content stops at 686.6 pt**, so 155.3 pt of the sheet is empty
when the content moves to g8. Row 23 needs 231.5 pt and cannot split, so it is pushed whole.

That is the mechanism of page 7's split, and it is arithmetic rather than inference:

    headroom on declared page 7                      9.45 pt
    Google's growth over the 21 rows that precede it ~12 pt each  = ~250 pt
    room left on g7 when the spill happens          155.3 pt   <  231.5 pt  (row 23)

So the page does not overflow because it is over-full. It overflows because **a row too tall to fit
the remaining room cannot be broken**. The refuted arm "drop all 88 `cantSplit` (12 -> 12)" dropped
every one of them document-wide; the narrower form — release `cantSplit` only on a row whose declared
height exceeds the room the page will actually have — has not been measured.

**BUT RELEASING IT DOES NOT CLEAR THE PAGE, AND THAT IS THE REAL ANSWER.** g7 + g8 are together the
whole of source page 7 (g8 opens on its `Veri&not;cation I, ______` block and g9 opens on source page
8's `Instruction:`). Their content bottoms are 686.6 pt and 434.4 pt, so **source page 7 lays out at
~1121 pt in Google against a 842 pt sheet — 1.33 sheets.** It cannot fit one sheet at the declared
pitches no matter where a break is put. The 25-33 % excess is the writer's `w:line` pitch (the source's
own baseline pitch, hairline boxes) against Google's 1.18 em line box, applied to every line on the
page.

So the honest statement of the class is:

> Source page 7 of 041122 needs 1.33 Google sheets at the pitch this writer declares. Clearing the
> refusal therefore requires the page's content to be laid ~25 % shorter, and **every construct that
> shortens it is one the 42 checks measure as fidelity loss** — which is why the eight previous
> attempts all moved the count by one page and none cleared it.

That is not a shave, a bucket, a reserve or a gap. It is the line pitch itself.

## 6. What is left, stated so the next run does not re-derive it

The only lever that survives §2 and §3 is **fewer declared lines, or a smaller declared em, on the
three pages that spill** — and both cost fidelity, which the 42 checks measure. Concretely, the
untested options are:

1. **Line-count census from the render.** Every refuted arm dosed the model's own line count. None
   measured how many lines Google actually lays on declared pages 7, 8 and 9 of 041122, or on
   declared page 8 of Prakashan (where two findings disagree by one page — see §6). That census does
   not exist yet and it is the number any dose would need.
2. **Scope the cell charge to the page that overruns, not the corpus.** §3's objection is that the
   charge rewrites pages that fit *today*. A page-scoped form — apply it only to a page whose
   declared flow already exceeds, say, 95 % of the paper — would leave the 183 untouched by
   construction. This has not been measured. It is the one arm that answers the objection in §3
   rather than ignoring it.

## 7. A number in the findings that does not agree with another finding

For Prakashan, `18DEC-PRAKASHANS-SURPLUS-SHEET-IS-SECTION-06-NOT-THE-CARRIER` puts the surplus on
declared page 8, and the rowbucket/body-charge finding says declared page 9. A run reading the
second one will census the wrong page. Both are prose; neither carries a sheet map like §1. **Take
the sheet map before dosing.**

## 8. What was NOT done, said plainly

* No engine change was made, so there is no patch in hand and nothing to commit but this file and
  the two attempt records.
* `corpus-changed.py --record` was run: `244 .docx recorded: 24 changed since the last record, 0
  never measured, 24 to measure`. `grestamp.py --stamp` then **refused**: *"the proof describes
  df613ed43f1a90a6, the tree is 4c4ab5349244b4f2 - re-prove, do not guess"*.
* **Two tools disagree and the next run should settle it.** `gverify.py --report` reads
  `google 244 of 244 current against the engine in the tree` and `carrying the engine stamp itself:
  google 244 of 244`; `corpus-changed.py --record` says 24 `.docx` changed since its last record.
  If gverify is right there is no measurement debt and grestamp has nothing to carry; if
  corpus-changed is right, 24 documents carry a verdict taken on bytes that are no longer on disk.
  `grestamp` cannot arbitrate because its own proof is stale. **Re-prove first, then decide** — do
  not re-render 24 documents in Google on the strength of the weaker of the two numbers.

---

## 9. Arm 3 (measured after §5-6) — the declared pitch does not reach Google at all

The prior run measured declared page 9 of 041122 as **2.0 pt over** an 842.0 pt sheet. So 5.6 pt of
declared height should collapse the empty twelfth sheet. Declared page 9 carries **62 paragraphs at
`w:line="80"` (4.0 pt) `w:lineRule="exact"`** — the form's tail labels and the footer digit. Set all
62 to `w:line="72"` (3.6 pt): 5.6 pt off the page, 0 tokens changed, declared pages still 9, so
LibreOffice cannot move.

**Result: Google 12 -> 12, and the render did not move at all.** Every one of the twelve sheet
content bottoms is identical to the HEAD leg, to 0.1 pt — g11 reads 791.6 pt before and after.

**That is the most useful number this run produced.** It says `w:line` in this range does not reach
Google's page: Google lays its own 1.18 em line box whatever the declared value says. So:

* no dose of the declared pitch can move a Google page on this document, which is why every
  `w:line`-based arm on this class returned the same count; and
* the engine's `googleLineExcessTw` is not an estimate to be tuned — it is the whole of the gap, and
  it is already modelled. `DocxWriter:1980` keeps it out of the break test for a measured reason.

The only construct left is one that changes how many lines Google lays, not how tall each one is.
