# `18_displacement` — the two code sites, one candidate rule, and what the local instrument can and cannot see

**01 Dec 2026 · explore run · repo `kavopdf/app` @ `5051363` (2026-12-01 04:01 UTC), cloned to
`/scratch/work/CS`.** Nothing under `app/` was modified, nothing was committed or pushed, nothing was
deleted, `verify_google.py` was not touched, no Google Drive call was made. Three documents were
converted with the engine's own `ConvertOne`; the only writes are this file and `/scratch/work/m18/`.

Time box 20 min. Read-only code archaeology + one local measurement on three solo-18 documents.
**The corpus was not built** (`pod-prep.sh` reached step 8 of 6 — the 214-document corpus conversion —
and was stopped there by the 300 s call limit; everything before it, including the engine compile,
completed).

---

## 0. The answer in one paragraph

The engine asks Google for a **correct y** and Google does not deliver it. Both carriers are in one file,
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`: an empty spacer paragraph whose height is a
`w:line` with `w:lineRule="exact"` (`table()`, **6186-6199**) and a `w:before` on the first paragraph of a
sheet (`flowFromBox()` **4521-4533**, `flowRow()` **3638-3646**, `place()` **4187-4195**, each emitted
through `spacing(..., ctx.newPage)` at **4676** and **3825**). The single change that would move text back
onto the PDF's y is to stop using a line box as a *distance*: carry the gap in **whole real paragraphs of
the page's own pitch, with the remainder in `w:before` on a paragraph that is no longer the sheet's
first** — both properties Google honours 1:1. **It cannot be shown locally on the three solo-18 documents
I measured, and the local measurement is what proves the interesting half of the finding:** on all three
the *ask* already sits on the PDF's baseline to **0.02 pt**, the rule changes it by **0.000 pt** on 71
matched runs, and the displacement these documents actually carry is **inside the table rows**, where the
ask itself is off by +1.70 pt per row (72) and +5.10 pt worst (403). A construct change is invisible to a
local instrument that reads the ask; only a Google render can price it.

---

## 1. The code, quoted

### (a) An empty spacer paragraph carrying an exact line height

`DocxWriter.table()`, **6186-6199** (the two branches are the guarded split and the unguarded whole gap;
both end in `w:lineRule="exact"` on a paragraph with no text run, only `<w:rPr><w:sz w:val="2"/></w:rPr>`):

```java
6186            if (spendTw > 0) {
6187                sb.append("<w:p><w:pPr><w:snapToGrid w:val=\"0\"/>")
6188                        .append("<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\"")
6189                        .append(spendTw)
6190                        .append("\" w:after=\"0\" w:line=\"")
6191                        .append(Math.max(spacerHairTw, spacerTw - spendTw))
6192                        .append("\" w:lineRule=\"exact\"/><w:rPr><w:sz w:val=\"2\"/></w:rPr></w:pPr></w:p>");
6193                ctx.spacerSplitTw += spendTw;
6194            } else {
6195                sb.append("<w:p><w:pPr><w:snapToGrid w:val=\"0\"/>")
6196                        .append("<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\"0\" w:after=\"0\" w:line=\"")
6197                        .append(spacerTw)
6198                        .append("\" w:lineRule=\"exact\"/><w:rPr><w:sz w:val=\"2\"/></w:rPr></w:pPr></w:p>");
6199            }
```

`spacerTw` is the gap measured from the flow's real position to the table's measured top edge
(`extraAbs = t.rowTopPt - flowTopPt(ctx)`, **6082**, spent only when `extraAbs >= 2f`, **6091**). The
engine's own comment at **6136-6145** states the delivery law it is fighting:

> *"Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt - 21.6 % of
> what is asked, so a gap carried by w:line alone is a gap the reader never draws and every block under the
> table sits high by 0.784 * G. It honours w:before 1:1 …"*

The same construct is what every **text** paragraph uses as its line box: `spacing()`, **155-160**:

```java
155    private static String spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst) {
156        if (!auto) {
157            return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
158                    + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
159                    + "\" w:lineRule=\"exact\"/>";
160        }
```

(`lineTw` is a hairline, `hairlinePt(size) = HAIRLINE_EM * size = 0.069 em`, **4120-4122**, `HAIRLINE_EM`
**113** — so on ordinary prose the exact line box is deliberately tiny and the pitch lives in `w:before`;
the 21.6 % under-delivery therefore bites hardest exactly where the box is asked to be *tall*, i.e. the
spacer at 6186-6199 and the first line of a sheet.)

### (b) `w:before` on the first paragraph of a page

`flowFromBox()`, **4521-4533** — the whole of the page-top gap is written as `w:before`:

```java
4521        } else if (ctx.newPage) {
...
4529            float topGap = b.y - LINE_BASE * linePt;
4530            if (topGap > 0f) {
4531                beforeTw = (int) Math.min((long) firstGapCapTw(ctx), Math.round(topGap * TWIPS_PER_PT));
4532            } else if (b.y > 0f) {
4533                linePt = Math.min(linePt, Math.max(b.size, b.y / LINE_BASE));
```

The same five lines appear for a row of fields in `flowRow()` **3638-3646**, again in `place()` **4187-4195**
(the model used by `fitPage`), and again on both deliberate page-break paths **3690-3696** and **4604-4610**
("*Break it here … and let the row be the first line of the new sheet — which means it takes its own y as
its top gap, exactly as the page's first line does*"). `firstGapCapTw()` **4036-4038** bounds it by the
paper height (`max(2000, pageHeightPt*20)`), so the cap is no longer the binding error.

It reaches the bytes at **4676** (single line) and **3825** (row of fields):

```java
4676                .append(spacing(beforeTw, lineTw, b.size, autoFlowLines(), ctx.newPage))
3825                .append(spacing(beforeTw, lineTw, size, autoFlowLines(), ctx.newPage))
```

**The instrument that already knows this is broken** names both sites, and is the reason the fix cannot be
"a rule the run remembers": `tools/p2w-bench/google_safe.py:87-97` carries two ratchets for it —
`w:before-after-pagebreak` (*"Google drops w:before at a page top after a hard break: 55.15 pt asked,
0.33 rendered"*) and `w:before-first-para` (*"Page one has no preceding break, so the page-top defect there
is a w:before on the first body paragraph (72_bank_statement: one page, 99 before-gaps, fails
18_displacement)"*). Any rule here must leave those two counts falling, not rising.

---

## 2. The candidate rule

**A vertical distance the page drew is never written into a line box, and never onto a sheet's first
paragraph. It is carried by (i) whole real paragraphs at the page's own measured pitch — a paragraph with
a single space run, so the reader lays a full line — for `k = floor(gap / pitch)` of it, and (ii) the
remainder `gap - k*pitch` in `w:before` on the paragraph that follows, which is by then no longer the
sheet's first and is honoured 1:1.**

Why this one and not the alternatives:

* **It never names a construct's owner.** It is true of a table spacer, of a page-top gap, of a gap between
  two stacked tables, and of a gap above a first line that is itself a row of fields — the four sites in
  §1 are the four callers, not four cases.
* **It asks Google for nothing it is known to scale or drop.** `w:before` off the sheet's first paragraph
  is measured 1:1 (`DocxWriter.java:6136-6145`, and `18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005-agentA`:
  1230/269/587/307/268 twips land at +0.17…+0.23 pt on 72_bank_statement). A space-bearing paragraph is
  the only construct in the corpus that Google lays at its full line height — it is what every line of
  prose below a page top already uses, and prose below a page top is the part of these documents that
  passes.
* **It is exact for Word and LibreOffice**, because `k*pitch + remainder == gap` to the twip; the sum is
  preserved and only its carrier changes — the same invariant the existing split at 6186-6199 already
  relies on.
* **`k = 0` degenerates safely**: a gap smaller than one pitch stays a single `w:before`, which is the
  current behaviour, so no page can gain a paragraph it did not need.

**What this rule is not.** It is not `-Dp2w.lineRule=auto`, which is already refuted in Google three times
(`18-displacement-BASELINE-IN-BOX-MEASURED-IN-GOOGLE-27NOV-fixer.md:54`: +4.57 median, spread 7.58;
`18-displacement-AUTO-LINE-RULE-WORSE-IN-GOOGLE-26NOV-fixer.md`; `18-DISPLACEMENT-DOC30-AUTO-AND-CAPPED-
LINE-BOTH-REFUTED-29NOV.md`: 40/42, +9.8). That flag rewrites **every text line's** box and inherits the
substitute face's own `r` on all of them. This rule touches only paragraphs that carry **no text**, where
there is no `r` to get wrong — the pitch is measured off the page, and the only thing Google contributes is
the box it would have drawn for a space anyway.

**What it is not, second.** It is not the row pitch / `capTw` / border-pair family. Those were measured and
refuted on these same documents (01 Dec, `FINDINGS/18-DISPLACEMENT-IS-TWO-CONSTRUCTS-AND-THE-UNRULED-CAP-
IS-REFUTED-01DEC-fixer.md` §4: identical to 0.1 pt on 663 matched runs).

---

## 3. The local measurement — and why it is a refutation, not a confirmation

Method: `tools/engine-verify/ConvertOne` converts each PDF to `.docx` (engine `5051363`, default flags).
`/scratch/work/m18/measure.py` walks `word/document.xml` in body order and replays the engine's own
arithmetic — `baseline = flowY + w:before + LINE_BASE*(w:line/20)` with `LINE_BASE = 0.8`
(`DocxWriter.java:220`), tables advanced by their declared height (`w:trHeight`, `hRule="exact"`) — giving
**the y the .docx asks for**. PyMuPDF gives **the PDF's own baselines** (`span.origin[1]`). Matching is
greedy in reading order, ±12 pt window. `/scratch/work/m18/transform.py` then applies the §2 rule to the
page-first gap and re-measures.

| document | solo-18 mechanism (01 Dec census) | page-1 top gap | page pitch | matched runs | **before** mean / max \|dy\| | **after** mean / max \|dy\| | Δ mean |
|:--|:--|--:|--:|--:|--:|--:|--:|
| `303_discharge_summary` | A ruled rows | 430 tw = **21.50 pt** | 15.00 | 25 | **+0.061 / 0.180** | **+0.061 / 0.180** | **+0.000** |
| `72_bank_statement_no_rules_right_amounts` | B unruled rows | 1230 tw = **61.50 pt** | 17.00 | 26 | **+1.277 / 4.280** | **+1.277 / 4.280** | **+0.000** |
| `403_crossword_puzzle` | B unruled rows | 870 tw = **43.50 pt** | 22.00 | 20 | **+0.874 / 5.100** | **+0.874 / 5.100** | **+0.000** |

Rule application, per document: 303 → `k=1` pitch line + 130 tw remainder; 72 → `k=3` + 210 tw;
403 → `k=1` + 430 tw. Every one of the 71 matched runs is unchanged to the twip, which is by construction
(`k*pitch + remainder == gap`).

**Where the displacement actually is, read off the same table.** The ask is not merely close at the page
top, it is exact — and then it goes wrong *inside the table*:

| document | first 5 paragraphs | worst line |
|:--|--:|:--|
| 303_discharge_summary | +0.02, −0.00, −0.01, −0.03, +0.00 | +0.18 (last line) |
| 72_bank_statement | +0.02, +0.04, +0.02, −0.02, −0.02 | header row **+4.28**, then **+1.70 on every body row** |
| 403_crossword_puzzle | −0.02 on the first twelve | +5.10 |

+1.70 pt on every row of a 17.00 pt grid is a row-height ask error, and it is a **declared** error: Google
lays a row at what is declared, so this part *is* visible locally and is *not* the page-top construct at
all. This is the same conclusion the 01 Dec fixer reached from the Google side (A = border pair, B = per-row
placement), reached here without a single Drive call.

### What the local instrument cannot see, stated plainly

The defect is in **delivery**, not in the ask. A local measurement of "PDF y vs the y the .docx asks for"
is therefore **blind to the page-top construct by construction**: the engine computes `topGap = b.y -
LINE_BASE*linePt` from the PDF's own baseline, so the ask is right whenever the arithmetic is right — which
it is, to 0.02 pt, on all three documents. What changes under the §2 rule is only *which property carries
the number*, and the modelled consequence is large:

| document | gap | delivered today (0.33/55.15 = 0.6 % of ask, `google_safe.py:87-97`) | delivered under §2 |
|:--|--:|--:|--:|
| 303_discharge_summary | 21.50 pt | **0.13 pt** | 21.50 pt |
| 72_bank_statement | 61.50 pt | **0.37 pt** | 61.50 pt |
| 403_crossword_puzzle | 43.50 pt | **0.26 pt** | 43.50 pt |

**These three rows are MODELLED from the recorded Google law, not measured in Google.** They are the
prediction to be tested, not evidence that the rule works. What the local run does establish is the
narrower and still useful fact: *the three documents' page tops are the one place in them where the ask is
already perfect, so a local instrument cannot price a page-top fix — and a run that "verifies" this rule
locally will always see 0.000 pt and learn nothing.*

---

## 4. What would refute this

1. **A Google render of one document whose only change is the page-top carrier**, same PDF, same engine,
   `--doc` conversion of the base and of the §2 build, uploaded twice: if `18_displacement`'s `med_dy` does
   not move towards 0 by at least half the page-top gap (≥10 pt on 303, ≥30 pt on 72, ≥20 pt on 403), the
   page-top gap is not what Google is dropping and §2 is wrong. Note the trap: on these three documents the
   Google `med_dy` is small (−1.0 on 72, −7.7 on 403) *while* the page top asks 61.5 and 43.5 pt — so if
   Google really were dropping the whole page-top `w:before`, the median would be −61.5, not −1.0. **That
   discrepancy is the first thing to explain, and it is not explained here.** Either the drop is partial
   (0.33 of 55 pt is the one recorded number, and it was recorded after a hard break, not on page 1), or
   the corpus documents' first paragraph is not the one carrying the gap, or the check's per-page origin is
   not the sheet's top. Any of the three would change the size of the prize for §2.
2. **`google_safe.py --corpus --check` must not refuse the patch.** §2 adds `w:before-first-para` nowhere
   and removes it, but it *adds paragraphs*; if a filler paragraph ends up first in `<w:body>` carrying a
   `w:before`, the ratchet goes up and the gate is right to refuse.
3. **The 21.6 % law must not apply to a space-bearing paragraph.** §2's whole delivery argument is that a
   paragraph with a run is laid at its full line height while an empty one is laid at 21.6 % of its box. If
   a Google render of a *known* spacer with and without a `<w:t xml:space="preserve"> </w:t>` shows the same
   delivered height, the rule delivers nothing and the gap has to move somewhere else entirely.
4. **A document that gets worse.** 72's rows are already +1.70 pt low in the ask; if the page top moves
   down 61.5 pt without the row error being taken out, its last rows go past the paper and
   `27_text_off_page` / page count must be checked on the same render. §2 must be priced together with the
   row-ask fix, not before it.

---

## 5. What was not done, and why

* **No patch file.** The insertion point is known and is one call site per writer: `flowFromBox`
  (emit the fillers into `sb` immediately before the `sb.append("<w:p><w:pPr>")` at **4671**), the same in
  `flowRow` (**3819**), and the two `breakPage` fallbacks (**3690-3696**, **4604-4610**). A patch that
  compiles was not attempted inside the time box; writing one blind and not compiling it would be a worse
  artefact than the code reading above, which names the lines.
* **No Google measurement.** Out of scope by the brief (and Drive was excluded), which is why §3's delivery
  column is labelled MODELLED.
* **The corpus was not built** — `pod-prep.sh` stops at step 8 (214-document conversion) at the 300 s call
  limit. The engine compile it performs (steps 1-6) completed, and all three documents were converted with
  the resulting `tools/engine-verify/out`.
* **Only three documents were touched**, all solo-18: 303 (mechanism A) and 72, 403 (mechanism B). No
  mechanism-C document (70_magazine_drop_cap_photo_caption, no table at all) was converted, so the claim
  that a page-top gap is the *only* construct on a table-free page remains untested here.

## 6. Files

* `measure.py` — PDF baselines vs declared `.docx` y (ask model, `LINE_BASE=0.8`).
* `transform.py` — applies the §2 rule to the page-first gap and re-measures; writes `after_*.docx`.
* `inv.py` — construct inventory per document.
* All under `/scratch/work/m18/`; the base `.docx` set is in `/scratch/work/m18/base/`.
