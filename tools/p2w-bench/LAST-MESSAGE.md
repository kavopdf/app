# P2W Fixer - Run Report

**19 Dec 2026 · slot 02:00 → running IST · 1h 20m**


## Stage

**STAGE A — refusals are not zero.** Google refused **3** of 244, LibreOffice refused **0** of 244.
While either is above zero the only legal row is `[page-count]`, and that is the only row this run
worked. `classpick.py` printed the same, for the same reason. Pending sits at **202** and was not
touched — it waits for Stage A.

The three refusals, re-measured this run on the bytes this tree emits, on fresh Drive names
(release `ctrl-19dec-0200`, suffix `ctrl0200`):

    041122-Account_Opening_Form             renders 12, source 9
    Account_Opening_Form_Fillable_filled    renders 12, source 9
    Prakashan_Print_Fidelity_Handbook       renders 11, source 10

## Patches in hand

**One landed. No document became clean.** The patch is a measurement tool, not an engine change.

`cache-vs-build.py` compared the tree's build against a document the corpus never produces. It built
with `ConvertOne`; the corpus is built by `ConvertAll` + `ReadingOrder` + the two merges, and those
fold 179 paragraphs out of `041122` (1452 -> 1273) and 368 out of `Prakashan` (1271 -> 900) — exactly
the cache's counts and exactly the `docxml` the store recorded. So it reported a control failure that
was its own defect, and the 00:55 run spent its arms on that conclusion.

    before   0 of 3 rebuild to the cache                       exit 1
    after    3 of 3 rebuild to the DOCUMENT                     exit 0
    after   20 of 20 on a wider sample                          exit 0
    negative control: one w:sz changed in a cache copy -> MOVED, 0 of 1, exit 1

`regress.py --check` on the full corpus: **PASS**, both formats, no document worse.
Committed and pushed (`9eb44eddb`, finding `0dd9ac3cf`).

## Attempts

**1 recorded** on `page-count:041122-Account_Opening_Form` (23/5, held open), plus **4 Google
measurements** by this run and **2 agents** working the class for the whole slot.

| Arm | Google pages | What it measured |
|:--|--:|:--|
| control, HEAD bytes | **12** | the store's 12 is true of this tree's bytes |
| every `w:sz` 2 -> 12 (6 pt) | **15** | font size is not the lever; enlarging it is worse |
| `TableText` style 10 pt -> 1 pt | **12** | the style size is inert |
| L: every `w:trHeight` -> 1, every `w:before` -> 0 | **9 / 9 / 10** | clears the refusal — and must not land |
| row staircase removed faithfully (agent) | **11 / 11 / 11** | removes all 63.0 pt — refusal still stands |

Rows closed: **0**. No refusal count moved. Google 3, LibreOffice 0, before and after.

## Why arm L is not a fix

Arm L takes all three refusals to exactly the source counts — **9 / 9 / 10**, Google refusals 3 -> 0.
It is a false fix and it is not landed.

`hRule="atLeast" val="1"` does not shave the row floor, it deletes the table geometry: Google lays
all 88 rows at its own 0.75 pt lattice point and the tables collapse to a sliver. `041122`, scored
against its source for the first time (it has always been refused), reads **26/47** with 21 named
fails, most of them table geometry.

Against the corpus it would be the worst document in it: **241 scored documents, median 40 passes,
mean 40.2, and zero at or below 26.**

## What this run found that the next run must not re-learn

**The two Account forms render 46,880 of their 50,206 characters at 1 pt.** The source draws them at
6.0-6.5 pt. 1445 of 1445 `w:sz` values in `041122` are `w:val="2"`; 1443 of 1466 in `Fillable`. It is
specific to these two (12 random corpus documents read 0.0-3.2 %, `Prakashan` 2.5 %).

The cause is in the page's own operators:

    /TT0 1 Tf
    6 0 0 6 71.3276 493.7383 Tm
    (\(Father Name is mandatory, if PAN is not provided\))Tj

The drawn size is 1 x 6 = 6 pt. `PdfToWord:2231` takes the size from `TextPosition.getFontSize()`,
the **unscaled** text-space size, and its comment states the belief that this equals
`getFontSizeInPt()` "without the rounding" — true only when the text matrix does not scale.

**One store row was stale and nothing noticed.** `Prakashan`'s row holds `docxml e26d74a2...` (903 p)
while the tree emits `447288bd...` (900 p); `merge-baseline-paragraphs.py` landed 56 minutes after
the row was measured. `engine_now()` hashes `app/.../engine/*.java` only, so it covers neither
`ConvertAll.java` nor `merge-*.py`, and the row stayed CURRENT through a change to the document it
names. `gverify.py --report` still reads `244 of 244` current. `grestamp.py --stamp` is the mechanism
for this and is still not in the fixer's loop.

