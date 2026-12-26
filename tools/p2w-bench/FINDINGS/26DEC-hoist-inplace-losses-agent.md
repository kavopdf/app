# 26 DEC — why five documents lose a Google check when the text-box hoist is flushed in place, and the narrower hoist that does not

Read-only clone of `kavopdf/app` at HEAD `108b18688a15b3fc` (engine `108b18688a15b3fc`), plus
`FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` read (not applied) to see the hoist code, plus the
two 26 Dec attempt findings. No build, no conversion, no Google measurement — this is a code read
with a static simulation of the `.docx` side run in `/scratch/work`. All `DocxWriter.java` line
numbers are HEAD's; all `verify_google.py` line numbers are HEAD's.

## Verdict

The in-place flush loses these checks for **two unrelated reasons, and only one of them is about
where the line is placed**.

1. **The hoisted line is written as a brand-new, property-less run.** `hoistTxbx()` reads four
   numbers out of the box's XML (`w:before`, `w:line`, `w:left`, `w:sz`) and nothing else, and then
   does `b.runs.add(new PdfToWord.Run(text, false, false, size))`. That 4-argument constructor
   leaves `font = ""` and `color = -1` (`PdfToWord.java:81-83`), so `runXml()` writes the hoisted
   run with **no `w:rFonts`, no `w:color`, no `w:b`/`w:i` and no `w:spacing`** — where the anchored
   box's own `lineParagraph()` wrote all five, because it handed the page's real runs to the *same*
   `runXml()`. That single difference is what takes `53_embedded_faces` off four of the five
   documents and `34b_span_colour_match` / `13_text_colours` off three of them.
2. **The hoisted line now occupies flow height, and nothing checks it against the line above.**
   That is the only mechanism for `26_text_overlap` on `eq-matrix-05`: a positive-pitch flow write
   has no collision test, and the only test that exists (`thisBoxBottom <= prevBoxTop`,
   `DocxWriter.java:7348-7352`) re-anchors the line back into a `wps:txbx` — which is the very
   thing the hoist removed, and which variant B has already disabled on the two gap-cap branches.

So the answer to "is there a way to write the hoisted line so they do not?" is **yes for four of
the five documents** (carry the box's own run properties into the hoisted run — a fix inside
`hoistTxbx()`, where the synthetic `Run` is built), and **no for `eq-matrix-05`'s
`26_text_overlap`**, which needs a separate placement guard. Neither fix touches the
`Prakashan_Print_Fidelity_Handbook` refusal, which is a page-count matter.

---

## 1. What `flowFromBox()` writes for a hoisted line that the anchored box did not

### 1.1 The run: one synthetic run, no face, no colour, no weight, no letter spacing

The hoist reads exactly four things out of the box's `w:txbxContent`
(`FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`, added block `hoistTxbx()`):

```java
int beforeTw = txbxInt(inner, "w:before=\"", 0);
int lineTw   = txbxInt(inner, "w:line=\"",   0);
int indTw    = txbxInt(inner, "w:left=\"",   0);
int szHalf   = txbxInt(inner, "w:sz w:val=\"", 0);
float size   = szHalf > 0 ? szHalf / 2f : 8f;
```

and builds the line from them:

```java
PdfToWord.Box b = new PdfToWord.Box();
b.x = textX + indTw / 20f;
b.y = baseline;
b.size = size;
b.right = b.x + text.length() * size * 0.5f;
b.bottom = baseline + size * 0.2f;
b.runs.add(new PdfToWord.Run(text, false, false, size));     // <-- the whole rPr is lost here
```

`txbxText(inner)` has already concatenated **every** `<w:t>` in the box into that one string, so a
box drawn with two runs (measured: 5 of the 19 hoistable boxes on `eq-matrix-05`) becomes one run
at the first run's size.

The four-argument constructor is a delegating one (`PdfToWord.java:81-83`):

```java
Run(String text, boolean bold, boolean italic, float sizePt) {
    this(text, bold, italic, sizePt, "", -1);
}
```

and `runXml()` writes each property only when it is present (`DocxWriter.java:7796-7836`):

