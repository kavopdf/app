# FINDING — the discriminator question: every arithmetic the writer has is shared by pages that fit, and the one quantity that separates the pair is the page's own ink room

**Run:** 17 Dec, read-only research (no engine change, no commit, no push, no Drive upload).
**Engine in the tree:** `cc26032089ec6e51` (`gverify.py --report` stamps it as the engine in the tree;
`build-engine.sh` built it from the clone and every conversion below ran on it).
**Corpus:** 244 of 244 fetched (`corpus-fetch.sh`), **all 244 converted** with
`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` — 606 pages of `BUDGET` lines, kept per document.
**Pair:** `330_cad_drawing_sheet` (Google 2 pages, refused) and `406_passport_mrz_page`
(Google 1 page, correct). Every Google number in this file is the relay's Drive measurement
(`FINDINGS/17DEC-THE-GROWTH-OWING-PAGE-CANNOT-BE-TOLD-FROM-THE-PAGE-THAT-FITS-17DEC-relay.md`);
**nothing was uploaded by this run.** LibreOffice page counts are mine (`soffice --convert-to pdf`).

---

## 0. The answer in one paragraph

**No quantity built out of the writer's height arithmetic separates the two pages, and I can now say
that as a measurement rather than an opinion: four different composites of `writtenTw`,
`googleExtraTwSeen`, `cellGrowTw` and `cellGrowPinnedTw` were run over all 606 emitted pages and each
one fires on 15 to 174 of the 244 documents, of which at most 7 refuse.** The quantity that does
separate the pair is not a height at all — it is **the room the page's own ink leaves on its sheet,
`pageBudgetTw − round(pageInkBottomPt × 20)`**, which the writer already computes at
`DocxWriter.java:8807` and reads in exactly one place, the spacer guard, and in no height test.
It reads **254 twips (12.7 pt) on `330`** and **2614 twips (130.7 pt) on `406`** — a separation of
2360 twips, with the existing measured constant `GOOGLE_UNDERCOUNT_TW` (1531, `:1555`) sitting
between them. Proposed site: a fourth conjunct on the `AUTOSLACK` scope at `:2780`, factored through
a named constant so it cannot drift into the `autoSlack` boundary. **Measured blast radius at HEAD:
zero documents** — the six pages that arm fires on today carry 254, 365, 482, 762, 789 and 1164 twips
of room and all pass the test, and `406` (2614) is the one page it keeps out when the scope is widened
to the arm the relay built and refuted. The same quantity is
**refuted as a general page-count predictor** by `350_question_paper` (91 twips of room, Google
renders it at source count) and by `eq-matrix-05` (6902 twips of room, refused).

---

## 1. The premise, checked before it is used

The brief asks about two pages with "the same declared height, the same uncharged table growth and
the same modelled overrun". Two of the three are not the same, and it matters for what a discriminator
is allowed to be:

| | `330_cad_drawing_sheet` | `406_passport_mrz_page` |
|---|---|---|
| sheet (`pgSz`) | 16838 × 11906, `orient="landscape"` | 11906 × 16838, portrait |
| top margin | 395 tw | 1373 tw |
| budget (`pageBudgetTw`) | **11904** | **16836** |
| declared height (`writtenTw`) | 11339 (565 inside) | 14159 (2677 inside) |
| uncharged growth (`cellGrowTw`) | 1640 | 1743 |
| pinned part (`cellGrowPinnedTw`) | 654 | 1503 |
| growth as a share of the sheet | 13.8 % | 10.4 % |

The declared heights differ by **4932 twips**, because the sheets differ by that much. What the two
pages genuinely share is the thing the relay's refuted arm keyed on: **both sums are inside their own
sheet, both owe ~1.7 k of uncharged cell growth, and adding that growth to the sum puts both over**
(`330` by 1841, `406` by 466 on the `BUDGET` lines; by 855 and 226 if the pinned part alone is added;
875 and 790 on the post-rewrite numbers the relay printed). That is the class the discriminator has to
cut, and it is a 15-document class in this corpus (§4.1).

## 2. The pair, verbatim

`330_cad_drawing_sheet`, this engine, this pod:

```
BUDGET written=11339 flow=11523 extra=766 pinned=654 cellGrow=1640 budget=11904
FOOTERGAP grow=1640 gave=0 auto=11746 budget=11904
AUTOSCOPE box=0 cellGrow=1640 total=0
AUTOPAGE exact=11339 google=12105 extra=766 budget=11904 auto=11746
AUTOSLACK slack=158 want=1373 gave=1373
FLOW page=1 flowTw=10150 budgetTw=11904 overTw=-1754 needTw=11523 writtenTw=10373 overheadTw=0 f=1.0
AUTOPAGE-FINAL spacing=9978
330_cad_drawing_sheet	pages=1	paragraphs=7
```

`406_passport_mrz_page`, same engine, same pod:

```
BUDGET written=14159 flow=14209 extra=1400 pinned=1503 cellGrow=1743 budget=16836
CELLGAP grow=1503 paid=0 written=14159 extra=1400 budget=16836
AUTOSCOPE box=0 cellGrow=1743 total=0
AUTOPAGE exact=14159 google=15559 extra=1400 budget=16836 auto=14483
FLOW page=1 flowTw=14209 budgetTw=16836 overTw=-2627 needTw=14209 writtenTw=14483 overheadTw=0 f=1.0
AUTOPAGE-FINAL spacing=13110
406_passport_mrz_page	pages=1	paragraphs=8
```

Two things to read off that the relay's report does not say out loud:

1. **The writer already takes a different branch on the two pages at HEAD.** `406` prints `CELLGAP`
   and never prints `FOOTERGAP` or `AUTOSLACK`; `330` prints `FOOTERGAP` and `AUTOSLACK` and never
   prints `CELLGAP`. The branches are chosen by the sign of the judged Google height:
   `:2472` `writtenTw + googleExtraTwSeen <= pageBudgetTw` is **true** for `406`
   (15559 ≤ 16836) and **false** for `330` (12105 > 11904); `:2582`
   `autoTw + cellGrowTw > pageBudgetTw` is **true** for `330` (13386 > 11904) and **false** for
   `406` (16226 ≤ 16836).
2. **`406` is exactly the page `pinnedOnlyRewrite` (`:2516`) was built for** — its flow alone fits and
   the pinned growth tips it over — and on that page the arm works: it rewrites to 14483, keeps the
   rewrite (14483 > 14159, so `:2715` does not abandon it), and Google renders one page. `330` is the
   other kind of page: its flow alone already overruns Google's sheet, the rewrite lands it at 158
   twips of slack, and Google still answers with a second sheet.

LibreOffice, measured this run on both emitted `.docx`: **1 page each**. LibreOffice is not the
discriminator and never was — both pages are already right there.

## 3. The candidate audit

Each candidate: where the engine computes it, whether it is available **before** the page is emitted,
whether it separates the pair on the real numbers, and the corpus test that would falsify it (with the
result, where I ran it). The corpus column is "documents on which the property is true / how many of
the 7 live refusals are among them" — a discriminator that is true on 175 of 244 documents cannot be
a page-count rule whatever else is right about it.

### 3.1 Font substitution risk — does not separate

`faceSubstituted(Box)` at `:7276` returns true when the run's family starts with `dejavu` (`:7300`),
the only family whose substitute width was measured (`:7291-7299`: DejaVu Serif → Arial = 0.83).
Both pages are wholly substituted: `330` emits one face, `DejaVuSans`; `406` emits `DejaVuSans` and
`DejaVuSansMono`. **Both true → no separation.** Computable before emit (it is a property of the
boxes). Corpus: 76 documents emit only DejaVu faces, **1** of them a refusal. Falsified the moment it
is written.

### 3.2 Number of distinct faces — separates, in the wrong direction

