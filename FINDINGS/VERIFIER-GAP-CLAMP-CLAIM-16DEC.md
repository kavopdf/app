# Adversarial verification of `621168d65` / THE-GOOGLE-DEBT-GAP-CLAMP-CANNOT-REACH-A-REWRITTEN-PAGE

Repo `github.com/kavopdf/app`, tree `c852d8792aa6b785aeeba53746d6e807d025ac89`,
engine `7cef7b3b4a2da27c`. Nothing committed, nothing pushed, no file deleted,
no tracked file left modified (`tools/p2w-bench/TRACE.md` was rewritten by
`build-engine.sh`'s own `trace.py` and was restored to HEAD afterwards).
The arm was re-implemented in a **copy** at `/scratch/work/ARM`, never in the clone.

## Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | exactly 9 Google page-count refusals in 244 | **HOLDS** |
| 2 | 8 of 9 are rewritten into the auto construct; the 9th is not and carries no measured excess | **DOES NOT HOLD** (7 of 9 are; the 9th carries 2717 tw of measured excess) |
| 3 | `googleExtraTw` is only accumulated under `if (!ctx.autoPage)`, so a clamp fed by it is invisible on rewritten pages and cannot clear those refusals | **PARTLY** — the code fact and the 0-of-9 outcome hold; the generalisation "invisible on the pages that are rewritten" is false, and there is a live code path that bypasses it |

---

## Claim 1 — HOLDS

`python3 tools/p2w-bench/gverify.py --report` on this tree:

```
  244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
  on the engine in the tree (7cef7b3b4a2da27c): google 244 of 244, libreoffice 244 of 244
  refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
```

Read off the store `benchmarks/gverify/*.json` (`status == "page_count_refused"`), 9 rows,
all stamped `7cef7b3b4a2da27c`, and the stems are exactly the 9 in the brief:

| stem | pages | want |
|---|---:|---:|
| 041122-Account_Opening_Form | 12 | 9 |
| Account_Opening_Form_Fillable_filled | 12 | 9 |
| Prakashan_Print_Fidelity_Handbook | 12 | 10 |
| 300_prescription_rx | 2 | 1 |
| 330_cad_drawing_sheet | 2 | 1 |
| eq-matrix-05 | 2 | 1 |
| itr-computation-with-slab-table | 2 | 1 |
| price-list-right-aligned-amounts | 2 | 1 |
| script-devanagari-heavy-08 | 2 | 1 |

How it could still be false: the number is only true for engine `7cef7b3b4a2da27c`, which is the
engine this tree hashes. Any engine change resets it (OWNERSHIP.md §4b).

## Claim 2 — DOES NOT HOLD

Converted all 9 with `-Dp2w.debugFlow=1` on the tree engine. `AUTOPAGE` lines read:

```
041122-Account_Opening_Form            AUTOPAGE exact=16742 google=22667 extra=5925 ... auto=28894   (x6 pages)
Account_Opening_Form_Fillable_filled   AUTOPAGE exact=16720 google=22696 extra=5976 ... auto=27136   (x6)
Prakashan_Print_Fidelity_Handbook      AUTOPAGE exact=14814 google=16738 extra=1924 ... auto=14998   (x5)
300_prescription_rx                    AUTOPAGE exact=16002 google=18753 extra=2751 ... auto=16664
330_cad_drawing_sheet                  AUTOPAGE exact=11339 google=12105 extra=766  ... auto=11746
eq-matrix-05                           AUTOPAGE exact=8447  google=13007 extra=4560 ... auto=8324
                                       AUTOPAGE ABANDONED - the rewrite paid nothing
itr-computation-with-slab-table        AUTOPAGE exact=16773 google=17639 extra=866  ... auto=17081
price-list-right-aligned-amounts       AUTOPAGE exact=16056 google=17133 extra=1077 ... auto=16187
script-devanagari-heavy-08             AUTOPAGE-FINAL spacing=11461   (no AUTOPAGE line at all)
```

The finding's table numbers reproduce exactly. Two of its conclusions do not.

### 2a. `eq-matrix-05` is NOT rewritten — the rewrite is ABANDONED

`DocxWriter.java:2631-2639`:

```java
if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0) {
    pg.setLength(0);
    pg.append(exactXmlBefore);          // the MEASURING pass output captured at :2441
    ctx.autoPage = false;
    autoRewrote = false;
    ...
    System.err.println("AUTOPAGE ABANDONED - the rewrite paid nothing");
}
```

On `eq-matrix-05` the rewrite is measured (auto=8324) and then thrown away; the page that is
written is the exact/measuring pass. Proof in the file itself — count `w:lineRule` in
`word/document.xml` of the emitted `.docx`:

```
eq-matrix-05                 auto=0    exact=204
script-devanagari-heavy-08   auto=0    exact=33
041122-Account_Opening_Form  auto=349  exact=1103
300_prescription_rx          auto=13   exact=43
330_cad_drawing_sheet        auto=5    exact=46
Account_Opening_Form_..._filled auto=340 exact=1148
Prakashan_Print_Fidelity_Handbook auto=98 exact=1175
itr-computation-with-slab-table  auto=5  exact=137
price-list-right-aligned-amounts auto=6  exact=153
```

`eq-matrix-05` carries **zero** auto paragraphs. So **7 of the 9**, not 8, are written into the
auto construct. The finding's §3 table also lists `auto written 8324` for `eq-matrix-05`; 8324 is
the abandoned rewrite's measured height, and it is not in the file (`AUTOPAGE-FINAL spacing=6798`).

### 2b. `script-devanagari-heavy-08` DOES carry a measured Google excess — 2717 tw

The finding says it "carries no excess at all ... `extra` never printed". `extra` is only printed
by the `AUTOPAGE` line (`:2610`), which lives inside the rewrite branch — so its absence is not
evidence of zero. The instrument that owns the number is the `BUDGET` line (`:2358`):

```
$ ... -Dp2w.debugBudget=1 ConvertOne script-devanagari-heavy-08.pdf ...
BUDGET written=12791 flow=12896 extra=2717 pinned=0 cellGrow=1729 budget=16836
```

`extra=2717` is `googleExtraTwSeen`, the same quantity. The page is not rewritten because
12791 + 2717 = 15508 < 16836 — it has 1328 tw of judged slack, not because it has no excess.
(For contrast `eq-matrix-05`: `BUDGET written=8447 flow=8425 extra=4560`.)

This is the one place the finding writes a number it did not get from the tool that owns it.

## Claim 3 — PARTLY

### The code fact HOLDS, exactly as cited

`grep -n googleExtraTw` — two accumulate sites and five resets, nothing else:

```
1668:        ctx.googleExtraTw = 0;      // breakPage(), a forced mid-page break
2232:            ctx.googleExtraTw = 0;  // per-page reset, before the measuring pass
2357:            int googleExtraTwSeen = ctx.googleExtraTw;   // <-- the SNAPSHOT
2449:                ctx.googleExtraTw = 0;                  // start of the rewrite pass
2602:                ctx.googleExtraTw = 0;                  // after the rewrite
2809:                    ctx.googleExtraTw = 0;              // before EVERY squeeze attempt
5887:        if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(size);
6851:        if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size);
```

`:5887` (tab-stop / band-row paragraph) and `:6851` (flow paragraph) are both gated
`if (!ctx.autoPage)`, exactly as the claim says. So during the rewrite (`:2446 ctx.autoPage=true`,
`:2467-2469 pageBody` with `ctx.measuring=true`) the excess is not accumulated, and it is zeroed
before the pass anyway.

Measured on the re-implemented arm over all 244 documents: **648 clamp fires, every single one
`measuring=true auto=false`**, and 174 of them on the 9 refusals:

```
041122-Account_Opening_Form          79 fires
Account_Opening_Form_Fillable_filled 76
Prakashan_Print_Fidelity_Handbook    16
300_prescription_rx                   2
price-list-right-aligned-amounts      1
330_cad_drawing_sheet                 0
eq-matrix-05                          0
itr-computation-with-slab-table       0
script-devanagari-heavy-08            0
```

`300_prescription_rx` reproduces the finding's number exactly —
`CLAMPFIRE ... measuring=true`, `AUTOPAGE exact=14320 google=17071 extra=2751 ... auto=16664`
against HEAD's `exact=16002` — and all 9 bodies are byte-identical HEAD vs arm. The 0-of-9 outcome
is real.

**No code path writes a rewritten page with a non-zero `ctx.googleExtraTw`.** I looked at every
`= 0` site, at `ctx.measuring` (`:2329-2331`, `:2467-2469`, `:1607`), and at the `bestXml`
selection `:2765-2845`: each of the three `pageBody` calls that can end up in the file
(measuring `:2330`, rewrite `:2468`, squeeze `:2822`) is preceded by a zeroing, and the rewrite and
the squeeze both run with `ctx.autoPage = true` (`:2807 ctx.autoPage = keepAuto`, and
`keepAuto = autoRewrote && !"0".equals(p2w.keepauto)`).

### The generalisation DOES NOT HOLD — three bypasses

**Bypass 1 (live in HEAD): the excess survives the rewrite as `googleExtraTwSeen`, and three
existing arms already spend it on the written rewritten page.**

`:2357` snapshots the excess *before* the rewrite and nothing clears it. It is read at `:2391`,
`:2432`, `:2465`, `:2665`, `:2710`, `:2751` — all after the rewrite. `:2665` is gated on
`autoRewrote`, i.e. it can *only* run on a page the rewrite wrote:

```java
2665:  if (autoRewrote && googleExtraTwSeen > pageBudgetTw
2666:          && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
...
2674:          int gaveTw = shaveGapThatCanPay(pg, wantTw);   // mutates the WRITTEN page
2677:          writtenTw = spacingTw(pg);
```

`:2710` `BODYGAP` is guarded by `!ctx.autoPage` — and that guard is satisfied on a rewritten page,
because `:2608` sets `ctx.autoPage = false` before it runs. `:2751` `EVENSHAVE` has no
`autoPage` term at all. And EVENSHAVE **fired on a rewritten, Google-refused page** in this run:

```
Prakashan_Print_Fidelity_Handbook
  AUTOPAGE exact=16386 google=18246 extra=1860 budget=16836 auto=15976
  EVENSHAVE over=1000 paid=995 written=14981
```

995 twips of gap taken out of a page the rewrite had just written, driven by
`googleExtraTwSeen = 1860`. So the excess is **not** invisible on the pages that are rewritten;
what is invisible is only the *accumulation during the rewrite's own `pageBody`*. A clamp built on
the snapshot — or written as a post-rewrite byte shave, the pattern `AUTOSLACK`/`FOOTERGAP`/
`EVENSHAVE` already use — reaches those pages. That is the engine route the finding says does not
exist.

**Bypass 2 (in code, not exercised by this arm): the ABANDON path writes a clamp-shaped page.**
`:2631-2639` restores `exactXmlBefore`, captured at `:2441` from the measuring pass — the pass on
which the clamp does fire. So on a page whose rewrite is abandoned the clamp's output *is* the
written bytes. It did not happen here because the only two abandoned pages in the corpus
(`eq-matrix-05`, `76_devanagari_table`) have 0 clamp fires — but the path exists.

**Bypass 3 (and the real reason the clamp misses 4 of the 9): the clamp's own guard, not
`autoPage`, is what spares `eq-matrix-05`, `itr`, `330_cad` and `script-devanagari`.**

```java
if (ctx.flowTw + ctx.googleExtraTw + beforeTw + lineTw <= ctx.budgetTw) return roomTw;
```

On `eq-matrix-05` the page's model sum is 13007 against 16836, so the guard returns early on every
paragraph (`CLAMPFIRE=0`), and the clamp is never even consulted. `script-devanagari-heavy-08` is
the same story with `extra=2717` and 4045 tw of slack. So the finding's explanation for those
documents ("not rewritten ... nothing to give up") is the wrong mechanism: there *is* excess to
give up, the guard just never lets the clamp see a page that is under budget mid-line. A clamp
scoped on judged overrun rather than on the per-line crossing would reach them.

## What the arm's 8 changed documents show

`ConvertAll` over all 244, HEAD vs arm, bodies sha256'd: **8 of 244 changed**, none of them a
refusal —

```
balance-sheet-and-profit-loss      bank-statement-5-pages
boq-tender-bill-of-quantities      electricity-bill
insurance-policy-schedule          mutual-fund-statement
salary-slip-factory-wages          table-across-page-break-repeated-header
```

HEAD is deterministic under this command (two HEAD runs: 0 of 244 differ), so these 8 are the arm's,
and they are exactly the pages where the clamp fired and the page was **not** rewritten. E.g.

```
balance-sheet-and-profit-loss
  CLAMPFIRE room=4929 extra=1108 flow=11907 before=4668 line=9 budget=16836 measuring=true auto=false
  FLOW page=1 ... writtenTw=15458
```

— no `AUTOPAGE` line, so the measuring pass *is* the written page and the clamp moved it. This is
the sharpest form of the counter-argument to claim 3: the clamp is not structurally unable to
reach written bytes; it is unable to reach the 9 because those pages take the rewrite.

## Where the claim fails, in one line each

1. Claim 2: `eq-matrix-05`'s rewrite is ABANDONED (`:2631-2639`) and its body has 0 auto
   paragraphs — 7 of 9, not 8.
2. Claim 2: `script-devanagari-heavy-08` carries `extra=2717`, measured (`:2358` BUDGET line);
   "extra never printed" is an artefact of the print site `:2610` living inside the rewrite branch.
3. Claim 3: `googleExtraTwSeen` (`:2357`) is the same excess, is not cleared by the rewrite, and is
   already spent on the written rewritten page by `:2665` (only reachable on rewritten pages) and
   demonstrably by `:2751` on `Prakashan_Print_Fidelity_Handbook` (995 tw, refused page).
4. Claim 3: the pages the clamp misses for a second reason are missed by its own under-budget guard,
   not by `autoPage`.

## What I could not test

* No Google Drive render was performed. Whether a clamp applied post-rewrite via
  `googleExtraTwSeen` would actually clear a page-count refusal is **not established here** — only
  that the mechanism the finding calls non-existent exists and reaches the written bytes.
* The two abandoned rewrites in the corpus have 0 clamp fires, so Bypass 2 is a code path, not a
  measured case.
