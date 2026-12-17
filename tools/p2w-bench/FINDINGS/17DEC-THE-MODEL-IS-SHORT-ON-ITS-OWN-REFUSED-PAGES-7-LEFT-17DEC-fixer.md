# 17 Dec — the model is short on its own refused pages, and here is by how much

Fixer slot 05:53 IST, 17 Dec 2026. Author: this run. Stage A (`00_page_count`).

## What the live tools said, copied, not remembered

    python3 tools/p2w-bench/gverify.py --report
      243 verified | 13 pass every check offered | 223 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 243 of 243, libreoffice 243 of 244
      refused (page count), both gates: google 7 of 243, libreoffice 0 of 244

    python3 tools/p2w-bench/classpick.py
      suggest : 00_page_count  because : STAGE A: google 7 refused ... libreoffice 0 refused

So: **STAGE A. Google 7 refused, LibreOffice 0.** The only legal row is `[page-count]`.

## First, the tree was unmeasured, and that was the work

On the clone, before anything else:

    gverify.py --report
      189 verified | 11 pass every check | 4 refused
      of those, carrying the engine stamp itself: google 0 of 189
      NOT BUILT HERE: 51 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

OWNERSHIP §4b is explicit: an unmeasured tree means no number about the corpus is true. `install-gate.sh`
installs all three hooks in its first second and then times out in `pod-prep.sh` (corpus conversion
exceeds 300 s on a cold pod) — that is by design, the hooks go first. The conversion was finished by hand:

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
      187/244 already converted on engine cc26032089ec6e51 - resuming
      244 converted in 0.6 min (6 workers) - cached for engine cc26032089ec6e51

After the build the same command reads **243 of 243 current**, up from 189 of 189 with 0 stamped and
51 unbuilt. That is the whole difference between a number and a guess.

## The seven, and proof each is a fact about today's bytes

A refused record is only current if its `word/document.xml` hash equals what the tree emits now
(`_record_current`). All seven match — so these are not stale refusals:

| document | Google pages / source | docxml stored = tree |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 12 / 9 | `eb49bacc387c0f0b` ✓ |
| `Account_Opening_Form_Fillable_filled` | 12 / 9 | `69cbd546c14aa094` ✓ |
| `Prakashan_Print_Fidelity_Handbook` | 12 / 10 | `7518003d94cb3b4d` ✓ |
| `330_cad_drawing_sheet` | 2 / 1 | `b16da2fd4d5478be` ✓ |
| `eq-matrix-05` | 2 / 1 | `a8490b6be4af908c` ✓ |
| `itr-computation-with-slab-table` | 2 / 1 | `6f9988f6e860a3f4` ✓ |
| `script-devanagari-heavy-08` | 2 / 1 | `9534e27718de2e9a` ✓ |

## What the model claims, and what Google actually did

Two of the seven have a Google Doc copy in the corpus folder made on **16 Dec**, the same day the
refusal was recorded, so the export is the current build's render. Exported and measured with PyMuPDF:

**`330_cad_drawing_sheet`** (landscape 842 × 596)

    page 1: last flow block ends y = 590.8 of 596   → 5.2 pt of bottom slack
    page 2: one text block ' ' at y = 28.7–31.0 (2.3 pt)
            one image at y = 575.8–582.6, x = 19.6–283.6 (264 × 6.8 pt)
    model : BUDGET written=11339 … budget=11904, and after the auto rewrite
            FLOW page=1 writtenTw=10373 budgetTw=11904   → the model claims 1531 tw (76 pt) of slack

The model is **71 pt short** on this page: it believes 76 pt is free, Google had 5.2 pt, and the last
paragraph needed ~9 pt. `p2w.fitreserve` (96 tw = 4.8 pt) cannot see a 71 pt error, and the auto rewrite
already ran and left the page 76 pt "short" of a budget it was already over.

**`eq-matrix-05`** (portrait 596 × 842)

    page 1: flow blocks run y = 83.4 → 801.0  → 718 pt of flow
    page 2: 8 blocks of real content, y = 89.4 → 161.8 ('∣ ∣ ∣…', 'det M = 1 · ∣…', '(5)')
    model : BUDGET written=8447 flow=8425 extra=4560 budget=16836
            → written is 8447 tw = 422 pt, i.e. the model claims 3829 tw (191 pt) of slack
            AUTOPAGE exact=8447 google=13007 auto=8324 → "AUTOPAGE ABANDONED - the rewrite paid nothing"

The model says 422 pt is on the page and Google laid 718 pt. **296 pt short**, and because of that the
rewrite that would have saved the page was abandoned as "paid nothing".