`330`: **1** (`DejaVuSans`, 40 `w:rFonts`). `406`: **2** (`DejaVuSans` ×17, `DejaVuSansMono` ×14).
It separates the pair, and it says the page that spills is the page with *fewer* faces. Corpus: 1 face
in 73 documents (2 refusals), ≥2 faces in 163 documents (5 refusals) — the refusals are overwhelmingly
multi-face, so a rule keyed on "few faces" would fire on 71 documents that fit to find one that does
not. Computable before emit (the writer knows each run's `face`).

### 3.3 Table count — does not separate

`330`: 2 `w:tbl`. `406`: 2 `w:tbl`. Identical. Corpus: 64 documents with ≥2 tables, 6 refusals —
i.e. the property is nearly universal among refusals and useless as a cut.

### 3.4 Row count — does not separate

`330`: 12 `w:tr` (`ctx.pageRowCount`, `:1965`, set at `:3514`). `406`: 11 `w:tr`. One row apart; the
difference is inside the noise of what Google charges a ruled row (15 twips, `:8806`). Corpus: ≥10
rows in 73 documents, 6 refusals.

### 3.5 hRule type — does not separate

Every `w:trHeight` in both documents is `hRule="atLeast"`: `330` at 220/230/260/290 (12 rows), `406`
at 220/290 (11 rows). `406`'s values are a subset of `330`'s. No `hRule="exact"` row in either
(only `Prakashan_Print_Fidelity_Handbook` has any, in the whole corpus). Computable before emit. No
separation.

### 3.6 `cellGrowPinnedTw / cellGrowTw` — separates, and the direction is causally backwards

`330`: 654 / 1640 = **0.399**. `406`: 1503 / 1743 = **0.862**. A threshold anywhere in (0.40, 0.86)
separates them. But the reading is inverted: `cellGrowPinnedTw` is *the part of the growth a row's own
`w:trHeight` cannot absorb* (`:1923-1934`, computed at `:10296-10298`), so a **higher** ratio means
**more** of the growth is real — and the page with the higher ratio is the one Google renders
correctly. Any rule that fires on the low ratio is firing on "less real growth", which is the opposite
of what the arm wants to say. The engine already uses this ratio for a different question
(`:2603` `ctx.cellGrowPinnedTw * 4 >= cellGrowTw`, the quarter floor measured on
`375_attendance_register` at 1.6 % against 38 %); re-using it as a page-count cut would contradict its
measured purpose. **Falsified on the corpus directly:** `script-devanagari-heavy-08` has pinned 0 of
1729 (ratio 0.00) and is refused, while `406` has 0.86 and is not.

### 3.7 The page's own line count — does not separate

`330`: 51 `w:p` (11 in the flow, 40 inside cells), 46 `w:line` exact + 5 proportional. `406`: 32 `w:p`
(10 flow, 22 in cells), 24 exact + 8 proportional. On the lines that actually carry the Google excess
the two are within a line or two of each other: `googleExtraTw` 766 against a per-line charge of
~122 twips at `330`'s 5.5 pt is ~6 flow lines; 1400 against ~133 twips at `406`'s 6 pt is ~10.
The spilling page carries **fewer** lines and **less** excess. Corpus: ≤12 flow paragraphs in 80
documents, 3 refusals. No separation.

### 3.8 Whether the page ends inside a table — does not separate, and is anti-correlated

Neither document ends inside a table: `330`'s body ends `… tbl, p` and `406`'s ends `… tbl, p, p, p, p`,
where `330`'s final `p` is the 4-pt table-follower the writer appends after every table (`:10303`).
Corpus: **6** documents end inside a table and **none of them is a refusal.** A rule keyed on it would
have fired on zero refusals.

### 3.9 Whether any `w:line` is proportional — does not separate

Both pages carry proportional lines: `330` 5 of 51 (`w:line="240"`, `lineRule="auto"`), `406` 8 of 32
(`240` ×6, `111`, `61`). Corpus: 185 documents carry at least one. The writer's own construct is
`lineRule="exact"` by default (`LINE_MODE`, `:252-258`), so this is a property of the page's spacing,
not of the arm.

### 3.10 Landscape vs portrait — separates, and is refuted by frequency

`330`: `pgSz w=16838 h=11906 orient="landscape"`. `406`: `w=11906 h=16838`, portrait. It separates,
and it cannot be causal: a landscape sheet is not why Google lays a page taller than its declaration.
Corpus: **13** landscape documents, of which **1** is a refusal — `330` is the only landscape refusal
in 244. A rule "landscape → pay" would fire on 12 documents that fit. Computable before emit
(`pw`/`ph` are in hand before the page is written).

### 3.11 The fraction of the page that is anchored vs flowed — separates hugely, and is already refuted

`330`: **115** `wp:anchor` elements (no `wp:inline`), anchored area **1.71 ×** the sheet, against 11
flow paragraphs. `406`: **2** anchors, **0.75 ×** the sheet, 10 flow paragraphs. (The relay counts
"all 230" anchors of `330`; the emitted `document.xml` on this build holds 115 — exactly half, and I
cannot account for the difference, so I quote my own count. `eq-matrix-05` matches at 36 either way.)
This is the largest
separation of any candidate. It is also the one already refuted through Drive: the relay's §1 deleted
every anchored run from the emitted bytes — all 230 of `330`'s — and Google still rendered 2 pages with
the last page's ink at exactly 31.0 pt. **The construct is not the cause.** Corpus, for completeness:
anchors appear in 228 documents; anchored area > sheet area in **16** documents, of which **4** refuse
— the best hit rate of the structural set (25 % against a 2.9 % base rate) and still a rule that would
fire on 12 documents that fit.

### 3.12 The arithmetic candidates the brief did not list, because the arm's own numbers are one of them

These are the quantities a *height* discriminator would have to be built from, so they were measured
too, over all 606 pages:

| quantity | `330` | `406` | separates the pair? | corpus (pages / documents it fires on) |
|---|---|---|---|---|
| judged slack `b − (w + e)` | **−201** | **+1277** | yes, by sign | **211 pages / 174 docs** — refuted |
| residue `w + e + cellGrow − b` | **1841** | **466** | no (both positive) | 16 pages / 15 docs |
| residue `w + e + pinned − b` | 855 | 226 | no | — |
| the arm's own `over` (relay) | 875 | 790 | no | 2 docs (the arm's blast radius) |
| `w + pinned − b` vs the page's ink room | 89 vs 254 | −1174 vs 2614 | no | — |
| judged + pinned > ink room | 855 > 254 ✓ | 226 > 2614 ✗ | yes | **197 pages / 162 docs** — refuted |
| ink room < cellGrow | 254 < 1640 ✓ | 2614 > 1743 ✗ | yes | **138 pages / 103 docs** — refuted |

