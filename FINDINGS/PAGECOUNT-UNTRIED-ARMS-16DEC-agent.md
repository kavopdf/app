# UNTRIED ENGINE MECHANISMS THAT COULD CLEAR GOOGLE PAGE-COUNT REFUSALS ON THE NINE

**16 Dec 2026 · read-only analysis.** Clone `github.com/kavopdf/app` at `79c96d7` ("claim: fixer takes
the slot"), engine in the tree `7cef7b3b4a2da27c` (`benchmarks/gverify/*.json`, 244 of 244 rows on
that fingerprint). No engine file edited, nothing built, nothing uploaded, nothing committed.

**What this run did and did not do.** It read, in the order the brief gives, `tools/p2w-bench/OWNERSHIP.md`,
the first 200 lines of `tools/p2w-bench/FIXER-BRIEF.md`, `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`,
`FINDINGS/16DEC-SIX-SINGLE-SHEET-AUDIT-agent.md`, `FINDINGS/16DEC-MULTISHEET-AUDIT-agent.md`,
`FINDINGS/LASTINK-PREDICTOR-16DEC-agent.md`, `FINDINGS/16DEC-A-VERDICT-IS-A-FACT-ABOUT-A-DOCX-NOT-AN-ENGINE-STAMP-fixer.md`,
and then `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (10,975 lines) end to end at the
sites cited below. Every `file:line` in this document was **re-read in this clone**; where a past
finding's line number has drifted, this document's number is the one to use. It did **not** build, convert or
render anything: this pod has no JDK (`which java` empty), the corpus PDFs are not in the repo (only
2 of 244 under `benchmarks/realworld/`), and Google is not reachable from here. So every page count
below is a **quoted store or finding number**, and every mechanism below is a **proposal with a
falsifier**, not a measurement.

The conclusions of the eight documents above are taken as measured fact and are not re-litigated. In
particular: the row-height `hRule` family (`exact` and the one-bucket rung), the floored-line
`w:lineRule` family, autoslack/shave, the spacer ledger, empty-cell paragraph marks and the hairline
anchor lift are **closed**, and `FIXER-BRIEF.md:30-90` says so in its own dated blocks.

---

## 1. The nine, and the single construct that places each surplus page

Store: `benchmarks/gverify/<name>.json` (`want`, `pages`) and `benchmarks/gverify-lo/<name>.json`
(`checks.01_page_count.render`). Both were read for this table, on engine `7cef7b3b4a2da27c`.
`deficit` is the height the page must give up for the surplus block to stay on sheet 1, from
`FINDINGS/THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-AND-THE-BEFORE-CLAMP-IS-PROVEN-ON-THREE-16DEC-relay.md` §1.

| # | document | src | Google | LibreOffice | deficit | the single construct the audits name | file:line in the engine |
|--:|:--|--:|--:|--:|--:|:--|:--|
| 1 | `041122-Account_Opening_Form` | 9 | **12** | 9 | +3 sheets | body-level hairline line box: every flow line written `w:before=pitch` + `w:line="1" w:lineRule="exact"` under an `sz=2` run; Google does not implement `exact` and lays a real box per paragraph | `spacing()` `:305-307` (the non-auto branch), called from `flowRow()` `:5934` and `flowFromBox()` `:6893`, `lineTw` from `hairlinePt()` `:6240` |
| 2 | `Account_Opening_Form_Fillable_filled` | 9 | **12** | 9 | +3 sheets | same document as #1 (one template, two exports) | same |
| 3 | `Prakashan_Print_Fidelity_Handbook` | 10 | **12** | 10 | +2 sheets | same construct | same |
| 4 | `300_prescription_rx` | 1 | **2** | 1 | 1,166 tw (58.29 pt) | one absolute `w:before="1371"` in front of the two-line disclaimer, which crosses the sheet | decided by `fitPage()` `:1660-1669` (`room = budgetTw - flowTw` at `:1660`, `gap = min(beforeTw, room - lineTw)` at `:1666`), emitted by `spacing()` `:305-307` |
| 5 | `330_cad_drawing_sheet` | 1 | **2** | 1 | 1,202 tw (60.10 pt) | the title block's **row set** not fitting (5 rows `w:trHeight 230–290 hRule="atLeast"` + `w:cantSplit`); the only payer is the table's own **spacer paragraph** in front of the table | row emitter `:9528-9530`; the spacer at `table()` `:8727-8775` (`roomTw` computed `:8727`, discarded; `spendTw = 0.70 * wantTw` `:8737`; emitted `:8762-8775`) |
| 6 | `eq-matrix-05` | 1 | **2** | 1 | 10,621 tw (531.06 pt) | **35 body-level paragraphs that hold nothing but a `wp:anchor` `wrapNone` box** (the equation pieces live in the anchor's `w:txbxContent`), each written `w:line="1" w:lineRule="exact"`; the model charges each **1 twip**, Google lays 23.0 pt (17 on p1) and 13.3 pt (17 on p2) | `anchorShape()` `:8235` (`out = ctx.inColumn ? new StringBuilder(4096) : sb`) and `:8236-8238` (the `<w:p>` + one-twip pPr it writes at body level); charged 1 tw by `flowTwOf()` `:4426` |
| 7 | `itr-computation-with-slab-table` | 1 | **2** | 1 | 551 tw (27.56 pt) | a two-row row set (`w:trHeight 343` / `233`, `hRule="atLeast"`) plus a trailing empty `w:p` worth 2.25 pt | row emitter `:9528-9530`; trailing carrier `breakPage()` `:1701-1705` |
| 8 | `price-list-right-aligned-amounts` | 1 | **2** | 1 | 1,018 tw (50.92 pt) | one absolute `w:before="1898"` on the footer, which crosses the sheet | `fitPage()` `:1660-1669` → `spacing()` `:305-307` |
| 9 | `script-devanagari-heavy-08` | 1 | **2** | 1 | 117 tw (5.84 pt) | one absolute `w:before="358"` on the last paragraph | `fitPage()` `:1660-1669` → `spacing()` `:305-307` |

LibreOffice equals the source page count on all nine, so **every one of these refusals is Google-only**
(`benchmarks/gverify-lo/*.json`, `01_page_count` ok on 9 of 9).

**Two conflicts in the record, declared, not resolved:**

* The three multi-sheet forms read **12 / 12 / 12** in the store (engine `7cef7b3b4a2da27c`, `at`
  15 Dec 16:01–16:14) and **14 / 14 / 19** in two `gpage.py` arms on 15 Dec
  (`FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md`).
  `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` §"Not verified here"
  lists this UNVERIFIED. This document uses 12/12/12 and says so; a run that lands anything on the
  forms must take a same-session HEAD control with `docx_content_sha256` recorded.
* The **count of body-level hairline paragraphs** on the forms disagrees between two findings:
  `FINDINGS/FINDING-HAIRLINE-DISCRIMINATOR-16DEC-agent.md` §3b measures **30 / 31 / 26** body-level
  (and 568 / 560 / 9 in-table) while `FINDINGS/FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` §3 counts
  **777 / 772 / 403** total and §4 treats **209 / 394** as body-level. Both are quoted here with
  their file; neither is adopted.

**The mechanism-level defect under all nine, and why it is not a candidate.** `ctx.budgetTw` is set
from the **page** height at `:2306` (`Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW`, with
`PAGE_ROUNDING_TW = 2` at `:564`), so the top margin is budgeted as usable room. That was proposed as
"budget the band, not the sheet" and **refuted before build** in
`FINDINGS/16DEC-THREE-CANDIDATE-RULES-MEASURED-AND-REFUTED-agent.md` §1: every `w:pgMar` in these
files is 0, so the band **is** the sheet and the "`w:top` = 264…1649" is the first paragraph's
`w:before`. It is closed; it is not re-proposed below.

---

## 2. Five candidate mechanisms, ranked

Ranking metric, the repo's own: **expected new documents moved off the Google refusal list, per
minute of measurement.** "New" = not already cleared by a construct the repository has proven by
hand on the Google render (`300`, `price-list-right` and `script-dev` are each already cleared that
way — see `FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` — so an arm
that only re-clears them scores zero *new*; they are still refused today, which is why #2 is still
worth building).

---

### C1 — A body-level anchored box is written as a **run**, not as a paragraph of its own

**The rule, with no document in it.** *A box whose position is absolute — `wp:positionH/V
relativeFrom="page"` with `wp:wrapNone` — is not placed by the paragraph it sits in, so it must not
get a paragraph of its own: its run joins the page's shape carrier.*

**Documents it would plausibly clear.** `eq-matrix-05` (deficit 10,621 tw = 531.06 pt, the largest in
the class by an order of magnitude, and **the deficit is exactly this construct**: 17 boxes at
23.0 pt on p1 + 17 at 13.3 pt on p2 ≈ 617 pt of Google height the model charges 35 twips for).
Plausibly `041122` / `Fillable` / `Prakashan`, whose surplus sheets are furniture (store
`extra_pages`: sheet 11 of `041122` carries 142 drawings and 665 images, sheet 12 carries 1 drawing
and 15 images and **no words**) — but only the box **count** on those sheets is recorded, not the
paragraph count, so the payoff there is unquantified.

**Exact function and constant.** `DocxWriter.anchorShape()`, `app/.../engine/DocxWriter.java:8235`:
`StringBuilder out = ctx.inColumn ? new StringBuilder(4096) : sb;` — at body level `out` is `sb` and
`:8236-8238` writes a whole `<w:p>` with the one-twip pPr
(`w:before="0" … w:line="1" w:lineRule="exact"`, `sz=2`) for **each** box. The change is the one the
file already performs for the stamp box, **eight lines, verbatim at `:7967-7978`**: call
`anchorShape` into a throwaway builder, take `indexOf("<w:r>")` … `lastIndexOf("</w:r>")`, append that
slice to `ctx.shapeCarrier`. The carrier is flushed once per page by `flushShapes()` `:5091-5096`
with `SHAPE_PARA_PPR` `:5064-5068`. The same one-line change applies to
`anchoredPicture()` `:4745-4747`, which writes one `<w:p>` per placed picture and has never been
routed anywhere.

**Why it is not one of the closed arms.**
* Not the row-height family: no `w:trHeight` and no `hRule` is touched.
* Not a `w:lineRule` variant: the surviving carrier paragraph keeps the identical `w:line="1" exact`
  declaration — this arm **removes paragraphs**, it never re-declares a line.
* Not the refuted "fold the carrier into the paragraph above" (measured worse,
  `share@5` 25.08 → 46.31 on `eq-matrix`): that arm merged the box into a *text* paragraph that
  carries `w:ind` and a real baseline; this one merges it into a zero-indent carrier whose only
  property is the one-twip pPr — the same object `flushShapes` already writes.
* Not the landed in-cell hoist (`f`-series, 16 Dec, `FINDINGS/THE-CELL-IS-THE-CHARGE-AN-ANCHOR-IN-A-TABLE-CELL-COSTS-GOOGLE-A-SHEET-16DEC-relay.md`):
  that change is gated on `ctx.inColumn` at `:8235` and is byte-identical outside a column cell.
* Not U3 (one shape per drawn path): this does not change how many shapes are drawn, only how many
  **paragraphs** carry them.
* It uses no construct Google ignores. It deletes one.

**The one measurement that refutes it in a single build.**
1. Build with the change; `corpus-convert.py --force`; on `eq-matrix-05`'s emitted
   `word/document.xml`, count `<w:p>` whose only run is a `<w:drawing>`. Expect **35 → ≤ 2** (one
   carrier per page). If it stays 35, the site is wrong and the arm is dead on arrival — no upload
   needed.
2. If the count falls, **one** `gpage.py` render of `eq-matrix-05` with a unique suffix and a
   same-session HEAD control. **Refuted if it still reads 2 pages.** Expected if right: 1 page, with
   ~500 pt of the 531 pt deficit gone.
3. Kill criterion on the other leg: `share@5` on `eq-matrix-05` must not rise (HEAD's is 25.08 per
   `FINDINGS/16DEC-SIX-SINGLE-SHEET-AUDIT-agent.md` §4).

**Named risk.** LibreOffice places a page-anchored box from the paragraph's **text area**
(`anchorShape`'s own comment at `:8165-8174`, which is why the in-cell hoist adds `ctx.cellLeftPt`).
The carrier paragraph has no `w:ind`, so its text area starts at the same origin the box's current
paragraph uses — but that equality is an inference from the code, not a measurement, and it is the
first thing the LibreOffice leg should check.

---

### C2 — The crossing-gap clamp, run at `fitPage` for **every** page and dosed from the page's own per-line excess

**The rule.** *A body-level `w:before` that would cross the bottom of the sheet is not spent: it is
written as `min(gap, room − lineTw − reserve)`, where `reserve` is the height the renderer will lay
on this page beyond what the model charged — the page's own per-line excess, not a constant.*

**Documents it would plausibly clear.** `300_prescription_rx` (1371 → 205 clears, measured),
`price-list-right-aligned-amounts` (1898 → 879 clears, measured), `script-devanagari-heavy-08`
(358 → 180 clears, measured; 241 does not). Three of the nine, all by hand surgery on the Google
render — the only construct in the repository with a Drive-measured clearance on more than two of
the nine.

**Exact function and constant.** `DocxWriter.fitPage()` `:1615`; `room` at `:1660`; the clamp at
`:1666` (`int gap = Math.max(0, Math.min(beforeTw, room - lineTw));`); the reserve subtracts from
that expression. The dose is `ctx.googleExtraTw`, accumulated by
`googleLineExcessTw()` `:6235` at `:5927` and `:6891` (and currently skipped whenever `ctx.autoPage`
is true — a scope question the arm must decide).

**Why it is not one of the closed arms.** The clamp **has** been built once, as
`clampCrossingGap` inside the `ctx.autoPage` rewrite block
(`FINDINGS/THE-CROSSING-GAP-CLAMP-CLEARS-ONE-GOOGLE-REFUSAL-AND-FIRES-ON-EIGHTY-FOUR-DOCUMENTS-16DEC-relay.md`):
it cleared `300` (1371 → 0), wrote 1470 on `price-list` (needs 879) and 1407 on `330` (needs ~115),
and was refused by `google_safe`'s `w:before-any` mark. Three things distinguish C2 from it:
1. **Site.** That arm could only fire where `autoRewrote` was true. `eq-matrix`'s rewrite is
   **ABANDONED** (`auto 8324 < exact 8447`, `FINDINGS/…SIX-MECHANISMS…` §2.3) and `script-dev` emits
   no rewrite at all (12791 against 16836, no `AUTOPAGE` line), so neither was ever reachable.
   `fitPage` is on every line's path.
2. **Dose.** That arm dosed by `auto + extra − budget`; the measured doses are 1,019 tw on
   `price-list` and 178 tw on `script-dev`, neither of which that expression produces.
3. **Refusal cause.** `w:before-any` is documented in `google_safe.py` as *"not a defect on its own
   (Google honours it 1:1 except at a page top)"* and the arm's own finding says the ink cost was
   **3 of 84 documents, all allowed by the ratchet**. So the correct route is a `DEBT-JUSTIFIED.json`
   entry with the measurement, which that file exists for and has been used for
   (`FIXER-BRIEF.md:100-110`).

It is not autoslack (that shaves the page's *largest* gap whatever sits under it), not `fitreserve`
(a constant off every rewritten page's budget, 700/1200 measured 0 of 9 and 2 worse), not the
body-gap / `judgedSlackTw` + `cellUnpaidTw` arm (inert twice; `FIXER-BRIEF.md:150-165` cites it at
`:2496`, and in this tree the surrounding statements sit at `:2431`, `:2471-2472` — the arm itself is
not in the tree), not `gapcap` (which looked only at the `afterTablePt` branch of
`flowFromBox`/`flowRow` and left `330` byte-identical).

**The one measurement that refutes it.** Build; `corpus-convert.py --force -j 6`; then **one** Drive
round trip covering `300`, `price-list-right-aligned-amounts` and `script-devanagari-heavy-08` with a
HEAD control in the same session. **Refuted if any of the three does not read 1 page at the integer
the rule actually writes** (not at the hand dose — `FINDINGS/FINDING-A2-ABSOLUTE-GAP-CAP-16DEC-agent.md`
§5 records a non-monotonic dose sweep on `330` that no model-room rule reproduces, so the written
integer is the only honest target). Second kill criterion: `regress.py --check` on all 244.

**Honest risk.** The scope is the wall every arm has hit: `FINDINGS/CROSSING-GAP-CLAMP-NO-MODEL-QUANTITY-SEPARATES-THE-NINE-16DEC.md`
measures that the crossing trigger fires on **125 of 244 documents and 7 of the 9 refusals**, and that
no threshold on `extra`, `extra/exact`, `debt` or gap/budget separates the nine from the clean
documents it also fires on. C2 is therefore an arm that will change a lot of documents to buy three,
and its acceptance test is the pixel leg, not the page count.

---

### C3 — The per-paragraph vs per-line-box probe, and then one paragraph per page for the text layer

**The rule.** *If Google bills a page's height per paragraph rather than per line box, a run of
paragraphs that share one indent and one pitch is written as one paragraph whose lines are separated
by `<w:br/>`.*

**Documents it would plausibly clear.** The three multi-sheet forms — `041122` (12 → 9 or 10),
`Fillable` (12 → 9 or 10), `Prakashan` (12 → 10) — i.e. **three documents and eight refusal-sheets,
the largest prize left in the class**. The prediction is
`FINDINGS/FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` §6.4.

**Exact function and constant.** The emission site is `flowRow()`'s `spacing(...)` at `:5934` and
`flowFromBox()`'s at `:6893`, both writing through `spacing()` `:285-307`; the merge is a
per-page pass over the paragraphs those two functions write, joining consecutive ones whose
`w:ind w:left` and `lineTw` agree into a single `<w:p>` with `<w:br/>` between their runs. Nothing in
`w:spacing` changes: the surviving paragraph keeps its own `w:before` and `w:line="1" exact`.

**Why it is not one of the closed arms.** Every `w:lineRule` arm re-declared the box; every shave arm
moved ink; the `lineBox` re-parameterisation (`-Dp2w.lineBox=1`) moved `natural` out of `w:before`
into `w:line` and cleared two of three on Google but changed **112 of 244** documents
(`FINDINGS/THE-LINE-BOX-REPARAMETERISATION-CLEARS-TWO-OF-THREE-GOOGLE-REFUSALS-16DEC-relay.md` §3-5).
None of them changed **how many paragraphs there are**. Note also that the `lineBox` property is **not
in this tree** — `grep -c lineBox app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` = 0 — so
a run that wants to compare against it must re-apply the two-line `spacing()` change first. And this
arm is explicitly named as the next
measurement by `FINDINGS/16DEC-MULTISHEET-AUDIT-agent.md` §"Recommendation": *"A probe that decides
whether Google's drift is charged per paragraph or per line box … One synthetic document, two
variants (157 paragraphs of one 1 pt line vs one paragraph of 157 `<w:br/>` lines), one Drive round
trip, page count and last-ink y read from the export."*

**The one measurement that refutes it.** The probe, and it needs **no build and no engine change**:
one synthetic `.docx` in two variants, one `gpage.py` round trip. **Refuted if the merged variant
still lays N line boxes** (same page count, same last-ink y). That is the cheapest decisive
measurement in this document, and it closes the largest remaining prize either way.

**Honest risk, stated before anyone builds it.** If the charge *is* per paragraph, the arm changes
the paragraph structure Google exports, which is what checks `17_matched_runs`, `23_line_pitch` and
`43_within_10pt_x` read — so the cost lands on the 42-check leg, not only on `share@5`. That is a
second reason to run the probe first and the arm never, unless the probe passes cleanly.

---

### C4 — The table's spacer paragraph is the one gap no rule reads: cap it against the page's remaining room

**The rule.** *The spacer paragraph that places a table spends `min(70 % of the gap, room the page
has left)`; where the page has no room, it spends nothing.*

**Documents it would plausibly clear.** `330_cad_drawing_sheet` only — and it is the **only** payer
that document has. Its five-row title block needs 15 pt and the page has 10.00 pt
(`FINDINGS/…SIX-MECHANISMS…` §2.2); the gap in front of the surplus block is **0.00 pt**, so nothing
above the block can be shaved. The table's own spacer, `w:before="2015"` (100.75 pt), sits above the
whole table and moving it up is the one lever the geometry leaves.

**Exact function and constant.** `DocxWriter.table()` `:8727-8737`. `roomTw` **is already computed**
at `:8727` (`slackTw - ctx.spacerSplitTw - rowExcessTw`) and then **thrown away**: `:8737` is
`int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);` with `SPACER_SPEND_FRAC = 0.70f` at `:160`.
The change is `spendTw = min(spendTw, max(0, ctx.budgetTw - ctx.flowTw - spacerHairTw))` — the same
ledger `fitPage` uses at `:1660`.

**Why it is not one of the closed arms.** The two arms that touched this site did something else:
`gapcap` (`FINDING-A2-ABSOLUTE-GAP-CAP-16DEC-agent.md` §5) capped the `afterTablePt` gap in
`flowFromBox`/`flowRow` and left `330` **byte-identical** (`w:before="2015"` still 2015) — which is
exactly the refutation its own spec set; and the spacer **ledger** arm
(`FINDINGS/16DEC-THE-SPACER-SPLIT-IS-LOAD-BEARING-AND-THE-LEDGER-IS-INERT-relay.md`) clamped
`spendTw` against `slackTw` derived from `pageInkBottomPt` (`:8724`), fired on 39 pages of `041122`
with `clamped=0`, and cleared **0 of 15**. Neither capped the spacer against the flow ledger. Also
not `spacerFrac=0`: that arm moves the whole gap from `w:before` into `w:line` and costs three
documents 3 / 4 / 7 pages — this one **reduces** the total gap instead of re-splitting it.

**The one measurement that refutes it.** Build; convert `330`; read the spacer's `w:before` in
`word/document.xml`. **Refuted if it is still 2015** (the `gapcap` failure mode, one conversion, no
upload). If it moves, one `gpage.py` render at the integer written — **refuted if 330 still reads 2
pages**.

**Honest cost, stated up front.** Shaving 95 pt off the spacer moves the entire table on page 1 up by
95 pt. That is a **displacement, not a correction** — unlike C2, where the shave puts the block back
on the coordinate the source drew it at (`FINDINGS/16DEC-THE-DOSE-IS-THE-DRIFT-AND-THE-HEIGHT-ARM-IS-BLIND-TO-ALL-NINE-fixer.md`
§1: 699.9 against 699.8 pt). So the pixel leg is the expected killer here, and it should be measured
before the render is spent.

---

### C5 — `loAutoDeficitTw`'s face table is six faces and reads zero on eight of the nine (enabler, not a closer)

**The rule.** *The engine's one height-correction term must carry the faces the corpus actually
names, not six.*

**Documents it would clear.** **None on its own.** It is the only term in the writer that charges a
page for the height a renderer lays beyond the model (`loAutoDeficitTw()` `:876`, called at `:3003`,
with `loFaceEm()` `:961` returning a ratio only for `NotoSansDevanagari, NotoSerifTamil, NotoSans,
Times New Roman, Liberation Serif, Liberation Sans`). Measured
(`16DEC-THE-DOSE-IS-THE-DRIFT…` §2): `041122` names Effra/Webdings, `300` and `330` DejaVuSans,
`eq-matrix-05` CM10/CMSY10, `itr` Arial, `Prakashan` Noto-Sans/Noto-Serif/Noto-Devanagari — **eight
of nine name no face in the table**, so the arm returns before computing a twip. And `300` fails the
other gate too: its only `w:line="3"`-class paragraph is `w:line="477"`, not `< 120`.

**Why it is not a closed arm.** It has never been built with a widened table; the finding names it as
the defect (*"the faces the corpus actually uses were never measured"*) and stops.

**The one measurement that refutes it.** Build; convert the nine with `-Dp2w.debugFlow=1`;
**refuted if `loAutoDeficit` still prints zero on all nine.** No render needed.

**Why it is ranked last.** It clears nothing by itself; it only makes the model's room truthful, which
is the precondition C2 and C4 are sized from. Build it only as part of one of those.

---

### Not a candidate: `itr-computation-with-slab-table`

It needs 551 tw (27.56 pt), its spill is a two-row set whose only height lever is the closed row-height
family, it has no top-level gap of 1,500 tw or more, and its trailing empty paragraph is worth 2.25 pt
(and "delete empty paragraphs / empty rows" is refuted: `FINDINGS/…SIX-MECHANISMS…` and arm #48 of
`16DEC-PAGE-COUNT-ARMS…` §(a) — LibreOffice stays at 10/10/10). `FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md`
§1 says it plainly: *"No arm in the repository can reach it; the honest state is a hard tail."* I
agree, and I have nothing to add that the findings do not already refute.

---

## 3. What I would build FIRST, and what would prove it wrong

**C1 — the body-level anchored box becomes a run, not a paragraph.**

Three reasons, in order of weight:

1. **The deficit and the construct are the same number.** `eq-matrix-05`'s surplus is 531.06 pt of
   Google height, and 34–35 box paragraphs laid at 23.0 / 13.3 pt each is 500–617 pt of exactly that
   height (`FINDINGS/…SIX-MECHANISMS…` §2.3). Nothing else in the class has that tight a match
   between a named construct and a measured deficit — every other document's shortfall is spread over
   gaps, row sets and line boxes that the repository has already failed to move.
2. **The change is already in the file, eight lines long, at `:7967-7978`.** It is not a new construct;
   it is applying a construct that is in production for the stamp box and for every `Shape` block
   (`shape()` `:5080-5082` → `shapeRun()` `:5113`, and the page loop at `:3465-3492`) to the one path
   that never got it. The `w:before-after-pagebreak` and `w:lineRule` hazards do not arise: no line
   rule is re-declared and no page break is emitted — a paragraph is **deleted**.
3. **It is cheap to be wrong.** The first two steps are one build, one conversion and a `grep`; the
   only Drive round trip is the third. If `eq-matrix` reads 2 pages after the change, the arm is dead
   for the cost of one upload — and `eq-matrix`'s shortfall is the one the repository has explicitly
   failed to *locate* (`16DEC-PAGE-COUNT-ARMS…` §(b′) U7, "the shortfall location is not located by
   any run"), so even a refutation here is a fact nobody has yet.

**What would prove it wrong — all three, in this order:**

* **Site refutation (no upload):** the count of `<w:p>` in `eq-matrix-05`'s `word/document.xml` whose
  only run is a `<w:drawing>` does not fall from 35 to ≤ 2. Then the 35 paragraphs come from a path
  other than `anchorShape()` `:8236` / `anchoredPicture()` `:4745`, and the arm is aimed at the wrong
  function — the same failure that killed `gapcap` on `330`.
* **Renderer refutation (one upload):** the count falls but Google still renders 2 pages at the same
  `docx_content_sha256`-attributed control. Then Google's charge is not the paragraph but the
  `w:txbxContent` inside the anchor, and no carrier change can remove it.
* **Leg refutation (no upload):** `share@5` on `eq-matrix-05` rises above HEAD's 25.08 — i.e. the
  boxes moved, because the carrier paragraph's text area is not the origin the boxes were written
  against (`anchorShape`'s comment at `:8165-8174`). Then the box needs the `ctx.cellLeftPt`
  treatment at body level too, and the arm is a two-step change, not a one-step one.

**If C1 dies at the first step, the order becomes C2, then the C3 probe** (which costs one upload and
is worth doing regardless of what C1 does, because it decides whether the eight refusal-sheets on the
forms are reachable at all).

---

## 4. Where this leaves the class, stated plainly

* **Nothing in the findings refutes C1** — it is named as untried (A1) in
  `FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` and nothing has built it.
* **C2 is a repair of a refused arm, not a new construct**, and its scope problem is measured, not
  argued (`CROSSING-GAP-CLAMP-NO-MODEL-QUANTITY-SEPARATES-THE-NINE-16DEC.md`: 125 of 244 fire, 7 of 9
  reached, no separating threshold).
* **C4's cost is a displacement** and the pixel leg is expected to refuse it.
* **`itr` is a hard tail** and I have no mechanism for it.
* **`330` has one payer and it moves 95 pt of ink.**
* **The forms are the biggest prize and the least understood**: the per-paragraph-vs-per-line probe
  (C3) is the only measurement in the repository that can say whether 8 refusal-sheets are reachable
  at all, and it has not been run.

So: the findings do **not** refute every remaining idea, but they refute most of them, and the
strongest remaining one is **C1 — the body-level anchored box must not get a paragraph of its own.**

---

## 5. Not stated / open

* **No page count in this document was measured by this run.** No JDK, no corpus, no Drive from this
  pod. Every Google number is the store's or a finding's, and every LibreOffice number is
  `benchmarks/gverify-lo/*.json`.
* **Which call site emits `eq-matrix-05`'s 35 box paragraphs** is **not recorded**. The candidates are
  `anchorAt()` `:8122` (call sites `:5482`, `:5502`, `:5508`, `:7355`) and `anchorShape()` `:8163`;
  the first step of C1's test decides it.
* **The count of placed-picture paragraphs** on the forms' surplus sheets is **not recorded** — the
  store counts image XObjects (`extra_pages[].images`), which `FINDINGS/16DEC-MULTISHEET-AUDIT-agent.md`
  §1 shows does not even discriminate on `Prakashan` (its source references 30 images on every page).
* **The three forms' Google page count** is 12/12/12 in the store and 14/14/19 in two `gpage.py` arms
  on byte-identical `document.xml`. Unresolved.
* **The body-level hairline count** on the forms is 30/31/26 in one 16 Dec finding and 209/394 in
  another. Unresolved; both are quoted with their file in §1.
* **Google's per-hairline-box charge on the forms** is **not stated** anywhere: the 4.0–5.5 pt window
  in `FINDINGS/FINDING-MULTIPAGE-OVERFLOW-16DEC-agent.md` §4 is a **LibreOffice** calibration standing
  in for Google, and that file says so itself in §7 ("Everything in §4 is LibreOffice standing in for
  Google, and it reproduces Google's *count*, not its layout").