## Three explanations measured and ruled out, so the next run does not re-test them

1. **The drawing-only carrier paragraphs are not the cause here.** `041122-Account_Opening_Form` has
   582 paragraphs and exactly **2** drawing-only ones — the `flushShapes` consolidation works. The
   0.83 pt-per-paragraph figure from `00_page_count-EMPTY-PARAGRAPH-COSTS-THE-PAGE-0530-fixer.md` is
   intact and cannot account for 3 extra pages on a 582-paragraph document.
2. **Table row heights are not the cause on `eq-matrix-05`.** 11 `w:trHeight` rows sum to 1305 tw
   (65 pt). The gap to close is 296 pt.
3. **The 10 Dec `keepauto` + 400-twip `autoreserve` patch is already in the tree** — `fitreserve` 96 and
   `autoreserve` 400 at `DocxWriter.java:2989-3001`. That lever is spent, not pending.

## The cause, measured: Google FLOWS each anchored text box, it does not overlay it

This is the number the three ruled-out explanations could not produce. The source PDF and the Google
render of `eq-matrix-05` page 1, line by line, same document:

    source PDF                          Google render, page 1
    y=131.6  'a11'                      y=184.1  'a'
    y=132.3  'a12'                      y=195.1  '11'
    y=139.1  'A ='                      y=207.4  'a'
    y=145.9  'a21'                      y=218.4  '12'
    y=145.9  'a22'                      y=233.7  'A ='
                                        y=254.8  'a'
                                        y=265.8  '21'

In the source the two matrix columns sit on **two** baselines (131.6 and 145.9), 14 pt apart, side by
side. In Google they are **six** lines, 11–13 pt apart, stacked in document order — and `A =`, which the
source draws at y=139.1 *between* them, comes out **after** all six.

Every one of those entries is its own anchored text box in the `.docx`:

    <w:p><w:pPr>…<w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>…
      <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>
      <w:r><w:drawing><wp:anchor … behindDoc="1" …>
        <wp:positionV relativeFrom="page"><wp:posOffset>2805693</wp:posOffset></wp:positionV>
        <wp:extent cx="3021143" cy="159327"/><wp:wrapNone/>
        <wps:wsp><wps:cNvSpPr txBox="1"/>…<wps:txbx><w:txbxContent>…

`positionV relativeFrom="page"` + `wrapNone` is a floating overlay pinned to a page coordinate. LibreOffice
honours it, which is why LO renders this document at its source page count and scores it. **Google does not:**
it lays each `txbx` as a flowing block at the anchor's place in the text, one per line.

That is the 296 pt. 35 boxes stacked at ~12 pt each is ~420 pt of flow where the writer's model charges
zero — the writer charges only `googleLineExcessTw(size)` for the *inner* line of the box, one line per box,
and nothing for the box being lifted out of the overlay into the flow.

**And it closes the arithmetic on the forms.** Counted from the built `.docx` (`<wps:cNvSpPr txBox="1"/>`):

| document | `txbx` anchors | extra pages Google adds | boxes × 12 pt |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | 189 | 3 | 2268 pt ≈ 2.7 pages |
| `Account_Opening_Form_Fillable_filled` | 192 | 3 | 2304 pt ≈ 2.7 pages |
| `Prakashan_Print_Fidelity_Handbook` | 349 | 2 | 4188 pt (boxes multi-line; over, not short) |
| `eq-matrix-05` | 35 | 1 | 420 pt against a measured 296 pt short |
| `itr-computation-with-slab-table` | **0** | 1 | — different cause |
| `script-devanagari-heavy-08` | **0** | 1 | — different cause |
| `330_cad_drawing_sheet` | 2 (of 115 anchors) | 1 | — different cause, pictures |

Four of the seven are this one mechanism and the box count lands on the missing height. Three are not,
and they are not the same defect as each other either.

**`330_cad_drawing_sheet` is the control.** Its 113 shapes are anchored *pictures* (`behindDoc="1"`, no
`txbx`), and the 05-30 finding already measured what Google does with those — it rasterises them at their
page coordinates and charges 0.83 pt for the carrier paragraph. Its page 1 is 5.2 pt short, not 296 pt
short, exactly as that mechanism predicts.

So the two families are different defects and must not be fixed by one number:

| family | what Google does | measured cost | documents here |
|:--|:--|--:|:--|
| anchored **picture** | rasterises in place | 0.83 pt per carrier paragraph | 330 |
| anchored **text box** (`txbx`) | **flows it, one line per box** | ~12 pt per box; 189 boxes on `041122` = the 3 extra pages | `041122`, `Fillable_filled`, Prakashan, eq-matrix |