Note the second row against the arm's own band: on the pre-rewrite numbers `330`'s residue is **1841**,
which is *outside* the 1531 band the arm used, while `406`'s **466** is inside it. The band, read off
the `BUDGET` lines, excludes the page that spills and includes the page that fits. (The relay's
different figures, 875 and 790, come from a post-rewrite `written` that is not in the tree — §4.1.)

The first row is the important one. `330`'s judged Google height *is* over its sheet (12105 of 11904,
printed by the engine itself in the `AUTOPAGE` line) and `406`'s is under (15559 of 16836) — the sign
of `pageBudgetTw − (writtenTw + googleExtraTwSeen)`, which is `judgedSlackTw` at `:2826`, separates the
pair exactly as a sign and needs no constant. **It is refuted the moment it is asked to be a rule:**
211 of 606 emitted pages, in 174 of 244 documents, carry a negative judged slack and only 7 documents
refuse. The reason is visible in the numbers: on `01_stamp_rotated_15deg_upright` the writer charges
4503 twips of Google line excess on a page Google renders at its source count. `googleExtraTw` is a
worst-case charge, not a height, and **any discriminator multiplied by it inherits its error.**

### 3.13 The two things the engine computes for Google and does not charge to the page's height

Both are per-page quantities already in `Ctx`, and both are worth naming because they are the only
terms by which Google is known to lay a page taller than `spacingTw` says:

* **`ctx.pageRuledRowCount`** (`:1977`, set at `:3515` by `pageRuledRows`, `:4644-4653`) — the rows on
  this page that belong to a table the page actually ruled. `330`: **12 of 12** rows ruled
  (`tblBorders/top val="single" sz="3"`). `406`: **0 of 11** — both its tables are all-`nil`. Google
  lays a ruled row 15 twips (0.75 pt) taller than the declaration; the engine knows it
  (`:8806` `int rowExcessTw = 15 * Math.max(0, ctx.pageRuledRowCount);`) and charges it **only** to the
  spacer guard's room clamp (`:8810`), never to the page-break test. `330`'s uncharged excess is
  **180 twips** — 60 % of the ~300-twip dose the relay measured — and `406`'s is **exactly 0**.
* **`ctx.pageInkBottomPt`** (`:1953`, set at `:3513` by `pageInkBottom`, `:4656-4669`) — the lowest
  ink on the page, read from the page's own blocks before a byte is written. `budgetTw − inkBottom·20`
  is the **room** the page leaves, and it is `slackTw` at `:8807`. See §5.

## 4. What the corpus says, and how each candidate dies

### 4.1 The class is 15 documents, and the arm cannot be reproduced from the tree

