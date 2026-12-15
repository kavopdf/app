# THE ABSOLUTE-GAP SHAVE — ARM SPEC

**16 Dec 2026 · relay slot · SPEC ONLY: no engine edit, no commit, no git write, no Google render was
made by this run.**

Owner: `tools/p2w-bench/OWNERSHIP.md`, read first. It outranks this file. The three of its §5 rules
this spec is built to satisfy: *never let a number lie*, *do not write a rule for one specific
document*, *do not use a construct Google does not honour*.

---

## 0. Provenance, and one thing that was not in the tree

Read before this file: `OWNERSHIP.md`, then `FIXER-BRIEF.md`'s dated blockquote register (lines
30–270 — the row-height family closed 16 Dec, the autoslack/shave family closed 15 Dec, the cell-gap
and foot-gap families before that), then the two committed 16 Dec relay findings that this arm sits
on top of:

* `FINDINGS/THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-AND-THE-BEFORE-CLAMP-IS-PROVEN-ON-
  THREE-16DEC-relay.md` — the per-document geometry: judged height, budget, Google's room at the
  break, the gap in front of the surplus block, the deficit.
* `FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` — the surgery
  doses measured through Drive on three documents, with a dose sweep on the third.

**NOT IN THE TREE, AND IT MATTERS:** `FINDINGS/THE-ABSOLUTE-GAP-PLACES-THE-SPILL-16DEC-relay.md`
(the file this run was told to read second) is **not present** in either `FINDINGS/` directory of the
clone at `07c8e59`, and neither is the 16 Dec page-count arms triage the 04:20 report cites. The
measured facts in the brief below are therefore taken as given (the brief states them as measured,
not to be re-derived), and every number in §3 that is not from that brief is read from the two
committed files above and is marked as such. Nothing here is remembered.

Where the brief and the committed files disagree, §3.4 says so out loud rather than picking one.

---

## 1. THE RULE, STATED WITHOUT NAMING A DOCUMENT

> **An absolute gap that places a paragraph after a block may not spend the sheet's last room.**
>
> **Which paragraphs it may touch.** A **body-level** paragraph — not in a column cell, not inside a
> table — whose `w:spacing w:before` is an **absolute gap**: a distance measured from the bottom edge
> of the block above it (a table's last row, or another block's measured edge), rather than from the
> pitch of the line above it. The paragraph's source page must be the **same page as the block above
> it**, so the gap is a gap and not a page boundary in disguise.
>
> **The cap.** The written gap is
>
> ```
> written = max(0, min(gap, room − lineTw − reserve))
> ```
>
> where `gap` is the gap the source drew, `room` is the room the model has left on the sheet, and
> `lineTw` is the paragraph's own line box. So:
>
> * **never more than the gap.** The gap is white space; taking more than it is not a shave, it is a
>   position, and below zero the paragraph has to be *anchored* — a different construct, out of scope
>   here.
> * **never more than keeps the paragraph's bottom inside the sheet.** A shave moves ink **up**, so
>   this cap is one-sided and is satisfied a fortiori by any non-negative written gap; what it
>   actually forbids is sizing the shave by anything other than the room the page has left. It also
>   forbids the opposite error, which is the one that has been measured: a gap shaved by a flat
>   amount on a page that had room, which is the refuted family (the register's autoslack/shake arms,
>   and `DocxWriter.java:2850`'s own note that "a reserve taken off every page's budget … is wrong").
>
> **What it may not touch.** A `w:before` that belongs to a **cell** (the cell-gap family landed on
> 11 Dec and is not this arm); a gap that is the paragraph's own **pitch** (that is `flowLinePt`'s
> line box, not an absolute gap); a gap on a paragraph whose source page differs from the block
> above it; and a gap already clamped by `fitPage`, which is the model's own overflow and is not this
> rule's business.

The rule names no document and no font, size, page size or row count. Its two inputs are both
measurements of the page being written.

