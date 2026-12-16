# UNTRIED PAGE-COUNT ARMS vs THE NINE CURRENT GOOGLE REFUSALS — ranked, with the cheapest refuting measurement

Read-only. Engine in tree `7cef7b3b4a2da27c`, 16 Dec. Google refuses 9, LibreOffice refuses 0,
Google clean 13, LibreOffice clean 68, corpus 244 with `416_many_tiny_pages` exempt. Nothing was
built, converted, committed or pushed by this run; every number below is quoted from the file named
beside it and every figure the repository does not state is written **not stated**.

Ranking metric: **expected NEW documents moved off the refusal list, per minute of measurement.**
"New" means not already cleared by a construct the repository has proven (300_prescription_rx,
price-list-right-aligned-amounts and script-devanagari-heavy-08 are each already cleared by at least
one proven construct — the hand `w:before` clamp, `pitchinline`, the auto construct or the line-box
arm — so an arm that only re-clears them scores zero new).

---

## 1. The table

| # | arm (untried against these nine as they stand) | which of the nine it could clear, and why | cheapest first measurement (tool + command) | documents changed | finding that makes it plausible | new clears / min (est) |
|--:|:--|:--|:--|:--|:--|--:|
| 1 | **A1 — an anchor-only carrier paragraph gets no line box**: write the 35 body paragraphs of `eq-matrix-05` that contain nothing but a `wp:anchor` as one paragraph (or into `ctx.shapeCarrier`, `DocxWriter.java:5036-5055`), so Google has no line to lay on top of them | **eq-matrix-05** (1→2). Deficit **10,621 tw = 531.06 pt**; the spilling element is 35 paragraphs each `w:line="1" w:lineRule="exact"` whose anchor carries the equation, and Google lays **13.3–23.0 pt each** where the model charges 1 twip for the lot. No other refusal has a carrier of that weight (041122/Fillable carry 157/193 one-twip carriers spread over 9 pages) | 1) no build, no upload: `python3 tools/p2w-bench/gink.py --suffix <s> --stems eq-matrix-05` on a fresh export to read Google's per-page ink against the declared boxes; 2) hand-merge the 35 carriers in the existing `.docx` (`unzip -p /scratch/work/p2w/out/eq-matrix-05.docx word/document.xml \| grep -c 'w:line="1" w:lineRule="exact"'` = 35), one `upload` → `python3 tools/p2w-bench/gpage-local.py --tag eqmerge --s3key <key>`. **Refuted if still 2 pages** | not stated (corpus-wide count of anchor-only carriers is not recorded; per-document 157 / 193 / 35 / 37 are) | `THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS…-16DEC-relay.md` §2.3; `FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` §2.3 | 0.05 |
| 2 | **A2 — the absolute-gap cap, built as a rule**: a body-level `w:before` that would cross the sheet is written as the room that is left (`written = max(0, min(gap, room − lineTw))`). Never built as written; the two engine variants that shipped were different rules (see §2) | **330_cad_drawing_sheet** (1→2): needs **60.10 pt**, its empty-paragraph gap is `w:before="2015"` (100.75 pt) in front of the 4-row title block, and the measured dose is **1,900 tw → 1 page** (1,000 and 1,500 both stay at 2). Also re-confirms 300 (1371→205), price-list (1898→879) and script-dev (358→180), all proven by hand — **new documents: 1** | build the cap, then `python3 tools/p2w-bench/corpus-convert.py --force -j 6` and `python3 tools/p2w-bench/grestamp.py --prove <head> <arm>`; then one Drive round trip `python3 tools/p2w-bench/gpage-local.py --tag gapcap330 --s3key <key>`. **Refuted if 330's gap is written unchanged, or the render is still 2** | not stated (spec only; the two engine variants that shipped changed 16 of 244 and 6 of 244) | `THE-ABSOLUTE-GAP-SHAVE-ARM-SPEC-16DEC-relay.md` §1; `THE-SIX-SINGLE-SHEET-OVERFLOWS…` §3; `THE-JUDGED-OVERRUN-SHAVE…-16DEC-fixer.md` §3 (dose sweep) | 0.024 |
| 3 | **A3 — `-Dp2w.lineBox=1` on the three multi-sheet forms**. The property is **not in the tree** (`grep -c lineBox DocxWriter.java` = 0); it was measured only on script-dev, price-list and itr | **041122 (9→12), Fillable (9→12), Prakashan (10→12)** — up to **3 documents, 8 refusal-pages**. Their overflow is the **body-level hairline box**: 209 / 212 / 394 paragraphs written `w:line="1" w:lineRule="exact"` under 1 pt runs, and Google does not implement `exact`. The arm is the only construct aimed at that box | re-apply the two-line `spacing()` change, then `P2W_PROPS="-Dp2w.lineBox=1" python3 tools/p2w-bench/variant-convert.py /scratch/work/arm-lb/out`, 3 `upload`s, `python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys.json`. **Refuted if all three still read 12 / 12 / 12** | **112 of 244** for the arm as measured; whether the three forms are inside that 112 is **not stated** | `THE-LINE-BOX-REPARAMETERISATION…-16DEC-relay.md` §2-4; `FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` §4 | 0.02 |
| 4 | **A4 — charge the hairline at Google's 1.18 em inside the table/cell path too**. The fitPage-only form is refuted (0 of 9, because the lines are in cells); the cell form was named and not built | Plausibly the three forms and script-dev (21 of its 32 hairlines sit in one 7-row table). Model-only charge, so it can only move a gap — **unproven by any render** | build, `python3 tools/p2w-bench/corpus-convert.py --force -j 6`, `python3 tools/p2w-bench/grestamp.py --prove …`. **Refuted if 0 of the nine's bodies change** (the fitPage-only form changed 31 of 244 and 0 of 9) | 31 of 244 for the refuted fitPage-only form; cell form **not stated** | `16DEC-THREE-CANDIDATE-RULES-MEASURED-AND-REFUTED-agent.md` §2 | ≤0.01 |
| 5 | **A5 — scoped `pitchinline`**: apply the fold only on a page whose `written + extra + pinned` crosses `pageBudgetTw` (the predicate the writer already prints under `-Dp2w.debugBudget=1`) | price-list and script-dev (2 of 9 unscoped, measured) — **both already cleared**, so 0 new | build the scope, `corpus-convert.py --force -j 6`, `python3 tools/p2w-bench/score-slice.py` (~43 min), `python3 tools/p2w-bench/regress.py --check` | 168 of 244 unscoped (measured); scoped **not stated** | `16DEC-THE-GATE-EXCUSED-235-DOCUMENTS…-16DEC-fixer.md` §2 | 0 |
| 6 | **A6 — U5: charge the face's own line height per RUN, not per paragraph** (`googleLineExcessTw` `:5824`, inside `flowFromBox`'s run loop) | script-dev only (needs > 425 tw; `LEADDBG` measures Noto Serif Devanagari at 1.555 em against the 1.18 constant) — **already cleared**, so 0 new | **no render**: one conversion with `-Dp2w.debugFlow=1` and read the judged height; if it does not cross 16,836 the trigger never fires | not stated | `16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED…` §(b′) U5 | 0 |
| 7 | **A7 — measure the corpus's real faces into `loFaceEm` and lift gate 1** (`loAutoDeficitTw` `:876`; the table carries six faces) | **none alone** — it is the only term that can make the model's room truthful, and the model's room is what every gap clamp sizes against. Eight of the nine name no face the table carries (Effra, DejaVuSans, CM10/CMSY10, Noto-Sans/Noto-Serif, Arial); 300 also fails gate 1 (`w:line="477"` is not `< 120`) | build, `corpus-convert.py --force -j 6`, then `-Dp2w.debugFlow=1` on the nine and look for a non-zero `loAutoDeficit`. **Refuted if it still prints zero on all nine** | not stated (the finding says it touches the page height of every document in the corpus) | `16DEC-THE-DOSE-IS-THE-DRIFT-AND-THE-HEIGHT-ARM-IS-BLIND-TO-ALL-NINE-16DEC-fixer.md` §2, §4 | 0 |
| 8 | **A8 — U6: scope the auto path's page-first correction** (`DocxWriter.java:302`, `LINE_BASE` `:364`) | **none directly**; it is the pixel-leg cost that blocks the auto construct (+12.37 share5 on `316_contract_with_schedules`, −35 on the Indic pair) | `python3 tools/p2w-bench/screen.py --docs "316_contract_with_schedules,script-devanagari-heavy-08"` — two documents, no Drive round trip | not stated | `16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED…` §(b′) U6 | 0 |

