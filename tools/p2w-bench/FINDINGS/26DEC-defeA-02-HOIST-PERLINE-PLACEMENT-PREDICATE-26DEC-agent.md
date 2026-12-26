# 26 DEC — defeA-01 — a per-line placement predicate for `flushHoist0()`, and whether the "line box taller than the box's own pitch" story explains the hoist's 13 lost checks

Read-only. Repo cloned to `/scratch/work/CS` at HEAD `6c43803` ("claim: fixer takes the slot"),
nothing edited, nothing built, `corpus-convert` not run. All arithmetic below is from the HEAD
source plus a Python replay of `flowFromBox`'s vertical branch (`/scratch/work/hoist_sim.py`).

## Verdict

**The mechanism as stated — "the flow's own line box is taller than the pitch, so the second
hoisted line is placed below its own y" — is NOT supported, and cannot be: its worst case is
0.65 pt.** The hoist arm's 13 lost checks are better explained by the opposite sign — a hoisted
line whose own y sits *above* the flow (`pitch` negative by tens of points), where `w:before` is
written as 0 and the one rescue that HEAD applies (the `ZERO_GAP_ANCHOR` re-anchor at
`DocxWriter.java:7364`) is switched off by the arm's own `!ctx.inHoist`. That is supported by the
code and by HEAD's own recorded measurements on the same documents, but **no measured number for
the arm's per-line placements exists in the repo** (the arm was reverted and the `benchmarks/gverify`
store holds HEAD), so the identification is inferred, not measured.

---

## 1. What the flow actually writes for a hoisted line

`hoistTxbx()` (patch lines 164–216) builds a synthetic `PdfToWord.Box` with
`b.y = baseline = textTop + beforeTw/20 + LINE_BASE*linePt` where its local `linePt` is the box's
own `w:line` (`1.15*size`, written by `lineParagraph()`, `DocxWriter.java:6483-6488`). It then
hands that box to `flowFromBox()`.

`flowFromBox()` **recomputes** the line box as a hairline (`DocxWriter.java:7174`):

```java
float linePt = hairlinePt(b.size);   // = min(0.069 * size, 0.6485)  — DocxWriter.java:6765-6787
float pitch  = b.y - ctx.lastBaseline;                                  // :7170
...
float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;   // :7261
if (extra > 0f) beforeTw = round(extra * TWIPS_PER_PT);                         // :7279
// abs fallback, clamped at 0 on both ends:
absBeforeTw = max(0, round(min(absTop - ctx.flowY, gapCapTw()/20) * 20));        // :7286-7290
if (beforeTw == 0 && absBeforeTw > 0 && !ctx.newPage && ctx.afterTablePt < 0f) beforeTw = absBeforeTw; // :7312
```

So `extra < 0` ⟺ `pitch < (1-LINE_BASE)*lastLinePt + LINE_BASE*hairlinePt(size)`. With
`LINE_BASE = 0.8` (`:463`) and both boxes hairlines of the same size `s`:

```
extra = pitch - hairlinePt(s),        hairlinePt(s) <= 0.6485 pt  for every s >= 9.4 pt
```

and the landing is

```
landY = flowTopPt(ctx) + beforeTw/20 + LINE_BASE*lineTw/20
      = lastBaseline + 0.2*hairlinePt(prev) + 0.8*hairlinePt(this)     (when beforeTw = 0)
err   = landY - b.y = hairlinePt(s) - pitch                            (DocxWriter.java:7352)
```

`recordBaseline(ctx, b.y, linePt, b.size)` (`:7090`) then sets `lastBaseline = b.y` — **the page's
own y, not the landing** — so the error does not accumulate down a flush.

### 1.1 The stated mechanism's ceiling: 0.65 pt

`pitch ∈ (0, hairline]` gives `err ∈ (0, 0.6485]` pt. Replayed (`hoist_sim.py` case A):

```
y=200.000 pitch=100.000 before=99.352 err= +0.000
y=200.324 pitch=  0.324 before= 0.000 err= +0.324
y=200.649 pitch=  0.324 before= 0.000 err= +0.649
y=200.973 pitch=  0.324 before= 0.000 err= +0.973   <- only after a 3rd line, and it is still <1 pt
```

That cannot produce either lost check:

* `26_text_overlap` needs an overlap of **more than 1 pt on both axes**:
  `verify_google.py:6726-6731` — `r["y"] < o["y1"] - 1 and r["y1"] > o["y"] + 1`.
  A 0.65 pt shift cannot cross it. (The check's threshold is
  `on_text <= max(s_on_text, 2, len(g_runs)//50)`, `verify_google.py:6821`.)