## What this leaves, and the shape of the next attempt

Every one of the seven is the same defect with a different size: **the page's Google estimate is short,
so no arm fires on a page that Google is already refusing.** The two measured sizes are 71 pt and 296 pt;
`itr-computation-with-slab-table` shows the same thing from the other side — the flow test reads 400 tw of
slack (`writtenTw=16436`, `budgetTw=16836`) while Google puts 24 words and 7 drawings on page 2.

The arms that exist are all gated on the estimate crossing the budget:

    cell-gap arm   pinned >= FOOTER_SHAVE_MIN_TW (1500). 330 carries pinned=654 (33 pt) → does not fire.
                   eq-matrix carries pinned=3904 and CELLGAP grow=3904 paid=0 → the gaps are too small to pay.
    rewrite arm    needs written + extra > budget. On 330 and eq-matrix it does not cross.
    fitreserve    96 tw. Two orders of magnitude below the measured error.

So the next attempt is not another shave and not another scope on a shave. Four of the seven are one
mechanism — an anchored `txbx` that Google flows and the writer charges nothing for — and the charge is
computable at write time from the XML the writer has already produced: sum the `wp:extent/@cy` of every
`wps:txbx` anchor on the page, in document order, and charge the total into `ctx.googleExtraTw`.

Two things must be true before that lands, and neither was provable in this run's window:

1. **It must not fire on a page Google renders correctly today.** The charge is large (~456 pt on
   `eq-matrix-05`), so it will push many pages over the budget and rewrite them. That is the exact trade
   that cost 183 of 233 documents on 08 Dec, and it has to be measured on the full corpus in LO, not argued.
2. **The rewrite must be able to change the construct**, or the charge only makes the model honest and
   clears nothing. Flowing a text box means writing it as a normal paragraph at its anchor — which is what
   Google does anyway, and which is a different score in LibreOffice. That is the real decision, and it is
   a construct decision, not a number.

Neither is a patch this run could build, measure on both renderers and land inside its window. That is
recorded as an attempt, not as a success.

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    python3 tools/p2w-bench/gverify.py --report | head -4
    # export a current Google Doc copy, then:
    python3 -c "import pymupdf as f; d=f.open('render.pdf'); \
      [print(i+1, [(round(b[1],1), round(b[3],1), b[4][:30]) for b in p.get_text('blocks')]) \
       for i,p in enumerate(d)]"

---

## Attempt 2, built and measured: charging the boxes is REFUTED

The charge the section above proposes was written and run on this pod, not argued:

    if (!ctx.autoPage) ctx.googleExtraTw += txbxFlowTw(pg);      // DocxWriter.java, page loop

`txbxFlowTw` scans the page XML for `<wp:anchor …>` chunks holding `txBox="1"` and sums the anchor's
`wp:extent/@cy` (EMU ÷ 635 = twips). Engine rebuilt, the seven refused documents converted, and
`probe-lo.py` run before and after on the same pod:

| document | share5 before | share5 after | delta |
|:--|--:|--:|--:|
| `eq-matrix-05` | 23.67 | **30.52** | **+6.85 worse** |
| `Prakashan_Print_Fidelity_Handbook` | 68.53 | **68.95** | **+0.42 worse** |
| `041122-Account_Opening_Form` | 99.02 | 99.02 | 0.00 |
| `Account_Opening_Form_Fillable_filled` | 99.02 | 99.02 | 0.00 |
| `itr-computation-with-slab-table` | 80.12 | 80.12 | 0.00 |
| `script-devanagari-heavy-08` | 1.69 | 1.69 | 0.00 |
| `330_cad_drawing_sheet` | 10.83 | 10.83 | 0.00 |

And on `eq-matrix-05` the model now says what it should — `extra` 4560 → **12960** twips,
`AUTOPAGE exact=8447 google=21407 auto=8324`, the rewrite fires and is kept — **and the page count does
not move**, because the rewrite changes the *layout*, not the *construct*: the boxes are still anchored
text boxes, so Google still flows them onto page 2.

That is the second thing the section above said must be true before the charge could land, answered by
measurement: **a charge cannot clear a refusal whose cause is the construct.** The charge only makes the
model honest, and it is paid for by two documents getting worse in LibreOffice.

