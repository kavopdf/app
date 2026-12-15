# The band scope selects 22 % of the corpus, and the floored-line charge cannot pay the page

**15 Dec 2026 · fixer, second run · slot 15:50 IST.** Stage A. Google refused **9 of 244**,
LibreOffice refused **5 of 244**, both read from `gverify.py --report` and confirmed by
`pagecount.py` at the start and at the end of this run, all 244 rows stamped on the engine in the
tree `574f5e4b1eddaf85`.

One arm built, measured and reverted. No document moved. Two numbers below are new and they are the
reason the next run should not build this arm or any other arm scoped by the band.

---

## 1. What was built

`DocxWriter.flooredLineDeficitTw()` plus its per-paragraph share, and one call site in `fitPage`.

The law is the one the file already trusts. `spacing()` writes a flowing line's box as the pitch the
PDF drew, and the reader floors that pitch at the em, so a floored line is written
`w:lineRule="exact"` with a `w:line` far below the box the renderer lays. The 15 Dec floored-line
finding measured the two renderers on this pod: `w:line="13" exact` is laid at **0.65 pt by
LibreOffice and 12.98 pt by Google** — 1.18 em of an 11 pt line, which is exactly `GOOGLE_LINE_EM`.
So the writer charges 0.65 pt for a line Google lays at 1.18 em.

`autoBoxDeficitTw()` already charges exactly this deficit — but only for a paragraph whose
`lineRule` is `auto` **and** whose runs carry more than one `w:sz`. The arm asked the same question
of an `exact` line, which is where the floored lines are:

    deficit = max(0, round(GOOGLE_LINE_EM * maxSz/2 * TWIPS_PER_PT) - w:line)

charged only when `lineRule="exact"`, never negative, top-level paragraphs only, tables and text
boxes skipped by depth — the same walk `autoBoxDeficitTw` does.

**The scope, and it is the part this finding is about.** Charged document-wide the law fires on
**138 of 244** documents (measured by running the same walk in Python over all 244
`word/document.xml`: `416_many_tiny_pages` alone carries 1199 floored lines, `Prakashan` 57,
`317_rti_response` 26, `eq-matrix-05` 23, `script-devanagari-heavy-08` 11). That is the blast radius
the 15 Dec writer-side floored arm was refused for. So the charge was applied **only where it
changes the page's verdict**: only when it takes the page from outside the band Google actually
requires — `GOOGLE_UNDERCOUNT_TW = 1531` of slack, measured on `76_devanagari_table` — to inside it.
The debt is then paid the way the RTL arm pays it, `shaveEvenly()` capped at `EVEN_SHAVE_STEP_TW`
(128 tw) per gap, because the deficit is spread over every floored line and a largest-first shave
re-lays the page.

Built in 8 s. Converted all 244 in 38 s. Both builds are deterministic: two runs of the same build
gave **0 of 244** differing `sha256(word/document.xml)`.

## 2. What it measured

| | |
|:--|:--|
| documents whose `word/document.xml` changed against the HEAD build | **54 of 244** |
| documents the arm fires on among the 9 Google refusals | **1** — `script-devanagari-heavy-08` |
| its numbers | debt **2739 tw**, slack after the charge **1306 tw**, want **225**, paid **216** |
| `eq-matrix-05` | **not reached**: debt 5109 tw against **8389 tw** of slack |
| Google refusals cleared | **0** |
| Google page counts spent on this arm | **0** — see §3 |

`041122`, `Account_Opening_Form_Fillable_filled`, `Prakashan`, `300_prescription_rx`,
`330_cad_drawing_sheet`, `itr-computation-with-slab-table` and `price-list-right-aligned-amounts` do
not fire it: their deficit is 690, 938, 10799, 23, 293, 0 and 0 tw, and `Prakashan`'s pages sit far
below the band.

## 3. Why it cannot be a fix, stated before a Drive round trip

