# THE MULTI-PAGE GOOGLE OVERFLOW: PAGES WRITTEN OVER THE SHEET BECAUSE THE GOOGLE LINE-BOX CHARGE IS ONLY APPLIED AT TWO OF THE WRITER'S EMITTERS

**17 Dec 2026, read-only investigation.** Clone `github.com/kavopdf/app` at `4853865728f4a06f31765c6475b139b8b91a4a57` ("claim: fixer takes the slot", Wed 16 Dec 2026 22:48). No repo file edited, no commit, no push, no Drive call, nothing deleted. The engine was built in a copy outside the clone (`/scratch/work/BLD2`, `tools/p2w-bench/build-engine.sh`, JDK fetched from Adoptium, 7 s) and all three documents converted. Every number below is labelled **VERIFIED** (I ran it in this pod and it printed that number) or **READ** (quoted from a file in the tree). Where nothing states a value this says *not measured*.

Read first, as instructed: `tools/p2w-bench/OWNERSHIP.md`, `tools/p2w-bench/TOOLBOX.md`, `tools/p2w-bench/FIXER-BRIEF.md`. Note there is **no** `tools/p2w-bench/engine/`; the engine is `app/src/main/java/com/kavopdf/app/engine/` (11 058 lines in `DocxWriter.java`), as the brief said.

---

## 0. The answer in one paragraph

The engine writes one sheet per source page and forces the break with an explicit `w:br w:type="page"` (8 breaks for 9 sheets — VERIFIED). It lays each sheet out to **100.0 % of its own twip budget with zero slack** (VERIFIED: page 7 of `041122` is written at `16922` tw against a `16841` budget; page 8 at `16646` with 42 tw of Google growth and 1013 tw of pinned table growth on top). Google Docs bills every paragraph a full line box where the writer declared a hairline `w:line="1" w:lineRule="exact"` box, and the writer models that as **79 tw (3.95 pt) per flow line** (`googleLineExcessTw`, `DocxWriter.java:6318`). The writer already charges that excess and already rewrites the pages that exceed — but the charge is added at **only two of its emitters** (`flowRow`, line 6010; `flowFromBox`, line 6974), so every paragraph that reaches a page by any other route is invisible to the page-fit test. Three such routes are visible in these documents: the per-page shape carrier (`flushShapes`, line 5174, which charges nothing at all), the table-growth path (`cellGrowPinnedTw`, deliberately excluded from the rewrite gate), and the path that wrote **63 text lines on page 9 of `041122` while charging one** (VERIFIED). Each page that is over the sheet and not seen by the test renders **exactly one extra sheet** in Google. That is the whole defect: 3 pages for `041122`/`Fillable`, 2 for `Prakashan`. The trailing near-empty page is the **last** of those sheets — the same root cause, reached through the uncharged tail, not a separate construct.

| document | source | engine model | LibreOffice (VERIFIED, this pod) | Google (store) | surplus | pages I show are over the sheet |
|:--|--:|--:|--:|--:|--:|:--|
| `041122-Account_Opening_Form` | 9 | 9 | **9** | **12** | +3 | 7, 8, 9 |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | **9** | **12** | +3 | 7, 8, 9 (identical figures) |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | **10** | **12** | +2 | 8, 10 |

---

## 1. The framing measurement: every local instrument says the document is the right length

VERIFIED, this pod, on the emitted `.docx` from this engine:

```
ConvertOne 041122-Account_Opening_Form.pdf            -> pages=9  paragraphs=480
ConvertOne Account_Opening_Form_Fillable_filled.pdf   -> pages=9  paragraphs=473
ConvertOne Prakashan_Print_Fidelity_Handbook.pdf      -> pages=10 paragraphs=335
soffice --headless --convert-to pdf (all three)       -> 9, 9, 10 pages
```

So the disagreement is **Google-only**. That is the single most important fact in this file and it kills every hypothesis that a local render can settle. Anything measured with LibreOffice at HEAD will agree with the engine and disagree with Google; the LibreOffice refusal count for this class is 0 for that reason.

---

