# THE REWRITE IS LOAD-BEARING ON THE TWO FORM DOCUMENTS, AND THE SIGNED-DEBT ARM IS INERT

17 Dec 2026, fixer slot 09:54-. Stage A: Google 7 refused of 244, LibreOffice 0 refused of 244.
Three attempts, every one refuted on a measurement. Engine unchanged (`cc26032089ec6e51`), corpus rebuilt at
HEAD, 0 of 244 `word/document.xml` differ from the pre-arm snapshot.

---

## 1. ATTEMPT 113 - "a rewrite may not replace a page that fits with one that does not" - REFUTED ON GOOGLE

**What the code does today.** `DocxWriter.java:2715` abandons an auto rewrite only when
`pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0` - i.e. only when the rewrite came out
SHORTER and paid nothing. It has no rule against the opposite: a rewrite that comes out LONGER than
the sheet on a page the exact model had inside it.

**The census, measured over all 244 on this pod** (`-Dp2w.debugFlow=1`, one JVM, stderr captured):

    AUTOPAGE lines                 225   (the rewrite fires on 225 pages)
    of those, auto > budget
      while exact <= budget         36   pages
    documents carrying one          28

Worst case, `041122-Account_Opening_Form` page 1: `exact=16742` of `16836` (fits) becomes
`auto=28894` - 12,058 twips over the sheet from a page that needed nothing. That document and its
filled variant are two of the seven live Google refusals.

**The arm.** One boolean, no threshold, no document name:

```java
boolean rewriteOverruns = autoTw > pageBudgetTw && writtenTw <= pageBudgetTw;
if (rewriteOverruns || (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0)) {
    pg.setLength(0); pg.append(exactXmlBefore); ...
```

**Measured, both legs.**

| | Google pages | instrument |
|---|---:|---|
| HEAD control, rebuilt this run | **12** | `gpage-local.py`, uploaded through Drive, exported PDF |
| arm (rewrite abandoned) | **19** | same tool, same folder, same run |

The control was re-measured today rather than read from the store: 12 pages, last page ink bottom
**11.2 pt** - the twelfth sheet carries two characters and nothing else.

**Verdict: the rewrite is load-bearing.** On these form documents the `w:line="240" w:lineRule="auto"`
the rewrite writes is what makes Google lay the page at the pitch the writer believes. Reverting to
the exact page costs 7 pages on one document. The model's `google=` figure (22667 for a page it calls
"exact") is not what Google does to the exact page - Google lays it far taller. **Any future arm that
reads `AUTOPAGE google=` as a prediction of the exact page is reading a number that has now been
measured wrong in the safe direction.** Do not rebuild this arm.

## 2. WHAT THE CONTROL EXPORT SHOWS ABOUT *WHY* 041122 IS 12 PAGES - THE PAGE IS NOT FULL WHEN IT BREAKS

From the HEAD export (`/scratch/work/gpage-local-ctl17dechead041122.pdf`), per page: ink extent and
character count, against the source PDF:

| Google page | blocks | ink y | chars | source page (chars) |
|---:|---:|---:|---:|---:|
| 1 | 73 | 2-661 | 3914 | 1 (3604) |
| 2 | 54 | 2-662 | 3910 | 2 (3809) |
| 3 | 19 | 2-400 | 565 | - |
| 4 | 56 | 2-654 | 5055 | 3 (5610) |
| 5 | 10 | 2-275 | 11517 | 4 (5162) |
| 6 | 4 | 2-227 | 10152 | 5 (11535) |
| 7 | 35 | 3-687 | 3320 | 6 (10112) |
| 8 | 21 | -5-490 | 3295 | 7 (3473) |
| 9 | 66 | 2-733 | 2724 | 8 (3446) |
| 10 | 10 | 5-128 | 778 | 9 (2086) |
| 11 | 18 | 2-792 | 507 | - |
| 12 | 1 | 9-11 | 2 | - |

**Pages 1 and 2 break at y=661 and y=662 on an 842 pt sheet** - 180 pt of the page is empty when
Google breaks it, and the page carries 3914 characters where the source page carried 3604. So the
defect on this document is not "the page is too full": the writer packs MORE text onto the page than
the source did, and then something that does not fit in the remaining 180 pt - a block that cannot
split - is pushed whole to the next sheet. The last sheet holds two characters.

That is the shape the next arm on 041122 should attack: **not spacing, but what Google refuses to
split**. A page that breaks with 180 pt of blank paper under it is a page whose break is a keep-together
decision, not a height.

## 3. ATTEMPT 114 - THE SIGNED-DEBT ARM - INERT ON ITS TARGET, AND IT MOVES TWO CLEAN DOCUMENTS