---

## 2. WHERE THAT GAP IS COMPUTED, AND THE SMALLEST CORRECT EDIT

All line numbers re-read in the tree at `07c8e59`, in
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

### 2.1 The gap is computed in `flowFromBox`

The absolute gap after a block is the `afterTablePt` branch of **`flowFromBox(StringBuilder,
PdfToWord.Para, PdfToWord.Box, Ctx)`**, which starts at **`:6549`**. The branch opens at **`:6621`**
and the gap is turned into twips at **`:6676`**:

```java
6621:        if (ctx.afterTablePt >= 0f) {
6622:            // The box above this one is a layout table - or the top of a column cell - and a
6623:            // table's height is decided by the renderer from its own line boxes, not by the
6624:            // page's baselines. So this line is placed against the measured edge: the gap is
6625:            // exactly what the page left between that edge and this line's box top.
6626:            float topPt = b.y - LINE_BASE * linePt;
6627:            float edgeGap = topPt - ctx.afterTablePt;
6628:            placeTopPt = ctx.afterTablePt;
6629:            ctx.afterTablePt = -1f;
...
6676:            beforeTw = (int) Math.max(0L, Math.round(edgeGap * TWIPS_PER_PT));
```

`edgeGap` (`:6627`) is the quantity the whole arm is about: the source's own distance from the block's
drawn bottom edge to this paragraph's box top. `ctx.afterTablePt` is set where the block closes —
`ctx.afterTablePt = rowEndPt;` at **`:4344`** — and it is `-1f` everywhere else, so the branch fires
only on the first paragraph after a table.

The twin of this branch, for a paragraph written as a **row of tabbed fields** rather than one box,
is in **`flowRow(...)`**: branch at **`:5677`**, `edgeGap` at **`:5681`**, `beforeTw` at **`:5692`**.
Any edit that does not cover both leaves half the class untouched.

### 2.2 The clamp that exists, and why it does not fire

`beforeTw` and `lineTw` are then handed to **`fitPage(Ctx, int beforeTw, int lineTw, float size)`**
at **`:1575`**, called from **`:6755`** (`flowFromBox`) and **`:5738`** (`flowRow`). `fitPage` already
gives the gap up first — **`:1620–1626`**:

```java
1620:        int room = ctx.budgetTw - ctx.flowTw;
1621:        if (beforeTw + lineTw <= room) {
1622:            ctx.flowTw += beforeTw + lineTw;
1623:            return new int[]{beforeTw, lineTw};
1624:        }
1625:        // 1. the gap goes first.
1626:        int gap = Math.max(0, Math.min(beforeTw, room - lineTw));
```

Line **`:1621`** is the whole problem in one line: the model's own arithmetic says the page fits, so
`fitPage` returns the gap at its full value and `:1626` is never reached on the documents this arm is
for. `ctx.budgetTw` is the **whole sheet** (`:2266`, `pageHeightPt` − `PAGE_ROUNDING_TW`), and the
section carries zero margins, so the flow is charged from the paper's top edge — which is why the
model believes in a sheet's worth of room that no line can occupy (the six-single-sheet finding §1
measures that belief at 264–1649 tw of top margin).

### 2.3 The smallest correct edit

**One boolean, one clamp, at the two `fitPage` call sites. `fitPage` itself is not touched**, so no
other family of gaps moves.

In `flowFromBox` (`:6610`), beside `int beforeTw = 0;`:

```java
        int beforeTw = 0;
        boolean gapAfterBlock = false;      // NEW: this gap was measured from a block's edge
```

at the end of the `afterTablePt` branch (`:6676`), one line:

```java
            beforeTw = (int) Math.max(0L, Math.round(edgeGap * TWIPS_PER_PT));
            gapAfterBlock = true;           // NEW
```

and immediately before the fit call (`:6750`/`:6755`), the shave itself:

