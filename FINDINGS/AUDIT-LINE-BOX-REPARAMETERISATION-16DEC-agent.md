# Audit — the line-box re-parameterisation claim (16 Dec, `7cef7b3b4a2da27c`)

Read-only. Repo cloned at `--depth 1`, engine tree unmodified, nothing built, nothing committed.
Every line number below is from `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` in the
cloned tree unless a file is named.

The change under audit (as described by the finding, **not present in the tree** — `grep -rn lineBox`
finds the property only in `FINDINGS/`, `tools/p2w-bench/REPORT.md` and `LAST-MESSAGE.md`): in
`spacing()`, the `!auto` branch (signature `:285`, branch opens `:286`, current `exact` return
`:305-307`), when `lineTw < round(1.18*size*20)` and `beforeTw >= round(1.18*size*20) - lineTw`,
emit `before' = beforeTw - (natural - lineTw)`, `line' = natural`, `lineRule="exact"`.

The four `spacing()` call sites are `:5894` (`flowRow`), `:6853` (`flowFromBox`), `:10060` (simple
cell), `:10365` (`cellParaXml`). With the default `-Dp2w.lineRule=exact`, `LINE_MODE = 0`, so
`autoFlowLines()` and `autoCellBoxes()` are both false and **all four sites pass `auto = false`** —
the gate fires on flow lines and on table cells alike.

---

## 1. Call sites — REFUTED

The identity `before' + line' = before + line` cannot fail arithmetically at any call site: it is
computed from the two arguments the site just passed in. It fails as a *layout* invariant in three
places.

**(a) Post-emission rewriters read `w:before` alone.** `spacing()` is the last step of the page; the
page string is then rewritten by five functions that take twips out of `w:before` and never out of
`w:line`:

| function | definition | called |
|---|---|---|
| `shaveToFit` | `:982`, scans `BEFORE` only at `:998` | `:2919`, `:3021` |
| `shaveEvenly` | `:1045`, scans `BEFORE` only at `:1061`, per-gap cap `:1081-1086` | `:2754` |
| `shaveLastGap` | `:1323` | `:2523`, `:2903` |
| `shaveLastBodyGap` | `:1359` | `:2714` |
| `shaveGapThatCanPay` | `:1480` | `:2574`, `:2670` |

The arm reduces every firing paragraph's `w:before` by Δ and puts Δ into `w:line`. The page's total
is unchanged, but the *pool these five draw on* shrinks by ΣΔ. A page HEAD brought onto the paper by
shaving S twips is left `S − pool_arm` twips over when the shave was gap-limited. `shaveEvenly` is
worse: its cap is `Σ min(v, 128)` (`:1081-1086`) and it returns 0 when `cap < excessTw`, so a Δ of
189 tw at 8.5 pt can turn a shave that fired at HEAD into a no-op. Both renderers see the shaved
bytes, so this is a page break in Google *and* LibreOffice.

**(b) `foldTopGapIntoMargin` (`:3320`, called at `:3049` for every one-page source, guard `:3048`)
converts `w:before` into a page margin.** Regex `w:before="([1-9]\d*)"` at `:3332`, zeroed at `:3346`.
Under the engine's own baseline model (`LINE_BASE = 0.8f`, `:401`; "the space from the box top to the
baseline is `LINE_BASE * box`", `:398-400`) the folded first baseline is `margin + 0.8*box`; the arm
makes the margin `before − Δ` and the box `line + Δ`, so the first baseline moves by
`(1 − LINE_BASE)·Δ = 0.2Δ` — 1.89 pt at 8.5 pt type, 2.35 pt at 10.5 pt. The `before + line` identity
is preserved in the bytes and the layout still moves, because a margin is not multiplied by 1 in the
advance the way `w:before` is. Second failure at the same site: if `before'` lands on exactly `0`,
`:3332`'s `[1-9]\d*` does not match and the fold silently does not fire.