`FINDINGS/17DEC-THE-CHARGE-IS-THE-DEFECT-FOUR-SINGLE-PAGE-OVERFLOWS-agent.md` §3.3 proposed six
repairs. A source audit (this run) found only one that survives contact with the code:

```java
// DocxWriter.java:2784, before
if (autoSlackTw >= 0 && wantTw > 0) {
// after
if (wantTw > 0) {
```

On `itr-computation-with-slab-table` the arithmetic is real: `FOOTERGAP grow=6619 gave=0 auto=17081
budget=16836`, so `autoSlackTw = -245` and `wantTw = 1531 + 245 = 1776`, and the guard is the only
thing between the page and a payment.

**Measured, built, whole corpus converted, `word/document.xml` compared document by document:**

    changed under the patch : 2  -  property-tax-receipt, admit-card
    itr-computation-with-slab-table : IDENTICAL (document.xml byte-identical)

`itr` is unchanged because the page has no top-level `w:before` of 1776 twips to pay: `AUTOSCOPE
box=20 cellGrow=6619` - 6619 of its 6639 twips of growth are inside table cells, and
`shaveGapThatCanPay` refuses a gap inside a table (`:1539`). So the guard was never the blocker; the
instrument it would unlock has nothing to unlock it with.

**Verdict: dropped unmeasured in Google.** It clears no refusal and changes two documents no refusal
names, so there is no page-count question left to ask of it. The audit's own falsifier ("build it and
run itr - `AUTOSLACK gave=0` means no top-level gap holds 1776") is what answered it.

## 3b. ATTEMPT 115 - "THE ROW THAT WILL NOT SPLIT" - REFUTED, AND THE TAG IS PROTECTIVE

The control export's page-break at y=661 of an 842 pt sheet names a mechanism worth testing: a row
that does not fit the remaining 180 pt, pushed whole. `041122` declares 88 rows, and **exactly one is
taller than 180 pt - 4630 twips (231 pt)**. Every row carries `w:cantSplit`.

So the tag went behind a property (`-Dp2w.cantSplit`, default 1 = every document unchanged), and the
tag was removed for one conversion and measured through Drive:

| | Google pages |
|---|---:|
| HEAD control, same instrument, same run | **12** |
| `-Dp2w.cantSplit=0` | **14** |

**Refuted, in the wrong direction.** Letting the renderer split those rows costs two more sheets, not
fewer. The row is not being pushed for want of a split: it is being pushed because Google lays it
TALLER than the 231 pt declared, and a split row then re-wraps each half taller still. `w:cantSplit`
is protective on this document. Do not rebuild this arm.

What this leaves is a narrower question than "who breaks the page": the row is declared 4630 twips and
Google lays it at more. That is the same undercharge §4 finds on `eq-matrix-05` and
`script-devanagari-heavy-08` - a page that fits its own model by thousands of twips and still spills.

## 4. WHAT IS LEFT ON THE SEVEN

| document | want -> got | what the engine says now |
|---|---|---|
| 041122-Account_Opening_Form | 9 -> 12 | rewrite fires, lands 28894 on a page that fit; Google still 12. Break is a keep-together at 180 pt of blank paper (§2) |
| Account_Opening_Form_Fillable_filled | 9 -> 12 | same document, same pages |
| Prakashan_Print_Fidelity_Handbook | 10 -> 12 | one page of the ten overruns under the rewrite; two extra sheets |
| 330_cad_drawing_sheet | 1 -> 2 | `AUTOSLACK slack=158 want=1373 gave=1373` - it already pays; model lands 10373 of 11904 and Google still spills |
| eq-matrix-05 | 1 -> 2 | `AUTOPAGE ABANDONED - the rewrite paid nothing`; model 8447 of 16836, Google 13007 |
| itr-computation-with-slab-table | 1 -> 2 | model 17081 of 16836 after the rewrite; no top-level gap to pay (§3) |
| script-devanagari-heavy-08 | 1 -> 2 | no AUTOPAGE, no AUTOSCOPE: model 12896 of 16836 and Google lays it over the sheet - an uncharged construct, not a spacing debt |

`eq-matrix-05` and `script-devanagari-heavy-08` are the two where the writer believes the page is
comfortably inside the sheet (8447 and 12896 of 16836) and Google does not. A page that fits by 8390
twips and still spills is not a page-count arithmetic problem; it is a construct the model does not
charge at all. That is where the next arm should look.

---

**Instrument note.** `gpage-local.py` measures a sandbox build through Drive with no release tag:
`upload(toolkit="google_drive", tool_slug="GOOGLEDRIVE_UPLOAD_FILE", path=...)` -> `s3key` ->
`gpage-local.py --keys keys.json`. Four documents measured in 100 s. This is the cheap path the 16 Dec
finding did not have, and it is what made a both-legs refutation possible inside one run.