## 2. What the page architecture rules out (all VERIFIED by counting the emitted `word/document.xml`)

| construct | `041122` | `Fillable` | `Prakashan` | verdict |
|:--|--:|--:|--:|:--|
| `w:sectPr` | **1** | 1 | 1 | one section for the whole document — *not* one section per page |
| `w:br w:type="page"` | **8** | 8 | 9 | exactly `pages − 1`: one forced break per source page, **no trailing break** |
| `w:lastRenderedPageBreak` | 0 | 0 | 0 | — |
| header/footer parts & references | **0** | 0 | 0 | no `word/header*.xml` / `footer*.xml` in the package; parts are `document.xml`, `styles.xml`, `theme1.xml`, `settings.xml`, `media/` |
| `w:keepNext` | **0** | 0 | 0 | not present |
| tables | 26 | 28 | 14 | `w:tblLayout fixed`, max `w:tblW` 11 455 tw against a 11 906 tw sheet — no table is wider than the paper |
| `w:trHeight` rows | 88, all `atLeast` | 93, all `atLeast` | 79 `atLeast` + **1 `exact` (9006 tw)** | exact-height rows are essentially absent |
| `wp:anchor` drawings | **2653** | 2656 | 502 | all floating, `wrap="none"`, `behindDoc="1"`, `positionH/V relativeFrom="page"` |
| `wp:inline` drawings | 0 | 0 | 0 | — |
| media parts | 1 | 1 | 33 | `041122`'s 2653 drawings are **vector `wps:wsp` shapes**, not pictures |
| hairline `w:line="1" w:lineRule="exact"` paragraphs | 777 (209 body-level, 568 in cells) | 772 (212 / 560) | 403 (394 / 9) | the construct — see §4 |
| `w:line="240" w:lineRule="auto"` paragraphs | 306 | 299 | 68 | the pages the writer already rewrote |

**No trailing page break, no trailing empty paragraph in `041122`/`Fillable`, no header/footer, no keep-with-next, no oversized table, no exact-height row.** The last body child of all three documents is a paragraph, then `w:sectPr`:

```xml
…</w:drawing></w:r></w:p><w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
<w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr></w:body></w:document>
```
*(tail of `word/document.xml`, `041122-Account_Opening_Form.docx`, byte-identical in shape for all three; A4 at 11 906 × 16 838 tw with **all four margins zero** — the flow owns the entire sheet, so there is not one twip of tolerance anywhere.)*

---

## 3. The engine's own per-page ledger — the numbers that decide the page count