On the `BUDGET` lines (pre-rewrite), **16 pages in 15 documents** fall in the band the relay's arm used,
`0 < writtenTw + googleExtraTwSeen + cellGrowTw − pageBudgetTw ≤ 1531`. Only **2** of them are live
refusals (`eq-matrix-05` at 75, `script-devanagari-heavy-08` at 401); the other 13 render at source
count today, including `370_offer_letter` (1379), `76_devanagari_table` (798) and `344_customs_declaration`
(1046). So even the arm's *scope* is a 15-document class containing 2 refusals — a 13 % hit rate — and
that is before any discriminator is applied.

I could not reproduce the arm's exact scope: its code is not in the tree (the relay records it as built
and not landed), and its printed `written` values (9498 for `330`, 13693 for `406`) match neither the
`BUDGET` `written` (11339 / 14159) nor `AUTOPAGE-FINAL spacing` (9978 / 13110) nor `FLOW writtenTw`
(10373 / 14483). The relay's `over` figures (875 / 790) *are* reproducible as
`FLOW writtenTw + extra + cellGrow − budget`. **Stated plainly: I could not verify which variable the
refuted arm summed, only that its residue arithmetic cannot separate the pair.**

### 4.2 The frequency table, all 244 documents

| candidate | documents | refusals found | verdict |
|---|---|---|---|
| landscape | 13 | 1 | fires on 12 that fit |
| 1 distinct face | 73 | 2 | fires on 71 that fit |
| all faces DejaVu | 76 | 1 | fires on 75 that fit |
| ≥2 distinct faces | 163 | 5 | fires on 158 that fit |
| ends inside a table | 6 | **0** | finds no refusal at all |
| any proportional `w:line` | 185 | 5 | fires on 180 that fit |
| ruled rows > 0 | 103 | 6 | fires on 97 that fit |
| rows ≥ 10 | 73 | 6 | fires on 67 that fit |
| tables ≥ 2 | 64 | 6 | fires on 58 that fit |
| anchors > 0 | 228 | 7 | fires on 221 that fit |
| anchored area > sheet area | **16** | **4** | best structural hit rate, refuted causally |
| flow paragraphs ≤ 12 | 80 | 3 | fires on 77 that fit |

Read down the "refusals found" column: five of the seven refusals are multi-face, multi-table,
multi-row, anchor-carrying, proportional-line documents, and so are 150 documents that fit. **The
refusals are not structurally distinguishable from the passes as a class.** That is the same wall the
relay hit, now measured on 244 documents instead of two.

## 5. The discriminator I propose: the room the page's own ink leaves

**The quantity.** `pageRoomTw = pageBudgetTw − round(ctx.pageInkBottomPt × TWIPS_PER_PT)` — the white
the page drew below its lowest text or table ink, in twips. The engine already computes it, as
`slackTw` at `:8807`, and reads it in one place only:

```java
8806|            int rowExcessTw = 15 * Math.max(0, ctx.pageRuledRowCount);
8807|            int slackTw = ctx.budgetTw - Math.round(ctx.pageInkBottomPt * (float) TWIPS_PER_PT);
8808|            // How many twips of this gap the page can still hold as real space. The spend is a
8809|            // CLAMP, not a gate: a page that can hold part of the gap now holds that part.
8810|            int roomTw = Math.max(0, slackTw - ctx.spacerSplitTw - rowExcessTw);
```

**The numbers.** `330`: **254 twips** (12.7 pt — the page's own ink runs to within 13 pt of the
sheet's bottom edge; it is a CAD sheet drawn edge to edge). `406`: **2614 twips** (130.7 pt of white
below the MRZ). Separation **2360 twips**, and `GOOGLE_UNDERCOUNT_TW` = 1531 (`:1555`) sits inside the
window: 1277 above `330`, 1083 below `406`.

**Why it is the right quantity and not just a lucky number.** It is the only per-page number the writer
holds that measures the *paper*, not the flow. Every other candidate is a property of what the writer
wrote; this one is a property of what the page drew, and it is therefore the only one that can disagree
with `spacingTw` in the direction that matters — the amount of white a renderer's uncharged line height
has to eat before ink leaves the sheet. `330` has 13 pt of it, so ~300 twips of uncharged height is
enough to put a line on sheet 2. `406` has 131 pt of it, so paying 790 twips of gap out of it buys
nothing in Google (measured: 1 page before, 1 page after) and costs 13 points of LibreOffice position
(8.30 → 21.35) by moving the MRZ off the y the page drew it at.

**Blast radius at HEAD: zero documents, measured.** The narrow `AUTOSLACK` scope fires on **six**
pages in this corpus at HEAD — `grep -l AUTOSLACK` over the 244 debug logs:

| document | `AUTOSLACK` line | page room (tw) |
|---|---|---|
| `300_prescription_rx` | `slack=172 want=1359 gave=1359` | 789 |
| `330_cad_drawing_sheet` | `slack=158 want=1373 gave=1373` | **254** |
| `365_recipe_card` | `slack=770 want=761 gave=761` | **1164** |
| `newsletter-3col-header-footer` | `slack=203 want=1328 gave=1328` | 365 |
| `price-list-right-aligned-amounts` | `slack=649 want=882 gave=882` | 762 |
| `table-with-rotated-header` | `slack=391 want=1140 gave=1140` | 482 |

(The comment at `:2777-2778` names three of these; the tree fires on six — a discrepancy worth fixing
in the comment in the same run that touches it.) **All six have room below 1531, so adding the test
changes no byte of any document the engine writes today.** It also fixes the threshold: a room test at
**300 twips** — the number my first pass at this looked at, because `330` (254) and `350_question_paper`
(91) sit near it — would strip the payment from four of these six pages (`365_recipe_card` 1164,
`300_prescription_rx` 789, `price-list-right-aligned-amounts` 762, `table-with-rotated-header` 482),
turning three cleared refusals back into refusals. `1531` keeps all six and still excludes `406` (2614).
What it changes is the widened scope the relay built: `406` falls out and `330` stays in.

**The exact code site.** Two edits, both in `DocxWriter.java`:

1. A named constant beside `GOOGLE_UNDERCOUNT_TW` at `:1555` — *not* a reuse of it. The file's own
   lesson at `:8796-8803` ("the two must not be coupled: the hairline is an accuracy constant, and
   moving it by a twip must not move a document in or out of the spendable set") applies exactly here:
   the `autoSlack` boundary and the page's room are two measurements that happen to agree at 1531
   today, and a probe that moves one must not move the other.

```java
1555|    private static final int GOOGLE_UNDERCOUNT_TW = 1531;
     /** The room a page's own ink leaves on its sheet, in twips (see pageInkBottom and :8807). */
     private static final int PAGE_ROOM_MIN_TW = 1531;
```

2. The scope of the `AUTOSLACK` arm, `:2780-2784`, which is the block that pays a rewritten page's
   residue out of its gaps — and the block any rebuild of the relay's refuted `OWEDPAY` arm would
   have to widen:

```java
2780|            if (autoRewrote && (autoSlackAll() || googleExtraTwSeen > pageBudgetTw || unpaidCellGrowth)
2781|                    && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
2782|                int autoSlackTw = pageBudgetTw - writtenTw;
2783|                int wantTw = autoSlackBoundaryTw() - autoSlackTw;
2784|                if (autoSlackTw >= 0 && wantTw > 0) {
```

becomes

```java
            int pageRoomTw = pageBudgetTw - Math.round(ctx.pageInkBottomPt * (float) TWIPS_PER_PT);
            if (autoRewrote && pageRoomTw < PAGE_ROOM_MIN_TW
                    && (autoSlackAll() || googleExtraTwSeen > pageBudgetTw || unpaidCellGrowth)
                    && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
                int autoSlackTw = pageBudgetTw - writtenTw;
                int wantTw = autoSlackBoundaryTw() - autoSlackTw;
                if (autoSlackTw >= 0 && wantTw > 0) {
```

`ctx.pageInkBottomPt` is live at that point (`:3513`, before `pageBody`), `pageBudgetTw` is the local,
and `-Dp2w.autoSlack=0` still disables the whole arm. The same expression should be factored into one
helper used by both `:8807` and this site, so the guard and the arm cannot drift apart.

**How it would be falsified.** Three tests, in order of cost:

1. **The one-round-trip test, already available:** `350_question_paper` has **91 twips** of room —
   less than `330`'s — and Google renders it at its source count. If a rule keyed on room alone were
   proposed as a page-count predictor, that document falsifies it. It does not falsify the arm's scope,
   because the arm also requires a rewritten page that owes unpaid cell growth, and `350` owes none.
2. **The widened-arm test:** rebuild the relay's `OWEDPAY` arm with this conjunct and measure the
   corpus. The prediction is 1 changed document (`330`: 2 → 1 pages in Google) instead of 2, with
   `406`'s LibreOffice share@5 staying at 8.30. If `406` still moves, the conjunct is not the scope and
   the arm must not land.
3. **The class test:** for every page the arm reaches, print `pageRoomTw` alongside the existing
   `AUTOSLACK` line. If any page with room ≥ 1531 is later shown through Drive to spill, the constant
   is wrong and must be re-measured — the same way `GOOGLE_UNDERCOUNT_TW` was (`:1550-1554`).

## 6. What this does not explain, and must not be read as explaining

* **`eq-matrix-05`** refuses with **6902 twips** of room and 3829 of judged slack. Its spill is not a
  page-full problem at all.
* **`script-devanagari-heavy-08`** refuses with **4006 twips** of room, 1328 of judged slack, and a
  pinned growth of **0**.
* **`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
  `Prakashan_Print_Fidelity_Handbook`** refuse on multi-sheet sources (9, 9, 10) whose rewrites are
  load-bearing (relay §4); `041122` and `Fillable` do have negative room (−31), `Prakashan` has 274,
  but their refusal is a rewrite-over-sheet question, not this one.

So the room test is **not** a predictor of page-count refusal — 175 of 244 documents carry a page with
room below 1531 and 5 of the 7 refusals are among them. It is a **filter on the arm's own subject**:
a page may pay its uncharged growth out of its gaps only if it has less white than the growth is worth.
That is the question the refuted arm got wrong, and it is the only question I have found a quantity
that answers.

## 7. What I could not verify

* **Every Google page count in this file is the relay's**, not mine. This run was told not to upload
  anything, so no Drive round trip was made and `330`'s "2 pages / ink bottom 31.0 pt" and `406`'s
  "1 page, 38/42" are quoted from
  `FINDINGS/17DEC-THE-GROWTH-OWING-PAGE-CANNOT-BE-TOLD-FROM-THE-PAGE-THAT-FITS-17DEC-relay.md`.
* **`ctx.pageInkBottomPt` is not printed by any debug flag**, so I could not read the engine's own value.
  I measured the same quantity independently with PyMuPDF on the source page (the bottom of the text
  bbox), which is what `pageInkBottom` (`:4656-4669`) computes from `Para.boxes`/`Table.bottom`. The
  two can differ by a point or two — the engine ignores drawn shapes, which on `330` is the frame — but
  the separation being used is 2360 twips, three orders of magnitude larger than that error.
* **The relay's `OWEDPAY` arm is not in the tree**, so its scope cannot be read, only inferred (§4.1).
* **I did not run `regress.py --check` or `corpus-convert.py`**, and I made no engine change; the
  blast-radius claim in §5 is a measurement of the six pages the `AUTOSLACK` arm fires on at HEAD, not
  a `regress.py --check` run.
* **The live refusal count is `gverify.py`'s, not mine.** It reports `google 7 of 8, libreoffice 0 of
  244` with 236 of 244 verdicts not built on this pod; the seven are taken from that report and
  `PAGE-COUNT-REFUSALS.json`'s census.
* **What this run changed in the tree: nothing but this file.** `git status` shows
  `?? FINDINGS/17DEC-THE-DISCRIMINATOR-QUESTION-audit.md` and two files `build-engine.sh` appends to by
  its own design (`tools/p2w-bench/RUN-LOG.md`, `tools/p2w-bench/TRACE.md`);
  `git diff app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` is empty. Nothing committed,
  nothing pushed, nothing uploaded.

## 8. Open questions

1. **Does `406` actually owe 1743 twips?** Google renders it at source count with 2614 twips of room and
   a pinned growth of 1503 — the growth the model says must advance the page. If Google absorbed 1503
   twips of row growth in 2614 twips of white, the growth is real and the room explains it; if it did
   not, `cellGrowPinnedTw` is over-charged on this page and `324_loan_amortisation_schedule` (6191 of
   invented growth, pinned 0) is not the only case. One Drive render with the page's row heights raised
   would settle it, and that is a question this run was not allowed to ask.
2. **Is `1531` the right value for the room test, or is it coincidence?** It sits inside the window
   (789, 2614) with 1000+ twips of clearance on both sides, which is why it costs no new measurement
   today — but the window is two documents wide. A corpus-wide print of `pageRoomTw` next to the
   existing `AUTOSLACK` line (§5, test 3) is the cheap way to widen it.
3. **Nothing in this file addresses `eq-matrix-05` or `script-devanagari-heavy-08`**, which refuse with
   6902 and 4006 twips of room. Whatever clears those is not a height and not a room.
