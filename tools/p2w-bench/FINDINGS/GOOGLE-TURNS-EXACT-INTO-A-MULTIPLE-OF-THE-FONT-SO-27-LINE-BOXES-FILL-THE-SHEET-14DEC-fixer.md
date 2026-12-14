# Two external findings on why Google lays these pages taller: `exact` becomes a multiple of the font, and 27 line boxes fill a 595 pt sheet

**14 Dec 2026 · fixer run, Stage A · two research agents deployed this run · engine `ee5a5b45773ee07f`, `app/` untouched**

Neither finding is a measurement of this corpus. They are **external** evidence, and every claim
below is labelled *documented*, *reported* or *unverified*, because a claim that cannot be labelled
must not be used to justify an engine change. What they do is give the page-count class a mechanism
with arithmetic, which it has never had.

---

## 1. Google Docs has no absolute line height at all

**Documented.** The Google Docs API exposes exactly one line-spacing control, `ParagraphStyle.lineSpacing`:
*"the amount of space between lines, as a percentage of normal, where normal is represented as
100.0"*. There is **no field carrying a length in points**.

**Documented.** Since Sep 2020 Docs computes that "normal" from *the font*, not the font size alone;
Google's stated motive was making *"converted Microsoft Word documents retain a similar length"*.

**Documented.** Google shipped line spacing *below* 1.0 in Sep 2019, explicitly to *"preserve
formatting when importing and exporting files in legacy formats"*.

**Reported, single developer test (Oct 2026, Drive upload → convert → PDF export):** *"Google Docs has
no exact line spacing. On import it keeps `w:line` but changes the rule to `auto`, so the value
becomes a multiple of the paragraph's line height."* Their case: an exact 145 pt line over a 1 pt font
became *"about 12 lines of a 1 pt font"*.

**Reported, community (not Google documentation):** the UI accepts a minimum of **0.06** (6 % of
normal) in some builds, **0.5** in others.

### What this does to this engine

This engine writes `w:line="1" w:lineRule="exact"` (and 9–45 twips elsewhere) on paragraphs whose real
spacing is carried in `w:before`. That construct depends on the reader honouring an exact line box far
below the font size. **LibreOffice does honour it** — a controlled test this run measured exact
spacing honoured 1:1 down to 0.10 pt, at 8/12/20/40 pt fonts, in body **and** in cells, and the
"1.0–2.4 pt clamp" recorded in this repo's 14 Dec probe is a **UI dialog artefact**
(`MIN_FIXED_DISTANCE 28` twips plus whole-point rounding), not a layout clamp.

**Google does not honour it.** Under the model above it cannot: an exact twips height has no
representation in a Google Doc, so it becomes a percentage of a font-derived normal, and the smallest
percentage anyone has observed is far above 0.65 pt.

**Unverified but the most economical reading of this repo's own datum:** the measured "Google lays
12.25 pt at every size" is **0.5 × 24.5 pt**, and 24.5 pt is ≈1.225 em of a 20 pt font. If that is
right, Google's floor is **proportional to the font size**, not a constant — and the discriminating
test is one import of the same 0.65 pt exact spacing at 10 / 20 / 40 pt. Constant output means an
absolute floor; proportional output means a multiple of normal. **That test has not been run.**

## 2. The arithmetic of a 595 pt sheet

Taken together the two mechanisms close on a number that matches this corpus.

`401_trifold_brochure` is landscape A4, **595.3 pt tall**, all four `w:pgMar` at **0**. Its body is
**27 paragraphs**, every one of which asks for an exact line box of 1–45 twips (0.05–2.25 pt) and
carries its real spacing in `w:before`. Summed as written, the flow is **9020 twips = 451 pt** —
**144 pt of slack**, so by the writer's own model the page is not full at all.

Let Google lay one font-sized line box per paragraph instead. At an average of ~22 pt:

    27 paragraphs x 22 pt = 594 pt   against a 595.3 pt page

**The page is full to within a point, and the 27th paragraph is the one carrying the 21 anchored
shapes.** Google's page 2 of this document carries **0 words and 21 images** — measured 3 Dec and
still true in the 14 Dec HEAD control. That is the trailing anchor paragraph, pushed to page 2 with
everything anchored to it.

**Reported (OOXML engine semantics, third-party):** *"The object belongs to the page its anchor
paragraph's first line is on. A paragraph that moves to the next page ... takes its objects with it."*

**Documented:** the Docs API has no page-relative positioning base at all — `PositionedObjectPositioning`
carries `layout`, `leftOffset`, `topOffset`, and both offsets are *"relative to the beginning of the
Paragraph it's tethered to"*. So `wp:positionV relativeFrom="page"` has **no faithful representation**
either.

**Unverified:** whether Docs' importer maps `relativeFrom="page"` to "Fix position on page" or
silently to "Move with text". If the latter, the 21 shapes on page 2 are the *expected* consequence of
a documented behaviour, not a defect — and the fix is to stop giving Docs a trailing anchor paragraph
to move.

## 3. What this predicts, and what it does not

