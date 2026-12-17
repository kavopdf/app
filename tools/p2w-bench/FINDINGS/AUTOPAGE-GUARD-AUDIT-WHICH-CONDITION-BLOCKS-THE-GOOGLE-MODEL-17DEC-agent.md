# Which guard stops the engine acting on its own Google-height model — audit of `AUTOPAGE` on 041122 page 1

**Read-only audit. Nothing built, nothing converted, no engine run, no file modified in the clone.**
Repository `kavopdf/app`, clone HEAD `c8661d29b250f2a0bebbcb7cd9ea6c547bec68bf` ("report: 17dec fixer
23:00 …"). All line numbers are `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` in that
clone, **11 201 lines**. Findings are quoted from `tools/p2w-bench/FINDINGS/`.

The engine numbers used are the ones supplied with the brief (17 Dec 23:00 fixer run, engine
`562b4558250de5d3`) and are not re-derived here. Nothing in this file was produced by running the
engine.

---

> **Filed by the 17 Dec 23:00 fixer run.** Produced by a read-only sub-agent from the measurements
> that run took; the one line it turns on was re-checked by the run itself before this file was
> committed - `DocxWriter.java:2592` reads
> `boolean pinnedOnlyRewrite = writtenTw + googleExtraTwSeen <= pageBudgetTw;`, exactly as quoted
> below. Nothing in this audit was built, converted or measured; every number it reports about the
> engine's behaviour on 041122 page 1 comes from the run's `-Dp2w.debugFlow=1` output, and every
> blast-radius number it reports comes from a FINDINGS file, cited. **Read it as a map of the next
> attempt, not as evidence that the attempt works.**

## 0. Verdict

**The guard is the `pinnedOnlyRewrite` scope condition on the "rewrite paid nothing" test —
`DocxWriter.java:2592` gating `:2792`.** It is the only code in the region that judges whether the
rewrite's own model of a page is *honest* (the rewrite's own sum against the exact sum it replaced),
and it is the gate that decides whether the engine keeps or discards the rewrite's model. On
041122 page 1 it is **false**:

```
pinnedOnlyRewrite = writtenTw + googleExtraTwSeen <= pageBudgetTw
                  = 16742 + 5925 <= 16836
                  = 22667 <= 16836            → false, by 5831 tw (291.6 pt)
```

so the guard is never consulted on that page, `writtenTw = autoTw` (`:2803`) installs **28 894 tw
(1 444.7 pt)** as the page's height, and every arm downstream that could still pay the engine's
Google model is then excluded by the slack-sign tests (`:2861`, `:2956`) that the rewrite's own
inflation — **+12 152 tw (607.6 pt) over the exact page** — makes negative.

**Smallest general change to that condition:** drop the `googleExtraTwSeen` term —

```java
boolean pinnedOnlyRewrite = writtenTw <= pageBudgetTw;
```

— i.e. "the abandon test applies to every rewrite of a page the exact model fits", instead of only
to a page whose exact-plus-Google sum *also* fits. No new constant, no document name, no threshold.

**But that change does not move 041122 page 1, and no change to this guard can**, because the
sibling conjunct is also false there: `autoTw (28 894) <= writtenTw (16 742)` is false — the rewrite
*raised* the sum, so the abandon test has no premise to act on. The condition that actually binds on
page 1 is downstream, in the `AUTOSLACK` scope at `:2857` (`googleExtraTwSeen > pageBudgetTw`,
5 925 ≤ 16 836) together with `autoSlackTw >= 0` (`:2861`, −12 058). The corpus has already measured
that widening four times and refused it every time (§3): **36 of 244**, **34 of 244 with three
documents destroyed on the LibreOffice leg**, **20 of 244 with eight documents worse**, **50–52 of
244**. It has also measured the abandon-side loosening twice and refused it (§3.5, §3.6).