* `23_line_pitch` fails only when **`abs(median(render_gap - source_gap)) > 1.0` pt**
  (`verify_google.py:6668`, over pairs of consecutive lines of one column, `:6643-6660`).
  A sub-0.65 pt error on a minority of pairs cannot move a median past 1.0.
* Also, two hoisted lines whose baselines are within 0.6 pt are merged into a **row**
  (`flushHoist0`, patch lines 294-298) and go to `flowRow`, not `flowFromBox` — so the
  `pitch < hairline` population is mostly not even on this path.

### 1.2 The sign that does reach the checks

`pitch` negative means the line's own y is above the flow's position. Then `extra < 0`,
`absTop - ctx.flowY < 0` so `absBeforeTw` is clamped to 0 (`:7286-7290`), `beforeTw` stays 0, and
`err = -pitch + 0.2*lastLinePt + 0.8*hairline` grows one-for-one with the negative pitch.
Replay (`hoist_sim.py` cases B/C/D), `ZERO_GAP_FLOOR_PT = 6.0` (`:602`):

```
B  ZGA enabled  (HEAD):  y=196.0 pitch=-4   err=+4.649  no anchor (below the 6 pt floor)
                         y=192.0 pitch=-4   err=+9.297  ANCHORED at its own y
C  ZGA disabled (hoist arm, `!ctx.inHoist`):  err=+9.297  written as a flowed line, 9.3 pt low
D  flow already past the diagram (lastBaseline 400, line at 200):  err=+200.649
```

The withhold threshold in the pitch language is `pitch <= 0.6485 - 6.0 = -5.35 pt`.

The arm removes exactly this rescue: the patch adds `!ctx.inHoist` to **both**
`ZERO_GAP_ANCHOR` conditions (`patch` lines 83-84 → `DocxWriter.java:6299` in `flowRow`, and
`patch` 92-93 → `:7349` in `flowFromBox`), and the `err >= ZERO_GAP_FLOOR_PT` body is the only
place in the writer that turns a negative-gap line back into a `wps:txbx` at its own y
(`anchorBox(sb, p, b, ctx)` at `:7367`; row form at `:6326`). Note the asymmetry: the **positive**
gap-cap branch (`extra*20 > gapCapTw()`, `:7270-7273`, cap 120 pt, `:529`) is *not* gated by
`inHoist`, so a hoisted line far *below* the flow is still re-anchored; only the *negative* gap
lost its escape.

### 1.3 The other way a hoisted line misses its own y: the page budget

`fitPage()` (`:1853-1910`) gives up the gap first when `beforeTw + lineTw > budgetTw - flowTw`,
then shortens the box, then breaks the page. The arm **adds** the real gap to `ctx.flowTw` on the
flow path (the anchored box charged nothing), so a page that previously fitted can now be
squeezed, and the squeezed hoisted line lands **high** by the shortfall — no collision test exists
on the positive-pitch write (stated in `26DEC-hoist-inplace-losses-agent.md` §2.4 and
`hoist-inplace-flush-26DEC-agent.md` §5.5). That is a second, independent route to
`26_text_overlap` and to a `23_line_pitch` median shift, and it is also a line "the flow cannot
place at its own y".

## 2. Evidence in the repo, for and against

**For the negative-gap mechanism (indirect, none of it measured on the arm):**

* HEAD's own comments record the exact numbers on the exact losing documents:
  *`DocxWriter.java:7336-7346`* — "on `69_two_col_legal_numbered_clauses` one line landed **16.9 pt
  low** and dragged four more with it, and again at **41.1 pt**"; *`:6296-6306`* — "on
  `69_two_col_legal_numbered_clauses` 'binding.' was written **18 pt low** here and the row that
  followed it, correctly anchored, landed on top of it".
* *`:7364-7374`* — "anchoring 'This agreement...' at its own y (306.8) put it 2.6 pt into the line
  above, which is itself 18 pt low, and that is a **NEW 26_text_overlap failure**". The mechanism
  that comment is defending against is the one the arm switches off.
* `benchmarks/gverify/69_two_col_legal_numbered_clauses.json` (HEAD): `displacement.med_dy = 54.8`,
  `worst_dy = 84.6`, `n_out = 11`, `every_run_out = true` — this document is already one whose
  lines the flow cannot reach, before the hoist.