```java
        int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT));
        if (gapAfterBlock) {
            // AN ABSOLUTE GAP MAY NOT SPEND THE SHEET'S LAST ROOM. The block above this
            // paragraph is laid by the renderer at its own row heights, not at the edge the
            // source drew, so the room the model has left is not the room the renderer will
            // use. Give the gap up as far as that room allows, less the reserve, and no
            // further: never negative, and never a paragraph that already has room.
            int roomTw = ctx.budgetTw - ctx.flowTw - lineTw - ABSGAP_RESERVE_TW;
            if (beforeTw > roomTw) beforeTw = Math.max(0, roomTw);
        }
        int[] fit = fitPage(ctx, twScale(beforeTw, ctx.squeeze), twScale(lineTw, ctx.squeeze), b.size);
```

The identical three lines go before `:5738` in `flowRow`, with its own `gapAfterBlock` set at
`:5692`.

Three properties that make this the *smallest* correct edit rather than merely a small one:

1. **It writes no new construct.** The same `<w:spacing … w:before="N">` element carries a smaller
   integer — the shape the 15 Dec newspaper-band fix landed with, and the shape Google honours.
2. **It cannot move a gap the model already had to clamp.** `fitPage` still runs afterwards and is
   still the last word; on a page whose model room is negative the edit is a no-op by construction
   (`roomTw < room`, and `fitPage` shaves to `room − lineTw` anyway).
3. **It is one build with one knob.** `ABSGAP_RESERVE_TW` reads a system property the way
   `fitReserveTw` already does at `:2866` (`-Dp2w.fitreserve`, default 96), so a single build sweeps
   the dose:

```java
    private static final int ABSGAP_RESERVE_TW =
            Integer.parseInt(System.getProperty("p2w.absgapreserve", "0"));
```

**Stage 1 of the arm is `-Dp2w.absgapreserve=0`** — the pure form of trigger (b) below, which is the
only form that is provable from the source. §3 predicts what it will do, and the prediction is that
it does nothing.

---

## 3. THE DOSE QUESTION, STATED HONESTLY

### 3.1 The engine's model says the page fits, so no rule of its own can fire

`pageFits(...)` at **`:5978`** walks the page's blocks through the same line-box solver and returns
`required <= ph + 0.5f - TABLE_SLACK_PT` (**`:6065`**), with `TABLE_SLACK_PT = 12f` (**`:10433`**) —
the room a table may grow by. `ctx.spendGaps = pageFits(page, ph)` at **`:2274`**. When it is true,
`gapCapTw(ctx)` returns `GAP_CAP_SPEND_TW = 20000` (**`:597`**, **`:470`**) and the page spends its
white space at its drawn position. On every document in this class the model says the page fits —
which LibreOffice confirms by laying it on one sheet — and Google lays the same page taller, so the
last gap-placed paragraph crosses the bottom edge and Google breaks the page for it and discards the
gap at the top of the new sheet.

So the arm cannot be triggered by the model's own overflow: **there is none.** Two candidate triggers
remain, and they are not symmetric.

### 3.2 Candidate (a) — a fitted constant for the measured per-row surplus

Shave each gap-placed paragraph by a constant representing how much taller Google lays the rows above
it. **Not provable.** Three reasons, all of them already measured in this tree:

* The surplus is not per-row. The committed geometry table puts the deficit at **1166 tw** on a
  three-element trailing block, **1018 tw** on a one-paragraph trailing block and **117 tw** on
  another — the same construct, a factor of ten apart. A per-row constant would have to know the row
  count, the row content and the wrap, which is the height model this pipeline has spent a month
  failing to make exact.
* The per-row model itself is closed. `FINDINGS/ROW-HEIGHT-EXACT-16DEC-fixer.md` measured that Google
  lays a declared `w:trHeight` at `(round(pt/0.75)+1)*0.75` — always the bucket above — so no
  declaration reproduces a drawn pitch that is not a multiple of 0.75 pt, and a "per-row surplus" is
  a quantisation, not a constant.