One further fact decides the value of any of this: **page 1 is not the sheet that spills.**
`FINDINGS/ARMMAP-THE-7-REFUSALS-AGAINST-THE-SHAVE-ARMS-17DEC-agent.md` §1.5 puts 041122's spill on
segment s8 ("the page that spills on `041122`/`Fillable` is s8, and s8 was never rewritten"), and the
per-page census in `FINDINGS/FIVE-GOOGLE-REFUSALS-17DEC-census-dose-and-two-refutations-agent.md` §1
puts the three extra sheets on p10–p12, i.e. segments 8–9. A change that makes the engine act on
page 1's Google model therefore cannot clear the document.

---

## 1. Every condition on the path from `googleExtraTwSeen` to an emitted byte change

The region is `:2455`–`:3191` (the per-page block that starts at "the page's flow, measured before it
is written"). The two inputs are fixed at the top of it:

```java
2487   int writtenTw = spacingTw(pg);          // the EXACT page's own sum
...
2511   int googleExtraTwSeen = ctx.googleExtraTw;   // the engine's own Google model for THIS page
```

`ctx.googleExtraTw` is per-page (zeroed at `:2386`, and at `:2610`/`:2765`/`:3075` inside the
rewrite), and it is charged at exactly two sites, both skipped while the page is written in the auto
construct:

```java
6153   if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(size);
7117   if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size);
```

The debug line the brief quotes is printed at `:2772-2774`:

```java
2773   System.err.println("AUTOPAGE exact=" + writtenTw + " google="
2774           + googleTw + " extra=" + googleExtraTwSeen + " budget=" + pageBudgetTw + " auto=" + autoTw);
```

Ten gates stand between that number and a byte. In order:

### G1 — the cell-gap shave (`CELLGAP`), `:2544-2547`

```java
2544   if (!autoFlowLines() && !ctx.autoPage && cellPinnedTw >= FOOTER_SHAVE_MIN_TW
2545           && writtenTw + googleExtraTwSeen <= pageBudgetTw
2546           && writtenTw + googleExtraTwSeen + cellPinnedTw > pageBudgetTw) {
2547       cellPaidTw = shaveTableGaps(pg, cellPinnedTw);
```

Scope: table page, flow **fits** on its own, crosses **with** the pinned growth. Requires
`writtenTw + extra ≤ budget`.

### G2 — the auto rewrite itself, `:2592-2594`

```java
2592   boolean pinnedOnlyRewrite = writtenTw + googleExtraTwSeen <= pageBudgetTw;
2593   if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0
2594           && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw) {
```

with `cellUnpaidTw` from `:2589`:

```java
2589   int cellUnpaidTw = Math.max(0, cellPinnedTw - cellPaidTw);
```

This is the one gate the Google model *opens*. Inside it: `ctx.autoPage = true` (`:2607`),
`ctx.squeeze = 1f`, `ctx.flowTw = 0`, `ctx.googleExtraTw = 0` (`:2610`), the page is re-written
(`:2629`) and re-measured (`autoTw = spacingTw(pg)`, `:2631`).

### G3 — the footer band gap (`FOOTERGAP`), `:2658`, `:2679`, `:2686-2700`

```java
2658   if (cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw) {
2679       if (autoTw <= pageBudgetTw && ctx.cellGrowPinnedTw * 4 >= cellGrowTw) {
2680           gaveTw = shaveBandGap(pg, cellGrowTw);
...
2686       if (gaveTw < cellGrowTw) {
2699           gaveTw += shaveFootRow(pg, cellGrowTw - gaveTw);
```

### G4 — the owed-gap nudge (`OWEDGAP`), `:2726-2735`

```java
2726   int owedTw = Math.max(0, cellGrowTw - gaveTw);
2727   autoOwedCellTw = owedTw;
2728   if (owedTw > 0) {
2729       int overTw = autoTw + owedTw - pageBudgetTw;
2735       if (gaveTw > 0 && overTw > 0 && overTw <= FOOT_NUDGE_MAX_TW) {
2736           int paidTw = shaveGapThatCanPay(pg, overTw);
```

### G5 — the auto-box deficit, `:2757-2759`

```java
2757   autoUnpaidCellGrowth = cellGrowTw >= FOOTER_SHAVE_MIN_TW && gaveTw == 0;
2758   int boxTw = autoBoxDeficitTw(pg);
2759   autoScopeTw = boxTw > 0 ? boxTw + Math.max(0, cellGrowTw - gaveTw) : 0;
```

Paid later, at `:3162-3176`, through `shaveLastGap` only.

### G6 — the abandon test, `:2776-2803`  ← **the guard**

```java
2776   // A REWRITE THAT DOES NOT RAISE THE WRITER'S OWN HEIGHT HAS PAID NOTHING, AND IS
2777   // TAKEN BACK.
...
2792   if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0) {
2793       pg.setLength(0);
2794       pg.append(exactXmlBefore);
2795       ctx.autoPage = false;
2796       autoRewrote = false;
2797       autoScopeTw = 0;
2798       autoTw = writtenTw;
2800           System.err.println("AUTOPAGE ABANDONED - the rewrite paid nothing");
2802   }
2803   writtenTw = autoTw;
2804   autoRewriteTw = autoTw;
```

Three conjuncts. `pinnedOnlyRewrite` is the *scope* (`:2592`), computed before the rewrite; the other
two are the *test*. Its documented subject is "a page the rewrite itself wrote this pass" that "came
out SHORTER than the exact page it replaced" (`:2782-2783`).

### G7 — the auto-slack shave (`AUTOSLACK`), `:2857-2862`

```java
2856   boolean unpaidCellGrowth = autoUnpaidCellGrowth;
2857   if (autoRewrote && (autoSlackAll() || googleExtraTwSeen > pageBudgetTw || unpaidCellGrowth)
2858           && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
2859       int autoSlackTw = pageBudgetTw - writtenTw;
2860       int wantTw = autoSlackBoundaryTw() - autoSlackTw;
2861       if (autoSlackTw >= 0 && wantTw > 0) {
2862           int gaveTw = shaveGapThatCanPay(pg, wantTw);
```

`autoSlackAll()` is `-Dp2w.autoSlackAll=1`, default off (`:1649-1651`). `autoSlackBoundaryTw()` is
`GOOGLE_UNDERCOUNT_TW` = 1531 unless `-Dp2w.autoSlackTw` overrides (`:1592`, `:1630-1639`).
`autoRewrote` is set false by G6 when the rewrite is taken back.

### G8 — the paid-residue arm (`OWEDRESIDUE`), `:2914-2930`

```java
2914   int owedResidueTw = writtenTw + googleExtraTwSeen + autoOwedCellTw - pageBudgetTw;
2915   int pageRoomTw = pageBudgetTw - Math.round(ctx.pageInkBottomPt * (float) TWIPS_PER_PT);
2928   if (autoRewrote && autoUnpaidCellGrowth && owedResidueTw > 0
2929           && owedResidueTw <= GOOGLE_UNDERCOUNT_TW && pageRoomTw < PAGE_ROOM_MIN_TW
2930           && !"0".equals(System.getProperty("p2w.owedPay", "1"))) {
```

### G9 — the last-body-gap shave (`BODYGAP` / `TRAILGAP`), `:2953-2969`

```java
2953   if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0) {
2954       int judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen);
2955       int wantTw = GOOGLE_UNDERCOUNT_TW - judgedSlackTw;
2956       if (judgedSlackTw >= 0 && wantTw > 0) {
2957           gaveTw = shaveLastBodyGap(pg, wantTw);
...
2965               if ("0".equals(System.getProperty("p2w.trailingPay", "1"))
2966                       || wantTw > TRAILING_PAY_MAX_TW) {
2969                   gaveTw = shaveLastGapFull(pg, wantTw);
```

Note this arm computes `judgedSlackTw` **without** `cellUnpaidTw` — the omission
`FINDINGS/DEAD-GATES-AUDIT-20-MORE-BEYOND-THE-KNOWN-SIX-14DEC-explore.md` §5.4 records as "one term,
three arms".

### G10 — the even shave (`EVENSHAVE`), `:3017-3020`

```java
3017   if (!autoFlowLines() && googleExtraTwSeen > 0 && carriesRtlText(pg)) {
3018       int googleOverTw = (writtenTw + googleExtraTwSeen) - pageBudgetTw;
3019       if (googleOverTw > 0 && googleOverTw <= EVEN_SHAVE_MAX_TW) {
3020           int paidTw = shaveEvenly(pg, googleOverTw);
```

`EVEN_SHAVE_MAX_TW` = 1200 (`:1667`).

### After them: two arms that never read `googleExtraTwSeen` at all

```java
3031   if (writtenTw > pageBudgetTw) {            // the squeeze ladder, 3 attempts
3055       boolean keepAuto = autoRewrote
3056               && !"0".equals(System.getProperty("p2w.keepauto", "1"));
3059       float f = Math.min(1f, Math.max(SQUEEZE_FLOOR,
3060               (float) pageBudgetTw / (float) (keepAuto ? bestWritten : needTw)));
...
3178   if (writtenTw > pageBudgetTw - fitReserveTw
3179           && !"1".equals(System.getProperty("p2w.noshave"))) {
3184       int over = writtenTw - (pageBudgetTw - fitReserveTw);
3185       int left = shaveToFit(pg, over);
```

with the rewrite's own reserve, `:3133-3144`:

```java
3133   if (autoRewrote && "1".equals(System.getProperty("p2w.keepauto", "1"))
3134           && autoRewriteTw > pageBudgetTw) {
3143       fitReserveTw = Integer.parseInt(
3144               System.getProperty("p2w.autoreserve", "400"));
```

**So the engine's Google model reaches an emitted byte through exactly five gates — G1, G2, G7, G8,
G9, G10 — and the squeeze ladder and `shaveToFit` act only on `writtenTw`.**

### 1.1 The gates on 041122 page 1, with the brief's own numbers

`pageBudgetTw = 16836`, `writtenTw = 16742` (94 tw of slack), `googleExtraTwSeen = 5925`,
`googleTw = 22667` (5 831 tw / 291.6 pt over the sheet), `autoTw = 28894` (12 058 tw / 602.9 pt over
the sheet; 12 152 tw / 607.6 pt above the exact page).

| gate | line | predicate as it reads on page 1 | verdict |
|---|---|---|---|
| G1 CELLGAP | 2545 | `16742 + 5925 = 22667 <= 16836` | **false** |
| G2 rewrite | 2593-2594 | `extra 5925 > 0` and `22667 + cellUnpaidTw > 16836` | **true — fires** |
| G3 FOOTERGAP | 2658 | `cellGrowTw >= 1500 && autoTw + cellGrowTw > 16836` | `cellGrowTw` on page 1: **not stated** |
| G4 OWEDGAP | 2735 | `gaveTw > 0 && overTw <= 400` | depends on G3; **not stated** |
| G5 auto box | 2757-2759 | `autoUnpaidCellGrowth`; `autoScopeTw` | depends on G3; **not stated** |
| **G6 abandon** | **2592** | **`pinnedOnlyRewrite` = `22667 <= 16836`** | **false** |
| G6 abandon | 2792 | `autoTw 28894 <= writtenTw 16742` | **false** |
| G6 abandon | 2792 | `gaveTw <= 0` | depends on G3; **not stated** |
| G7 AUTOSLACK | 2857 | `autoSlackAll()` false by default; `extra 5925 > 16836` | **false** |
| G7 AUTOSLACK | 2861 | `autoSlackTw = 16836 − 28894 = −12058 >= 0` | **false** |
| G8 OWEDRESIDUE | 2929 | `owedResidueTw = 28894 + 5925 + autoOwedCellTw − 16836 = 17983+` vs cap 1531 | **false** |
| G9 BODYGAP | 2956 | `judgedSlackTw = 16836 − (28894 + 5925) = −17983 >= 0` | **false** |
| G10 EVENSHAVE | 3017 | `carriesRtlText(pg)` | 041122 is not recorded as RTL in the repo — **not stated**; the second conjunct is decisive anyway: `googleOverTw = 17983 > EVEN_SHAVE_MAX_TW 1200` → **false** |
| squeeze | 3031 | `writtenTw 28894 > 16836` | **true — fires, `f = 16836/28894 = 0.583`** |
| `shaveToFit` | 3178 | `writtenTw > 16836 − 400` | fires only if the squeeze left the page over |

Every gate that could pay the engine's own 5 831-twip Google excess is false. The two that fire —
G2 and the squeeze ladder — act on the rewrite's own sum, not on `googleExtraTwSeen`, and the
squeeze's `keepAuto` (`:3055-3056`) calibrates `f` on `bestWritten = 28894`, not on `needTw`.

---

## 2. Exactly which condition is false on 041122 page 1, and why

### 2.1 The false condition

**`pinnedOnlyRewrite`, `:2592`: `writtenTw + googleExtraTwSeen <= pageBudgetTw` → `22667 <= 16836`
→ false.**

It is false because the page's exact sum already sits 94 tw *under* the sheet while the engine's own
model of Google puts it 5 831 tw *over* it. The condition asks for both to fit, and by construction
only the second is the reason the rewrite exists. On this page the two numbers disagree by the whole
of `googleExtraTwSeen`.

The consequence is the one the brief's own note guesses at. The rewrite is **not** abandoned — not
because `autoTw <= writtenTw` (28 894 > 16 742), but because `pinnedOnlyRewrite` is false *first*, so
the test is never reached. `writtenTw = autoTw` (`:2803`) then makes the page's height 28 894 tw, and
from that point on:

* `AUTOSLACK`'s dose is negative (`:2861`, −12 058);
* `OWEDRESIDUE`'s residue is 17 983+ against a 1 531 cap (`:2929`);
* `BODYGAP`'s judged slack is −17 983 (`:2956`);
* `EVENSHAVE`'s overrun is 17 983 against a 1 200 cap (`:3019`).

The rewrite's own inflation is **12 152 tw = 607.6 pt**, i.e. **2.05×** the 5 925 tw of Google excess
the rewrite was invoked to model, and **larger than the sheet's remaining 94 tw by a factor of 129**.
The brief records 862 paragraphs whose `w:spacing` carries `w:lineRule="exact"` with `w:line < 100`
and 2 653 `wp:anchor` drawings on the document; the repository does **not** state which of those the
12 152 tw is attributable to, and this audit does not guess. What the repository does state
(`FINDINGS/ARMMAP-…-17DEC-agent.md` §1.5) is that every one of the 2 653 shapes is `wp:anchor` with
`relativeFrom="page"`, so "they cost the flow model nothing" — the rewrite's inflation is therefore
in the line construct, not in the shapes.

### 2.2 The smallest general change to that condition

```java
2592   boolean pinnedOnlyRewrite = writtenTw <= pageBudgetTw;
```

**The rule it states:** *the abandon test applies to every rewrite of a page the exact model fits* —
not only to a page whose exact sum **and** the engine's Google excess both fit. It adds no constant,
names no document, and does not weaken the test itself (which is unchanged at `:2792`); it only
removes the `googleExtraTwSeen` term from the scope, which is the term that is false on every page
the rewrite exists for. Under the current definition `pinnedOnlyRewrite` can only be true on a page
whose Google excess is smaller than the page's own slack — a page the rewrite was not written for.

This is the smallest change that is a *rule*: one term, one line, no new threshold, and it is
checkable against the corpus by hashing `word/document.xml` (the repository's standard method).

### 2.3 What the change does not do

It is **inert on 041122 page 1.** With the scope flipped, the test reads
`autoTw 28894 <= writtenTw 16742` → false, so the rewrite is still kept and `writtenTw` is still
28 894. The page's rewrite raised the sum, so no form of the abandon test reaches it. **Any claim that
this change clears 041122 would be false**, and the audit says so rather than presenting the flip as
a fix.

The condition that actually binds on page 1 is `googleExtraTwSeen > pageBudgetTw` at `:2857` with
`autoSlackTw >= 0` at `:2861`; and even those, once satisfied, name a dose of `16836 − 28894 < 0` on
this page, so the smallest change that reaches page 1 has to be a change to how the rewrite's own sum
is *charged*, not to the scope of a shave. The repository has measured that class of change too
(§3.6, §3.7) and it does not move 041122's page count.

---

## 3. Every existing finding that refutes a change of this shape

Searched: `tools/p2w-bench/FINDINGS/` (1 014 files) for `googleExtraTw`, `autoSlackAll`,
`pinnedOnlyRewrite`, `AUTOPAGE`, `AUTOSLACK`, and the 52-of-244 figure. Seven findings bear on the
change; **all seven refuse it**, and two of them measure the exact two candidate changes this audit
identifies.

### 3.1 `THE-AUTOSLACK-CLAUSE-ASKS-FOR-A-PAGE-TALLER-THAN-THE-SHEET-14DEC-fixer.md` — the honest `AUTOSLACK` scope

Measured on engine `ee5a5b45773ee07f`, all 15 Google page-count refusals of that run, `-Dp2w.debugBudget=1`:

* the **largest per-page `extra` anywhere in the 15 is 12 863 tw** (`newspaper-2col-fullwidth-headline`);
  `extra > budget` fires on **0 of 15**. The arm has closed exactly one document in its life
  (`newsletter-3col-header-footer`).
* the honest scope `writtenTw + googleExtraTwSeen > pageBudgetTw` fires on **4 documents / 5 pages**
  and clears **2** in Google: `300_prescription_rx` 2→1, `59_landscape_mixed_portrait` 3→2.
* **blast radius: `word/document.xml` changes on 36 of 244 — 4 refused, 32 healthy.**
* no discriminator exists in the docx: pre-shave slack for refused pages is 158/172/523/594/649 tw
  and the healthy set "spans both sides of every refused value"; the source ink-bottom gap shows
  "19 healthy documents sit below 40 pt, inside the refused band".
* its own conclusion: "`googleExtraTw` over-estimates for healthy pages, which is why 32 of them are
  flagged here and render at the right page count."

### 3.2 `THE-AUTOSLACK-ARM-FIRES-ON-ONE-DOCUMENT-AND-FIXING-ITS-SCOPE-COSTS-THREE-15DEC-fixer.md` — Arm 1, the corrected scope

`writtenTw + googleExtraTwSeen > pageBudgetTw`, depth derived from the page's own debt:

* **34 of 244** `word/document.xml` change; full corpus pixel-measured on `221dfa9e2e13f840`;
* **three documents worse**: `newsletter-3col-header-footer` 6.31 → **90.37**,
  `57_centred_title_page_left_body_pages` 8.46 → **91.92**, `374_org_chart` 5.47 → **15.16**;
* the two refusals it was aimed at did not move (`300` 4.76 → 4.76, `59_landscape` 14.67 → 14.67);
* `rank.py` printed `REGRESSION: 3 document(s) worse than baseline`, `do not commit`. Patch kept at
  `PATCHES/15DEC-AUTOSLACK-SCOPE-AND-DEBT-REFUTED-ON-THE-PIXEL-LEG.patch`.

### 3.3 `AUTO-SLACK-ARM-CLEARS-TWO-GOOGLE-REFUSALS-AND-COSTS-EIGHT-DOCUMENTS-16DEC-fixer.md` — the `> 0` widening

The exact widening this audit's §2.3 points at (`googleExtraTwSeen > pageBudgetTw` → `> 0`):

* "the guard was replaced with the idiom the other two arms in the same method use
  (`googleExtraTwSeen > 0`)" — on `300_prescription_rx` it shaves 1 359 tw and the emitted gap goes
  7754 → 6395;
* **20 of 244** `.docx` change; **2 refusals cleared**; **8 documents worse on the LibreOffice leg**
  (e.g. `352_certificate_ornate_border` 6.32 → 8.21); `regress.py` refused it; the arm was reverted;
* its own summary table: "autoslack guard `> 0` — 2 cleared, 3 worse (Google), 8 worse (LibreOffice)
  — refused"; and the single-page variant: "2 cleared, 8 worse — refused".

### 3.4 `1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md` and the 52-of-244 figure

* `-Dp2w.autoSlackAll=1 -Dp2w.autoSlackTw=4000` → **50 of 244 documents change**, "forty-eight of
  those fifty are not Google-refused".
* The **52-of-244** figure is carried in the engine itself, at `DocxWriter.java:2840-2843`:
  *"Turning the whole arm on (autoSlackTw=4000 autoSlackAll=1) DOES clear this document … but it
  moves 52 of 244 documents to do it, and 51 of those are pages that fit today"* — and at
  `:2851-2853`: *"Every one of the 52 documents the wide arm moves carries gave>0 or grow=0 on its
  rewritten pages (measured this run, all 52, with -Dp2w.debugFlow=1)"*. The comment's source run is
  **not stated** by filename in the repository; the nearest measured finding is the 50-of-244 probe
  above, and the two numbers are the same probe at `autoSlackTw=4000` on two different engines. **A
  second, unrelated 52-of-244 exists** in the corpus — `15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-…-fixer.md`
  :111, "52 documents of 244 sit within 500 tw of their budget, 45 of them NOT refused" — and it must
  not be quoted as the blast radius.
* `59_landscape_mixed_portrait`'s 1 134 tw of growth is below the 1 500 floor, and paying it "cost the
  document one Google check (2 -> 3 failing) on a page Google already renders correctly" (`:2848-2851`).

### 3.5 `THE-ABANDON-TEST-COMPARES-TWO-DIFFERENTLY-BIASED-SUMS-13DEC-fixer.md` — the abandon test itself

This is the finding that owns the guard in §2. It measures a **stronger** version of the change —
keeping the rewrite only when the judged auto page fits and the judged exact page does not:

* full corpus, 244 documents, `word/document.xml` hashed: flag off = **244 identical**; flag on =
  **1 changed** (`eq-matrix-05`);
* LibreOffice leg: `share@5` **23.87 → 30.52**, `invent@5` 23.84 → 32.07, `max_pt` 40.80 → **75.84**;
* not landed: "the rewrite re-lays every line box on the page, and on a page carrying 19
  equation-fragment paragraphs of mixed size that moves ink up to 75.8 pt from where the source drew
  it";
* and its mechanism note is the reason a scope flip cannot be enough: the two sums the test compares
  "under-count Google by different amounts" (316 tw on the auto side, 4 560 tw on the exact side).

### 3.6 `17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md` — abandoning, measured

* Attempt A: `-Dp2w.abandon=0` on `eq-matrix-05` → **still 2 pages**, and *more* content on the
  spilled sheet (p2 ink bottom 205.5 → **386.0** pt). "**The abandon rule was correct here. Refuted.**"
* Attempt B, unscoped Google charge: **`041122` 12 → 14 pages**, `Prakashan` 12 → 19 — i.e. making the
  engine act harder on its Google model makes **this very document worse**, not better.

### 3.7 `17DEC-THE-MODEL-IS-SHORT-ON-ITS-OWN-REFUSED-PAGES-7-LEFT-17DEC-fixer.md` — charging the model

Charging text-box content into `googleExtraTw` so the model is less short: on `eq-matrix-05` `extra`
goes 4 560 → 12 960 and the rewrite "fires and is kept", and **the page count does not move**; on
041122 the LibreOffice leg reads `0.00` change. A bigger or more honest Google model does not change
the outcome, because the binding constraint is what the construct does to the page, not the size of
the charge.

### 3.8 Two further refusals of the whole family, quoted for completeness

* `FINDINGS/DEAD-GATES-AUDIT-20-MORE-BEYOND-THE-KNOWN-SIX-14DEC-explore.md` §5.4: `judgedSlackTw`
  omits `cellUnpaidTw` and `pinnedOnlyRewrite` "is computed with the same two terms. One term, three
  arms" — so a scope change to one arm silently moves two others.
* `FINDINGS/FIVE-GOOGLE-REFUSALS-17DEC-census-dose-and-two-refutations-agent.md` §4: a scope of
  `overTw > 0` reaches **3 pages in 240** documents (`041122` p7 overTw=1, `Fillable` p7 overTw=1,
  `itr` p1 overTw=183), and **4 of the 5 refusals have `overTw <= 0` on every page** — "the writer's
  sum and Google's layout are two different numbers and the four remaining refusals live in the gap
  between them." §3 of the same finding refutes the carrier-line hypothesis corpus-wide (five
  non-refused documents carry a larger carrier deficit than `eq-matrix-05`).

### 3.9 Verdict on the corpus

**Yes — the corpus refutes the change.** Every widening of the Google-excess scope on record has been
built, hashed over all 244 and refused on a measured cost: 36/244, 34/244 with three documents
destroyed, 20/244 with eight worse, 50–52/244 with ~48–51 healthy. The two loosenings of the abandon
guard on record are refused as well: `abandonJudged` (1/244 changed, `share@5` 23.87 → 30.52) and
`p2w.abandon=0` (`eq-matrix-05` still 2 pages, more ink spilled). No finding in the repository
records a scope change of this shape that cleared more refusals than it cost.

---

## 4. Facts this audit could not establish from the repository ("not stated")

* `cellGrowTw` / `cellPinnedTw` / `gaveTw` for **041122 page 1** — so G3, G4, G5 and the third
  conjunct of G6 are undetermined here. Only the `AUTOPAGE` line, which prints after them, is given.
* Whether `carriesRtlText(pg)` is true on 041122 page 1. No finding records RTL text in the document,
  but no finding records its absence either; G10 is false on its second conjunct regardless.
* What the 12 152 tw of rewrite inflation on page 1 is attributable to. The repository records the
  counts (862 exact-line paragraphs with `w:line < 100`; 2 653 `wp:anchor`) but no attribution.
* The finding file that produced the 52-of-244 figure in the `:2841-2843` comment. The nearest
  measured record is the 50-of-244 probe in `1531-IS-NOT-THE-BOUNDARY-…-14DEC-fixer.md`.
* Whether a change to `pinnedOnlyRewrite` alone has ever been built and hashed over the corpus. The
  repository records the *stronger* `abandonJudged` arm and `-Dp2w.abandon=0`, not the one-line scope
  flip — so the flip's blast radius is **not stated**, and this audit does not estimate it.

---

## 5. What a next run should not re-derive

1. The `AUTOSLACK` scope `googleExtraTwSeen > pageBudgetTw` is false on 041122 page 1 (5 925 vs
   16 836) and on 14 of the 15 refusals of 14 Dec; that is measured, not inferred (§3.1).
2. Widening it to `> 0`, or to `writtenTw + googleExtraTwSeen > pageBudgetTw`, is measured and
   refused three separate times with three different blast radii (§3.1–§3.3).
3. The abandon test is scoped by `pinnedOnlyRewrite`, which is false on any page whose Google excess
   alone exceeds the sheet — i.e. on every page the rewrite exists for. That is this audit's finding,
   and it is a one-line statement at `:2592`.
4. Loosening the abandon test does not clear a refusal on the one document it was measured on (§3.5,
   §3.6).
5. 041122's spilling sheet is s8, not page 1 (§0, ARMMAP §1.5), so no arm scoped on page 1 can clear
   the document.