* The lost-check set is stable across attempts and is *only* placement checks:
  attempt 4 (`…ATTEMPT-4…md:41-50`): 66 `-23`, 69 `-26`, gst-invoice `-26`, Prakashan `-23`;
  attempt 6 (`…ATTEMPT-6…md:63`): "seven documents still lose a check … **every one of them on
  `26_text_overlap` or `23_line_pitch`**"; attempt 8 (`…ATTEMPT-8…md`): 66 `-23`, 69 `-23 -26`,
  policy-2col `-23 -26 -47`, gst-invoice `-26`, 322 `-26`. The same documents recur.

**Against the stated mechanism:** §1.1 above (the 0.6485 pt ceiling, the >1 pt overlap test, the
1.0 pt median tolerance, the 0.6 pt row merge).

**Not present in the repo:** any per-line placement dump from the arm (`HOIST x=… y=…` /
`FLUSH n=…` from `-Dp2w.hoistDbg=1` appears nowhere in any finding — `grep -rn "HOIST x=" ` is
empty), any `ctx.zeroGap` / `ctx.zeroGapWorstPt` / `ctx.zeroGapNoRoom` reading for the arm, and
any gcheck value for the arm's renders (`RESULTS.jsonl` has no hoist rows; the gverify store holds
the reverted HEAD). So **which of §1.2 and §1.3 dominates on each of the 8 losers is not stated
anywhere.**

## 3. The per-line predicate

Place it in `flushHoist0()` immediately after `p.boxes.addAll(group);` and before the
`if (group.size() == 1) flowFromBox(...) else flowRow(...)` write (patch lines 304-313). `group`
is built in ascending-y order (patch lines 287-298), so `group.get(0)` is the group's top line —
the same box `flowRow` will use as `first`.

```java
// --- the per-line placement predicate ------------------------------------------------
PdfToWord.Box hb   = group.get(0);
float hLinePt      = hairlinePt(hb.size);          // the box flowFromBox/flowRow will write
int   hLineTw      = (int) Math.max(1L, Math.round(hLinePt * TWIPS_PER_PT));
float hTop         = hb.y - LINE_BASE * hLinePt;   // the line's own top, as flowFromBox sees it
float placeTop     = flowTopPt(ctx);               // where the flow's next line starts (:7056)

// (1) NEGATIVE GAP: the flow cannot walk up to this line. err = landY - hb.y with w:before = 0.
boolean withhold   = (placeTop - hTop) >= ZERO_GAP_FLOOR_PT;      // :7364's own threshold

// (2) BUDGET SQUEEZE: fitPage (:1853-1910) will give the gap up and land the line HIGH.
float hGapTw      = (hTop - placeTop) * TWIPS_PER_PT;
boolean squeezed   = ctx.budgetTw > 0
        && (long) ctx.flowTw + (long) Math.round(hGapTw) + hLineTw > ctx.budgetTw;

if (withhold || squeezed) {
    // Withhold: write the group the way HEAD writes it — the wps:txbx — and keep the flow's
    // books exactly as the ZERO_GAP_ANCHOR block does at :7349-7382.
    PdfToWord.Para hp = new PdfToWord.Para();
    hp.align = 0;
    hp.boxes.addAll(group);
    for (PdfToWord.Box ab : group) anchorBox(sb, hp, ab, ctx);   // :5433 — b.x/b.y/b.runs are set by hoistTxbx
    ctx.zeroGapAnchored += group.size();
    ctx.lastLinePt = hLinePt;
    ctx.lastBaseline = hb.y;
    ctx.lastSize = hb.size;
    if (PAGE_POSITION_ON_ANCHOR) ctx.positioned = true;          // :599
    anchorKeepsFlow(ctx, placeTop, 0, hLineTw, "hoist-withhold"); // :6912, ANCHOR_KEEPS_FLOW default true
    i = j;
    continue;
}
```

Notes on the predicate:

* **`ctx.inHoist` must stay `true` across the `anchorBox` call.** The hoist hook at `anchorShape`
  is `&& !ctx.inHoist` (patch line 124), so with `inHoist` still true the box just written stays a
  box — which is what "withhold" means. Do **not** clear the flag: that re-queues the box into
  `ctx.hoistB` and the flush never terminates (the recursion the patch's own comment at lines
  19-27 describes).
* `hLinePt` is the *hairline*, not the box's `w:line`: it is what `flowFromBox:7174` and
  `flowRow:6209` will use, and therefore what decides whether the flow reaches `hb.y`. Using the
  box's `1.15*size` here would overstate the needed room by ~0.9 em (~9 pt at 10 pt) and withhold
  lines the flow can place exactly.
* `placeTop - hTop` is identical to the `err` at `:7352` when `beforeTw == 0`
  (`err = flowTopPt + 0.8*hairline - hb.y = placeTop - hTop`), so clause (1) is literally
  "the ZERO_GAP_ANCHOR rule, asked *before* the write instead of after it" — the same predicate,
  the same 6.0 pt constant, moved to where the hoist can still choose.