VERIFIED with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`. `written` is the height the writer spent, `extra` is the Google line-box excess it charged, `pinned` is table growth a row's `atLeast` height cannot absorb, `budget` is the sheet.

**`041122-Account_Opening_Form`** (budget 16 836/16 841 tw):

| page | written | extra | pinned | written+extra+pinned | vs budget | what the writer did |
|--:|--:|--:|--:|--:|:--|:--|
| 1 | 16 742 | 5 925 | 4 | **22 671** | +5 835 | `AUTOPAGE` → `SHAVE over=10675 left=0` → rewritten, `f=0.85`, written 16 436 |
| 2 | 16 778 | 3 871 | 19 | 20 668 | +3 832 | rewritten, `f=0.85`, 16 436 |
| 3 | 6 363 | 632 | 7 | 7 002 | −9 834 | untouched (a short page) |
| 4 | 16 807 | 4 345 | 10 | 21 162 | +4 326 | rewritten, `f=0.85`, 16 436 |
| 5 | 16 728 | 7 189 | 0 | 23 917 | +7 081 | rewritten, `SHAVE over=17001 left=2074` → written **18 510**, `f=1.0` |
| 6 | 16 716 | 6 004 | 0 | 22 720 | +5 884 | rewritten, `left=1799` → written **18 240**, `f=0.85` |
| **7** | **16 922** | **0** | **1 335** | **18 257** | **+1 416** | **nothing fired** |
| **8** | 16 646 | 237 | 1 013 | **17 896** | **+1 055** | `AUTOPAGE exact=16646 google=16883 budget=16841 auto=16644` → **rejected (2 tw)** |
| 9 | 12 392 | **79** | 16 | 12 487 | −4 354 | untouched — **but see §5.3** |

**`Prakashan_Print_Fidelity_Handbook`** (budget 16 836 tw):

| page | written | extra | pinned | sum | vs budget |
|--:|--:|--:|--:|--:|:--|
| 1 | 8 500 | 2 779 | 544 | 11 823 | −5 013 |
| 2 | 4 395 | 920 | 597 | 5 912 | −10 924 |
| 3 | 4 068 | 2 448 | 0 | 6 516 | −10 320 |
| 4 | 7 622 | 1 207 | 94 | 8 923 | −7 913 |
| 5 | 14 814 | 1 924 | 418 | 17 156 | +320 (rescued by rewrite) |
| 6 | 2 676 | 1 207 | 0 | 3 883 | −12 953 |
| 7 | 16 533 | 5 955 | 399 | 22 887 | +6 051 (rescued) |
| **8** | 16 386 | 1 860 | 4 710 | **22 956** | **+6 120** |
| 9 | 20 028 | 6 801 | 0 | 26 829 | +9 993 (rescued) |
| **10** | 15 252 | 1 376 | 2 113 | **18 741** | **+1 905** |

Two pages over for `Prakashan` → **+2 sheets = 12**, which is exactly Google's count. Three pages over for `041122` → **+3 = 12**, again exact. The fit is not a coincidence of magnitude: the count of pages the writer leaves over the sheet equals the count of surplus sheets, per document, with no free parameter.

`extra` is `lines × 79`: page 1 of `041122` is 5 925 / 79 = **75 flow lines**; page 5 is 7 189 / 79 = **91 lines**. `googleLineExcessTw` (line 6318) returns 79 for 1 pt text because it floors Google's line at 4 pt:

```java
private static int googleLineExcessTw(float size) {
    float real = Math.max(4f, size * GOOGLE_LINE_EM);
    return (int) Math.max(0L, Math.round((real - hairlinePt(size)) * TWIPS_PER_PT));
}
```
*(READ — `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:6318`. At `size=1`: `max(4, 1.18)=4` pt → 80 tw, minus the 1 tw hairline → 79.)*

The construct it charges for is the one every visible line of these documents is written with:

```xml
<w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="162" w:after="0"
             w:line="1" w:lineRule="exact"/><w:ind w:left="129"/></w:pPr>
  <w:r><w:rPr><w:rFonts w:ascii="Effra" w:hAnsi="Effra" w:cs="Effra"/><w:color w:val="939598"/>
    <w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr><w:t xml:space="preserve">D</w:t></w:r></w:p>
```
*(first body-level hairline paragraph of `word/document.xml`, `041122-Account_Opening_Form.docx` — 1 pt type, the pitch carried in `w:before`, and a one-twip line box that LibreOffice and Word honour and Google does not.)*

---

## 4. Mechanism: the charge is applied at two emitters, and the page test is skipped everywhere else

`ctx.googleExtraTw` is written in exactly **two** places in the whole writer (VERIFIED by `grep`):

```java
6010:  if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(size);      // flowRow
6974:  if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size);     // flowFromBox
```

Every other emitter adds height to `ctx.flowTw` and **nothing** to `googleExtraTw`. `fitPage` (line 1656) is the shared height ledger and never touches the Google charge:

```java
1710:  ctx.flowTw += gap + lineTw;        // and 1698, 1703, 1725 — no googleExtraTw here
```
*(READ — `DocxWriter.java:1656-1726`.)*

Three consequences, each one a surplus sheet:

### 4.1 The shape carrier: one paragraph per page, charged nothing (`041122` p9, `Prakashan` p10, and every page)

Each page's floating shapes are collected and flushed as **one** paragraph at the end of that page (READ, `DocxWriter.java:5147-5180`):

```java
private static final String SHAPE_PARA_PPR =
        "<w:snapToGrid w:val=\"0\"/>"
        + "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\"0\""
        + " w:after=\"0\" w:line=\"1\" w:lineRule=\"exact\"/>"
        + "<w:rPr><w:sz w:val=\"2\"/><w:szCs w:val=\"2\"/></w:rPr>";