* A constant that fires on unseen documents is the thing OWNERSHIP §5 forbids. The register's
  precedent is exact: `PICBAND_MIN_FRAC = 0.75` is labelled "fitted, not proven" in the code itself
  (`:6653`), and the brief's instruction is that a run finding a fourth document should *measure and
  move it, not widen it blind*.

### 3.3 Candidate (b) — the source's own gap against the room the model has left

Shave only where the gap the source drew is larger than the room the model has left for it: fire when
`beforeTw + lineTw > room`, and write `room − lineTw`.

**This is the one that is provable without a fitted constant, and the reason is that both of its
terms are already computed from the source page:**

* the gap is `edgeGap` at `:6627`, measured from the block's drawn bottom edge — a property of the
  PDF the writer is reading, not of any renderer;
* the room is `ctx.budgetTw - ctx.flowTw` at `:1620`, where `budgetTw` is the source page's own height
  (`:2266`) and `flowTw` is the sum of what the writer has already written on that page.

No number is invented: the rule is a **comparison** of two measured quantities. It is self-limiting in
both directions of §1's cap (it can never write a negative gap, and it cannot touch a paragraph the
page has room for), so it cannot make a document worse *by construction* — and that is the property
an arm on this class has to have, because the last six arms on it were refused for making documents
worse.

**And it is inert, and that is already measured.** The committed 16 Dec finding says it in these
words: *"a rule that writes `min(before, model room)` changes **nothing** on the three that need it"*.
The arithmetic, from the same file's own table and labelled **derived** because the next run must
confirm it with one conversion:

| document | judged height (tw) | gap (tw) | line (tw) | model room before the gap (tw) | gap + line vs room |
|---|---:|---:|---:|---:|---|
| `price-list-right-aligned-amounts` | 16188 | 1898 | 257 | **2803** | 2155 ≤ 2803 — **fits, no clamp** |
| `300_prescription_rx` | 16664 | 1371 | 606 | **2742** | 1977 ≤ 2742 — **fits, no clamp** |
| `script-devanagari-heavy-08` | 12790 | 358 | 342 | **4746** | 700 ≤ 4746 — **fits, no clamp** |

(derived as `model room = budgetTw − flowTw_before`, with `budgetTw = 16836` on each of these A4 sheets
and `flowTw_before = judgedHeight − gap − lineTw`; judged heights, gaps and the surplus block's drawn
height are the committed table's. **The derivation carries one uncertainty that §4.1 settles:** the
committed table prints the *written* height, and the page's ledger `flowTw` is a different sum — on
`300_prescription_rx` the file prints both (`flowTw=16071`, `writtenTw=16664`), so its room is **2742
on the ledger and 2149 on the written height**, and every reserve below moves with it. Neither
reading changes the conclusion: all of them are far above `GOOGLE_UNDERCOUNT_TW`.)

### 3.4 What the dose actually is, and why a constant cannot carry it

The surgery that cleared these pages wrote **absolute integers chosen from Google's measured layout**:
`1898 → 879` (shave 1019 tw), `1371 → 205` (shave 1166 tw), `358 → 180` (shave 178 tw). Those are the
deficits — `gap + surplus block − Google's room on page 1` — and the deficit is a property of the
renderer, not of the source. Read back against §3.3's model room, the reserve each document needs in
order for the rule to write that integer is:

| document | model room (tw) | Google's room (tw) | written gap that cleared (tw) | **reserve the rule needs (tw)** |
|---|---:|---:|---:|---:|
| `price-list-right-aligned-amounts` | 2803 | 1137 | 879 | **1666** |
| `300_prescription_rx` | 2149–2742 | 811 | 205 | **1944–2537** |
| `script-devanagari-heavy-08` | 4746 | 584 | 180 | **4566** |