## The two agents, and the hypothesis they overturned

Both ran the whole slot and both changed the answer.

**The staircase is 0.07 of a page.** Google's entire per-row lattice inflation over all 88 rows is
**63.0 pt**; three surplus sheets are 2525.7 pt. Every height arm this class has ever run — the rung,
the bucket, arm I, arm J, arm L — has been dosing 2.5 % of the deficit. That is why each moved the
count by one page and stopped.

**Where the sheets go.** Ink extent per page on the Google export of `041122` against the source:

    pages 1-6   reproduce the source within 1.0 pt of the last ink row
    page 7      159.0 pt dead      page 8   277.0 pt dead, no source page
    page 9      108.0 pt dead      page 10  730.0 pt dead, no source page
    page 12     636.0 pt of blank above the first ink

    dead band 1540.0 pt on Google against 347.0 on the source = 1193.0 pt wasted

**The mechanism is a non-splitting table pushed.** Row rules matched Google against LibreOffice on
page 7: Google is **+118.6 pt** lower by row 22, of which **8.2 pt is the staircase and 110.4 pt is
five rows Google lays 17-32 pt taller than LibreOffice lays the same cells in the same bytes**.
Table `@400`'s 23rd row is 231.5 pt and `cantSplit`; from 675.5 it needs 909 pt of an 841.9 pt page,
so Google pushes it and everything after onto page 8 — one push per segment, which is exactly why
segments 7, 8 and 9 each overflow by one sheet. `62_table_columns` reads **23 against the source's
14** and `66_table_cell_width` **9 against 3**: the columns are not the source's, so the cells wrap
into more lines.

**And an arm that removes the staircase in full, faithfully, does not clear the refusal.** Every
`w:trHeight` declared 8 twips under the bucket Google lays, bucket taken from the cumulative height,
every row keeping its source height: **Google 11 / 11 / 11**, LibreOffice 9 / 9 / 10, score
**24 / 47 — the same failing set as HEAD's 24 / 47**. Not landed: a faithful repair of the wrong
thing, and it would cost every row of every table 8 twips of declared height.

**So the next arm is not a height arm.** It is the column geometry of `@400` and `@407`.

The other agent settled the 1 pt question at its source: `TextPosition.getYScale()` is exactly
`Tf x Tm x CTM`, unrounded — measured `getFontSize()=1.0`, `getFontSizeInPt()=6.0`,
`getYScale()=6.0` on this document, with the model holding 1.0. So `PdfToWord:2231` is the one wrong
expression and the bug is fixable in a line. **It must not land alone:** with the true sizes the table
model lays all 88 rows taller and `041122` goes **Google 12 -> 29, LibreOffice 9 -> 23** (fillable
12 -> 30). Blast radius **21 of 244** documents, 19 of them with unchanged page counts and identical
non-space character counts. The size fix and the geometry fix have to arrive together.

## What remains

* **Stage A, 3 Google refusals.** The mechanism is now localised to the COLUMN GEOMETRY of the two
  large tables, not the row height: the staircase is 63.0 pt of a 2525.7 pt deficit and removing all
  of it leaves the refusal standing. Ruled out by measurement, not reasoning: the row staircase (full
  removal, 11/11/11), the cell `w:before` (inert once clamped), text size (15 pages at 6 pt), the
  style size (inert), 97 % of the 2653 anchored shapes (inert, prior run), `hRule="exact"` (clips,
  then refuses), `cantSplit` (inert), cell margins (already 0).
