# THE PAGE-9 EMITTER IS `anchorShape`: SIXTY-TWO ANCHORED TEXT-BOX PARAGRAPHS AND ONE FLOWED LINE, CHARGED ONE LINE BETWEEN THEM

**18 Dec 2026, read-only investigation with a local build.** Clone `github.com/kavopdf/app` at
`00235197a660fca21dee21d21a401905d800e5c2` ("relay 18dec: the three uncharged-route gates built and
measured on both renderers…", Thu 17 Dec 2026 20:12Z). No commit, no push, no Drive call, nothing
deleted. The engine was built in the clone's own `tools/engine-verify` tree with
`tools/p2w-bench/build-engine.sh` (JDK + PDFBox fetched by the script, 7 s), and three temporary
`System.err.println` probes were added to the **clone copy only** (`git status`: `DocxWriter.java`
modified, `TRACE.md` modified by the build script's own `trace.py`); the fix in §4 is applied on top
of those probes and is likewise uncommitted. Every number below is labelled **VERIFIED** (I ran it in
this pod and it printed that) or **READ** (quoted from the tree or from the measurement store). No
Google page count was measured by me; every Google number is quoted from
`benchmarks/gverify/*.json` and marked as such.

---

## 0. The answer in one paragraph

The 63 text-bearing body-level paragraphs on page 9 of `041122-Account_Opening_Form` were written by
**two** emitters, not one: **62 by `anchorShape`** (`DocxWriter.java:8389`, the hairline paragraph it
writes at **8462**), reached from **`para()`'s `ctx.positioned` branch at `DocxWriter.java:5509-5513`**
→ `anchorBox` (5164) → `anchor` (7576) → `anchorAt` (8348) → `anchorShape` (8389); and **1 by
`flowFromBox`** (6815) — the only line on the page that was charged, and therefore the `extra=79`.
`anchorShape` emits `<w:p><w:pPr><w:snapToGrid/><w:spacing … w:before="0" w:after="0" w:line="1"
w:lineRule="exact"/><w:rPr><w:sz w:val="2"/>…</w:pPr><w:r><w:drawing>…` — a hairline paragraph with a
1 pt run, exactly the construct `flowRow` (6153) and `flowFromBox` (7117) charge 79 tw for — and it
charges neither `flowTw` nor `googleExtraTw`. The page became absolute because **one** line,
`"Annexure-2"`, was anchored by the zero-gap rule in `flowFromBox` (`err = 20.24 pt` ≥
`ZERO_GAP_FLOOR_PT = 6.0`), and `PAGE_POSITION_ON_ANCHOR` (line 7072) then set `ctx.positioned = true`,
which routes **every remaining paragraph on the page** through the anchored branch — so a single
20 pt placement decision silently took 62 of the page's 63 lines out of the charge, and out of the
flow: the page's own ledger reads `written=12392 flow=12433 extra=79 pinned=16` against a `16841`
budget, i.e. **4 354 tw (217.7 pt) of slack it never spent**. The minimal general change is one
statement in `anchorShape`: **`if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);`**.
Measured, it turns page 9's `extra` from `79` into **`4977` = 63 × 79 exactly**, charges **765**
anchored paragraphs across the five Google-refused documents at exactly 79 tw each with no exception,
leaves LibreOffice at **9/9/10/1/1** (unchanged), and makes page 9 *visible* to the page-fit test for
the first time (sum `17369` against `16841`). It does **not** make the page fit: 4 898 of those twips
belong to absolutely positioned text boxes the flow cannot move, so the rewrite arm fires, re-lays the
page in auto mode (`written 12392 → 12609`), and the page is still 528 tw (26.4 pt) over its sheet.

---

## 1. The emitter, its file and line, and the call chain that reaches it

### 1.1 The emitter

| what | file | symbol | line (pristine `HEAD`) |
|:--|:--|:--|--:|
| **the emitter** | `DocxWriter.java` | `anchorShape(…, geomXml, lnXml, inner, lInsPt, tInsPt, vert)` | **8389**, paragraph written at **8462** |
| the geometry wrapper | `DocxWriter.java` | `anchorAt(…, borderRgb, borderWpt, lInsPt, tInsPt, vert)` | 8348 (calls `anchorShape` at 8361) |
| the box wrapper | `DocxWriter.java` | `anchor(…, inner, rotDeg, borderRgb, borderWpt)` | 7576 (calls `anchorAt` at 7581) |
| the line wrapper | `DocxWriter.java` | `anchorBox(sb, p, b, ctx)` | 5164 (calls `anchor` at 5198) |
| **the branch that routed 61 of the 62** | `DocxWriter.java` | `para(...)` — `if (ctx.positioned && !anyRotated)` | **5509**, `anchorBox` at **5513** |
| **the line that made the page positioned** | `DocxWriter.java` | `flowFromBox(...)` — `ZERO_GAP_ANCHOR` arm | **7067** (`anchorBox`), `ctx.positioned = true` at **7072** |
| the construct it writes | `DocxWriter.java` | the `<w:p>` literal in `anchorShape` | **8462-8464** |

READ, the literal (pristine 8462-8464):

```java
        StringBuilder out = ctx.inColumn ? new StringBuilder(4096) : sb;
        out.append("<w:p><w:pPr><w:snapToGrid w:val=\"0\"/>")
                .append("<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\"0\" w:after=\"0\" w:line=\"1\" w:lineRule=\"exact\"/>")
                .append("<w:rPr><w:sz w:val=\"2\"/><w:szCs w:val=\"2\"/></w:rPr></w:pPr>")
                .append("<w:r><w:drawing>")
```

VERIFIED, the bytes it produces on page 9 of the emitted `.docx` (the `"Annexure-2"` paragraph):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
 w:before="0" w:after="0" w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>
 </w:pPr><w:r><w:drawing><wp:anchor … >…<wps:txbx><w:txbxContent><w:p><w:pPr><w:snapToGrid w:val="0"/>
 <w:spacing … w:line="80" w:lineRule="exact"/>…
```

The **outer** paragraph — the one that sits in the document flow and is billed by a reader — is
`w:line="1" w:lineRule="exact"` with a 1 pt run (`sz=2`), i.e. **the same construct as `flowRow`'s and
`flowFromBox`'s**, whose charge is `googleLineExcessTw(1f) = 79` tw. The **inner** paragraph (inside
`wps:txbx`) is `w:line="80"` and is not in the flow. `anchorShape` adds nothing to `ctx.flowTw` and
nothing to `ctx.googleExtraTw` — VERIFIED: `grep "googleExtraTw +=" ` on the pristine tree returns
exactly two hits, 6153 (`flowRow`) and 7117 (`flowFromBox`).

### 1.2 The chain, for page 9 specifically (VERIFIED by probe)

```
flowFromBox("Details of Related Person…")   -> charged 79 tw                [extra = 79]
flowFromBox("Annexure-2")                   -> ZG-ANCHOR, err=20.24 pt      [line 7067]
                                             -> ctx.positioned = true       [line 7072, PAGE_POSITION_ON_ANCHOR]
para() x 61                                 -> ctx.positioned branch       [line 5509-5513]
                                             -> anchorBox                   [5164]
                                                -> anchor                   [7576]
                                                   -> anchorAt              [8348]
                                                      -> anchorShape        [8389, emits at 8462]
```

`-Dp2w.debugAnchorSite=1` on the whole document (VERIFIED):

```
     184  ANCHORSITE com.kavopdf.app.engine.DocxWriter.para(DocxWriter.java:5513)
       9  ANCHORSITE com.kavopdf.app.engine.DocxWriter.pinnedBoxes(DocxWriter.java:5892)
       2  ANCHORSITE com.kavopdf.app.engine.DocxWriter.flowFromBox(DocxWriter.java:7067)
```

with the probe's own page number added, the last block of that trace is `flowFromBox(…:7067) |
Annexure-2` followed by 61 × `para(…:5513) | Customer ID:` … `| 9`, i.e. every body line of page 9
after the title (VERIFIED).

---

## 2. Why the page became absolute — one line, 20.24 pt

`-Dp2w.debugPos=1` (a temporary probe in my clone copy only) printed the whole document's two
zero-gap anchors (VERIFIED):

```
ZG-ANCHOR p=3 err=34.25 y=102.19 | Bank / Branch to a?x rubber stamp of
ZG-ANCHOR p=9 err=20.24 y=34.85  | Annexure-2
POS-ANCHOR p=3 … 123 lines
POS-ANCHOR p=9 …  61 lines
```

So on page 9 exactly one line triggered the rule, and the rest followed it. READ, the rule
(`DocxWriter.java:7059-7072`): a line the flow would land ≥ `ZERO_GAP_FLOOR_PT` (default `6.0`,
line 521) below its own y is "a position, not a gap"; it is anchored, and because
`PAGE_POSITION_ON_ANCHOR` is on by default (line 518) the page stops being a flow — the comment at
line 510-517 states the reason (two positioners on one page disagree by exactly the miss).

**The consequence that decides page 9's page count:** the anchored branch is not only uncharged, it
is *unmeasured*. `anchorBox` never calls `fitPage`, so 62 of the page's 63 lines contribute **zero**
to `written`, **zero** to `flow` and **zero** to `extra`. The page's ledger sums 12 487 tw against
16 841 and is declared a short page.

---

## 3. The evidence (all VERIFIED in this pod unless marked)

**3.1 The 63 = 62 + 1.** Parsing the emitted `word/document.xml` by page-break segment (`w:br
w:type="page"`, 8 breaks → 9 segments), page 9 holds 69 body-level paragraphs, of which **63 carry
text**: **62** carry it inside a `wps:txbx` (an anchored text box — `anchorShape`) and **1** carries
it as a direct `w:r/w:t` run (`"Details of Related Person  (To be filled for minor)"`,
`w:before="1100" w:line="1" w:lineRule="exact"` — a `flowFromBox` paragraph). Page 9 also holds 129
cell paragraphs, 99 of them with text (the page's tables), which is a separate route (§4.2 of the
17 Dec file) and not this one.

**3.2 The per-line trace agrees, line for line.** `-Dp2w.traceLines=<file>` on page 9 (VERIFIED):

```
     62 anchorBox
      1 flowFromBox
      6 table
```

**3.3 The charge is exactly one line's.** `extra=79` and `googleLineExcessTw(1f) = 79` (READ, 6461:
`max(4, 1.18×1) = 4 pt` minus `hairlinePt(1) = 0.069 pt` → 78.62 → 79). 62 × 79 = 4 898 tw of
uncharged excess = **244.9 pt**, against the page's 4 354 tw = **217.7 pt** of declared slack. The
page is 528 tw = 26.4 pt over its sheet in Google's arithmetic and the writer never noticed.

**3.4 The identity holds across all five documents.** Applying only the §4 change and diffing every
`BUDGET` line (VERIFIED, same engine otherwise, `-Dp2w.debugBudget=1`), the delta on every page of
every document is **exactly 79 × (the number of `wps:txbx` hairline paragraphs on that page)** —
765 anchored paragraphs in total, no exception:

| document | anchors per page (`wps:txbx`) | Δ`extra` per page | check |
|:--|:--|:--|:--|
| `041122` | 3:124, 4:3, 9:62 | 632→**10 428**, 4 345→**4 582**, 79→**4 977** | +9 796 / +237 / +4 898 = 124/3/62 × 79 ✓ |
| `Fillable` | 1:3, 3:124, 4:3, 9:62 | 5 976→**6 213**, 632→**10 428**, 4 345→**4 582**, 79→**4 977** | +237/+9 796/+237/+4 898 ✓ |
| `Prakashan` | 1:30, 2:115, 3:79, 4:16, 5:14, 6:62, 9:4, 10:29 | 2 779→**5 149**, 920→**10 005**, 2 448→**8 689**, 1 207→**2 471**, 1 924→**3 030**, 1 207→**6 105**, 6 801→**7 117**, 1 376→**3 667** | +2 370/+9 085/+6 241/+1 264/+1 106/+4 898/+316/+2 291 ✓ |
| `eq-matrix-05` | 1:35 | 4 560→**7 325** | +2 765 = 35 × 79 ✓ |
| `itr-computation-with-slab-table` | none | 866→**866** | unchanged ✓ |

**3.5 `flushShapes` is not the emitter, and the 18 Dec relay was right to exclude it.** The shape
carrier writes a paragraph with the *same* pPr shape (`SHAPE_PARA_PPR`), which is why a naive census
over-counts by one per page; it carries no `wps:txbx`, and page 9's delta is 62 × 79 with no +79 for a
carrier. This is an independent confirmation of `FINDINGS/18DEC-THE-THREE-UNGATED-CHARGES…-relay.md`'s
measured elimination.

**3.6 The tree is the engine the store measured.** `regress.engine_fingerprint('docx')` = **`562b4558250de5d3`**
(VERIFIED), identical to the `engine` field of all five `benchmarks/gverify/*.json` records
(READ). The Google counts below are therefore measurements of this engine's bytes, not of an older
tree. (The `docxml` sha in the store, `eb49bacc…`, does not equal the one my build emits,
`15b405aa…`, because `relativeHeight` ids are allocated per run; the ledger reproduces the store's
finding to the twip, so the build is equivalent.)

---

## 4. The minimal general change

**One statement, at the one place that writes the paragraph** (pristine `DocxWriter.java:8462`,
immediately before the `<w:p>` literal):

```java
        StringBuilder out = ctx.inColumn ? new StringBuilder(4096) : sb;
+       // THE ANCHORED PARAGRAPH IS A HAIRLINE PARAGRAPH, AND GOOGLE LAYS A LINE BOX FOR IT.
+       // It declares w:line="1" w:lineRule="exact" and a 1 pt run (sz=2) just like flowRow's
+       // and flowFromBox's, so it is charged the same 79 tw, at the one place that writes it.
+       if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);
        out.append("<w:p><w:pPr><w:snapToGrid w:val=\"0\"/>")
```

Why this is the minimal *general* form and not a patch for one document:

* it is **one statement at one site**, and that site is the single literal that emits an anchored
  box: `anchorShape` is reached by every one of `anchorBox`'s nine call sites (`para` positioned,
  `pinnedBoxes`, both `flowRow` rules, both `flowFromBox` rules, the zero-gap rule) and by the
  rotated/ring/stamp paths through `anchorAt` (8361) and `frameOf` (8194);
* it needs **no per-document rule, no threshold and no new constant**: the size is fixed by the
  emitter itself (`<w:sz w:val="2"/>`), so `googleLineExcessTw(1f)` is exact, not fitted;
* it changes **nothing a reader renders**. It changes only what the page is *tested against*. A page
  whose `written + extra + pinned` still clears the sheet is written byte-identically; the change is
  confined to pages that were invisible to the fit test.

`!ctx.autoPage` mirrors the two existing charge sites (6153, 7117) and is immaterial to every number
below: an ungated build (`ctx.googleExtraTw += googleLineExcessTw(1f);`) prints **byte-identical
`BUDGET` lines for all five documents** (VERIFIED), because the anchored paragraphs are written in
the first pass, where `autoPage` is false. The gate only matters inside a re-lay, whose ledger line is
not printed.

### 4.1 What it measures on page 9

```
before:  BUDGET written=12392 flow=12433 extra=79   pinned=16 cellGrow=474 budget=16841
after :  BUDGET written=12392 flow=12433 extra=4977 pinned=16 cellGrow=474 budget=16841
         AUTOPAGE exact=12392 google=17369 extra=4977 budget=16841 auto=12609
         FLOW page=9 flowTw=12433 budgetTw=16841 overTw=-4408 needTw=12433 writtenTw=12609 f=1.0
```

* The charge now equals what the page emits: **63 lines × 79 = 4 977** (VERIFIED).
* The page is now **seen**: `google = 17 369 > 16 841`, 528 tw = 26.4 pt over, where before it read
  4 354 tw *under*.
* The arm fires, and it re-lays the page in auto mode: the one flowed line goes from
  `w:before="1100" w:line="1" w:rule="exact"` to `w:before="1078" w:line="240" w:rule="auto"`
  (VERIFIED by diffing page 9's XML before and after: `line="1" exact` 193 → 192, `line="240" auto`
  0 → 1, `wps:txbx` 62 → 62), and `written` rises 12 392 → 12 609.
* **It does not make the page fit.** 4 898 of the 4 977 twips belong to anchored text boxes whose
  positions are absolute; the squeeze has no purchase on them. The page is still 528 tw over its
  sheet after the rewrite.

---

## 5. What the change does to the other four Google-refused documents

LibreOffice page counts are **VERIFIED by me** (`soffice --headless --convert-to pdf` on the `.docx`
each engine emitted, read with pymupdf). Google page counts are **READ from
`benchmarks/gverify/*.json`**, measured 2026-12-17T19:54–19:57Z on engine `562b4558`, which is the
fingerprint of this tree; **I could not re-measure Google** (no Drive access in this run), so no
Google number below is mine.

| document | source pages | LibreOffice before → after | Google (store, READ) | ledger effect of the change |
|:--|--:|:--|--:|:--|
| `041122-Account_Opening_Form` | 9 | **9 → 9** | **12** (`pages:12, want:9`) | p3 +9 796, p4 +237, p9 +4 898. p9 crosses the sheet and is re-laid (written 12 392→12 609); p3 lands **45 tw** under the budget (16 791 of 16 836) and is *not* touched — one more anchored line on it and it would flip. |
| `Account_Opening_Form_Fillable_filled` | 9 | **9 → 9** | **12** (`pages:12, want:9`) | p1 +237, p3 +9 796, p4 +237, p9 +4 898. Same page 9 as `041122`, to the twip; p1 also crosses (16 720+6 213+799 = 23 732) and was already being rewritten. |
| `Prakashan_Print_Fidelity_Handbook` | 10 | **10 → 10** | **12** (`pages:12, want:10`) | 349 anchored paragraphs charged. Two pages that were silent become visible and fire the arm: **p8** (`EVENSHAVE over=1000 paid=995 written=14981`) and **p10** (`auto=15283`); p5, p7 and p9 already fired. p2 (14 997) and p6 (8 781) stay under. |
| `eq-matrix-05` | 1 | **1 → 1** | **2** (`pages:2, want:1`) | 35 anchored paragraphs: `extra 4 560 → 7 325`, `google = 8 447+7 325 = 15 772 < 16 836`, so the arm fires and then prints **`AUTOPAGE ABANDONED - the rewrite paid nothing`** — the page's bytes are unchanged. Its overflow is the 3 904 tw of `pinned` table growth, which is the *other* gate (§4.2 of the 17 Dec file), not this one. |
| `itr-computation-with-slab-table` | 1 | **1 → 1** | **2** (`pages:2, want:1`) | zero anchored paragraphs: the `BUDGET` line is identical to the digit (`written=16773 … extra=866 pinned=1657`) and the emitted bytes are identical. Its overflow is `pinned=1657` + the §4.2 gate. |

**Nothing got worse on the leg that was at zero.** LibreOffice renders 9/9/10/1/1 before and after
(VERIFIED). That is the one thing the 18 Dec relay's arms 1+2+3 and 2b could not say: both of them
added **two** LibreOffice refusals (`041122` and `Fillable` → 10 sheets). This change does not,
because it moves no text: it only stops the writer from believing a page is short when it is not.

**What it probably does to Google is not measured, and I will not guess a number.** The mechanism the
17 Dec file named as unclosed is closed: page 9 is no longer invisible. Whether Google then renders
11 (p9's tail absorbed) or 12 (the same three sheets) depends on whether 528 tw of excess — with 4 898
tw of it in boxes the flow cannot move — is enough to push the page's last content off the sheet.
Google counts the tail as its own sheet today; the honest prediction is that the *charge* is now
right and the *page* is still over, so a Google pass could well return 12 again, which is exactly what
the relay measured for the carrier charge (79 tw) and would be a different reason (4 898 tw, with no
lever to remove it). **This is the first arm in this class whose ledger number is big enough to move
a page, and it still has no way to pay it.**

---

## 6. VERIFIED vs READ

**VERIFIED — I ran it in this pod and it printed that:**

* the engine builds from this tree (`build-engine.sh`, 7 s) and `ConvertOne` reproduces the store's
  finding: `041122 pages=9`, and the nine `BUDGET` lines including `12392/12433/79/16`;
* page 9's census: 69 body paragraphs, 63 with text, **62 in `wps:txbx` + 1 direct-run**;
* `-Dp2w.traceLines`: page 9 = 62 `anchorBox`, 1 `flowFromBox`, 6 `table`;
* `-Dp2w.debugAnchorSite` on the document: 184 from `para(5513)`, 9 from `pinnedBoxes(5892)`, 2 from
  `flowFromBox(7067)`; with the page probe, page 9's block is 1 × 7067 + 61 × 5513;
* `-Dp2w.debugPos`: `ZG-ANCHOR p=9 err=20.24 y=34.85 | Annexure-2` and 61 `POS-ANCHOR p=9` lines;
  123 `POS-ANCHOR p=3` on page 3;
* `extra 79 → 4977` on page 9 and `79 × count` on all 765 anchored paragraphs of the five documents;
* `AUTOPAGE exact=12392 google=17369 … auto=12609` and page 9's post-fix XML (`line="240" auto`, 62
  `wps:txbx` unchanged);
* LibreOffice 9/9/10/1/1 before and after for the five documents;
* `regress.engine_fingerprint('docx') == 562b4558250de5d3`, equal to the store's `engine`;
* `AUTOPAGE ABANDONED - the rewrite paid nothing` on `eq-matrix-05` with the change.

**READ — quoted from the tree, not executed:**

* every `DocxWriter.java` line number and fragment in §1, §2 and §4 (pristine `HEAD`;
  `anchorShape` 8389 / literal 8462, `anchorAt` 8348, `anchor` 7576, `anchorBox` 5164,
  `para` 5509-5513, `flowFromBox` 6815 with 7067/7072, charge sites 6153 and 7117,
  `googleLineExcessTw` 6461, `hairlinePt` 6466, `ZERO_GAP_FLOOR_PT` 521, `PAGE_POSITION_ON_ANCHOR` 518,
  `ZERO_GAP_ANCHOR` 490, `lineParagraph` 6184);
* `benchmarks/gverify/*.json` — the five Google page counts (`12/12/12/2/2`) and their `engine`
  stamp, measured 2026-12-17T19:54–19:57Z;
* the `docxml` hash mismatch between store and my build (per-run `relativeHeight` ids).

**Note on line numbers.** The 17 Dec file quotes the two charge sites as **6010 / 6974** and
`googleLineExcessTw` as **6318**; at this `HEAD` they are **6153 / 7117 / 6461**. The tree moved under
the file; the symbols are the same. I quote this tree's numbers throughout.

---

## 7. What I could not close

1. **No Google measurement.** Every Google number above is the store's. Whether page 9's correct
   charge turns 12 into 11 is unmeasured, and the ledger says the page is still 528 tw over, so I
   would not predict it clears.
2. **The charge has no lever behind it on this page.** 4 898 of the 4 977 twips sit in anchored text
   boxes; `fitPage` cannot compress them, the shave cannot reach them, and the only way to remove
   them is to stop writing the page absolute — i.e. to revisit `PAGE_POSITION_ON_ANCHOR`, which is
   the very flag that keeps page 9's 62 lines where the page drew them (and which the 17 Dec file
   and the corpus history both defend: two positioners on one page was 21 overlaps, median |dy|
   105.7 pt, on `policy-2col-spanning-section-heading`). I did **not** measure what happens if page 9
   is left flowing instead of positioned; that is the next arm, not this one.
3. **Why `"Annexure-2"` misses by 20.24 pt** is not explained: the line's y is 34.85 and the flow
   wants to land it 20.24 pt lower. Whether that is a pitch the page really used or a model error in
   the flow's position after page 9's first line, I did not chase.
4. **Page 3 of `041122` is 45 tw from flipping** (16 791 of 16 836) after this change. I did not
   measure what a 46-twip shift anywhere on page 3 would do to the other documents' page counts.
5. **`pinned`/`cellGrow` is still outside the fit test** (`041122` p7/p8, `eq-matrix-05`,
   `itr-computation`), so two of the five refusals are untouched by this change by construction.
6. **The full 244-document corpus was not re-measured** with this change: `regress.py --check` needs
   the whole corpus built and rendered on both legs, and this run measured only the five
   Google-refused documents. The change is general and cannot alter a page that already fits, but
   that statement is an argument from the code, not a corpus measurement.

---

## 8. Reproduce

```
git clone https://github.com/kavopdf/app && cd app
bash tools/p2w-bench/build-engine.sh
bash tools/p2w-bench/corpus-fetch.sh
# baseline ledger for page 9:
cd tools/engine-verify && java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 \
  -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertOne ../../benchmarks/realworld/041122-Account_Opening_Form.pdf /tmp/o9
#   -> BUDGET written=12392 flow=12433 extra=79 pinned=16 cellGrow=474 budget=16841
# the emitter, per line:
#   -Dp2w.traceLines=/tmp/trace.txt     -> 62 anchorBox, 1 flowFromBox on p=9
#   -Dp2w.debugAnchorSite=1             -> 61 x para(5513) + 1 x flowFromBox(7067)
# the trigger (needs the two one-line probes in §2 of this report):
#   -Dp2w.debugPos=1                    -> ZG-ANCHOR p=9 err=20.24 | Annexure-2
# the change, then rebuild and re-convert:
#   DocxWriter.java:8462  +  if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);
#   -> extra=4977 ; AUTOPAGE exact=12392 google=17369 budget=16841 auto=12609
```