**The three reserves are 1666, 1944–2537 and 4566 twips — a factor of 2.7 apart, and every one of
them is larger than the engine's own measured undercount `GOOGLE_UNDERCOUNT_TW = 1531` (`:1514`).**
With the reserve set to that constant, the rule writes 1272 / 1211–1804 / 3215 tw respectively: it
shaves 626 tw on the first (needs 1018), 160–567 tw on the second (needs 1166) and **nothing at all**
on the third (its gap is 358 and the clamped room leaves 3215). **A single reserve at the engine's own
measured value clears none of the three.**

That is the honest statement of the dose question: **the dose is the model's own height error on that
page, and it is not a constant.** The model places the paragraph exactly where the source drew it —
which is where it should be — so any shave is a deliberate displacement away from the source,
sized by a renderer measurement the engine does not have. The one quantity the engine does have that
tracks that error per page is the model's judged height against the *usable* band, and the committed
finding measures that at 90–336 tw on these pages: one order of magnitude too small, and it clears no
page on its own.

### 3.5 The recommendation

**Recommend trigger (b).** Not because it clears anything — §3.4 says it does not, and the committed
finding already says so — but because it is the only form of this rule that can be stated as a general
rule, proved from the source, and cannot make a document worse; and because it is the *guard* any
later, better dose must be expressed inside. Everything (a) can do, (b) can bound.

**Recommend that the next run builds (b) and sweeps the dose, and lands it only if one value clears
9 → 8.** One build, `-Dp2w.absgapreserve` at 0 / 1531 / 1666 / 2537 / 4566, measured on the nine
through `gpage.py` with a unique suffix per value. The predicted outcome, from §3.4, is that **no
single value clears more than one document**, and that the largest values over-shave the one document
the smallest value is right for. If the sweep confirms that, the arm is **refused on the dose**, and
the finding worth keeping is that this family is closed — the deficit is a height-model error, not a
gap-size error, and the next arm must move the model's height, not the writer's gaps.

**Do not rescue the sweep by fitting a reserve to one document.** That is candidate (a) wearing (b)'s
clothes, and it is what OWNERSHIP §5 and the register's `PICBAND_MIN_FRAC` note both forbid.

### 3.6 One disagreement between the brief and the committed files, stated rather than resolved

The brief scopes this family to **two** documents and says the other seven "cannot be reached by this
family". The committed `THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` measures
**three** cleared by the same construct on the same day, the third (`script-devanagari-heavy-08`,
`w:before="358" → 180`) having a non-zero gap and the same shape. Two readings are possible and this
spec does not pick one: either the brief's seven includes a document whose gap is not "after the block
above it on the same source page" by some stricter test, or the brief's count is one short. **The
measurement in §4 measures all nine and lets the counts fall where they fall.** The pass condition is
the brief's: 9 → 8.

---

## 4. THE MEASUREMENT PLAN, BEFORE ANYTHING LANDS

Every command below is the tree's own tool, read from its own `--help`/docstring, not remembered.
`gpage.py`'s docstring is explicit that the suffix must be **new for every build**: `refresh-google.py`
resolves a stem with `fs[0]` and the staging folder is never emptied, so a re-used name measures the
*first* upload (measured 13 Dec: three builds, three identical wrong answers).

### 4.1 Step 0 — confirm the derived rooms before building anything

The three model rooms in §3.3 are derived from the committed table. One conversion confirms all three,
and it costs one build of HEAD and no Drive call:

```bash
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/build-engine.sh
export P2W_ENGINE_SRC=/scratch/work/CS
cp benchmarks/p2w.py /scratch/work/ && python3 /scratch/work/p2w.py --validate
python3 /scratch/work/p2w.py --force --budget 250     # --force AFTER ANY ENGINE CHANGE
python3 /scratch/work/p2w.py --budget 250             # repeat until the corpus is complete
# then convert the nine with the flow trace on and read FLOW / AUTOPAGE for the page in question:
#   -Dp2w.debugFlow=1  ->  "FLOW page=1 flowTw=… budgetTw=… overTw=… needTw=… writtenTw=…"
```