**It predicts** that this class is not a height-shave problem at all for the single-sheet documents.
Shaving `w:before` cannot fix a page whose height is set by *paragraph count x a line box Google
chooses*. It explains why the `autoSlack` shave (see
`THE-AUTOSLACK-CLAUSE-ASKS-FOR-A-PAGE-TALLER-THAN-THE-SHEET-14DEC-fixer.md`) clears only 2 documents
and why every gap-shave arm in the class's 51-attempt history has paid in displacement and bought
little.

**It predicts** a different arm: on a page the model says is tight, **merge paragraphs** — or write the
anchored shapes into an existing flow paragraph instead of a trailing one — so that the count of line
boxes Google will lay fits the sheet. That is a construct change, not a spacing change.

**It does not license an engine edit on its own.** Both halves are external evidence plus one
arithmetic fit. The two tests that would turn them into measurements are cheap and named above: the
font-size sweep for the floor, and a single Google render of `401` with its 21 shapes moved onto
paragraph 1 instead of paragraph 27. The second is one `gpage.py` call.

## 4. Ledger

| claim | status |
|---|---|
| Docs stores line spacing only as a percentage of a font-derived normal | documented |
| Docs has no absolute line height; `exact` has no verbatim representation | documented |
| Docs rewrites `exact` to `auto` on import | reported (one developer test) |
| Docs' minimum percentage is 0.06 / 0.5 | reported (community, conflicting) |
| Google's floor is proportional to font size (~0.5 x 1.225 em) | **unverified** — fits the 12.25 pt datum |
| LibreOffice honours `exact` 1:1 to 0.10 pt, body and cells, size-independent | reported (measured this run) |
| The repo's "LO clamps to 1.0–2.4 pt" is a UI artefact, not a layout clamp | reported (source + bug report) |
| A floating object travels with its anchor paragraph | reported (OOXML engine semantics) |
| Docs API has no page-relative positioning base | documented |
| Docs maps `relativeFrom="page"` to Move-with-text | **unverified** — the crux |
| 27 paragraphs x ~22 pt = 594 pt fills a 595.3 pt sheet | arithmetic on measured paragraph count and page height |

---

## 5. CORRECTION, measured later the same run: the 27 x 22 pt arithmetic does NOT hold for `401`

This run went on to test the mechanism instead of leaving it as arithmetic, and the arithmetic is
**wrong for `401_trifold_brochure`**. Recorded here rather than in a new file so the wrong reading
cannot be found without the correction.

**Test.** Took the HEAD docx of `401`, moved all **21 anchored shapes** out of the trailing paragraph
and into paragraph 1 (leaving a 1-twip empty trailing paragraph), rebuilt the zip, and rendered it
through Drive (`gpage.py --tag p2w-mv-14dec --suffix mv14`).

**Result: still 2 pages, and page 2 is completely EMPTY.**

| page | chars | images | drawings | text bottom |
|---|---:|---:|---:|---:|
| 1 | 342 (all of it) | 21 (all of them) | 1 (Google's white background) | **351.4 of 596.0** |
| 2 | 0 | 0 | 1 (Google's white background) | - |

So:

* **The trailing anchor paragraph is not the cause.** Moving all 21 shapes into paragraph 1 did not
  remove the second page.
* **Height is not the cause either.** Page 1 carries every character and every image and its text
  stops at **351 pt of a 596 pt page** - 245 pt of empty space - and Google still emits a second,
  entirely blank sheet. A page with 245 pt of slack cannot be spilling because it is too tall.
* Therefore the `27 x ~22 pt = 594 pt` fit in section 2 above is **not the mechanism for `401`**. It
  may still be the mechanism for the 1→2 documents whose page 1 is actually full, but it must be
  measured per document before anyone builds on it, and it does **not** explain this one.

**What this leaves.** `401`'s surplus sheet is a *blank page Google adds for a reason that is neither
height nor the trailing anchor paragraph*. The remaining candidates, none tested:
the page size rounding (`w:pgSz` 16838x11906 twips = 841.9 x 595.3 pt, while Google's own page
measures **842.2 x 595.5 pt** - every element is 0.3 pt taller than the sheet the writer declared), or
zero margins (`w:pgMar` all 0) interacting with Google's own minimum, or the full-page
`offY=0 ext=(3564000, 7560000)` panel box, which is **7,560,000 EMU against a page of 7,569,200 EMU**
- 310 EMU inside, a rounding away from over.

**A shape-free control was attempted and could not be measured.** A copy with all 26 anchored shapes
removed was built and published (`p2w-ns-14dec`) and its asset is reachable (`HTTP 200`), but
`GOOGLEDRIVE_UPLOAD_FROM_URL` failed twice on it, so whether the shapes are necessary for the blank
page at all is **unmeasured**. That is the single cheapest test the next run should run first: if the
shape-free document renders 1 page, the shapes are necessary and the search narrows to the panel box
and the page-size rounding; if it renders 2, the shapes are irrelevant and the cause is in the section
properties.

**Do not quote section 2's arithmetic as an explanation.** It is an arithmetic fit that this run's own
test did not support.
