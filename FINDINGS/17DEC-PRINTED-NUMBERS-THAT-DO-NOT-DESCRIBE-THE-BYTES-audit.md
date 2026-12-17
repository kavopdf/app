# 17 DEC — printed numbers that do not describe the bytes

**Audit only. No engine change, nothing committed, nothing pushed, nothing uploaded.**
Engine audited: `0bc62b5537828fb0ac9d659f6d176c862c7e2311` (17 Dec 11:33 UTC), built from a clean
`tools/engine-verify/out` (the committed `.class` files were newer than the sources, so `out` was
deleted before `build-engine.sh` — the build is real, not skipped).
Corpus: 244 PDFs, 0 missing (`corpus-fetch.sh`).

---

## 1. What was run

For each of the seven live Google page-count refusals, two conversions:

```
cd tools/engine-verify
java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertOne /scratch/work/p2w/corpus/<doc>.pdf /scratch/work/aud/<doc>
java -Dp2w.autoSlack=0 -Dp2w.noshave=1 -cp "..." \
     ConvertOne /scratch/work/p2w/corpus/<doc>.pdf /scratch/work/aud/<doc>__off
```

Documents, source pages, and the pages the engine emitted:

| document | source pages | docx pages | `AUTOPAGE` lines | arms that fired |
|---|---|---|---|---|
| 041122-Account_Opening_Form | 9 | 9 | 6 | AUTOSCOPE, SHAVE ×4, FOOTERGAP |
| Account_Opening_Form_Fillable_filled | 9 | 9 | 6 | same, byte-for-byte |
| Prakashan_Print_Fidelity_Handbook | 10 | 10 | 6 | FOOTERGAP ×3, AUTOSCOPE, SHAVE ×2, EVENSHAVE, CELLGAP |
| 330_cad_drawing_sheet | 1 | 1 | 1 | FOOTERGAP, AUTOSCOPE, AUTOSLACK |
| eq-matrix-05 | 1 | 1 | 1 | CELLGAP, AUTOSCOPE, AUTOPAGE ABANDONED |
| itr-computation-with-slab-table | 1 | 1 | 1 | FOOTERGAP, AUTOSCOPE, SHAVE |
| script-devanagari-heavy-08 | 1 | 1 | 0 | none |

Lines captured across the seven (one run each, `debugBudget`+`debugFlow`): `BUDGET` 32, `FLOW` 32,
`AUTOPAGE` 21, `AUTOSCOPE` 20, `SHAVE` 13, `FOOTERGAP` 7, `AUTOPAGE-FINAL` 4, `CELLGAP` 2,
`AUTOSLACK` 1, `EVENSHAVE` 1.

**`OWEDGAP`, `BODYGAP`, `LOFIT` and `AUTOSCOPE-PAY` never printed on any of the seven.** Their
numbers therefore have no byte check in this audit — not because they agree with the file, but
because no instance exists here to check. That is a gap in this audit and it is stated as one.

---

## 2. How the file was read

`word/document.xml` was extracted from each `.docx` and summed the way
`DocxWriter.spacingTw()` (line **694**) sums it, because that is the function that produced every
printed height:

* `w:before` and `w:line` counted only at depth 0 — not inside `<w:tbl>`, not inside
  `<w:txbxContent>`;
* every `w:trHeight w:val` counted at any depth;
* the page split on `<w:br w:type="page"/>`, and **1 twip subtracted from every page followed by a
  break**, because `breakPage()` (line **1743-1746**) emits the break inside a carrier paragraph
  with `w:line="1" w:lineRule="exact"`. Checked against the total: 041122's nine pages sum to
  138 195 with breaks and 138 187 without, and the nine printed `FLOW writtenTw` sum to 138 187.

The replication is exact. On all four single-page documents the file sum equals the printed
`AUTOPAGE-FINAL spacing=` to the twip: 330 → 9978, eq-matrix-05 → 6798, itr → 16049,
devanagari-08 → 11461.