* Evaluate the predicate **inside the loop, per group**, not once: `flowFromBox`/`flowRow` call
  `resync()` (`:6870`) which moves `ctx.flowY`/`ctx.flowBoxPt`, so `flowTopPt(ctx)` is a different
  number for every group of a flush — that is the whole point of a per-line test.
* Cost of the withhold: those characters go back inside a `wps:txbx`, i.e. they are dropped by
  Google again (`04_chars_missing` returns for that line only). That is the deliberate trade —
  it is the same outcome HEAD produces for that line today. A cheaper form of the same decision
  is to make `hoistTxbx()` return `false` for such a box, but the flow position is not known at
  hoist time, so it needs a pre-pass over the page; the in-flush predicate is the version that
  needs no second pass.
* If only clause (1) is wanted, drop `squeezed`: clause (1) is the negative-gap family that the
  `!ctx.inHoist` hunk broke; clause (2) is the positive-pitch family the two 26 Dec agent reads
  named (`26DEC-hoist-inplace-losses-agent.md` §2.4, `hoist-inplace-flush-26DEC-agent.md` §5.5)
  and it is the one that costs page height.

## 4. What would settle it

One run with `-Dp2w.hoistDbg=1` plus the `err` printed at `:7352` (or the predicate's own
`placeTop - hTop`) on the 8 losers, counting groups where `placeTop - hTop >= 6.0` (clause 1) and
groups where `squeezed` is true (clause 2). If clause 1 is empty on the losers, the mechanism is
the budget squeeze, not the negative gap, and the predicate should be reduced to clause (2).

## Files relied on

* `/scratch/work/CS/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (HEAD `6c43803`):
  constants `:238-254` (`ANCHOR_KEEPS_FLOW`, `LINE_FACTOR`, `GOOGLE_LINE_EM`), `:288`
  (`HAIRLINE_EM`), `:463` (`LINE_BASE`), `:529/:551` (gap caps), `:571` (`ZERO_GAP_ANCHOR`),
  `:599-603` (`PAGE_POSITION_ON_ANCHOR`, `ZERO_GAP_FLOOR_PT`); `fitPage` `:1853-1910`;
  `anchorBox` `:5433-5470`; `flowRow` `:6187-6350` (hairline `:6209`, ZGA `:6299-6345`); `lineParagraph` `:6468-6495`;
  `hairlinePt` `:6765-6787`; `resync` `:6870-6905`; `anchorKeepsFlow` `:6912-6935`; `flowTopPt`
  `:7056-7059`; `recordBaseline` `:7090-7110`; `flowFromBox` `:7114-7420` (pitch `:7170-7180`,
  `extra` `:7261-7279`, `absBeforeTw` `:7286-7312`, ZGA `:7349-7382`).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch`
  (hunks at patch lines 83-84 and 92-93; `flushHoist0` 283-318; `hoistTxbx` 164-216;
  `hoistTopY` 218-225; `HOIST_REORDER_PT` 148).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-8-…-26DEC-fixer.md`
  (the 119 / 13 / 3 result and the losers' check names).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-6-…-26DEC-fixer.md`
  (`:63` — every loss is `26_text_overlap` or `23_line_pitch`).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-4-…-26DEC-fixer.md`
  (`:41-50`).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/26DEC-hoist-inplace-losses-agent.md` (§2.4, §3.2).
* `/scratch/work/CS/tools/p2w-bench/FINDINGS/hoist-inplace-flush-26DEC-agent.md` (§3, §5.1-5.5).
* `/scratch/work/CS/tools/p2w-bench/verify_google.py` `:6600-6672` (`23_line_pitch`),
  `:6724-6733` and `:6821` (`26_text_overlap`).
* `/scratch/work/CS/benchmarks/gverify/69_two_col_legal_numbered_clauses.json` (HEAD displacement).
* `/scratch/work/hoist_sim.py` (this run's replay of `flowFromBox`'s vertical branch).

## Open questions:

* No measured per-line dump exists for the hoist arm in the repo — only a run with
  `-Dp2w.hoistDbg=1` plus an `err` print can say whether clause (1) or clause (2) fires on each
  of the 8 losers.
* The arm's actual Google check *values* (the `23_line_pitch` median difference, the
  `26_text_overlap` count) were never written into any finding — only the check names.
* Whether the three page-count refusals (330, Prakashan, magazine-2col) survive the withhold:
  withholding removes the added flow height, which should help, but that is unmeasured.
