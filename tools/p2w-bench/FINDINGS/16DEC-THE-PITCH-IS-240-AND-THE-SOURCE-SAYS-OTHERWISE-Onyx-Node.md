# 16 DEC — THE PITCH IS 240 AND THE SOURCE SAYS 180: WHERE THE 240 COMES FROM, WHAT IT COSTS, AND ONE GENERAL RULE THAT PUTS THE SOURCE'S OWN PITCH BACK

**Run:** agent, `kavopdf/app @ eb0373a14e3d91261978725cae43b639228e0a5c` (`eb0373a14`), engine
`7cef7b3b4a2da27c`, 244 of 244 documents in the corpus.
Every number below was produced in THIS run, from the engine's own printed lines and from the
bytes it wrote. Nothing is carried over from an earlier finding except where it is named as such.

**Headline.** The 240 is `DocxWriter.java:348`, `int lineOut = 240;`, and it is the correct
declaration of ONE LINE for Word and LibreOffice and the wrong number for Google, which reads
`w:line` as twips. The source of `041122` page 5 draws **78 baselines at 9.00 pt (180 tw)**; the
page the writer emits carries **18510 tw = 925.5 pt of pitch on an 842 pt sheet**. Both mechanisms
the brief asks about are present, and the counts are below. One general change — the pitch written
as the box, `w:line = <pitch> w:lineRule="exact" w:before="0"`, scoped to the page the writer
already rewrites — was implemented behind `-Dp2w.pitchfromsource=1` and **measured on both
documents and on the full 244-document corpus at the `.docx` leg; it is NOT landed, because the
pixel leg was not scored and `regress.py --check` was not run.**

---

## 0. Three things in the brief that the measurement corrects

Said first, because a finding built on a wrong premise is worse than no finding.

1. **The rule on those paragraphs is `auto`, not `exact`.** The brief says "nearly all with
   `<w:spacing w:before="0" w:line="240" w:lineRule="exact"/>`". The bytes say
   `w:lineRule="auto"`. That matters: under `exact` the 240 would be 12 pt in every reader; under
   `auto` it is 12 pt only in a reader that reads `w:line` as twips, and one line box in a reader
   that reads it as a multiple. The whole defect lives in that difference.
2. **Page 5 holds 101 text lines on 78 baselines, not 125.** Measured with PyMuPDF on the source
   PDF: 101 line objects, 109 spans, 78 distinct baselines (the same 78 at 0.1, 0.3, 0.5 and 1.0 pt
   tolerance). The **78 baselines is exactly right**; 125 is not reproducible by any of the three
   counts.
3. **The page-5 excess is not 91 × 12 pt = 1092 pt.** 77 of the 91 paragraphs carry the 240 box;
   the other 14 are floored to 1–3 twips. 77 × 240 tw = 18480 tw = 924.0 pt, and with the 14
   floored fragments the emitted total is **18510 tw = 925.5 pt**.

---

## 1. Reproduced, from the corpus and the debug output

```
export JAVA_HOME=/scratch/work/.p2w-jdk/jdk; export PATH=$JAVA_HOME/bin:$PATH
CP="tools/engine-verify/out:tools/engine-verify/libs/aar/classes.jar:tools/engine-verify/libs/aar/assets:tools/engine-verify/libs/bcprov.jar:tools/engine-verify/libs/bcpkix.jar:tools/engine-verify/libs/bcutil.jar"
java -Dp2w.assets=tools/engine-verify/libs/aar/assets -Dp2w.debugBudget=1 \
     -cp "$CP" ConvertOne /scratch/work/p2w/corpus/041122-Account_Opening_Form.pdf /scratch/work/head
```

`-Dp2w.debugBudget=1`, `041122-Account_Opening_Form`, HEAD, verbatim:

```
BUDGET written=16742 flow=16836 extra=5925 pinned=4 cellGrow=553 budget=16836
BUDGET written=16778 flow=16836 extra=3871 pinned=19 cellGrow=395 budget=16836
BUDGET written=6363 flow=6308 extra=632 pinned=7 cellGrow=474 budget=16836
BUDGET written=16807 flow=16836 extra=4345 pinned=10 cellGrow=316 budget=16836
BUDGET written=16728 flow=16728 extra=7189 pinned=0 cellGrow=0 budget=16836
BUDGET written=16716 flow=16716 extra=6004 pinned=0 cellGrow=0 budget=16841
BUDGET written=16922 flow=17041 extra=0 pinned=1335 cellGrow=4108 budget=16841
BUDGET written=16646 flow=16841 extra=237 pinned=1013 cellGrow=3950 budget=16841
BUDGET written=12392 flow=12433 extra=79 pinned=16 cellGrow=474 budget=16841
041122-Account_Opening_Form	pages=9	paragraphs=480
```

Line 5 is `written=16728 flow=16728 extra=7189 ... budget=16836` and line 3 is
`written=6363 flow=6308 extra=632` — **the brief's two numbers, to the twip.**

The same document with `-Dp2w.debugFlow=1` prints the page rewrite, which is where the pitch is
lost. Verbatim, HEAD:

```
AUTOPAGE exact=16742 google=22667 extra=5925 budget=16836 auto=28894
SHAVE over=10675 left=0 writtenTw=16436
AUTOPAGE exact=16778 google=20649 extra=3871 budget=16836 auto=26760
SHAVE over=9821 left=0 writtenTw=16436
AUTOPAGE exact=16807 google=21152 extra=4345 budget=16836 auto=27223
SHAVE over=10316 left=0 writtenTw=16436
AUTOPAGE exact=16728 google=23917 extra=7189 budget=16836 auto=33437
SHAVE over=17001 left=2074 writtenTw=18510
AUTOPAGE exact=16716 google=22720 extra=6004 budget=16841 auto=33208
SHAVE over=14241 left=1799 writtenTw=18240
AUTOPAGE exact=16646 google=16883 extra=237 budget=16841 auto=16644
```

Two readings, both from the engine's own numbers:

* **The prior finding's "1.5–1.8x" is confirmed and understated.** `auto / exact` is the rewrite's
  own height against the page it replaced: **p1 1.73x, p2 1.59x, p4 1.62x, p5 2.00x, p6 1.99x.**
* **Page 5 ends at 18510 twips.** `SHAVE over=17001 left=2074 writtenTw=18510` — the shave was
  asked for 17001 tw and found 14627 tw of gaps, so it took **every top-level `w:before` on the
  page to zero** and 2074 tw of the debt was left unpayable. 18510 tw = **925.5 pt of pitch on an
  842 pt sheet**, which is exactly the sum of the emitted page's own `w:before + w:line`.

The emitted page 5, counted from `word/document.xml` (the page split is the engine's own
`<w:br w:type="page"/>` carrier):

```
p5 paragraphs = 91
77  <w:spacing ... w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>
10  <w:spacing ... w:before="0" w:after="0" w:line="2"   w:lineRule="auto"/>
 3  <w:spacing ... w:before="0" w:after="0" w:line="3"   w:lineRule="auto"/>
 1  <w:spacing ... w:before="0" w:after="0" w:line="1"   w:lineRule="auto"/>
sum(w:before + w:line) = 18510 tw = 925.5 pt
```

The source page 5, from the PDF:

```
101 text lines, 109 spans, 78 distinct baselines (78 at every tolerance 0.1-1.0 pt)
consecutive baseline gaps: n=77  min 8.80  median 9.00  max 49.50  mean 10.39
66 of the 77 gaps are exactly 9.00 pt; baseline span 799.70 pt; sheet 841.9 pt
```

**The page drew its lines 9.00 pt (180 tw) apart. The writer emits 240 tw per line.** That is the
whole of it, and LibreOffice still renders the document at 9 pages:

```
soffice --headless --convert-to pdf --outdir /scratch/work/head/pdf \
        /scratch/work/head/041122-Account_Opening_Form.docx
python3 -c "import fitz; print(fitz.open('.../041122-Account_Opening_Form.pdf').page_count)"
-> 9
```

So does `Prakashan_Print_Fidelity_Handbook` -> **10**. Both match the brief.

---

## 2. Where the 240 comes from, and whether the per-line pitch is available there

### The literal

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, method `spacing(...)` at **line 285**,
auto branch, **lines 348–353**:

```java
348|        int lineOut = 240;
349|        if (b < 0) {
350|            lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
351|            b = 0;
352|            autoFloorHits++;
353|        }
354|        return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
355|                + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

and the arithmetic it is subtracted from, **lines 309 and 321**:

```java
309|        int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);
321|        long b = (long) beforeTw + lineTw - boxTw;
```

The construct is *correct as written for Word and LibreOffice*: `b` moves `pitch − box` into
`w:before`, and `w:line="240"` with `lineRule="auto"` declares **one** of the reader's own line
boxes, so both readers advance by `before + their own line height` = the pitch. Line 350 is the
same rule the code names in its own comment — *"a paragraph whose pitch is under one box must not
keep a whole box"* — and it fires on the 14 fragments.

### Which paragraphs take that branch

The call site for a flow line is **line 6853**:

```java
6853|                .append(spacing(beforeTw, lineTw, b.size, autoFlowLines() || ctx.autoPage, ctx.newPage))
```

so `auto` is true when `ctx.autoPage` is true, and `ctx.autoPage` is raised at **line 2446**
inside the rewrite arm whose guard is **lines 2432–2433**:

```java
2432|            if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0
2433|                    && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw) {
2434|                autoRewrote = true;
...
2446|                ctx.autoPage = true;
```

For page 5 the guard reads `16728 + 7189 + 0 > 16836`. Pages 1, 2, 4, 5 and 6 of `041122` take it; page 3 (38 % full) does not, and
its `w:line` values are all hairlines.

### Is the source's own pitch available at that call site? YES.

`flowFromBox` measures it one screen above the call, **lines 6605 and 6609**:

```java
6605|        float pitch = !ctx.newPage && ctx.lastBaseline >= 0f ? b.y - ctx.lastBaseline : -1f;
6609|        float linePt = hairlinePt(b.size);
```

and it is already *used* to place the line: `beforeTw` is solved from it at **line 6696**
(`float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;`). The exact pass
gets it right — the trace on page 5 shows every body line written `before=179 line=1`, i.e.
**180 tw = 9.00 pt, the page's own pitch, to the twip** — and the page's own sum is
`written=16728`, 836.4 pt, on 842 pt of paper. **The engine already knows the right answer before
the rewrite throws it away.** `spacing()` is handed `beforeTw` and `lineTw`, whose sum *is* the
pitch, so no new plumbing is needed.

### The trigger: the writer holds 1 pt of type where the page draws 6.5 pt

`extra=7189` is `91 × 79`, and 79 is `googleLineExcessTw(size)` at **size = 1.0**:
`(max(4f, 1.18·1.0) − 0.069)·20 = 78.6 → 79`. That is not a coincidence of arithmetic, it is a
measured property of this document:

* every run in `041122`'s `word/document.xml` is `<w:sz w:val="2"/>` — **1445 of 1445 `w:sz`
  elements are 2 half-points = 1 pt**, and it is the only document in the corpus for which that is
  true (I checked all 244; `Account_Opening_Form_Fillable_filled` is not one of them);
* the trace agrees from the other side: every page-5 line is `line=1` twip, and
  `hairlinePt(size) = min(0.069·size, 0.6485)` pt, so 1 twip means `size ≈ 0.7–1.0` pt;
* the page itself draws `6.5 pt` — the content stream sets `/C2_0 1 Tf` and then
  `6.5 0 0 6.5 25.5117 794.04 Tm`, i.e. the size is in the **text matrix**, not the `Tf` operand,
  and PyMuPDF reports `(6.5, 'Effra-Regular')` for 11208 characters of the page.

So `041122` is laid out as 1 pt type on a 9 pt pitch, `max(4f, …)` floors its predicted Google line
box at 4 pt, and the "excess" that pushes the page over the budget is computed from that. **This is
a second, independent defect and I did not trace it to a code line** — I measured the symptom
(1 pt in the bytes, 6.5 pt on the page, one document of 244), not the cause in the font-size read.

---

## 3. (a), (b), or both? Both are in the bytes. Only (a) is height.

### `041122` page 5 — both, and here are the counts

| | source page 5 | writer page 5 (HEAD) |
|---|---:|---:|
| text lines / fragments | 101 lines, 109 spans | 91 paragraphs |
| distinct baselines | **78** | 77 boxes + 13 splits |
| pitch | **180 tw = 9.00 pt** (66 of 77 gaps exactly) | **240 tw = 12 pt** on 77 of them |
| pitch laid on the sheet | 799.7 pt of baseline span | **18510 tw = 925.5 pt** |

* **(a) A uniform 240 box where the source pitch is smaller — YES, and it is the whole height.**
  77 boxes × (240 − 180) tw = **+4620 tw = +231 pt** on a page whose own text spans 799.7 pt.
  It is created twice over: by `lineOut = 240` (line 348) and then by `SHAVE over=17001 left=2074`,
  which zeroes every `w:before` on the page and leaves the 240 boxes standing — so the shave that
  exists to make a page *shorter* converts 14627 tw of gap into 14627 tw of box and pays nothing.
* **(b) Extra paragraphs because several fragments share one baseline — YES, 13 of them, and they
  cost nothing.** 91 paragraph starts for 78 baselines = **13 extra**; the 14 floored fragments
  (`w:line="1"/"2"/"3"`, `w:before="0"`) are those same-baseline splits and carry ≈ 0 tw each.
  So (b) inflates the *paragraph count* and not the page. The engine merges 9 of the 23 shared
  baselines into tab rows and splits 13 into their own paragraphs.

**Answer: (c) both — but on this page the inflation is (a) alone, and (b) is height-neutral.**

### `Prakashan_Print_Fidelity_Handbook` — the 240 is present and is NOT the inflation

| | count |
|---|---:|
| paragraphs in the emitted document | 335 |
| carrying `w:line="240"` | **68** (p5 9, p7 27, p8 9, p9 17, p10 6) |
| zero-height fragments (`w:before="0"`, `w:line ≤ 12`) | 10 in the auto construct |
| source baselines per page | 37 62 68 26 45 34 41 68 48 46 |

The source's own median pitch on the five pages that carry the box is **21.25 / 19.75 / 11.60 /
11.00 / 14.20 pt**, so a 240-tw (12 pt) box is **at or below the source's pitch on four of the
five** — p9 is the only page where it is 1 pt larger. And the rewrite's own height confirms it:

```
AUTOPAGE exact=14814 google=16738 extra=1924 auto=14998   p5   1.01x
AUTOPAGE exact=16533 google=22488 extra=5955 auto=18173   p7   1.10x
AUTOPAGE exact=16386 google=18246 extra=1860 auto=15976   p8   0.97x
AUTOPAGE exact=20028 google=26829 extra=6801 auto=20739   p9   1.04x
AUTOPAGE exact=15252 google=16628 extra=1376 auto=15283   p10  1.00x
```

**0.97x–1.10x.** On `Prakashan` the paragraph box is not what inflates the page; what does is
`google − exact` (the per-line Google line-box excess: 1924, 5955, 1860, **6801**, 1376 tw) plus
the row growth (`pinned=4710` on p8, `2113` on p10) plus a flow that is already over the sheet on
p9 (`written=20028` against `budget=16836`, before any excess is added). **A rule aimed at the 240
does nothing for `Prakashan`.** That is said plainly because it is the honest answer to "the general
cause of the inflation in both".

---

## 4. ONE general rule

> **A flow paragraph's advance must be written as the pitch the page drew, in the one form all
> three readers read as the same number: `w:line = <pitch in twips>` with `w:lineRule="exact"` and
> `w:before = 0`, where `pitch = (beforeTw + lineTw)` is the value `spacing()` is already handed.
> `w:line="240"` may never be written on a paragraph whose measured pitch is not a full line box,
> and a shave may never take a paragraph's `w:before` without shrinking the `w:line` it belonged to.**

Why this form and not another:

* `w:line` under `lineRule="exact"` is **twips to Word and LibreOffice** (`before + line/20`), and
  `w:line` is **twips to Google** — which is the disagreement the file itself records at
  `spacingTw` ("*`spacingTw` reads `w:line` as twips whatever `w:lineRule` says … the 2404 tw by
  which the page's sum and Google's render disagree*") and which the 16 Dec finding
  `SPACINGTW-DISAGREES-WITH-ITS-OWN-BYTES` attributes to the mutations that happen *after* the
  number is measured. With the pitch in `w:line` and nothing in `w:before`, every reader advances
  by the same twips: **there is no second term to disagree about.**
* **It can never make a page taller.** The box is the pitch, not a line box: `line ≤ pitch`
  always, and where the source sets its lines tighter than one line box — `041122` at 9.00 pt,
  `Prakashan` p3/p9 at 9.0/11.0 pt — this is the *only* construct that can say so at all.
* **It generalises.** It is a statement about every paragraph the writer emits in the auto
  construct, not about a document; the property that selects it is `ctx.autoPage`, which the
  engine already computes for every page of every file.
* The one term that does not cancel is the baseline law: a baseline sits at `LINE_BASE` (0.8) of
  its box, so replacing a hairline box with the pitch moves the page's **first** baseline down by
  `LINE_BASE × (pitch − hairline)`. That is per page and not per line, so it is given back out of
  the page's own top gap — the same correction the auto branch already makes at line 338.

### Why `-Dp2w.pitchinline=1` is not this rule

`pitchinline` writes the same bytes but **document-wide**, including on the 180-odd pages that are
already faithful; its ledger price is 101 of 243 worse on the LibreOffice pixel leg and it turns
`041122` and `Fillable_filled` into LibreOffice page-count refusals. The rule above is the same
construct **scoped to the page that is already being rewritten** — a page that is refused today and
therefore scores nothing — which is the scoping the writer already uses for every other arm.

---

## 5. Measured, not specified — and NOT landed

Implemented behind a new engine property, `-Dp2w.pitchfromsource=1`, in `spacing()`'s auto branch:
the pitch `(beforeTw + lineTw)` becomes `w:line` with `lineRule="exact"`, `w:before` goes to 0, and
the page's first paragraph gives back `LINE_BASE × (pitch − lineTw)` from its own top gap. The
whole change is 30 lines and is saved as
`FINDINGS/16DEC-PITCHFROMSOURCE-BEHIND-A-PROPERTY-NOT-LANDED-agent.patch`.

### `041122-Account_Opening_Form` — the rewrite no longer raises the page

`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -Dp2w.pitchfromsource=1`, the new per-page `BUDGET` lines
are **unchanged** (they are the exact pass, which was already right) and the `AUTOPAGE` line now
reports the rewrite at the exact page's own height instead of 1.6–2.0x it:

```
BUDGET written=16742 flow=16836 extra=5925 pinned=4 cellGrow=553 budget=16836
AUTOPAGE exact=16742 google=22667 extra=5925 budget=16836 auto=16742      (was auto=28894)
SHAVE over=2 left=0 writtenTw=16740
BUDGET written=16778 flow=16836 extra=3871 pinned=19 cellGrow=395 budget=16836
AUTOPAGE exact=16778 google=20649 extra=3871 budget=16836 auto=16778      (was auto=26760)
SHAVE over=38 left=0 writtenTw=16740
BUDGET written=6363 flow=6308 extra=632 pinned=7 cellGrow=474 budget=16836
BUDGET written=16807 flow=16836 extra=4345 pinned=10 cellGrow=316 budget=16836
AUTOPAGE exact=16807 google=21152 extra=4345 budget=16836 auto=16807      (was auto=27223)
SHAVE over=67 left=0 writtenTw=16740
BUDGET written=16728 flow=16728 extra=7189 pinned=0 cellGrow=0 budget=16836
AUTOPAGE exact=16728 google=23917 extra=7189 budget=16836 auto=16728      (was auto=33437)
BUDGET written=16716 flow=16716 extra=6004 pinned=0 cellGrow=0 budget=16841
AUTOPAGE exact=16716 google=22720 extra=6004 budget=16841 auto=16716      (was auto=33208)
BUDGET written=16922 flow=17041 extra=0 pinned=1335 cellGrow=4108 budget=16841
BUDGET written=16646 flow=16841 extra=237 pinned=1013 cellGrow=3950 budget=16841
AUTOPAGE exact=16646 google=16883 extra=237 budget=16841 auto=16646      (was auto=16644)
BUDGET written=12392 flow=12433 extra=79 pinned=16 cellGrow=474 budget=16841
041122-Account_Opening_Form	pages=9	paragraphs=480
```

The page-5 `SHAVE over=17001 left=2074 writtenTw=18510` line is **gone**: there is nothing to
shave, because the page's own sum is now 16728 tw and not 33437. The emitted page 5 is:

```
ARM p5 paragraphs = 91  sum(w:before + w:line) = 16728 tw = 836.4 pt   (HEAD: 18510 tw = 925.5 pt)
55  <w:spacing ... w:before="0" w:after="0" w:line="180" w:lineRule="exact"/>
13  <w:spacing ... w:before="0" w:after="0" w:line="178" w:lineRule="exact"/>
10  <w:spacing ... w:before="0" w:after="0" w:line="2"   w:lineRule="exact"/>
...
```

**180 twips = 9.00 pt, the number the page drew.** The page is no longer 925.5 pt of pitch on an
842 pt sheet; it is 836.4 pt.

### LibreOffice page counts, HEAD vs arm

```
soffice --headless --convert-to pdf --outdir <dir> <docx>
python3 -c "import fitz; print(fitz.open(<pdf>).page_count)"
```

| document | source | HEAD | `-Dp2w.pitchfromsource=1` |
|---|---:|---:|---:|
| `041122-Account_Opening_Form` | 9 | **9** | **9** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | **10** | **10** |

Unlike document-wide `pitchinline` (which the ledger records as taking `041122` from 9 to 10), the
scoped form holds both counts. And the LibreOffice render of `041122` moves *towards* the source on
exactly the pages in question — the text on the rewritten pages no longer collapses into a band at
the top of the sheet:

```
page   HEAD text top/bottom        ARM text top/bottom        d_bottom
p1     1.3 .. 260.3               47.4 .. 835.2              +574.9
p2     1.3 .. 338.5               32.8 .. 835.2              +496.7
p3     34.5 .. 839.1 (not rewritten) - identical -            0.0
p4     1.3 .. 641.7               28.1 .. 834.6              +192.9
p5     1.3 .. 120.7               27.7 .. 833.7              +713.0
p6     1.3 .. 102.5               27.7 .. 813.6              +711.1
p7,p9  24.6 .. 829.5 / 37.4 .. 839.1 (not rewritten) - identical -  0.0
p8     35.0 .. 800.4              28.1 .. 826.0              +25.6
```

`Prakashan` moves on three of ten pages (`p7` −3.1/+2.4 pt, `p8` +62.3 pt at the bottom, `p9`
+22.0 pt at the top) and is byte-identical on the other seven.

### The corpus, at the `.docx` leg only

```
P2W_PROPS="-Dp2w.pitchfromsource=1" python3 tools/p2w-bench/corpus-convert.py --force -j 6
  244 converted in 1.5 min (6 workers)
```
Comparing `word/document.xml` of the arm build against a HEAD rebuild of the same 244:

```
document.xml CHANGED 185 of 244
```

**185 of 244 documents change.** The blast radius is the whole point: this is a change to every
rewritten page in the corpus, and the two documents it was measured on are the two that were
already refused. It cannot be landed on that.

### What was NOT measured, said plainly

* **Google — not measured.** No Drive round trip was made, as instructed. The claim that Google
  reads `w:line` as twips is **an inference**, from (i) the file's own note at `spacingTw`, (ii) the
  16 Dec `SPACINGTW` finding, and (iii) the page-count evidence: `041122` renders 12 pages in
  Google while LibreOffice renders 9, and 77 × 240 tw = 924 pt is over the 842 pt sheet in a twips
  reading and 77 × ~1.2 pt in a multiple reading. A multiple reading predicts ~4 pages, not 12.
  **What would settle it:** one Drive round trip of the arm build on `041122` — if it lands at 9
  the inference is right and the arm clears the refusal; if it lands near 4 the twips reading is
  wrong and this rule is aimed at the wrong reader.
* **The LibreOffice pixel leg — not measured.** `score-slice.py` (~43 min) was not run, so **no
  `share@5` number in this finding is about a new build**, and `regress.py --check` was **not run**
  on the arm. Under OWNERSHIP.md §5 the arm therefore **is not committed as an engine change**. The
  engine source is reverted (`git status` clean on `app/`) and the corpus cache is rebuilt on HEAD
  (`cached for engine 7cef7b3b4a2da27c`), so the next run starts where this one did.
* **The 1 pt type was not diagnosed to a line.** The symptom is measured (1445/1445 `w:sz="2"`, one
  document of 244, `line=1` twip in the trace, 6.5 pt in the content stream); the cause in the
  font-size read is not. `PdfToWord` line 2230 (`g.sizePt = tp.getFontSizeInPt() > 0 ?
  tp.getFontSizeInPt() : tp.getFontSize();`) is where it lands, and the file's own comment there
  says `getFontSize()`/`getFontSizeInPt()` are "the Tf operand scaled by the text matrix" — this
  PDF puts the size in `Tm` with `Tf 1`, and 1 is what arrives.

---

## 6. The next run's cheapest questions, in order

1. **One Drive round trip of the arm on `041122`.** It answers whether Google reads `w:line` as
   twips, which decides whether the rule in §4 is aimed at the right reader. It costs one upload.
2. **`score-slice.py` to completion on the arm build (~43 min), then `regress.py --check`.** If the
   pixel leg holds, this is a construct that removes a 2.0x rewrite and costs the page count
   nothing, on 185 documents. If it does not hold, the scoping that is left is per page: apply it
   only where `writtenTw + googleExtraTwSeen > pageBudgetTw` — which is where it already applies.
3. **`041122`'s 1 pt type.** It is one document of 244, and it is the reason the rewrite fires on
   five of its nine pages. A size read that took `Tm`'s scale would change every box, every gap and
   every excess on that document at once — a much larger change than this one, and it should be
   measured on its own.

---

## 7. The verdict, in one line

The 240 is `DocxWriter.java:348` — one line box, which Word and LibreOffice honour and Google reads
as 12 pt — and on `041122` page 5 it replaces the 180 tw (9.00 pt) pitch the page drew, after a
shave that zeroed every gap on the page, for **925.5 pt of pitch on an 842 pt sheet**; writing the
pitch itself as the box (`w:line = pitch`, `exact`, `before = 0`) scoped to the page already being
rewritten puts the page back to 836.4 pt with both LibreOffice counts held, and it is **measured on
two documents and on 185 of 244 `.docx` and NOT landed**, because the pixel leg and Google were not
measured.