Reverted. `git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, engine rebuilt
clean, attempt recorded (`00_page_count: attempt 103/5`).

**What the next attempt must therefore be:** not a charge and not a shave. A page whose overflow is a
flowed `txbx` needs the box written as a *normal paragraph at its anchor position* — i.e. the construct
Google itself lays — and that must be scoped to the page, measured on the full corpus in LibreOffice,
and accepted as a trade only if the count of documents made worse is smaller than the refusals cleared.

---

## Where the construct actually lives — verified line by line

Two sub-agents were set on this. Their code findings were re-checked by hand against HEAD; one of them
cited three `FINDINGS/` files that **do not exist** in this repository, and nothing from those citations
is repeated here. What is below was read out of the file.

**The skip is deliberate and it is the whole defect.** `spacingTw` (`DocxWriter.java:694`) counts the
page's height by walking its XML, and at 706 it does this:

    } else if (startsWith(xml, "<w:txbxContent>", i)) {
        // A text box is placed at a y, not flowed, so its paragraphs are not the page's
        // height. Counting them is how a one-page document measures at 1277 pt on an
        // 842 pt page (D-21) - the stamp's own boxes are most of that number.
        depth++;
        i += 15;

So `writtenTw` (`= spacingTw(pg)`, 2414) never sees a text box's height, by design, because the writer
believes the box is an overlay. **Google does not overlay it.** The comment is right about LibreOffice
and wrong about Google, and the code has no way to say the difference.

**There is exactly one writer of `<wps:txbx>`** — `anchorShape` at 8246, emitting it at 8358:

    .append("<wps:txbx><w:txbxContent>").append(inner).append("</w:txbxContent></wps:txbx>")

It is **not** reached only through `anchorBox` (5021): `anchorShape` is also called by the stamp path and
by the rotated-line path, so any counter placed in `anchorBox` misses every stamp and every rotated box.

**`ctx.positioned = true` is set at six sites, not three** — 5811, 5835, 5917, 6795, 6829, 6929 — and
only 5917 and 6929 are gated by `PAGE_POSITION_ON_ANCHOR` (518). Gating the flag alone does not stop the
box: at 6795 the flag is set and 6796 calls `anchorBox` unconditionally and returns.

**`lineParagraph` (6041) cannot carry a flowed box as it stands**: it hardcodes `w:before="0"` (6048) and
`w:ind w:left="0"` (6051) with the comment "The anchor already put this line at its x; an indent here
would move it off", and it never charges `googleExtraTw` (only 6010 and 6974 do).

**And there is prior work here that this run did not re-derive:**
`FINDINGS/TXBX-CAN-BE-REPLACED-BY-FLOW-TEXT-ROOTED-25NOV.md` already roots this construct, and
`FINDINGS/STAMPS-ARE-TEXTBOXES-SO-GOOGLE-RASTERISES-THEM-27NOV-agent.md` and
`FINDINGS/04-chars-missing-CHECK-IS-BLIND-TO-TEXTBOXES-2110-agentB.md` are the same mechanism from two
other angles. The next run must read those three before writing a line, and must not re-invent the
hoist from scratch: the writer of the box is one function, and the accounting that hides it is one
`else if` at 706.

---

## Attempt 3, built and measured: the page-position cascade is not the boxes

The cascade rule (`PAGE_POSITION_ON_ANCHOR`, `DocxWriter.java:518`, `-Dp2w.pagepos=0`) is what turns a
page absolute after the flow misses a line. It is the obvious suspect for "why does this page have 35
boxes", so it was measured on the seven, engine unchanged, only the property moved:

| document | share5 default | share5 `pagepos=0` | delta |
|:--|--:|--:|--:|
| `Prakashan_Print_Fidelity_Handbook` | 68.53 | **100.00** | **+31.47 worse** |
| `eq-matrix-05` | 23.67 | **53.68** | **+30.01 worse** |
| `041122-Account_Opening_Form` | 99.02 | 99.02 | 0.00 |
| `Account_Opening_Form_Fillable_filled` | 99.02 | 99.02 | 0.00 |
| `itr-computation-with-slab-table` | 80.12 | 80.12 | 0.00 |
| `script-devanagari-heavy-08` | 1.69 | 1.69 | 0.00 |
| `330_cad_drawing_sheet` | 10.83 | 10.83 | 0.00 |

Two answers, both useful:

1. **It is not the lever.** `Prakashan` goes to a perfect-worst 100.00 and `eq-matrix` doubles.
2. **The cascade is not where five of the seven get their boxes.** Five documents are byte-identical
   under it, so their boxes come from the other doors - `pinnedBoxes` (5746), the row paths (5812,
   5836, 5913) and `flowFromBox`'s gap rule (6796, 6830, 6924). A fix aimed at `ctx.positioned` alone
   would move two documents, both the wrong way, and miss five.

Reverted (nothing to revert - the property is runtime only; the tree was never touched for this one).