If a room reads differently from §3.3, the reserve column in §3.4 moves with it and the sweep values
must be recomputed **before** the arms are built. Do not build arms on a derived number.

### 4.2 Step 1 — one build, four to six arms, one unique suffix each

```bash
# the control is the tree build, unmodified, under its own suffix
gh release create p2w-absgap-16dec-relay --notes "absolute-gap shave arm, 16 Dec relay"
gh release upload p2w-absgap-16dec-relay /scratch/work/p2w/out/*.docx

python3 tools/p2w-bench/gpage.py --tag p2w-absgap-16dec-relay --suffix absgap-base \
    --stems-from /scratch/work/nine.txt --json /scratch/work/pages-base.json
```

Then, for each dose, rebuild with `-Dp2w.absgapreserve=<N>`, re-convert the corpus with `--force`,
publish under a **new** tag, and measure under a **new** suffix:

```bash
gh release create p2w-absgap-r1531-16dec-relay --notes "absgap reserve 1531 tw"
gh release upload p2w-absgap-r1531-16dec-relay /scratch/work/p2w/out/*.docx
python3 tools/p2w-bench/gpage.py --tag p2w-absgap-r1531-16dec-relay --suffix absgap-r1531 \
    --stems-from /scratch/work/nine.txt --json /scratch/work/pages-absgap-r1531.json
```

Suffixes: `absgap-base`, `absgap-r0`, `absgap-r1531`, `absgap-r1666`, `absgap-r2537`. `nine.txt` is
the nine refused stems from `gverify.py --report`, written out at the time of the run, not copied from
this file.

**A count is only attributable if the asset is the build that was measured.** Verify it: the release
asset's `word/document.xml` must hash equal to the local build's, as the six-single-sheet finding did
for its six (`sha256 … byte-identical to the local build`).

### 4.3 Step 2 — the LibreOffice leg and the full corpus, in the same run

```bash
python3 tools/p2w-bench/regress.py --check          # exit 1 on any regression; FULL CORPUS, never a sample
python3 tools/p2w-bench/gverify.py --report | head -4    # the two refusal counts, and the engine hash
```

`regress.py --check` is the pixel leg: it refuses on `share@5` rising for any document
(`regress.py:17`), scored on a soffice render, against the frozen `DEBT-SNAPSHOT.json`, not against
HEAD's table. It also re-measures nothing — the `.docx` must already be the arm's, so `--force` in
§4.1 is not optional.

**If any document's `share5` rises** (a frozen level deepens), the commit must **add or change that
document's entry in `tools/p2w-bench/DEBT-JUSTIFIED.json` in the same commit** — `regress.py`'s
contract at `:443` is that a document may join the debt, deepen in it, or have its level raised *only*
when its entry is added or changed by the commit being judged — and the level is then frozen with:

```bash
python3 tools/p2w-bench/regress.py --freeze-debt
```

The entry is prose with the measurement in it, in the shape the file already uses (see the
`01_stamp_rotated_15deg_upright` and `041122-Account_Opening_Form` entries: both engines named by
hash, both numbers, and the sentence saying why the level describes the page that exists). A deepening
a run cannot defend in that form cannot land.

### 4.4 Step 3 — record it, in the same run

`ATTEMPTS.json`, one row per dose, `kept` or `reverted`, with `moved` read from the `gpage.py` JSON.
OWNERSHIP §4b: a kept commit with no kept record is work the next run cannot see.

### 4.5 The pass condition

> **Google refused 9 → 8 or fewer, LibreOffice refused 0 → 0, and no document worse on either leg.**

Read as four separate lines, none of which may be traded for another:

1. `gverify.py --report`'s Google page-count refusal count falls by at least one against the
   `absgap-base` control **on the same engine generation** — never against a remembered 9.
2. LibreOffice's refusal count does not rise from 0. It is 0 today; the only acceptable value after is
   0.
3. No document's Google page count rises, and no document that was clean becomes refused.
4. `regress.py --check` PASS on the **full corpus**, or a `DEBT-JUSTIFIED.json` entry that defends the
   deepening in words.

A document that clears on Google and deepens on `share5` is a trade the run may make **only** with
(4)'s justification written; a document that gets worse on Google is a refusal, full stop.

---

## 5. WHAT WOULD REFUTE THE ARM

Ordered by how early it can kill the arm — the first four are cheap and should be checked before a
Drive call is spent.

1. **The dose sweep clears nothing.** No single `-Dp2w.absgapreserve` value takes Google 9 → 8 with
   LibreOffice still 0. §3.4 predicts exactly this. This is the arm's most likely death and it is a
   *result*: the family is closed on the dose, and the deficit is a height-model error.
2. **The arm changes no bytes on the three documents that need it.** If `word/document.xml` is
   byte-identical for `price-list-right-aligned-amounts` and `300_prescription_rx` at
   `-Dp2w.absgapreserve=0`, then trigger (b) is confirmed inert and only (a) is left — which §3.2
   refuses. Confirm with a hash diff against the control build, not by reading the code.
3. **The reserve that clears one document over-shaves another.** The measured residues (§3.4) say the
   values are 1666 / 2537 / 4566 tw apart. If the value that clears one writes a gap 30 pt higher than
   the source drew on another, the arm has become a per-document shave with a constant's name.
4. **`google_safe` refuses the commit.** If a shave on any document turns an absolute gap into a
   `w:before-after-pagebreak` — the construct Google ignores, the way it did on
   `Prakashan_Print_Fidelity_Handbook` on 15 Dec (8 → 9) — the arm is refused before its page counts
   are read.
5. **Any document worse.** A Google page count up on any document, a clean document refused, or a
   `share5` rise the commit cannot defend in `DEBT-JUSTIFIED.json`. One such document ends the arm
   whatever the other eight do; that is the rule the last six arms on this class died by.
6. **The edit moves a gap it was not scoped to.** If any document's changed `w:before` is (i) inside a
   table (a cell gap — a different family), (ii) the paragraph's own pitch (a `flowLinePt` box), (iii)
   on a paragraph whose source page differs from the block above it, or (iv) on a page `fitPage`
   already clamped, then the edit is in the wrong place and the diff, not the page count, refutes it.
   Check the changed set directly: the number of documents whose `word/document.xml` differs must be
   small and every one of them must be a document with an absolute gap on its last room.
7. **A page whose bottom margin is crossed in LibreOffice.** LibreOffice is secondary but it is the
   cheap witness: if any arm's `.docx` lays a second sheet in soffice, the shave has gone past what
   the paper holds and the cap in §1 is not being enforced.

---

*Engine facts: `DocxWriter.java` at `07c8e59` — `flowFromBox` `:6549`, `afterTablePt` branch `:6621`,
`edgeGap` `:6627`, `beforeTw` `:6676`, `flowRow` `:5677/:5681/:5692`, `fitPage` `:1575`, gap-first
clamp `:1626`, `budgetTw` `:2266`, `pageFits` `:5978`, `spendGaps` `:2274`, `TABLE_SLACK_PT`
`:10433`, `GOOGLE_UNDERCOUNT_TW` `:1514`, `fitreserve` `:2866`, `afterTablePt = rowEndPt` `:4344`.
Page geometry and the three cleared doses: the two committed 16 Dec relay findings named in §0. The
model rooms in §3.3 and the reserves in §3.4 are **derived** from those two and must be confirmed by
§4.1 before any arm is built. No Google render and no engine edit was made by this run.*