**A warning about the literal instruction.** "the sum of `w:before` + `w:line` + `w:trHeight` in the
file" summed naively over the whole XML gives a number 1.5× to 4.1× the page the engine wrote,
because most of these documents' spacing sits inside tables and text boxes, which `spacingTw`
deliberately excludes (and which the row's own `w:trHeight` already carries):

| document | `spacingTw` (the page) | naive before | naive line | naive trHeight | naive total | ratio |
|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 138 195 | 109 187 | 107 286 | 39 226 | 255 699 | 1.85× |
| Account_Opening_Form_Fillable_filled | 138 195 | 109 103 | 111 478 | 40 221 | 260 802 | 1.89× |
| Prakashan_Print_Fidelity_Handbook | 105 404 | 91 670 | 142 114 | 48 525 | 282 309 | 2.68× |
| 330_cad_drawing_sheet | 9 978 | 6 888 | 6 685 | 3 230 | 16 803 | 1.68× |
| eq-matrix-05 | 6 798 | 9 388 | 16 882 | 1 305 | 27 575 | 4.06× |
| itr-computation-with-slab-table | 16 049 | 9 060 | 18 482 | 13 461 | 41 003 | 2.55× |
| script-devanagari-heavy-08 | 11 461 | 12 686 | 574 | 4 060 | 17 320 | 1.51× |

A run that does the naive sum will "prove" that eq-matrix-05's 6 798-twip page is 27 575 twips
tall — 16 390 twips (819 pt) of phantom height on a one-page document. The depth rule is not a
detail; it is the whole measurement.

---

## 3. The numbers, page by page

`file` = the page's sum in the emitted `word/document.xml`. `off` = the same page in the
`-Dp2w.autoSlack=0 -Dp2w.noshave=1` build. `bytes−budget` = the page's real overrun. `overTw err` =
`FLOW`'s printed `overTw` minus that real overrun.

| doc | pg | file | off | `BUDGET written` | `AUTOPAGE exact` | `AUTOPAGE auto` | `FLOW writtenTw` | `FLOW overTw` | bytes−budget | overTw err |
|---|---|---|---|---|---|---|---|---|---|---|
| 041122 | 1 | 16436 | 27111 | 16742 | 16742 | 28894 | 16436 | −1810 | −400 | +1410 |
| 041122 | 2 | 16436 | 26257 | 16778 | 16778 | 26760 | 16436 | −660 | −400 | +260 |
| 041122 | 3 | 6363 | 6363 | 6363 | — | — | 6363 | −10528 | −10473 | +55 |
| 041122 | 4 | 16436 | 26752 | 16807 | 16807 | 27223 | 16436 | −813 | −400 | +413 |
| 041122 | 5 | **18510** | 33437 | 16728 | 16728 | **33437** | 18510 | −654 | **+1674** | **+2328** |
| 041122 | 6 | **18240** | 30682 | 16716 | 16716 | 33208 | 18240 | −2651 | **+1399** | **+4050** |
| 041122 | 7 | 16730 | 16730 | 16922 | — | — | 16730 | 1 | −111 | −112 |
| 041122 | 8 | 16644 | 16644 | 16646 | 16646 | 16644 | 16644 | 0 | −197 | −197 |
| 041122 | 9 | 12392 | 12392 | 12392 | — | — | 12392 | −4408 | −4449 | −41 |
| AOF_filled | 1 | 16436 | 25699 | 16720 | 16720 | 27136 | 16436 | −1679 | −400 | +1279 |
| AOF_filled | 5 | **18510** | 33437 | 16728 | 16728 | **33437** | 18510 | −654 | **+1674** | **+2328** |
| AOF_filled | 6 | **18240** | 30682 | 16716 | 16716 | 33208 | 18240 | −2651 | **+1399** | **+4050** |
| Prakashan | 1 | 8500 | 8500 | 8500 | — | — | 8500 | −8370 | −8336 | +34 |
| Prakashan | 5 | 14998 | 14998 | 14814 | 14814 | 14998 | 14998 | −1490 | −1838 | −348 |
| Prakashan | 7 | 16436 | 16871 | 16533 | 16533 | 18173 | 16436 | −1672 | −400 | +1272 |
| Prakashan | 8 | 14981 | 14981 | 16386 | 16386 | 15976 | 14981 | −995 | −1855 | −860 |
| Prakashan | 9 | 16436 | 17028 | **20028** | **20028** | 20739 | 16436 | −3506 | −400 | **+3106** |
| Prakashan | 10 | 15283 | 15283 | 15252 | 15252 | 15283 | 15283 | −1248 | −1553 | −305 |
| 330 | 1 | 9978 | 11351 | 11339 | 11339 | 11746 | **10373** | −1754 | −1926 | −172 |
| eq-matrix-05 | 1 | 6798 | 6798 | **8447** | **8447** | 8324 (abandoned) | **8447** | −8411 | −10038 | −1627 |
| itr | 1 | 16049 | 16049 | 16773 | 16773 | 17081 | **16436** | **+183** | −787 | **−970** |
| devanagari-08 | 1 | 11461 | 11461 | **12791** | — | — | **12791** | −3940 | −5375 | −1435 |

(AOF_filled's remaining pages are byte-identical to 041122's; Prakashan's 2, 3, 4, 6 are quiet
pages with no arm and no delta. Full per-page data reproduced by the method in §2.)

**The one line that is always right is `FLOW writtenTw` on a multi-page document**: 28 of 28 pages
across the three multi-page documents, delta 0 to the twip. It is a re-read of the page's own bytes
(line 3043 `writtenTw = spacingTw(pg)`) taken after every arm. Everything else printed about a
height is either a model number or a snapshot from before an arm moved the page.

---

## 4. Findings, ranked by how much a run could be misled

### F1 — `AUTOPAGE auto=` and `AUTOPAGE exact=` are printed before the six arms that write the page. Off by up to 14 927 twips (746.4 pt) — 88.7 % of the page.

**Printed at:** line **2696** (`AUTOPAGE exact=" + writtenTw + " google=" ... + " auto=" + autoTw`).
**Bytes written at:** every arm after it — `AUTOSLACK` (2790-2810, re-read at 2804), `BODYGAP`
(2824-2836, `writtenTw -= gaveTw` at 2831), `EVENSHAVE` (2876-2886, `writtenTw -= paidTw` at 2879),
the squeeze ladder (2888-2965, `bestXml`/`bestWritten` chosen at 2952-2956 and installed at 2965),
`AUTOSCOPE-PAY` (3019-3031, re-read at 3028) and `SHAVE` (3036-3047, re-read at 3043).

**Measured.** 041122-Account_Opening_Form page 5:

```
AUTOPAGE exact=16728 google=23917 extra=7189 budget=16836 auto=33437
SHAVE over=17001 left=2074 writtenTw=18510
FLOW page=5 flowTw=16182 budgetTw=16836 overTw=-654 needTw=16728 writtenTw=18510
```

The emitted page 5 is **18 510** twips. `auto=33437` overstates it by **14 927 twips** (746.4 pt,
88.7 %). The page that is 33 437 twips tall exists only in the `-Dp2w.noshave=1` build — the
`off` column above shows 33 437 exactly — because `SHAVE` cuts 14 927 of it back out at line 3043.
Same page, same numbers on Account_Opening_Form_Fillable_filled. Page 6: `auto=33208` against
18 240 emitted, **14 968 twips** over.

**Which is wrong.** The printed number. `autoTw` is a true reading of the page the rewrite pass
wrote, but it is not a reading of the page the run emits, and the line says nothing about that. The
line also carries the word `exact=` for `writtenTw`, which on 041122 p5 is 16 728 — 1 782 twips
(89.1 pt) below the page that ships — so the line offers two heights and neither is the file.

**Why this ranks first.** This is the number the 17 Dec relay conclusion was drawn from. The relay
read `auto=33437` against a 16 836 sheet and concluded that a rewrite declaring two sheets is
nonetheless load-bearing in Google, i.e. "the printed height is not the height Google lays". The
observation is real but the arithmetic under it is not: the rewrite does **not** ship a 33 437-twip
page. It ships 18 510 twips — 1 674 twips (83.7 pt) over the 16 836 sheet, not 16 601 (830 pt)
over it. The page is over the sheet, so the relay's *conclusion* may still hold; the *evidence*
quoted for it is off by 89 % and would have been off by 0 had the run read `FLOW writtenTw`
instead. Any follow-up that sizes a fix from "33 437 against 16 836" will size it ten times too
large.

### F2 — `FLOW overTw` is not the page's overrun, and it contradicts `writtenTw` on its own line. Off by up to 4 050 twips (202.5 pt), with the sign flipped on three pages.

**Printed at:** line **3159-3163** (`FLOW page=... flowTw=" + ctx.flowTw + " budgetTw=" +
ctx.budgetTw + " overTw=" + (ctx.flowTw - ctx.budgetTw) + " ... writtenTw=" + writtenTw`).
**Bytes written at:** `writtenTw = spacingTw(pg)` at line 3043; `pg` holds `bestXml` installed at
2965; `ctx.flowTw` is last assigned by the last `pageBody` call at line 2950 inside the attempt
loop (reset to 0 at 2931) or by the rewrite at 2555.

**Measured.** 041122 page 6 prints, on one line:

```
FLOW page=6 flowTw=14190 budgetTw=16841 overTw=-2651 needTw=16716 writtenTw=18240 overheadTw=0
```

`writtenTw − budgetTw = +1399`: the page in the file is **1 399 twips over the sheet**.
`overTw=-2651` says it is **2 651 twips under** it. The two numbers on the same line disagree by
**4 050 twips (202.5 pt, 24 % of the sheet) and point in opposite directions.** Page 5 is the same
shape: `overTw=-654` beside `writtenTw=18510` on a 16 836 budget (+1 674 in the file), 2 328 apart.
itr-computation-with-slab-table flips the other way: `overTw=+183` while the file is 787 twips
**under** the sheet, 970 apart.

`overheadTw` is wrong on **25 of 32 pages**. It is computed once, off the measuring pass, at line
2418 (`overheadTw = Math.max(0, writtenTw - ctx.flowTw);`), and never recomputed for the page that is
kept. On page 6 it prints **0** while the kept page carries **4 050** twips the flow is not charged
for (`writtenTw − flowTw = 18240 − 14190`). On Prakashan page 9 it prints 3 506 while the kept page
carries 3 106.

**Which is wrong.** The printed `overTw` and `overheadTw`. `writtenTw` is the file; `flowTw` is the
writer's model of one pass. A run that asks "did this page fit?" of `overTw` gets "yes" on the two
pages of 041122 that do not fit, and "no" on itr, which does.

### F3 — `BUDGET written=` is the measuring pass, and a run reads it as the page the engine wrote. Off by up to 3 592 twips (179.6 pt).

**Printed at:** line **2440** (`BUDGET written=" + writtenTw`), where `writtenTw = spacingTw(pg)` was
taken at line 2414 — before `CELLGAP`, before the rewrite, before the squeeze, before every shave.
**Bytes written at:** as F1, plus `CELLGAP` (2471-2486, `writtenTw -= cellPaidTw` at 2476).

**Measured.** Prakashan page 9: `BUDGET written=20028` — the file is **16 436**, off by **3 592
twips (179.6 pt)**. 041122 p5: `written=16728`, file 18 510, off by 1 782. eq-matrix-05:
`written=8447`, file 6 798, off by 1 649. Prakashan page 10 is the rare page where the direction is
the other way: `written=15252` while the emitted rewrite is **15 283**, 31 twips taller — so
`BUDGET written` can understate as well as overstate.

The field name is `written`. It is the one field a run quotes when it says "the engine wrote a
20 028-twip page on a 16 836 sheet". It did not; it wrote 16 436.

**Which is wrong.** The label, and the absence of a re-read. The measurement is correct for what it
is (the measuring pass); the line does not say so.

### F4 — The audit's own control does not switch off five of the seven arms, so an on/off comparison reports "no change" for arms that did change the bytes.

`p2w.autoSlack` is read at exactly one site (line **2781**, the `AUTOSLACK` arm). `p2w.noshave` is
read at exactly two (line **3019** `AUTOSCOPE-PAY`, line **3036** `SHAVE`). Nothing gates
`CELLGAP` (2471), `FOOTERGAP` (2582), `OWEDGAP` (2650), `BODYGAP` (2825) or `EVENSHAVE` (2876).

**Measured.** 041122 page 8, `FOOTERGAP grow=3950 gave=653 auto=16644 budget=16841`:

| build | page 8 in the file |
|---|---|
| arm on | 16 644 |
| `-Dp2w.autoSlack=0 -Dp2w.noshave=1` | 16 644 |
| **difference** | **0** |

A run running the prescribed A/B would record that the `FOOTERGAP` arm changed nothing on this
page. It paid **653 twips** into the bytes. The proof that it did: `auto=16644` is the post-shave
height and the file is 16 644, so the pre-shave page was 16 644 + 653 = 17 297, and the file is not
17 297. Same story for `EVENSHAVE` on Prakashan page 8 (`paid=995`; on and off both 14 981, because
the arm runs in both builds) and for `CELLGAP` (paid 0 on both instances, so nothing to isolate).

**Which is wrong.** The control, not the numbers. This is the finding most likely to produce a
wrong *conclusion* rather than a wrong *quote*: any A/B a run does with this pair will under-report
five of the seven arms as inert. A control that means "no shave arm" needs a switch on
`FOOTERGAP`/`OWEDGAP`/`CELLGAP`/`BODYGAP`/`EVENSHAVE` as well, or the comparison must be made on
the printed `gave`/`paid`/`gaveTw` fields plus a byte re-read, never on the file diff alone.

**What does reconcile, where it can be isolated.** For the two arms the control does switch off, the
printed payment is exactly the byte difference:

| arm | page | printed | file diff (on − off) | agrees |
|---|---|---|---|---|
| `AUTOSLACK` | 330 p1 | `gave=1373` | 9 978 − 11 351 = **−1 373** | yes, exact |
| `SHAVE` | 041122 p1 | `over=10675 left=0` | 16 436 − 27 111 = **−10 675** | yes, exact |
| `SHAVE` | 041122 p2 | `over=9821 left=0` | 16 436 − 26 257 = **−9 821** | yes, exact |
| `SHAVE` | 041122 p4 | `over=10316 left=0` | 16 436 − 26 752 = **−10 316** | yes, exact |
| `SHAVE` | 041122 p5 | `over=17001 left=2074` | 18 510 − 33 437 = **−14 927** = over − left | yes, exact |
| `SHAVE` | 041122 p6 | `over=14241 left=1799` | 18 240 − 30 682 = **−12 442** = over − left | yes, exact |
| `SHAVE` | Prakashan p7 | `over=435 left=0` | 16 436 − 16 871 = **−435** | yes, exact |
| `SHAVE` | Prakashan p9 | `over=592 left=0` | 16 436 − 17 028 = **−592** | yes, exact |

So `SHAVE`'s `over`/`left` and `AUTOSLACK`'s `gave` are honest to the twip, and `left` correctly
means "twips the shave could not pay". The arms are not the problem. The reporting around them is.

### F5 — On every single-page document, every per-page height is taken before the two document-level mutations. `FLOW writtenTw` is short by 387–1 649 twips; only `AUTOPAGE-FINAL` is right, and it is printed once, at the end, for single-page documents only.

**Printed at:** `FLOW` line 3159 (`writtenTw`) and `AUTOPAGE` line 2696.
**Bytes written at:** line **3172** `xml = foldTopGapIntoMargin(xml)` (function at **3443**) and line
**3174** `xml = footPart(...)` (function at **3216**), both of which mutate `xml` after every
measurement and neither of which re-measures.

| document | `FLOW writtenTw` | `AUTOPAGE exact` | file | FLOW short by | exact short by | `AUTOPAGE-FINAL` |
|---|---|---|---|---|---|---|
| 330_cad_drawing_sheet | 10 373 | 11 339 | **9 978** | 395 | 1 361 | 9 978 ✓ |
| eq-matrix-05 | 8 447 | 8 447 | **6 798** | 1 649 | 1 649 | 6 798 ✓ |
| itr-computation-with-slab-table | 16 436 | 16 773 | **16 049** | 387 | 724 | 16 049 ✓ |
| script-devanagari-heavy-08 | 12 791 | 12 791 | **11 461** | 1 330 | 1 330 | 11 461 ✓ |

The comment at lines 3180-3192 already documents this and already cites two of these numbers
correctly — "1 649 on eq-matrix-05" and "1 330 on script-devanagari-heavy-08" reproduce exactly —
and the `AUTOPAGE-FINAL` line it added (3192-3194) is exact on all four. So the engine knows the
number and prints it. What it does not do is stop printing the stale one under a per-page name a
run reads first, and there is no `AUTOPAGE-FINAL` equivalent on a multi-page document (where it is
not needed for the fold, but where F1's staleness applies instead).

**Which is wrong.** The per-page lines, for single-page documents. `AUTOPAGE-FINAL` is right.

### F6 — `AUTOSCOPE total=` prints 0 beside a non-zero `cellGrow=` on 13 of 20 pages, and the debt it discards is real.

**Printed at:** line **2684** (`AUTOSCOPE box=" + boxTw + " cellGrow=" + Math.max(0, cellGrowTw -
gaveTw) + " total=" + autoScopeTw`). **Scope set at:** line **2682**, `autoScopeTw = boxTw > 0 ?
boxTw + Math.max(0, cellGrowTw - gaveTw) : 0;` — so when `boxTw` is 0 the whole `cellGrow` term
printed beside it is thrown away.

The thirteen instances: 041122 p1 `box=0 cellGrow=553 total=0`, p2 `395 → 0`, p4 `316 → 0`, p8
`box=0 cellGrow=3297 total=0`; Account_Opening_Form_Fillable_filled p1 `1410 → 0`, p2, p4, p8;
Prakashan p5 `3918 → 0`, p8 `6610 → 0`, p9 `1278 → 0`, p10 `3572 → 0`; 330 `1640 → 0`. Where `boxTw > 0` the line is self-consistent and right (eq-matrix `316 + 3904 =
4220`; itr `20 + 6619 = 6639`).

**Which is wrong.** The printed `total`, which is not the sum of the two numbers printed next to it.
On 041122 p8 a reader sees `cellGrow=3297` and `total=0` and has to know the ternary at 2682 to
learn that 3 297 twips of debt was dropped from the scope. `OWEDGAP` — the arm that exists to pay
that kind of residue — printed nothing on any of the seven, so the page ends at 16 644 with the
growth unaddressed and no line says so.

### F7 — `AUTOPAGE auto=` prints the height of a page that was then thrown away.

**Printed at:** line 2696, which runs **before** the abandon test at line **2715-2726**.
**Bytes:** the abandoned rewrite is discarded at 2716-2717 (`pg.setLength(0); pg.append(exactXmlBefore);`).

eq-matrix-05: `AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324`, then
`AUTOPAGE ABANDONED - the rewrite paid nothing`. The emitted page is 6 798. `auto=8324` is a page
that was never written to the file, 1 526 twips from it. The `ABANDONED` line discloses the
abandonment, so a careful reader recovers — but the `auto=` value is still in the log as a height.

**Which is wrong.** The ordering: the line reports a candidate, not a result.

### F8 — Two arms subtract instead of re-reading, and the file is right only because their shaves happen to land where `spacingTw` counts.

`BODYGAP` at line **2831** (`writtenTw -= gaveTw`) and `EVENSHAVE` at line **2879** (`writtenTw -=
paidTw`) update the height by subtraction. `AUTOSLACK` (2804), `AUTOSCOPE-PAY` (3028) and `SHAVE`
(3043) all re-read with `spacingTw(pg)`, and the comment at 2786-2802 explains exactly why they
must: `shaveGapThatCanPay`/`tableDepthAt` count `<w:tbl>` only, while `spacingTw` also skips
`<w:txbxContent>`, so a shave can land on a gap the sum never counted.

**Measured:** the single `EVENSHAVE` instance (Prakashan p8, `over=1000 paid=995 written=14981`)
does land exactly — the file is 14 981 and `auto` was 15 976, i.e. the 995 is in the bytes. That is
because `shaveEvenly` (line 1045) walks at `depth == 0` with the same `<w:tbl>`/`<w:txbxContent>`
rule `spacingTw` uses, so the subtraction is exact for this function. `BODYGAP` (`shaveLastBodyGap`,
line 1400) never fired here, so its subtraction is **unmeasured** — this is a code-level risk, not a
demonstrated defect, and it is listed as such.

### F9 — `google=` is a model number on a line whose neighbours are byte numbers, and nothing marks the difference.

`AUTOPAGE google=` is `writtenTw + googleExtraTwSeen` (line 2697), where `writtenTw` is the
pre-rewrite exact height. 041122 p5: `google=23917` while the file is 18 510 and while the rewrite's
own height is 33 437 — three numbers for one page, 14 927 apart, and the field named `google` is the
middle one. It is a legitimate prediction of what Google will lay (the page does spill in Google),
but it is not derived from any render and it inherits F1's staleness on `writtenTw`.

---

## 5. Direct answers to the two questions asked

**(1) Does the sum of `w:before + w:line + w:trHeight` in the file equal what the line claims?**

| printed field | equals the file? | worst measured error |
|---|---|---|
| `AUTOPAGE-FINAL spacing` | **yes**, 4 of 4 single-page documents, to the twip | 0 |
| `FLOW writtenTw` | **yes on all 28 pages** of the 3 multi-page documents; **no** on the 4 single-page ones (pre-fold) | 1 649 (eq-matrix-05) |
| `SHAVE writtenTw` | yes wherever it is the last writer; on single-page docs it is the pre-fold value | 387 (itr) |
| `AUTOSLACK`/`AUTOSCOPE-PAY`/`EVENSHAVE` heights | yes on the pages they fire (each re-reads, or its shave is depth-exact) | 0 |
| `AUTOPAGE auto` | **no** — a pre-arm snapshot | **14 927** (041122 p5) |
| `AUTOPAGE exact` / `BUDGET written` | **no** — the measuring pass, before every arm and before the fold | **3 592** (Prakashan p9); **1 782** (041122 p5) |
| `FLOW overTw` | **no** — `ctx.flowTw − budgetTw`, not the page | **4 050**, sign flipped (041122 p6) |
| `FLOW overheadTw` | **no** on 21 of 32 pages — the measuring pass's value | 4 050 |
| `AUTOSCOPE total` | **no** on 13 of 20 pages — contradicts the `cellGrow` printed beside it | 6 610 of debt shown as 0 |
| `CELLGAP written` | yes (it is `BUDGET written`, and `paid=0` on both instances) | 0 |
| `FOOTERGAP auto` | yes — it is the post-shave height and the file matches it | 0 |
| `OWEDGAP`, `BODYGAP`, `LOFIT`, `AUTOSCOPE-PAY` | **no instance printed** on these seven documents — unmeasurable here | not stated |

**(2) Does the gap the log says was paid actually differ from the same document with the arm
disabled?**

* `AUTOSLACK` — **yes, exactly**: 330 gives `gave=1373`, and the file differs by 1 373 twips
  (9 978 vs 11 351). The relay's finding is confirmed to the twip.
* `SHAVE` — **yes, exactly**, on all eight instances (table in F4). Where `left > 0` the difference
  is `over − left` to the twip (14 927 and 12 442).
* `FOOTERGAP` — **cannot be answered with the prescribed control**, because `-Dp2w.autoSlack=0
  -Dp2w.noshave=1` does not disable it: the on/off difference is 0 on 041122 p8 while `gave=653`.
  Answered instead by the identity `file == auto` (16 644) against `pre-shave = auto + gave`
  (17 297): the 653 **is** in the bytes. Same for `EVENSHAVE` on Prakashan p8 (`paid=995`, file
  14 981 = 15 976 − 995).
* `CELLGAP` — `paid=0` on both instances (eq-matrix-05, Prakashan p10), so the arm wrote nothing and
  the file is unchanged; nothing to reconcile.
* `OWEDGAP`, `BODYGAP`, `AUTOSCOPE-PAY`, `LOFIT` — never fired on these seven; **not measured**.

---

## 6. What this changes about the 17 Dec relay conclusion

The relay found that `AUTOSLACK`'s payment reaches the bytes (true, exact) and that abandoning the
rewrite on 041122 takes it from 12 Google pages to 19, so the rewrite is load-bearing. Both of those
survive. What does not survive is the number the conclusion rests on: the rewrite does not ship a
33 437-twip page on an 16 836-twip sheet. It ships **18 510**, which is 1 674 twips (83.7 pt, 9.9 %)
over — a one-line overrun, not a two-sheet one. The rewrite is load-bearing because it takes the
page from 33 437 (off build) down to 18 510 and the shave takes it the rest of the way to within one
line; it is not load-bearing because it declares two sheets.

The defensible statement from this data is: **041122 pages 5 and 6 are emitted 1 674 and 1 399 twips
over the sheet (83.7 pt and 69.9 pt, ~1 line each), and Google renders 12 sheets for 9 source
pages.** That is a much smaller, much more fixable defect than the log's own numbers suggest — and
it is the shape the `AUTOSLACK`/`OWEDGAP` arms were built for.

---

## 7. What is not established here

* No Google render was made. Every "Google lays" claim in this document is quoted from the engine's
  own model (`extra=`, `google=`) or from the relay's earlier measurement, and is labelled as such.
  The file measurements are independent of Google; the page-count claims are not.
* `OWEDGAP`, `BODYGAP`, `LOFIT`, `AUTOSCOPE-PAY` printed no instance on these seven documents, so
  their printed numbers were not checked against any bytes. Three of the eleven named lines are
  therefore audited only by reading the code, not by measurement.
* `BODYGAP`'s subtraction at line 2831 is unmeasured (no instance fired).
* Only the seven named documents were converted. The same staleness applies to every document the
  arms touch, but the magnitudes above are these seven's, not the corpus's.
* The `EVENCENSUS` line (2866, `-Dp2w.debugGaps=1`) was not captured; it is a census of gaps, not a
  height, and was out of scope.