`script-devanagari-heavy-08` is 1 source page, LibreOffice already renders it at 1, and Google
renders 2 with 13 words and 80.16 pt of ink on the second sheet. The source's own last ink is at
642.72 pt of an 841.89 pt sheet, so the page has 199 pt of white space at the bottom and Google's
render still spills: **Google lays roughly 5580 tw more than the source drew.** The arm recovers
`2739 + 216 = 2955 tw` — 53 % of it. A page that ends 1306 tw inside the band with a 1531-tw
requirement cannot come back to one sheet by paying 216 tw out of gaps.

That is arithmetic on numbers the engine prints, so no page count was bought to confirm it. This is
the same reason every earlier band arm ended where it did: **the band is a slack test, and these
pages are not short of slack, they are short of height.**

## 4. The number the next run needs: the band scope is not narrow

`54 of 244` documents changed. The scope was written to be narrow — "only where the charge changes
the verdict" — and it is not, and the reason is structural rather than a tuning mistake:

* the band is 1531 tw, and most of this corpus sits within 1531 tw of its own budget because the
  writer squeezes and shaves every page towards the paper;
* the charge is the page's whole deficit, so the window that satisfies
  `pageBudgetTw - 1531 < writtenTw + deficit` and `writtenTw <= pageBudgetTw` is
  `(1531 + deficit)` twips wide — wide enough to hold 22 % of the corpus.

**So any arm scoped as "the pages near the band" is a document-wide arm in disguise.** Measured
here, on this corpus, at HEAD. A run that proposes such a scope again should read this line first.

## 5. What this run did not establish

* **No Google page count was measured on the arm.** The arithmetic in §3 refutes it first; spending
  nine Drive round trips to confirm a 53 % recovery is ceremony, and the run before this one was
  right to say so in the same words.
* **The ~5580 tw by which Google exceeds the source on `script-devanagari-heavy-08` is not
  attributed.** The floored-line law accounts for 2739 of it (49 %). The remaining ~2840 tw — about
  11.8 pt on each of the document's 12 top-level paragraphs — is the same unexplained quantity the
  15 Dec per-element finding records for the Indic documents, and it is not charged by any constant
  in `DocxWriter`. `LEADDBG` measures Noto Serif Devanagari at 1.555 em against `GOOGLE_LINE_EM`
  1.18 em, which would be 0.375 em a line: at 11 pt over 12 paragraphs that is 990 tw, so even that
  face-corrected charge leaves ~1850 tw unaccounted. **The next measurement on this class is that
  remainder, not another construct.**
* **The Google export PDFs are still not kept.** `gverify.py:568` writes `<name>.refused.pdf` into
  `/scratch/work/p2w/gverify/gd/`, which does not exist on this pod and holds nothing in the repo,
  so every question of the form "how tall did Google actually lay this page" is answered by
  inference from a page count. Keeping that export would be the cheapest instrument this class
  could gain, and it is a one-line change to a tool this pipeline owns.

## 6. What a next arm on this class has to do differently

Not another charge, and not another band. Two of the nine are explained by nothing this run could
find: `eq-matrix-05` has **8389 tw of model slack** and Google still makes two sheets of it, and
`script-devanagari-heavy-08` has **4045 tw** and Google makes two. The other four of the six
one-sheet refusals (`300_prescription_rx`, `330_cad_drawing_sheet`,
`itr-computation-with-slab-table`, `price-list-right-aligned-amounts`) land **172, 158, 400 and 553
tw** under budget — they are inside the band and Google spills them anyway, which is what
`GOOGLE_UNDERCOUNT_TW` says and what the `autoSlack` arm already tries to pay and does not.

That splits the class in two and it has been treated as one all week:

* four pages are inside the band and need the band paid — the `autoSlack` arm is the right shape and
  is blocked because `shaveGapThatCanPay` refuses a partial payment;
* two pages are nowhere near the band and have a height cause nobody has located, and
  `eq-matrix-05` is the one to take because it is wrong by half a sheet and it is 1 page in
  LibreOffice.

**A single arm cannot be right for both, and the ledger's 65 rows are what it looks like to keep
looking for one.**