**(c) `resync` (`:6305`) reads the pre-change arguments, not the emitted bytes.** Its own comment
says so (`:6307-6309`), and the formula at `:6325` is
`y = topPt + beforeTw/20 + LINE_BASE*(lineTw/20)` — which is **not** invariant under the arm: it
moves by `(LINE_BASE − 1)Δ = −0.2Δ`. `ctx.flowBoxPt = lineTw/20` (`:6327`) records the pre-change box
too, and that value is read back at `:5772` and `:6796`.

**(d) Where `before` is not the paragraph's own `w:before`.** All in the cell paths, which the `!auto`
branch reaches:

* `:9900` — `cellBeforeTw = rowHeightTw - cellBoxTw;` a **row fill**, guarded by
  `deficitTw <= MAX_FILL_TW` (`:9897`).
* `:9775-9776` — `cellBeforeTw = Math.max(0, Math.round(LINE_BASE * (rowLineTw - cellBoxTw)));` a
  derived placement, and the comment at `:9769-9775` states exactly why it is not `rowLineTw - box`.
* `:9761-9762` — `cellBeforeTw = Math.max(0, Math.min(beforeTw, capTw));` clamped to the row.
* `:10032-10044` — `beforeTwA[q]` shaved to pay `wrapDeficitTw`.
* flow path: `fitPage` returns a reduced gap at `:1612`, `:1626`, `:1644`; `place()`/`flowRow` clamp
  the page-top gap with `firstGapCapTw` (`:6771`, `:5683`).

In every one of those the arithmetic identity still holds on the reduced pair; what does not hold is
the premise that `before` is a gap the page drew above the line, which the arm then "pays" out of.
In the cell paths the row's own height ledger (`deficitTw` `:9853`, `:10153`, `:10158`) is computed
from the *pre-change* pair, so the arm moves text inside a row whose declared height it never touches.

Also note: no `w:contextualSpacing` is written anywhere (grep: zero hits), and every `spacing()`
branch writes `w:after="0"` in the same element (`:302`, `:306`, `:354`), so the `w:after` /
contextual-spacing worry does not arise. And the finding's §2 statement that "the engine writes a flow
line as … `w:line = hairline`" is true for `flowRow` (`:5674`) and `flowFromBox` (`:6609`) but **not**
for cells, where the box is `rowLineTw` / `paraBoxTw` (`:9714-9721`, `:10316`).

## 2. Height accounting — CONFIRMED (and the arm is invisible to it)

* `writtenTw` is `spacingTw(pg)` (`:2333`, re-read after every shave at `:2828`, `:2905`, `:2920`,
  `:3023`), and `spacingTw` (`:694`) sums `BEFORE` and `LINE` at depth 0 from the **emitted bytes**
  (`:724-731`). Total invariant ⇒ `writtenTw` is unchanged by the arm.
* `ctx.flowTw` is written by `fitPage` (`:1613-1645`) from the **arguments**, which are pre-change.
* `ctx.googleExtraTw` is `googleLineExcessTw(size)` at `:5887`, `:6851`, `:10045`, `:10156`, and
  `googleLineExcessTw` (`:6195-6198`) is `(1.18*size − hairlinePt(size)) * 20` — a function of
  `size` and `hairlinePt` alone. **It never reads the emitted `w:line`, and it never reads `lineTw`.**
  So the arm's whole point — the emitted box is now the box Google lays — is not credited anywhere:
  `writtenTw + googleExtraTwSeen` (`:2391`, `:2431`, `:2711`, `:2752`) still carries 1.111 em of
  excess per line that the arm has just removed. `fitPage` therefore behaves exactly as at HEAD,
  which is the conservative direction, but it also means every branch keyed on the Google excess
  still fires on pages the arm has already fixed.