```java
7802        if (run.font != null && !run.font.isEmpty()) {
7804            sb.append("<w:rFonts w:ascii=\"").append(face) ...
7808        if (run.bold) sb.append("<w:b/>");
7810        if (run.italic) sb.append("<w:i/>");
7819        if (run.color >= 0) {
7820            sb.append(String.format("<w:color w:val=\"%06X\"/>", run.color & 0xFFFFFF));
7825        if (spacingTw > 0) {
7826            sb.append("<w:spacing w:val=\"").append(spacingTw).append("\"/>");
```

So with `font = ""`, `color = -1`, `bold = italic = false`, the hoisted run's `rPr` is
**`<w:sz>`/`<w:szCs>` and nothing else**. `spacingTw` is 0 as well, because it comes from
`stretchTw(b)` (`DocxWriter.java:7733-7745`), which returns 0 unless `b.stretchPt >= 3f` and the
hoist never sets `b.stretchPt`.

The anchored form did not do this. `anchorBox()` builds the box content with `lineParagraph()`
(`DocxWriter.java:6468-6491`), whose run loop is the *same* call with the page's *own* runs:

```java
6486        for (PdfToWord.Run run : b.runs) {
6487            if (run.text.isEmpty()) continue;
6488            runXml(sb, run, p.heading > 0, spacingTw, p.hidden);
```

and `b.runs` there are the PDF model's runs, which carry `font` and `color` (that is what the
`w:rFonts`/`w:color` in the HEAD `.docx` files show — see §2's measurements). `flowFromBox()`
writes the hoisted run the same way (`DocxWriter.java:7411-7414`), so the *writer* is not the
difference; the *Run it is handed* is.

`w:b`/`w:i` are lost the same way, and so is the box's letter spacing: measured on the five
documents, 60 bold characters (`policy-2col-spanning-section-heading`), 113 italic characters
(same document) and **1230 letter-spaced characters** (same document, boxes carrying
`<w:spacing w:val="7"/>`-style rPr) are in hoistable boxes.

### 1.2 The paragraph construct is different too (and that part is harmless)

| | anchored box (`lineParagraph`, 6468-6491) | hoisted line (`flowFromBox`, 7378-7417) |
|---|---|---|
| container | `<w:p>` inside `<wps:txbx><w:txbxContent>` | ordinary body `<w:p>` |
| paragraph mark | `<w:rPr><w:sz …/></w:rPr>` (6479-6483) | none |
| spacing | `w:before="0" w:after="0" w:line=… w:lineRule="exact"` (6474-6476) | `spacing(beforeTw, lineTw, …)` — a real gap and a hairline box (7403-7404) |
| indent | `w:left="0" w:right="0"` (6478) | `w:left=pIndentTw w:right=rightTw` — the page x (7405-7406) |
| runs | the page's runs, full `rPr` (6486-6488) | one synthetic run, `w:sz` only (7411-7414) |

The spacing/indent change is the point of the hoist (the line has to be placed by the flow). The
run change is collateral and is the subject of §2.

---

## 2. How that changes the three checks — verify_google.py's own definitions

### 2.1 `53_embedded_faces` — the family a run resolves to

Measured **on the `.docx`, not on the render**. `docx_faces()` (`verify_google.py:5098-5159`)
resolves every run's face the way a reader does, and its docstring says so:

> "A run's face resolves in the order a reader resolves it - its own w:rPr/w:rFonts, then its
> paragraph style (following w:basedOn), then w:docDefaults. DocxWriter writes w:rFonts on every
> run that has a face … and Calibri in docDefaults …, so **a run that resolves to the default is a
> run the engine could not name - counted, and counted as a loss, because Calibri is not the face
> the source drew.**"

```python
5155            face = None
5156            rpr = r.find(qn("rPr"))
5157            if rpr is not None and rpr.find(qn("rFonts")) is not None: ...
5158            if not face: face = from_style(psid) if psid else None
5159            out[family(face or default or "Calibri")] += len(text)
```

The verdict (line 2336) fails the document when, for any family the **source PDF draws with**, the
`.docx`'s share of characters carrying that family divided by the source's share is below
`SHARE_FLOOR = 0.25` (line 2272, `if ratio < SHARE_FLOOR:` at 2323).