* **Stage B, 202 pending rows.** Untouched, correctly — they wait for Stage A.
* **Stage C, 231 documents from clean in Google.** Not reached.
* The 1 pt text on the two forms: the fix is one line at `PdfToWord:2231` (`getYScale()`), blast
  radius 21 of 244, and it must land WITH the table-geometry fix or it takes these documents to 29
  and 23 pages.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 12.0 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:11 | **reverted** | 0/None | w:noWrap on table cells whose recorded text size is below 2.5 pt (92 cells corpus-wide, all in the two Account forms). The FORM NO.60 row growth is real (rows 17-21 declared 29.1/41.0/41.0/40.8 pt, la |

## Why nothing moved, in this run's own words

> Nothing became clean and the refusal count did not move: Google 3 of 244, LibreOffice 0 of 244,
> before and after. What moved is the instrument and the class.
>
> Four runs were stuck on a control failure - "a clean build of the same engine hash emits different
> bytes, 1452 paragraphs against 1273" - and had concluded that no arm on this class could be judged.
> That was the tool. `cache-vs-build.py` built with `ConvertOne`, which is not how the corpus is
> built, so it compared the tree against a document the corpus never produces. Fixed and measured:
> 0 of 3 -> 3 of 3, 20 of 20 on a wider sample, and an altered document is still caught.
>
> Then the measurements, and they overturned this run's own starting hypothesis. The row staircase
> the class has chased for four runs is 63.0 pt of a 2525.7 pt deficit. Removing all of it,
> faithfully, gives 11/11/11 and a score of 24/47 - the same as HEAD. The surplus is a non-splitting
> table pushed because Google's cells wrap taller than LibreOffice's in the same bytes, and the
> columns are 23 where the source has 14.
>
> And the thing the refusal has been hiding: these two forms render 46,880 characters at 1 pt
> against a source drawn at 6, because the size lives in the text matrix and `PdfToWord:2231` reads
> the `Tf` operand. That is fixable in one line and must not land alone.

### The run before this one said

> Nothing became clean, and the refusal count did not move: Google 3 of 244, LibreOffice 0 of 244,
> before and after. What did move is the instrument, and the class.
>
> Four runs had been stuck on a control failure — "a clean build of the same engine hash emits
> different bytes, 1452 paragraphs against 1273" — and had concluded that no arm on this class could
> be judged. That was the tool. `cache-vs-build.py` built with `ConvertOne`, which is not how the
> corpus is built, so it compared the tree against a document the corpus never produces. Fixed and
> measured: 0 of 3 -> 3 of 3, 20 of 20 on a wider sample, and an altered document is still caught.
>
> Then the measurements. Font size is not the page-count lever: 6 pt emits 15 pages, the style size
> is inert. And the one arm that reaches the source counts — collapse the row floor, zero the cell
> `w:before` — reaches them by deleting the table geometry, and scores 26/47, which would be the
> worst document in a corpus whose median is 40. So the class is now bounded from both sides, by
> measurement, and the next run does not have to rediscover either bound.
>
> And the thing the refusal has been hiding: these two forms render 46,880 characters at 1 pt
> against a source drawn at 6. Their size is in the text matrix (`/TT0 1 Tf`, `6 0 0 6 Tm`) and
> `PdfToWord:2227` reads the `Tf` operand. That is a content defect, not a page-count defect, and it
> is why these documents are not one page-count fix from clean.
>
>
> The three page-count refusals are not three defects. They are one: the engine writes text into a
> table cell at a size and a measure the page never used, and Google lays the extra lines while the
> row is `cantSplit` and `atLeast`, so the row grows and the table spills.
>
> Measured on 041122-Account_Opening_Form, Google's export of this build's own bytes: the FORM NO.60
> table's rows 17-21 are declared 29.1 / 41.0 / 41.0 / 40.8 pt and laid 52 / 73 / 58 / 57 pt. The
> growth is one cell per row - a 456 twip (22.8 pt) trailing column carrying a truncated copy of the
> description at 1 pt, which Google lays as 8-9 lines of 2.7 pt each where the model charges 24 twips
> (1.2 pt) a line. 92 such cells exist in the corpus and every one of them is in these two documents.
> LibreOffice charges the same 1.2 pt and does not grow, which is why this is 9 sheets there and 12 in
> Google: the LO leg cannot see this class at all.
>
> The arm that followed from that diagnosis - `w:noWrap` on every cell set below 2.5 pt - changed the
> bytes and moved no page: 14 / 14 / 19 before and after, measured in Google on this pod's own build.
> So the wrapping is not what charges the row; the cell's CONTENT is. The next form must ask why a
> truncated copy of the description is written into a rule sliver at all, not how to stop it wrapping.
>
> And the control itself is in doubt: the store's numbers reproduce from the cache (12 / 12 / 11) while
> a clean build of the same source renders 14 / 14 / 19 in Google. `cache-vs-build.py --all` reports
> 187 of 244 cached .docx rebuilding to the cache and 57 not. Until the pipeline names which binary the
> cache is, every page-count arm is judged against a document nobody can rebuild - which is the
> mechanical reason this class has survived four runs.
>
>
> Nothing became clean, but the document moved, and it moved further than in any of the four
> runs before this one.
>
> Three runs had measured the **paragraph** population on these refusals - paragraph marks on the
> empty in-cell fillers, a real 1 pt run in them, and the declared `w:line` of the tail paragraphs.
> All inert. The 23:57 run closed pointing the next run at "a construct that changes how many lines
> Google lays", and the obvious candidate was the 2653 anchored shapes.
>
> Arm B killed that: 97 % of the shapes removed, Google still 12.
>
> Arm F answered it instead. Delete the 26 tables and nothing else and Google renders the source's
> 9 pages. Every previous arm had been measuring a population that contributes none of the surplus.
>
> Arm G found a third of it: 681 cell paragraphs carrying 4461 pt of `w:before` on rows declared
> `hRule="atLeast"`. 12 to 11.
>
> The second agent then found the law the engine already writes down at `DocxWriter:109`:
> `laidTw(d) = (round(d/15) + 1) * 15`. Google lays every declared `w:trHeight` at the next 0.75 pt
> lattice point plus one pixel, so it never lays a row at or below its declaration - +62.95 pt over
> this document's 88 rows, against 47.2 pt of room on the two segments that are 99.4 % and 95.0 %
> full.
>
> Arm I applied that: declare 8 twips under the lattice point. **12 to 10 pages.** First arm in
> four runs to clear more than one surplus page.
>
> It is not 9, so the row is open and nothing is claimed as fixed. Arms J and K bound what is left:
> a further bucket buys nothing, and the cell `before` does not compound with it. One page is still
> inside the tables and is neither the row height nor the cell `before` - and that, with the lattice
> rule ready to land at `DocxWriter:9560` / `:9643-9646`, is the next run's start.
>
> No engine change is in hand, because the lattice rule touches 152 of 244 documents and the Google
> leg for that cannot be measured in one slot. Landing it unmeasured is the failure mode OWNERSHIP
> names first.
>
>
> Nothing moved because the mechanism was in the wrong population, and this run's job was to
> find out which one.
>
> Three runs before this one measured the **paragraph** population on these three refusals:
> the paragraph mark on the empty in-cell fillers, a real 1 pt run in the same fillers, and the
> declared `w:line` of the tail paragraphs. All three were inert. The 23:57 run closed with the
> conclusion that what is left is "a construct that changes how many lines Google lays, not how
> tall each one is" - which is right about the construct and pointed the next run at the obvious
> candidate, the 2653 anchored shapes.
>
> Arm B killed that: 97 % of the shapes removed, Google still renders 12.
>
> Arm F answered it instead. Delete the 26 tables and nothing else, and Google renders exactly
> the source's 9 pages. So the surplus sheets are the tables, and every previous arm was measuring
> a population that contributes none of them.
>
> Arm G found the first third of it: the 681 cell paragraphs carry 4461 pt of `w:before` between
> them, on rows declared `hRule="atLeast"` that Google grows to its own content. Zeroing it takes
> 12 to 11. Arm C and arm H say Google ignores `hRule="exact"`, so the row cannot be pinned from
> the declaration - the content has to get shorter. Arms D and H say `cantSplit` and cell padding
> are not it either.
>
> That leaves two pages, and the arithmetic says where they are: declared segment 7 is 836.5 pt of
> 841.9 and segment 8 is 800.1 of 841.9, so both spill on any growth at all. The cell `before` is
> one page; the other two are inside the tables and are not the row declaration, not `cantSplit`,
> not cell margins, and not the shapes.
>
> No patch is in hand, and none is claimed. What is in hand is the localisation, and it is the
> first time this document has been pinned to one population in four runs.
>
>
> Three arms, all refuted, and the refutations are the result rather than a failure to produce one.
>
> The class asks a question that the docx cannot answer: how many line boxes Google will lay on a
> page. This run answered it two ways and both say the same thing.
>
> **The declared pitch is not the number.** Arm 3 took 5.6 pt of declared height off a page the prior
> run had measured as 2.0 pt over its sheet, and the Google render did not move at all — every one of
> the twelve sheet content bottoms was identical to the HEAD leg to 0.1 pt. Google lays its own
> 1.18 em line box whatever `w:line` says in this range. So every arm that doses the declared pitch
> — bucket, shave, reserve, gap, `autoSlack`, `autoEm` — was dosing a number Google never reads. That
> is why eight previous attempts each moved the count by exactly one page and none cleared it.
>
> **The empty paragraphs are not the number either.** Arms 1 and 2 tried to cheapen the 173 empty
> in-cell filler paragraphs, by the paragraph mark's `w:sz` and then by a real 1 pt run. Both returned
> 12. And the census showed why there was nothing to gain: 172 of the 173 are the cell's only
> paragraph, so the DOCX schema requires them, and the suggestion this run was handed ("merge the
> in-cell spacers") had nothing to merge.
>
> **What the arithmetic leaves.** Source page 7 of 041122 lays out at ~1121 pt in Google against an
> 842 pt sheet — 1.33 sheets — while LibreOffice fits the same content in 829.5 pt. The gap is the
> line-box model, on every line, and the engine already models it exactly (`googleLineExcessTw`,
> `DocxWriter:6486`). It is deliberately kept out of the page-break test because putting it in
> rewrote 183 documents of the 233 that fit today (`DocxWriter:1980`). So the pipeline is not missing
> a measurement; it is declining to act on one it has, for a reason it measured.
>
> That is the honest state of the class: clearing these three needs a construct that changes **how
> many lines Google lays**, not how tall each one is — and the two routes to that are fewer lines or a
> smaller em, both of which the 42 checks read as fidelity loss. Nothing this run tried could have
> closed a row, and the run says so rather than dressing three inert probes as progress.
>
>
>
>
>
>
> The arm was not wrong; the control was. I built same-baseline fragment grouping, converted the three
> refusals, and measured Google twice under unique names - the arm at 14/14/19 and a control built from
> the same tree with no arm at 14/14/19. A neutral arm cannot close a gap, so nothing moved.
>
> But the control was supposed to read 12/12/11, which is what the store says. It did not, and a clean
> build of the same engine hash emits different bytes (1452 paragraphs against 1273). So no arm on this
> class can be judged until the control is re-measured on the bytes the tree actually builds. That is
> what this run hands the next one: cache-vs-build.py, which converts and compares, and a rate - 3 of 4
> on the refusals, 2 of 14 at random.
>
> Accounts share 9% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 27% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 12.0 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `textpagerow-size-01-01` | which expression produces Glyph.size, and what a get | 03:19 | - | - |
| `colupagestructure-census-02-01` | where the surplus sheets of 041122 go, and an arm th | 03:19 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:00 → running · 1h 20m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **38.1 min** — from 02:29:25, after `report` |
| Silences over 2 min | 6 |
| Time with no tool call | **77 min of 79 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| fix - diagnose and change the engine | **10 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `#################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `page-count:041122-Account_Opening_Form -> reverted`
- `hypothesis: Google ignores w:line=1 exact and lays one box per paragraph at the TableText style size; testing`
- `landing the cache-vs-build control fix: 0/3 -> 3/3, negative control catches an altered doc`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN (relay 21:15, all with controls in one Drive pass, gpage-local.py on released bytes): (1) the BREAK-RUN CHARGE is REFUTED - giving a page-break paragraph's run the mark's own sz=2 (18 documents, 47 paragraphs corpus-wide) moves nothing: Google 12/12/11 unchanged, LibreOffice 9/9/10 unchanged. Google bills a break-only paragraph at its PARAGRAPH MARK. Do not spend a slot on the breaks. (2) THE ANCHOR CHARGE on top of it takes both forms 12 -> 11 reproducibly, and the census of that export answers the blank-sheet question: page 9 holds everything at 843.9 pt of an 842.0 pt sheet (2.0 pt OVER), the break paragraph is stranded on p10, the break pushes the panel to p11 and p10 is left empty. So the blank sheet is a 1.9-2.0 pt OVERFLOW, not a freed page - there is no freed page. A construct that takes ~2 pt off that page collapses it. NOT LANDED: it buys 11 and never 9, and it costs 8 documents one check each (59_shape_anchor x5, 46_text_crossing_rule, 44_header_footer, 25_invisible_text), which regress.py --check refuses. Do not re-derive it. (3) FONT FAMILY NAMES ARE NOT THE WRAP COUNT - every w:rFonts names a hyphenated family (Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu); de-hyphenating every name makes Prakashan WORSE, 11 -> 13, and leaves 041122 at 12. Google resolves those names. (4) MEASURED BY SUB-AGENT B, and it corrects the previous run's reading: nine explicit page breaks lock Prakashan at 10 pages, and a variant that removes 212 pt still renders 10 in LibreOffice - so shrinking Prakashan CANNOT push LO under 10; the cost of shrinking is CONTENT, not pagination. Its hRule=exact row arm passes the page test (>=155.8 pt off Google, need 95) and is disqualified because on Google it clamps away ~155 pt of Nastaliq and Arabic cards - a hidden overflow, not a fit. NEXT ARM on the two forms: a construct that shaves a page whose laid height misses the sheet, scoped on the RENDERER-MEASURED height, not ctx.budgetTw - the writer's own budget has been the wrong number at every attempt on this document. NEXT ARM on Prakashan: the 6801 twips of Google line-box excess is >=307 pt of WRAP COUNT, which no height construct can see; the font-name route is refuted, so the remaining untested term is the table's cell width / text-extent arithmetic.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