* Branches that compare `lineTw` alone, all of which see the pre-change value: `fitPage` `:1612`
  (`room - lineTw`), `:1621` (`beforeTw + lineTw <= room`, the pair), `:1628` (`lineTw <= room`),
  `:1631` (`room >= ascent`), `:1644`; `ZERO_GAP_ANCHOR` `:5764-5765` and `:6784-6785`
  (`landY = topNow + LINE_BASE * lineTw/20`); `resync` `:6325-6327`.
* `fitPage` step 2 (`:1633-1637`) can return `room` as the box, shorter than the hairline. The gate's
  first condition still holds there but `beforeTw` is 0, so the arm does not fire — one place the
  construct correctly declines.

## 3. LibreOffice's exact baseline — REFUTED (`line - descent` is not the model)

The repository's stated and measured model is **`baseline = box top + LINE_BASE * box`** with
`LINE_BASE = 0.8f`:

> "A one-paragraph probe with zero margins was rendered through LibreOffice at seven box heights and
> four faces … in every case `boxHeight - baselineY` came to 0.2 of the box … The ratio does not
> follow the font size or the face; it follows the box." — `DocxWriter.java:394-400`

The repository has already measured the transform the arm performs, at the row level, and it moved
text:

> "The baseline inside a box sits LINE_BASE of the box below its top, and the old pair
> (before=0, box=rowLineTw) put it at LINE_BASE * rowLineTw … Keep that foot:
> `before = LINE_BASE * (rowLineTw - box)`, so `before + LINE_BASE * box = LINE_BASE * rowLineTw`,
> unchanged. **Writing `before = rowLineTw - box` instead moved every cell 0.2 * row pitch lower and
> 18_median_dy went 64 -> 100 documents.**" — `DocxWriter.java:9769-9775`

`before = rowLineTw - box` is precisely the arm's invariant (`before + box` constant). So the one
place in the repository where this exact algebra was tried, it was measured, and it lost 36 documents
on the LibreOffice pixel leg. The formula `line - descent` appears **only** in the finding under audit
(§2, line 56) and nowhere else in the repository.

What the two other measurements say, and why they do not rescue it:

* `FINDINGS/18-displacement-DOMINANT-SUBCAUSE-27NOV-agent.md:157` — `boxbase.py` read the baseline
  under a **hairline** box at "0.292–0.331 em, mean 0.312, n=19 — flat across 8, 9, 10, 10.5, 11 and
  12 pt type … at the face's own descent, not at a fraction of a box that is 1/16 of the em". `line -
  descent` at a 0.069 em box is *negative*, so the formula is not merely unmeasured, it is impossible.
* `FINDINGS/09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-GOOGLE-REFUTED-ON-LO-fixer.md` — the same
  construct (box at 1.18 em, difference out of `w:before`) measured over the full corpus:
  "documents worse **107** … net share5 **+983.1**" (Arm A) and "documents worse **100** … net share5
  **+749.4**" (Arm B), with the conclusion "LibreOffice's baseline inside an `exact` box is not at
  `LINE_BASE * line` … A box of 1.18 em moves each baseline down inside its own box by an amount the
  model does not describe, and it does so on every line."

Quantitatively, under the engine's own model the arm's LibreOffice error is
`(1 − LINE_BASE)·Δ = 0.2Δ` per line and **does not accumulate** — the Δ cancels out of the advance
`0.2·line_above + before + 0.8·line` whenever the line above and the line itself are both
re-parameterised, so what is left is a single shift of the first affected baseline by 0.2Δ, i.e.
1.89 pt at 8.5 pt type and 2.35 pt at 10.5 pt. That is under the 5 px the displacement check
resolves, which is exactly why the finding's 6-of-6 pixel screen read "same" while the claim as
written ("the baseline stays where it was") is false.

## 4. Google's charge for a sub-natural `w:line` exact — REFUTED for the `HAIRLINE_EM` formula

Every place in the repository that records a measurement of this construct:

| where | what it records |
|---|---|
| `DocxWriter.java:184-192` | `GOOGLE_LINE_EM = 1.18f`; "Measured on 41_coloured_headings_white_bg … a 13 pt run's glyph box is 61.9..77.2, i.e. 15.3 pt = 1.18 em" (flow line) |
| `DocxWriter.java:196-228` | `HAIRLINE_EM`: "Google advances by `w:before + max((w:line/240) * lineHeight(face, size), 0.069 * size)`", with `calibrate.py` face ratios 0.9583…1.277 |
| `DocxWriter.java:6190-6198` | `googleLineExcessTw`: "Google lays `before + 1.18 em`" |
| `DocxWriter.java:1108-1116` | `carriesRtlText`: 77_arabic_rtl_document "laid by Google at **1.73 em**" (Noto Naskh Arabic) |
| `tools/p2w-bench/FINDINGS/GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md`, Method + §1 | "Google lays a line for a face at size *s* as **1.15 x s** points … 8.5 pt cells declare `w:line=156 exact` (7.8 pt) and `w:before=156`, and Google's rows measure **17.574 pt = 7.8 + 1.15 x 8.5**" (table cells) |
| `FINDINGS/THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md` | 370_offer_letter, sz=21 half-points (10.5 pt), `w:line="13"` exact: "that box is **1.18 em** — 12.4 pt"; +10.5 pt per line measured against a predicted 11.74 |
| `FINDINGS/16DEC-THREE-CANDIDATE-RULES-MEASURED-AND-REFUTED-agent.md:63-110` | "`w:line="13" exact` lays 0.65 pt in LibreOffice and **12.98 pt** in Google at 11 pt" (1.18 em) |

The `HAIRLINE_EM` formula is refuted by the price-list row: `(156/240) × 1.15 × 8.5 = 6.35 pt`,
against a measured row advance of 17.574 − 7.8 = **9.775 pt** on the grown rows and 15.750 − 7.8 =
**7.95 pt** on the rows that did not grow. Neither is 6.35. So Google is not charging
`(line/240)·r·size` with a 0.069 em floor; it is charging something between the declared box and one
natural line, and on most rows of that table it charges the declared box.

`GOOGLE_LINE_EM` survives only as an **upper bound and a direction**, and its constant is wrong in
both constructs: 1.18 em is a flow-line number, while the cell measurement is 1.15 em — and the
finding's own §2 quotes 9.775 pt for a 7.8 pt box, which is 1.15 em, not the 1.18 em it ships.

The two models **can** both be true for different constructs, and the repository says so in two
separate places: cells are governed by the row (`FINDINGS/GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC-fixer.md`,
cited at `FINDINGS/REFUSAL-MAP-OF-THE-15-GOOGLE-REFUSALS-15DEC-agent.md:198`: "cell box is not the
lever: Google and LO charge the same cell row height (r ≈ 1.10–1.29, `GOOGLE_LINE_EM` 1.18 is
correct)") and `FINDINGS/THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md:22-37` argues the
1.18 em charge "has nothing to attach to" inside a column. But the cell case is not uniform either:
in the price list, 16 of 38 rows grew by one line and 22 did not.

## What would settle the open points

1. **LibreOffice baseline at a 1.18 em exact box.** Render one paragraph at two box heights
   (hairline vs `1.18*size*20` twips) with the same `before + line`, in the same LibreOffice, and read
   the baseline off both renders — the `boxbase.py` probe
   (`18-displacement-DOMINANT-SUBCAUSE-27NOV`) extended from 0.069 em to 1.18 em.
2. **The shave interaction.** Convert a document whose page is gap-limited for `shaveToFit` /
   `shaveEvenly`, with and without the arm, and compare `SHAVE over=… left=…` (`:2920-2923`) and the
   rendered page count.
3. **Google's cell charge.** A one-row probe at seven `w:line` exact values below 1.18 em, the way
   `GOOGLE_LINE_EM` was measured — the repository asks for this at
   `FINDINGS/WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md:87` and has not run it.