The hoisted run has no `w:rFonts`, its paragraph has no `pStyle` (`flowFromBox` writes `pStyle`
only when `p.heading > 0`, and the hoisted `Para` is a fresh `new PdfToWord.Para()` with
`heading = 0`), and no style in `word/styles.xml` declares `rFonts` (checked in all five
documents) — so every hoisted run resolves to **`docDefaults` = Calibri** (`stylesXml()`,
`DocxWriter.java:11772`). The family's characters move from the face the page drew to Calibri, and
its share collapses.

Measured, statically, on the HEAD `.docx` of the five documents (simulation in
`/scratch/work/hoist_sim.py`, applying `hoistTxbx`'s own eligibility tests — upright, no
`<w:tbl>`, text ≥ 2 chars — and rewriting each hoisted run to `w:sz` only, then running
`docx_faces()`'s own algorithm on both files):

| document | family | chars HEAD → arm | share HEAD → arm | ratio | measured 53 |
|---|---|---|---|---|---|
| 400_comic_page_speech_bubbles | DejaVuSans | 308 → 34 | 100.0 % → 11.0 % | **0.11** | **lost** |
| eq-matrix-05 | F34 | 286 → 98 | 52.9 % → 18.1 % | 0.34 | **lost** |
| eq-matrix-05 | CMR8 / CMSY10 / CMSY8 | 34→23 / 12→8 / 1→0 | — | 0.68 / 0.67 / **0.00** | (same loss) |
| legal-lineno-table-04 | Courier New | 43 → 9 | 4.10 % → 0.86 % | **0.21** | **lost** |
| policy-2col-spanning-section-heading | Times New Roman | 3189 → 200 | 96.0 % → 6.0 % | **0.06** | **lost** |
| Account_Opening_Form_Fillable_filled | Effra | 45672 → 39224 | 96.3 % → 82.6 % | 0.86 | **kept** |
| Account_Opening_Form_Fillable_filled | Effra-Medium | 1657 → 1292 | 3.49 % → 2.72 % | 0.78 | (kept) |

The share ratio is `got_arm / got_HEAD`; the check's own calibration says the ratio at HEAD sits
at 1.000 for the median of its 372 pairs, so `got_arm / want ≈` the ratio column. **The prediction
is 4 documents lose `53` and the fifth does not — which is exactly what the arm measured** (the
four with 53 in their lost list, `Account_Opening_Form_Fillable_filled` without it). The source-side
shares (`s_fa`) could not be recomputed here: the source PDFs are not in the repo.

Note the asymmetry that makes `53` fragile and `34b` not: `53` is a *share of characters*, so a
family that appears **only** inside text boxes (Courier New on `legal-lineno-table-04`, Times New
Roman on `policy-2col`) loses almost all of it at once.

### 2.2 `34b_span_colour_match` — the colour of each matched span

Measured on the **render** (Google's exported PDF) against the source:

```python
3527    for s_sp, g_sp in pairs:
3530        if colour_same(s_sp["colour"], g_sp["colour"]):
3531            ok_col += 1
3556    c["34b_span_colour_match"] = (100, 0 if none else round(100 * ok_col / tot),
3557                                    none or ok_col >= tot * 0.85)
```

A run with no `w:color` is left on **Automatic**, which every reader, Google included, draws black
(`runXml`'s own comment at `DocxWriter.java:7814-7818`). `colour_same()` (`verify_google.py:526-536`)
is a CIEDE2000 test at `COLOUR_DE = 6.0` with a black allowance at `BLACK_L = 13.0`, so:

* `#666666` on `400_comic_page_speech_bubbles` (L = 43.2) vs black — **not** the same colour;
* `#2A2076` on `Account_Opening_Form_Fillable_filled` (L = 19.4, chroma 57) vs black — not the same;
* `#1C1C1C` on `policy-2col-spanning-section-heading` (L = 10.3) — L is under `BLACK_L`, but the
  black allowance needs one side to be a CMYK black, so this too is a mismatch;
* `#000000` on `eq-matrix-05` and `legal-lineno-table-04` — already black, no colour change at all
  (which is why neither loses `34b`).

Character mass that loses its colour, measured the same way:

| document | colour | HEAD → arm | move |
|---|---|---|---|
| 400_comic_page_speech_bubbles | #666666 | 100 → 33 chars (32.5 % → 10.7 %) | −21.8 pts |
| Account_Opening_Form_Fillable_filled | #2A2076 | 47098 → 40234 (99.1 % → 84.6 %) | −14.4 pts |
| policy-2col-spanning-section-heading | #1C1C1C | 2941 → 117 (88.4 % → 3.5 %) | −84.9 pts |

`34b` allows 15 % of matched pairs to disagree. There is a **second** effect on top of the
recolour: at HEAD Google discards the box text entirely ("Google Docs discards the text inside a
text box on import", `FINDINGS/txbx-01-TEXTBOX-HOIST-PROVEN-AND-CENSUS-04DEC-fixer.md` §1), so
those source spans had no render counterpart and were not in `pairs` at all; once hoisted they
appear in the render, pair, and are counted as mismatches. So the hoist both enlarges the
denominator and fills the new entries with the wrong colour. Which documents cross the 85 % floor
depends on the render's span grouping, which I cannot measure here — the arm measured
`400_comic`, `Account_Opening_Form_Fillable_filled` and `policy-2col` losing it, and the three
documents whose box text is already black (`eq-matrix-05`, `legal-lineno-table-04`) not losing it.

### 2.3 `13_text_colours` (the other check `Account_Opening_Form_Fillable_filled` lost)

Same defect, different aggregation: `checks["13_text_colours"]` (line 5727) fails when the set of
colours changes **or** when "the share of the text a colour carries moved by more than 10 % of the
document" (`COLOUR_MASS_TOL = 0.10`, line 5683). `Account_Opening_Form_Fillable_filled`'s
`#2A2076` loses 14.4 points of character mass to black — over the floor, and the arithmetic matches
the measured loss. (`400_comic` already fails 13 at HEAD, so it is not a "lost" check there.)

### 2.4 `26_text_overlap` — the one loss that is about placement, not properties

Definition (`verify_google.py:6724-6733` and 6821):

```python
6724        for r in rs:
6726            if _ink_bearing(r.get("text") or ""):
6727                for o in rs_ink:
6730                    if (r["x"] < o["x1"] - 1 and r["x1"] > o["x"] + 1 and
6731                            r["y"] < o["y1"] - 1 and r["y1"] > o["y"] + 1):
6732                        on_text += 1
6821    checks["26_text_overlap"] = (s_on_text, on_text,
6822                                     on_text <= max(s_on_text, 2, len(g_runs) // 50), _p26)
```

It counts render runs whose box overlaps another ink-bearing run's box by more than 1 pt on both
axes, and fails when that count exceeds the source's own count (with a floor of 2). It is the
**only** one of the three checks that is about where the line landed.

Mechanism: an anchored box does not charge the flow — `anchorBox()` writes the box and returns
without advancing `ctx.flowY` (that is why `pageFits()` skips it). A hoisted line is an ordinary
`flowFromBox()` paragraph: it spends `w:before` and a hairline line box, advances `ctx.flowY`, and
the next block is then placed against the flow instead of against the page. `flowFromBox()` has
exactly one collision test — the zero-gap anchor rule at `DocxWriter.java:7340-7366`:

```java
7348            float prevBoxTop = flowTopPt(ctx) - ctx.flowBoxPt;
7349            float thisBoxBottom = b.y + (1f - LINE_BASE) * linePt;
7350            if (err >= ZERO_GAP_FLOOR_PT && thisBoxBottom <= prevBoxTop) {
7352                anchorBox(sb, p, b, ctx);   // a wps:txbx again
```

— and where that test cannot fire (`thisBoxBottom > prevBoxTop`) the line "stays in the flow and is
counted in `ctx.zeroGapNoRoom`" (the comment at 7343-7346 names a previous new `26_text_overlap`
failure from exactly this trade). A **positive-pitch** write has no test at all. The 26 Dec agent
read states the same thing from the other side (`tools/p2w-bench/FINDINGS/hoist-inplace-flush-26DEC-agent.md`
§5.5):

> "`26_text_overlap` (lost on 69_two_col_legal_numbered_clauses and gst-invoice-horizontal-rules-only
> in attempt 4). The only collision test is `thisBoxBottom <= prevBoxTop` inside the zero-gap branch
> (P:7372); **a positive-pitch write has none. A hoisted line inserted between two blocks the page
> drew flush has nothing stopping it landing on the line above.**"

`eq-matrix-05` is a page of equation labels sitting flush against the surrounding lines (19 of its
35 boxes are hoistable, 223 of the document's 541 characters), which is the shape that comment
describes.

**Not excluded, and I could not separate it here:** the hoisted run's face is Calibri instead of
CMR10/F34 (§2.1), and a substituted face has different ascender/descender metrics, so a run box
could poke into the line above by more than 1 pt without any placement error. Both mechanisms are
live on `eq-matrix-05` and only the arm's render can tell them apart.

---

## 3. The narrower form of the hoist

### 3.1 Fix A — carry the box's own run properties into the hoisted run (fixes 53, 34b, 34c, 13)

**Where:** inside `hoistTxbx()`, at the one line that builds the run — the patch's added block
(`FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`, `@@ -5982,6 +6015,205 @@`, the `hoistTxbx` body,
the line `b.runs.add(new PdfToWord.Run(text, false, false, size));`).

**What:** instead of one bare run from `txbxText(inner)`, walk the box's inner `<w:r>` elements and
build one `PdfToWord.Run` per box run from **its own** `rPr`:

* `w:rFonts/@w:ascii` → `font` (the 6-argument constructor, `PdfToWord.java:85-92`:
  `Run(String text, boolean bold, boolean italic, float sizePt, String font, int color)`);
* `w:color/@w:val` (hex, upper-cased, parsed as `0xRRGGBB`) → `color`;
* `<w:b/>` / `<w:i/>` → `bold` / `italic`;
* `w:sz/@w:val` → `sizePt` **per run**, not the first one in the box;
* the box's `w:spacing/@w:val` (letter spacing) → set `b.stretchPt` (in twips → pt per character:
  `stretchPt = val / 20f * text.length()`, so `stretchTw()`'s `b.stretchPt >= 3f` gate opens and it
  emits the same `w:spacing` the box's own run carried). `stretchTw` is `DocxWriter.java:7733-7745`.

Nothing else has to change: `flowFromBox()` already hands those runs to `runXml()`
(`DocxWriter.java:7411-7414`), which already writes `rFonts`, `w:b`, `w:i`, `w:color`, `w:spacing`
and `w:sz` — the *identical* call the anchored `lineParagraph()` made (`6486-6488`). So the `.docx`
that comes out is byte-for-byte the same as HEAD in everything `53_embedded_faces` and
`13_text_colours` read, and the same in what `34b`/`34c` read from the render, while the text is
still out of the `wps:txbx` (which is the whole of the gain: `04_chars_missing`, `44_header_footer`,
`17_matched_runs`, `45_char_accuracy`).

Why this is safe rather than a new dose: it changes no geometry, no gap, no page budget. It writes
back what the engine already wrote one line above, in the same `runXml`, from the same box.

Why the hoist cannot get these from the caller instead: the hook is in the 14-argument
`anchorShape()` (`DocxWriter.java:8755`, immediately before `int id = ctx.shapeSeq++;` at 8804) and
is handed `inner` — a `String` — not the `PdfToWord.Box` and its runs. A per-run parse of that
string is therefore the only source, and the function already parses it for `w:sz` and `w:before`.

### 3.2 Fix B — a room guard for the placement (the only candidate for `eq-matrix-05`'s 26)

**Where:** the in-place flush condition in `pageBody()`'s block loop, immediately before
`emitBlock(sb, block, ctx);` at `DocxWriter.java:3963` (the agent read puts it there; `blockTop()`
is `z.y - LINE_BASE * z.size` and returns `-1f` for non-Para/Table).

Today the condition only asks whether the held line's **top** is below the next block's top:

```java
if (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f
        && hoistTopY(ctx) < blockTop(block)
        && hoistTopY(ctx) >= flowTopPt(ctx)) {
    flushHoist(sb, ctx);
}
```

It does not ask whether the flow has room for the held line's whole **line box** above that block.
Add that: require `hoistTopY(ctx) + lineBoxTw/20f <= blockTop(block)` (with `lineBoxTw` the
`Math.max(1L, Math.round(hairlinePt(b.size) * TWIPS_PER_PT))` that `flowFromBox` will write at
`DocxWriter.java:7300`), and where it fails, **leave the box a box** (return `false` from
`hoistTxbx` for that box) rather than flushing it — i.e. do not spend a line box the page never
reserved. This is the same shape as the existing `thisBoxBottom <= prevBoxTop` test at 7348-7352,
moved to where it can be applied before the write instead of after.

It will cost some of the gains: a box that does not fit is a box Google still drops, so
`04_chars_missing` stays where that box was. The alternative the attempt-5 finding names as the
untried arm — hoist into real `PdfToWord.Para` blocks inserted in y order into a per-page copy of
`page.blocks` — is the version that would let `pageFits()` (`DocxWriter.java:6528`) and the budget
guard see the hoisted lines, and is the only route that addresses both the placement and the
`pageFits`/`spendGaps` disagreement the agent read flags. Neither was measured.

### 3.3 What no narrower hoist fixes

The `Prakashan_Print_Fidelity_Handbook` refusal (11 pages for 10, variant A) is a page-budget
matter and is untouched by both fixes; so is the `+24 w:drawing` the google-safe ratchet reads
(whether variant B's removal of the `!ctx.inHoist` guard brings that back is not stated in either
finding — variant B was measured on 6 documents only).

---

## What I could not verify

* **Nothing was built, converted or measured in Google.** No `gcheck.py` run, no page counts, no
  check values from the arm: the deltas quoted for the five documents are the ones the two 26 Dec
  attempt findings and the task statement record.
* **The source-side face shares (`s_fa`) are not recomputable here** — the corpus PDFs are not in
  the repo. The `53_embedded_faces` table in §2.1 is a *docx-side* measurement (`docx_faces()`'s own
  algorithm applied to HEAD's `.docx` and to a statically hoisted copy of it); the ratio against
  the source is inferred from the check's own statement that the HEAD ratio is ~1.000 for the
  median pair. The prediction matches the measured losses 5 for 5, but it is a prediction.
* **The static simulation is not the arm's decision.** It applies `hoistTxbx`'s own eligibility
  tests (upright, no `<w:tbl>`, text ≥ 2 chars) and nothing else; it does not model which boxes are
  re-anchored by `flowFromBox`'s gap-cap branches, which are skipped inside a column, or the
  budget guard's repeated passes. Its hoistable-box counts (24 / 187 / 19 / 24 / 61 for the five
  documents) are therefore not the arm's `-Dp2w.hoistDbg=1` counts (the attempt-5 finding reports
  10 for `eq-matrix-05`), so the per-family numbers are an upper-bound-ish estimate of the loss,
  not a replay.
* **`34b`'s and `13`'s denominators** (matched span pairs, render span grouping) need the render.
  I can show the colour mass that moves; I cannot show which documents cross the 85 % / 10-point
  floors without Google's export.
* **`26_text_overlap` on `eq-matrix-05`** — I can name the mechanism from the code and from the
  in-repo agent read, but I cannot tell whether the overlap is the hoisted line landing on the line
  above (placement) or the substituted Calibri box poking into it (the lost `w:rFonts` of §2.1).
  Fix A would settle it: if `26` survives Fix A, it was the face; if it does not, it is placement.
* Whether variant B (the `!ctx.inHoist` guard removed) is what turned the `53`/`34b` losses into
  the reported set is **not stated** anywhere I read — the guard affects re-anchoring, not run
  properties, so it should not touch these three checks; the arm's own numbers are the only test.

## Open questions:

* Which of the two `eq-matrix-05` mechanisms fires — needs the arm's render, or Fix A alone.
* Whether Fix A alone keeps every gain of the in-place flush, or whether a document's gain was
  riding on the run losing its face (e.g. a face-substitution width change). Only a re-measure of
  the 32 moved documents answers it.
* Whether the in-place flush's `26_text_overlap` exposure on the other gainers
  (`69_two_col_legal_numbered_clauses`, `gst-invoice-horizontal-rules-only` lost 26 in attempt 4)
  is the same defect as `eq-matrix-05`'s, and whether Fix B's room guard would also give those
  back.