**Where the nine actually stand (measured, quoted).** Deficits in twips against Google's own layout:
`eq-matrix-05` 10,621 · `330_cad` 1,202 · `300` 1,166 · `price-list-right` 1,018 · `itr` 551 ·
`script-dev` 117. The three forms are +3 / +3 / +2 sheets with no single deficit number (their pages
are written at 99.4–100.5 % of a 16,836-tw budget). Source:
`THE-SIX-SINGLE-SHEET-OVERFLOWS…-16DEC-relay.md` §1, `FINDING-MULTIPAGE-OVERFLOW…` §1.

**One of the nine no untried arm reaches: `itr-computation-with-slab-table`.** It needs 551 tw
(27.56 pt), its spill is a row set (rows 7–8, `w:trHeight 343/233 hRule="atLeast"`), the row-height
family is closed on both renderers (§2), it has no top-level gap of 1,500 tw or more, and its
trailing empty paragraph is worth 2.25 pt. No arm in the repository can reach it; the honest state is
a hard tail.

---

## 2. What the existing findings have already CLOSED — do not re-propose

| closed arm | the number that closes it | file |
|:--|:--|:--|
| top-margin fold / unfold (smaller `w:top`) | 0 of 6 cleared; Google charges the gap as margin and as space-before alike | `THE-JUDGED-OVERRUN-SHAVE…-16DEC-fixer.md` §2 |
| `-Dp2w.autoSlackTw=4000`, `autoSlackAll`, the 1531 constant | fires on none of the nine on this engine (byte-identical bodies); 1531 is not a boundary (300 and 59 need 4000) | `THE-LINE-BOX-REPARAMETERISATION…` §1; `1531-IS-NOT-THE-BOUNDARY…-14DEC-fixer.md` |
| any gate or ceiling on `exact + googleExtraTwSeen` | eq-matrix refused 3,829 tw **under** budget while `62_two_col_newsletter` is clean 6,360 tw **over**; and the ceiling is not a gate — price-list's 428 sits between 299 and 443, both clean | `THE-LINE-BOX-REPARAMETERISATION…` §1; `THE-CEILING-ON-THE-JUDGED-OVERRUN-IS-NOT-A-GATE-16DEC-relay.md` §3 |
| the row-height family, all three values (`atLeast`, `exact`, the one-bucket rung) | blanket `exact` clips 4 of 9 in LibreOffice; narrowed `exact` leaves Google 9→9 and makes three worse (12→14, 12→14, 12→19); Google lays any declaration one 0.75 pt bucket **above** it | `ROW-HEIGHT-EXACT-16DEC-fixer.md` §3-5a |
| the auto construct (`lineRule=auto` + `autoBox=advance` + `autoFirst=0` + `autoScope=single`) | clears 3 of 9 in Google (300, price-list, script-dev) but moves the LibreOffice baseline on **24 of 24** sampled documents, worst line 64.20 pt | `THE-AUTO-CONSTRUCT-CLEARS-THREE…-16DEC-fixer.md` §1-2 |
| unscoped `-Dp2w.pitchinline=1` | clears 2 of 6 in Google, 101 of 243 lost on the pixel leg, and it turns 041122 and Fillable into **new LibreOffice refusals** (9→10) | `16DEC-THE-GATE-EXCUSED-235-DOCUMENTS…-16DEC-fixer.md` §2 |
| the `w:before` clamp as the engine wrote it (`googleGapClamp`, the debt-gap clamp) | built, 16 of 244 bodies changed (≤8 by the arm), **0 of 9 refusals changed** — the model thinks the gap fits | `THE-GOOGLE-DEBT-GAP-CLAMP-CANNOT-REACH-A-REWRITTEN-PAGE-16DEC-fixer.md` §2 |
| the judged-overrun shave out of `shaveGapThatCanPay` | clears 300 and price-list, changes **47** documents, 44 of them clean, ink moved up to 9,409 tw; no gate separates them | `THE-JUDGED-OVERRUN-SHAVE…-16DEC-fixer.md` §3-4 |
| the same shave out of `shaveLastBodyGap` | clears price-list, blast radius 7, but `regress.py --check` refused it (11_stamp 5→6, 62 0→1) | same, §5 |
| `judgedShaveMax` at any ceiling (open, 500) | 10 / 6 documents changed, reaches **one** of the nine, at the cost of five clean documents' ink | `THE-CEILING-ON-THE-JUDGED-OVERRUN…` §2-4 |
| the combined in-column fix + shave (fixer §8) | refuted on arm 5's committed byte list: `62` is not in it, so the fix cannot rescue it | `THE-CEILING-ON-THE-JUDGED-OVERRUN…` §5 |
| arm 5, `!ctx.inColumn` on both charge sites | built, 5 of 244 changed, **not one a page-count refusal** | `THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md` |
| U1 picture band charged twice | **landed** 15 Dec (`PICBAND_MIN_FRAC`, `f09111520`), 2→1 both renderers | `16DEC-PAGE-COUNT-ARMS…` §(b′) U1 |
| U4 spacer-split ledger | refuted: 19 of 244 changed, **0 of 15 cleared**, share@5 identical | `16DEC-THE-SPACER-SPLIT-IS-LOAD-BEARING…-relay.md` |
| U8 `BREAK_WHEN_UNFITTABLE` | unreachable: flipped true, 244 converted, **0 of 244 bodies changed** | `THE-CELL-IS-THE-CHARGE…-16DEC-relay.md` §4 |
| U2 — 401 full-sheet background as cell shading | its document is **no longer one of the nine**: `401_trifold_brochure` was cleared 16 Dec by the cell-anchor hoist (15→14) | `THE-CELL-IS-THE-CHARGE…` §3 |
| U3 — one shape per drawn path | refuted by arithmetic and by render: anchors cannot pay any of the surplus sheets even at one line each (best case price-list reaches 41 % of a sheet); all drawings stripped takes 041122 only 12→11; 2,653 inlined → 36 sheets | `THE-CELL-IS-THE-CHARGE…` §4; `16DEC-PAGE-COUNT-ARMS…` arm #50 |
| the merged-cell-block wrap-width fix on the two account forms | built: table 1,084.2 → 855.6 pt, deficit 242 → 13.6 pt, **still 10 pages** | `THE-TWO-ACCOUNT-FORMS-CARRY-A-SURPLUS-SHEET…-15DEC-agent.md` |
| `cellWrapLines` / the `cellLinesIn` wrap charge | inert at the 3.0 gate (0 of 244); the wrap charge clears 1 refusal and costs one document 2.05 → 22.62 | `16DEC-PAGE-COUNT-ARMS…` §(a) arms #42-43 |
| "budget the band, not the sheet" | refuted before build: every `w:pgMar` is 0, so the band **is** the sheet; the "`w:top` = 264…1649" is the first paragraph's `w:before` | `16DEC-THREE-CANDIDATE-RULES…-agent.md` §1 |
| `clipToPaper`, `fitreserve` 300/700/1200, per-family `atLeast` lead, `keepauto=0` | 0 cleared each; fitreserve measured 0 of 9 and 2 worse; `keepauto=0` takes 041122 12→19 | `16DEC-PAGE-COUNT-ARMS…` §(a); `16DEC-THE-GATE-EXCUSED…` §3 |
| the line-box re-parameterisation itself | **not untried — it is the live arm**: 2 of 3 cleared, 6 of 6 pixel screen, 112 of 244 changed, not landed for want of the 43-minute `score-slice.py` corpus pass. What is missing is a corpus pass, not a clearing measurement | `THE-LINE-BOX-REPARAMETERISATION…-16DEC-relay.md` §5-6 |