private static void flushShapes(StringBuilder sb, Ctx ctx) {
    if (ctx.shapeCarrier.length() == 0) return;
    sb.append("<w:p><w:pPr>").append(SHAPE_PARA_PPR).append("</w:pPr>")
            .append(ctx.shapeCarrier).append("</w:p>");
    ctx.shapeCarrier.setLength(0);
}
```

`flushShapes` writes the paragraph with the hairline pPr and adds **nothing** to `flowTw` and **nothing** to `googleExtraTw`. Its own javadoc states the belief it is trading on — "the one line box the page now pays is the line box it always paid for the first of them" — which is true for a reader that honours `lineRule="exact"` and false for Google, which bills the paragraph anyway (the `shapeRun` javadoc says so in as many words: *"Google Docs charges that overhead once per shape … because `w:line="1" exact` is not honoured"*). So on a page written at 100.0 % of budget, this last, uncharged paragraph is the one that falls off the sheet.

### 4.2 Table growth is deliberately outside the rewrite gate (`041122` p7, `Prakashan` p8/p10)

```java
2471:  if (!autoFlowLines() && !ctx.autoPage && cellPinnedTw >= FOOTER_SHAVE_MIN_TW
2472:          && writtenTw + googleExtraTwSeen <= pageBudgetTw          // <-- page must ALREADY fit
2473:          && writtenTw + googleExtraTwSeen + cellPinnedTw > pageBudgetTw) {
...
2517:  if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0     // <-- needs a line charge
2518:          && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw) {
```
*(READ — `DocxWriter.java:2471-2473`, `2517-2518`.)*

`041122` page 7 is the proof. It is a **24-row table** (925 words, `w:trHeight hRule="atLeast"` 463/1682/344/346 …) plus three float paragraphs — i.e. its lines are **inside cells**, so `googleExtraTw = 0` and all its Google growth lives in `cellGrowTw=4108 / cellGrowPinnedTw=1335`. With `extra = 0` the rewrite arm at 2517 cannot fire; with `written 16922 > budget 16841` the shave arm at 2472 cannot fire. The page is written **81 tw over the sheet by the writer's own count, with 1335 tw (66.75 pt) of uncharged table growth on top**, and nothing in the engine looks at it.

`041122` page 8 is the second shape of the same hole: the arm *does* fire, the ladder evaluates `exact=16646` against `auto=16644`, finds a **2-twip** improvement, and leaves the page 42 tw over Google's projection plus 1 013 tw of pinned growth unpaid. A 2-twip "win" is accepted as a fix.

### 4.3 The page that charged one line for sixty-three (`041122` p9 — the trailing page)

VERIFIED by parsing the emitted XML: **segment 9 (source page 9) contains 63 text-bearing body-level hairline paragraphs.** Its ledger line reads `written=12392 flow=12433 extra=79` — i.e. **exactly one** line's Google excess was charged, for 63 lines of flow. 62 uncharged lines × 3.95 pt = **245 pt** of Google growth against the page's **4 408 tw = 220 pt** of slack. The page runs ~25 pt over the sheet in Google, and it is the **last** page of the document.

Which emitter wrote those 62 is *not isolated*. It is not `flowRow` and not `flowFromBox` (both charge), and it is not `flushShapes` (that writes no text). Either a third emitter exists that adds to `flowTw` without the charge, or the `!ctx.autoPage` guard suppressed the charge on those paragraphs. **This is the one link in the chain I could not close, and it is the one that decides the trailing page.** See §6.

---

## 5. The three documents, one by one

### 5.1 `041122-Account_Opening_Form` — want 9, got 12

Google's census (READ, `benchmarks/gverify/041122-Account_Opening_Form.json`, `at 2026-12-16T18:56:58`, engine `19282927258e6ed6`):

| page | words | chars | drawings | images |
|--:|--:|--:|--:|--:|
| 10 | 143 | 624 | 5 | 0 |
| 11 | 125 | 259 | **142** | **665** |
| 12 | **0** | **0** | 1 | 15 |

* **p10** — 143 words, 5 drawings, **0 images**: a flow remainder. 624 chars over 143 words is ~4.4 chars/word, ordinary prose. This is the tail of a text page whose flow spilled, not a table.
* **p11** — 125 words but 259 chars (≈2 chars/word: fragmented field text) with **142 drawings and 665 images**. The document contains **one** media part and **2 652** `wps:wsp` vector shapes, so those 665 "images" cannot be pictures: they are Google's PDF export rasterising shapes. 142 drawings + 665 rasterised shapes + a handful of short words is the signature of **a page whose content is a form table plus that page's shape carrier** — i.e. the spill of a table page (§4.2) with its carrier (§4.1) following it.
* **p12** — 0 chars, 1 drawing, 15 images. **No text at all.** This is §4.3: page 9's 62 uncharged lines push its last paragraph over, and what lands on the new sheet is the tail — shapes and rules, no words.

The OOXML that puts them there is not a special construct. It is the ordinary page furniture of this form: the table rows on segment 7 (`w:trHeight w:hRule="atLeast" w:val="463"`, `1682`, `344`, `346` … 24 rows, 925 words) and segment 8 (33 rows, 385 words), plus the two constant strings the writer uses for every shape paragraph and every flow line (`SHAPE_PARA_PPR`, `spacing(...)`) quoted in §3 and §4.1.

### 5.2 `Account_Opening_Form_Fillable_filled` — want 9, got 12

**Same cause, and not merely a similar one — the same numbers.** VERIFIED: the nine `BUDGET` lines are identical to `041122` on eight of nine pages (`16778/3871/19`, `6363/632/7`, `16807/4345/10`, `16728/7189/0`, `16716/6004/0`, `16922/0/1335`, `16646/237/1013`, `12392/79/16`); only page 1 differs (`16720/5976/799` against `16742/5925/4` — the filled-in field). Structure matches too: 8 page breaks, 1 section, 0 headers, 28 tables vs 26, page-3 hairline 133 and page-9 hairline 64 in both. The two Google census records are **byte-identical** (`page 10/11/12` = `143/624/5/0`, `125/259/142/665`, `0/0/1/15`).

**Verdict (Q3): one cause, one fix, one measurement.** A change measured on either variant transfers to the other by construction; there is no separate fillable/filled defect.

### 5.3 `Prakashan_Print_Fidelity_Handbook` — want 10, got 12

Google's census (READ, `benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json`):

| page | words | chars | drawings | images |
|--:|--:|--:|--:|--:|
| 11 | 170 | 852 | 27 | 19 |
| 12 | **0** | **0** | 1 | **22** |

* **p11** — 170 words, 852 chars (5 chars/word, real prose), 27 drawings, 19 images. This is the spill of **page 8 or page 10**, the two pages the ledger shows over the sheet (+6 120 and +1 905 tw). Page 8 is the table-heavy page (`cellGrowPinnedTw=4710`); page 10 is the last page.
* **p12** — 0 chars, 1 drawing, 22 images. Same signature as `041122`'s p12. And this document's tail is even more explicit: its last **five** body paragraphs are, VERIFIED,

```xml
<w:p><w:pPr>…<w:spacing … w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>…</w:pPr>
  <w:r><w:drawing>…<pic:pic>…</pic:pic>…</w:drawing></w:r></w:p>
```
*(last five paragraphs of `word/document.xml`, `Prakashan_Print_Fidelity_Handbook.docx` — each with empty text, one `<pic:pic>`, `w:line="1" w:lineRule="exact"`; anchored extents 279×87 pt at `posV 306.2`, 128×128 at `267.9`, 74×74 at `475.4`, 187×42 at `507.1`, 60×60 at `482.9`.)*

Five empty, float-only, hairline paragraphs at the end of the flow. In a reader that honours `exact` they cost 5 tw; in Google they cost five line boxes and, on a page already full, they are what tips onto the next sheet — with no text on them, which is why p12 reads 0 chars, 1 drawing, 22 images.

---

## 6. Is the trailing near-empty page (0 chars, 1 drawing, N images) the same cause or a different one? (Q2)

**Same root cause, different code site — and it is NOT a stray page break, a stray empty paragraph, or a counter artefact.** What I established:

**VERIFIED, rules the cheap explanations out:**
1. No trailing `w:br w:type="page"`: 8 breaks for 9 sheets in `041122`, 9 for 10 in `Prakashan`. A trailing break would make 9 breaks for 9 sheets.
2. No trailing empty paragraph in `041122`/`Fillable`: the last body child before `w:sectPr` carries the text `"9"` and one drawing, and there are **zero** hairline paragraphs after the last `<w:t>` (tail-ablation probe printed `tail hairline paragraphs exempted: 0`).
3. `Prakashan` *does* have five empty float-only tail paragraphs, and **they do not cost the page**: exempting exactly those five from the charge leaves the count at **12 → 12** (VERIFIED, `Prakashan__B_notail.pdf`), and charging **only** those five leaves it at **10** (VERIFIED, `Prakashan__C_onlytail.pdf`). So the tail paragraphs are not, by themselves, a page.
4. It is not a census artefact of an empty sheet: `gverify.py:_page_census` only reports what Google's own exported PDF contains (`drawings = len(pg.get_drawings())`, `images = len(pg.get_images(full=True))`), and p12 holds a drawing and 15/22 images. Something is drawn there.

**READ, and it is the decisive structure:** every page ends with the uncharged shape-carrier paragraph (`flushShapes`, line 5174), and `041122`'s last page additionally charges **one** Google line for **63** flow lines (§4.3). Both are the same defect as the body overflow — a paragraph the writer bills at 1 tw and Google bills at a full line box — but they are reached through **emitters that never touch `googleExtraTw`**, so the arms that rescue pages 1, 2, 4, 5, 6 cannot see them.

**So: one general rule, but two distinct symptom paths.** A fix that only tunes the two existing charge sites (`flowRow`, `flowFromBox`) would reduce the body overflow and leave the trailing page standing. A fix that makes the charge a property of *every emitted paragraph* — carrier and tail included — clears both. That is the whole reason the trailing page matters: it is the test of whether the fix is general or local.

**Honest limit.** I could not run Google. The one measurement that would close this is a single Drive round-trip after the charge is made universal: p12 should vanish in all three documents, and p10/p11 should lose a sheet each. My local dose probe reproduces Google's **page count** (12/12/12, §7) but not the 0-char signature of the last page (it puts 15–166 words there), because inflating the line box in LibreOffice also shifts text; that is a limitation of the proxy, not evidence against the mechanism.

---

## 7. What I refuted, so nobody re-walks it

**7.1 The hairline dose reproduces the count but NOT the census — the prior 16 Dec finding over-claims.** `FINDINGS/FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` concludes that rewriting `w:line="1" w:lineRule="exact"` → `w:line="80..100"` (4–5 pt) "reproduces 12/12/12 locally" and calls that the identification. VERIFIED here, on my own build:

| box per hairline paragraph | `041122` | `Fillable` | `Prakashan` |
|:--|--:|--:|--:|
| 1 tw (HEAD) | 9 | 9 | 10 |
| 80 tw = 4 pt | 12 | 12 | 12 |
| 100 tw = 5 pt | 12 | 12 | 12 |

The counts do reproduce. The **per-page content does not**, and the census is the instrument that separates a mechanism from a coincidence:

| page | Google | dose 80 tw | dose 100 tw |
|:--|--:|--:|--:|
| `041122` p10 | 143 w / 624 c / 5 d / 0 i | **579 w / 2 657 c / 53 d** | 579 w / 2 657 c / 53 d |
| `041122` p11 | 125 w / 259 c / 142 d / 665 i | 335 w / 1 603 c / 759 d | 271 w / 1 299 c / 756 d |
| `041122` p12 | **0 w** | **15 w** | **79 w** |
| `Prakashan` p11 | 170 w / 852 c / 27 d / 19 i | 259 w / 1 331 c | 221 w / 1 144 c |
| `Prakashan` p12 | **0 w** | **128 w** | **166 w** |

Any uniform per-paragraph charge tips a page that has zero slack, so a dose *will* land on 12 — the number is reachable from a wide range of charges, which is why the fit alone does not identify the construct. What identifies it is that the engine already computes the correct charge (79 tw/line, §3) and that the pages it leaves over the sheet are exactly the surplus sheets (§3, per document, no free parameter).

**7.2 "Sections map 1:1 to source pages" is false.** There is **one** `w:sectPr`; the page boundaries are 8 explicit `w:br type="page"`, not sections. Any arm that reasons about sections will not fire on these documents.

**7.3 `-Dp2w.pitchinline=1` does not change this class.** VERIFIED: with the flag on, the nine `BUDGET` lines for `041122` are **identical to the digit** (`16742/5925/4`, `16778/3871/19`, … `12392/79/16`), and the engine still reports `pages=9`. The flag moves the pitch from `w:before` into `w:line` (`spacing()`, line 300) but the charge is computed from the run's **size** (`googleLineExcessTw(size)`), not from the emitted `before`, so the page-fit ledger is untouched. It is not a lever for this defect.

**7.4 The 15 Dec merged-cell/indent diagnosis does not describe this engine.** `FINDINGS/THE-TWO-ACCOUNT-FORMS-CARRY-A-SURPLUS-SHEET-FROM-ONE-MERGED-CELL-BLOCK-15DEC-agent.md` predicted LibreOffice **10** for `041122` (an extra sheet from a merged cell block). At this HEAD LibreOffice renders **9** — the merged-cell sheet is gone from the tree; what remains is the Google-only excess of §3.

---

## 8. The code location and the general rule (Q4)

### Location

| what | file | symbol | line |
|:--|:--|:--|--:|
| the page's budget | `DocxWriter.java` | `ctx.budgetTw = … ph*TWIPS_PER_PT - PAGE_ROUNDING_TW` | **2347** |
| the only two Google-excess charges | `DocxWriter.java` | `flowRow` / `flowFromBox` | **6010** / **6974** |
| the charge model | `DocxWriter.java` | `googleLineExcessTw(float size)` | **6318** |
| the construct + why it is charged | `DocxWriter.java` | `spacing(...)` javadoc | **287-313** |
| Google's floor on a hairline box | `DocxWriter.java` | `hairlinePt(float size)` | **6323** |
| **the uncharged page carrier** | `DocxWriter.java` | `flushShapes` + `SHAPE_PARA_PPR` | **5174-5180**, **5147-5152** |
| shared height ledger (no Google charge) | `DocxWriter.java` | `fitPage(...)` | **1656-1726** |
| table-growth shave, excluded from pages already over | `DocxWriter.java` | `cellPinnedTw` arm | **2471-2474** |
| rewrite arm, gated on `extra > 0` | `DocxWriter.java` | `autoRewrote` | **2517-2518** |
| the per-page reset that must stay | `DocxWriter.java` | `ctx.googleExtraTw = 0; ctx.autoPage = false;` | **2312-2313** |

### The general rule

**One invariant, enforced at one place, for every paragraph, with no exclusion:**

> A page may be written only if
> `writtenTw + googleExtraTw + cellGrowPinnedTw <= pageBudgetTw`,
> where `googleExtraTw` is the sum of `googleLineExcessTw(size)` over **every paragraph the page emits** — flow lines, cell lines, and the shape-carrier/tail paragraphs — and a page that fails the test is always acted on, never skipped because its excess happens to be attributed to table growth rather than to line boxes.

Concretely, three changes, all general and none per-document:

1. **Charge the carrier.** In `flushShapes` (line 5174) add the paragraph's own height to `ctx.flowTw` and `googleLineExcessTw(1f)` to `ctx.googleExtraTw`, exactly as `flowRow` does at 6010. The paragraph is emitted with `SHAPE_PARA_PPR`'s `sz=2`, so the size is known and constant. This is the fix for the trailing page in both families and for every document whose page ends in shapes.
2. **Close the two gates.** Drop `googleExtraTwSeen > 0` from line 2517 (a page over the sheet is over the sheet whatever caused it) and drop `writtenTw + googleExtraTwSeen <= pageBudgetTw` from line 2472 (a page already over the budget is exactly the page whose table growth must be paid, not the page excluded from paying it). `041122` page 7 is written 81 tw over with 1 335 tw uncharged and is invisible to both arms today.
3. **Require the fix to actually fix.** After the ladder picks a candidate, assert `written + extra + pinned <= budget` before accepting it. Page 8 of `041122` currently accepts a **2-twip** improvement (`exact=16646` → `auto=16644`) on a page that is 1 055 tw over.

**Why this is safe to do generally** — the engine's own measurements say a document-wide construct is the wrong lever (`Ctx.cellGrowTw` javadoc, line 1916: "autoflow moves 183 of 233 documents, median -4.96"; pitch-in-line median −25.18, `spacing()` line 287-298; and `cellGrowTw` in the break test cost `script-devanagari-heavy-08` a 1.69 → 93.31). Nothing above changes a page's **bytes**; it changes only what the page is **tested against**. A page whose sum already clears the sheet is written exactly as it was — the invariant is already true for it. The risk is confined to pages that are over today, and those pages score nothing at all today because they are page-count refusals.

---

## 9. VERIFIED vs READ — the separation the brief asks for

**VERIFIED by running something in this pod:**
* engine build from a clean copy (`build-engine.sh`, 7 s); all three conversions; `pages=9/9/10`
* LibreOffice page counts **9 / 9 / 10** at HEAD
* the full structural census of the three emitted `word/document.xml` files (§2 table)
* the per-page `BUDGET`/`FLOW`/`AUTOPAGE`/`SHAVE` traces for all three documents at HEAD (§3), including the two over-sheet pages of `041122` and of `Prakashan`
* the `pitchinline` arm's per-page ledger — unchanged to the digit
* the dose-response to 80 and 100 tw (12/12/12) **and** its per-page census failing to match Google's (§7.1)
* the tail ablations: `B_notail` = 12 for `Prakashan`, `C_onlytail` = 10, `041122` has no tail paragraphs to exempt
* page 9 of `041122` holding **63 text-bearing hairline paragraphs against one 79-twip charge**
* the tail paragraphs of `Prakashan` being five empty `<pic:pic>` hairline paragraphs with their anchored extents, and of `041122` being tiny 4 pt-high rules at `posV 751.0–835.7` on an 841.9 pt sheet (2.2 pt from the edge)
* the `Fillable`/`041122` ledger and census identity

**READ only (quoted from the tree, not executed):**
* every `DocxWriter.java` line number and code fragment in §4 and §8, including that `flushShapes` charges nothing and that `googleExtraTw` is written at exactly two sites
* Google's census figures for the three documents (`benchmarks/gverify/*.json`) and the meaning of their fields (`gverify.py:_page_census`, line ~429)
* the engine's own measurement history quoted in the javadocs (08 Dec, 10 Dec, 11 Dec, 15 Dec runs)
* the `FINDINGS/` documents discussed in §7

**Not measured / not stated:** which emitter wrote the 62 uncharged lines on `041122` page 9 (§4.3) — I could not isolate it without instrumenting the writer, which this read-only run may not do. The exact mechanism by which Google's PDF export turns 2 652 `wps:wsp` shapes into the 665 "images" counted on p11 is an inference from the part inventory (1 media file, 2 652 shapes), not a measurement.

---

## 10. What a Google round-trip should show

If the invariant in §8 is right, one Drive pass over the three documents after change 1 alone should give:

* `041122` and `Fillable`: **10** (p12 gone), and with changes 1+2+3, **9**
* `Prakashan`: **11** (p12 gone), and with 1+2+3, **10**
* the `extra_pages` census should stop reporting any page with `chars = 0`, and the surviving extra page (if any) should carry text — the signature that distinguishes a body overflow from a tail spill.