---

## 3. Two arithmetic cautions on the two arms with the biggest payoff

1. **A3 (lineBox on the forms).** The arm moves `before' = before − (natural − line)` and
   `line' = natural`, so Google's advance falls from `before + natural` to `before + line` — a saving
   of `natural − line`. On these paragraphs the run is `w:sz=2` (1 pt) and `w:line="1"` (0.05 pt), so
   the saving is `1.18 − 0.05 ≈ 1.13 pt` per box: **≈ 236 pt over 041122's 209 body boxes, about
   0.28 of one sheet**, against a document that is 3 sheets over. The dose that reproduces Google's
   own 12 sheets in LibreOffice is **4.0–5.5 pt per box**. Both numbers are in the repository; the
   charge Google actually lays per hairline box is **not stated** anywhere. So the arm is cheap to
   test and may well clear nothing — it is ranked for payoff and cost, not for confidence.
2. **A2 (the gap cap).** The doses that clear 300, price-list and script-dev are proven by hand
   surgery, and 330's is measured by a dose sweep, but **no reserve reproduces all four** (the spec
   says so, and the two engine routes failed for exactly that reason). The cap must therefore be
   sized from the model's room, which on 330 is 158 tw of slack against a page Google overflows by
   60 pt — so on 330 the rule writes `0` and the shave is 100.75 pt, which is the measured dose. That
   is the one page where the rule and the measurement agree; on the other three the agreement is
   untested.

---

## 4. Not verified here

* Whether the three multi-sheet forms are inside the line-box arm's 112 changed documents.
* Google's per-hairline-box charge on the forms (the 4.0–5.5 pt is a LibreOffice calibration, not a
  measurement of Google).
* The corpus-wide count of anchor-only carrier paragraphs (A1's blast radius).
* Whether the three forms' Google count is 12/12/12 or 14/14/19 — two same-day runs disagree on
  byte-identical `document.xml`, and `16DEC-PAGE-COUNT-ARMS…` lists it as UNVERIFIED.
