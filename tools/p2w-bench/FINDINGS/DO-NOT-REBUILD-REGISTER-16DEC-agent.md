# DO NOT REBUILD — page-count arms already built and refused

Register of every page-count arm this repository has built and refused, with the measured cost of each.
Compiled 16 Dec 2026. Sources: the ten named finding files plus `FIXER-BRIEF.md`'s dated blockquote
register. Every number below is quoted from the line it is attributed to; where a finding states no
number the cell reads **not stated** rather than an inferred value.

Read this before claiming a page-count row. Two of the ten files named for this task
(`ROW-HEIGHT-EXACT-16DEC-fixer.md`, `GOOGLE-ONLY-GROWTH-AUDIT-16DEC-agent.md`) were written in the same
run as this register and were not yet pushed when it was compiled, so it could not read them: it took the
row-height material from the 16 Dec drift finding and the 14 Dec row-charge probe instead, and each row
names its actual file. **Both files exist in the tree as of the commit that carries this one** — read them
first; the row-height entry below predates the measurement that closed that family
(`hRule="exact"` was built and measured on both renderers on 16 Dec and is REFUTED, see
`ROW-HEIGHT-EXACT-16DEC-fixer.md`).

---

## 1. Arms BUILT and REFUSED

| arm | the construct in one line | what it did to Google page counts | what it did to LibreOffice | date | finding file | verdict |
|:--|:--|:--|:--|:--|:--|:--|
| Auto box, document-wide, `AUTO_LINE_EM=1.18` | `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`, whole document | "10 cleared, 9 unchanged, 3 WORSE (12->14, 12->14, 13->19)" | the 1.18 form "took `300` 1 -> 2 and `Prakashan` 10 -> 11 in LibreOffice" | 12 Dec | quoted in `FIXER-BRIEF.md` (12 DEC 02:55) and `THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md` §3 | REFUSED |
| Auto box scoped to the rewritten page (arm A) | `spacing(cellBefore, cellBox, size, autoCellBoxes() \|\| ctx.autoPage, false)` at `DocxWriter.java:9121` | **not stated** (file refuses it on the LO leg) | `300_prescription_rx` 1 -> **2**; `Prakashan` 10 -> **11**; two documents not refused in LO become refused | 12 Dec | `12DEC-THE-CELL-LINE-BOX-CLEARS-320-IN-GOOGLE-AND-COSTS-53-LO-DOCUMENTS-fixer.md` §"Arm A" | REFUSED |
| Pitch in `w:line`, `w:before`=0, at the cell call sites (arm B) | `w:before="0" w:line="<before+line>" w:lineRule="exact"`, the `-Dp2w.pitchinline=1` construct | `320_balance_sheet_statutory` 2 -> **1 CLEARED**; `300` 2 -> 2; `330` 2 -> 2 still refused | page counts identical to HEAD on all 7; but `rank.py` "REGRESSION: 19 document(s) worse than baseline" and `regress.py --check` "53 document(s) move the debt", `electricity-bill` 28.83 -> 49.59 | 12 Dec | same file, §"Arm B" | REFUSED (pixel leg) |
| Pitch-in-line, document-wide then per-page scoped | move the whole pitch out of `w:before` into `w:line`; `GOOGLE_LINE_EM = 1.18f` used as a prediction only | 3 of 3 text-flow documents recovered: `19_hanging_indent` 2 -> 1 (41/42), `16_right_aligned` 2 -> 1 (41/42), `mobile-bill` 2 -> 1 (45/47) | "**101 documents lost on the pixel leg**"; census "content-loss 11, displacement 135, mixed 51, clean 46" | 09 Dec | `09DEC-PITCH-IN-LINE-SCOPED-STILL-PAYS-THE-PIXEL-LEG-fixer.md` | REFUSED — see list 2 |
| `w:before` shave at the measured dose | shave `dose` points off every `w:before` in the document, proportionally (`SPILL-DOSE.json`) | **6 of 9 clear** to source count at 20, 20, 120, 120, 240, 240 pt; 3 plateau at 12 -> 11 and 480 pt buys nothing over 240 pt | page counts safe (1 -> 1 -> 1 on all six) but share@5 worse on 5 of 6: `script-devanagari-heavy-08` 1.69 -> **47.36**, `eq-matrix-05` 23.67 -> 38.79, `330` 7.08 -> 12.94, `300` 4.76 -> 6.74, `price-list` 2.08 -> 4.53 | 15 Dec | `15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md` | REFUSED — see list 2 |
| `atLeast` + reader-face guard | `lineRule="atLeast"` with the drawn pitch as `w:line`, guarded by a per-family reader line-height table; scope `atLeastInScope()` = `SOURCE_PAGES <= 2` | **6 refusals cleared, 0 Google document worse** (19 refused documents, one Drive round trip each) | **81 documents worse**, 24 better, 138 unchanged; `script-devanagari-heavy-08` 1.69 -> **47.62**, `script-kannada-05` 8.47 -> 50.81 | 14 Dec | `THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md` | REFUSED — see list 2 |
| Floored-line unit narrowing (`narrowFloorUnit`) | rewrite floored `w:line="N" auto` tokens to `exact`, only where clamp surplus >= 1370 tw and all floors carry one pitch (6 documents) | **six new refusals**, all six documents refused afterwards; Google 15 -> **21** | **3 refusals cleared, none worse**: `78_mixed_english_devanagari_line` 2 -> 1, `legal-indian-court-03` 3 -> 2, `script-tamil-01` 2 -> 1; LO refusals 6 -> 3 | 15 Dec | `THE-FLOORED-LINE-ARM-CLEARS-THREE-LO-REFUSALS-AND-MAKES-SIX-GOOGLE-ONES-15DEC-fixer.md` | REFUSED (Google leg) |
| AutoSlack, corrected scope + debt-derived depth | scope `writtenTw + googleExtraTwSeen > pageBudgetTw`; depth = the page's own judged Google height (4110 tw on `300`) | **not stated** — "the two refusals it was aimed at did not move" | `newsletter-3col-header-footer` 6.31 -> **90.37**, `57_centred_title_page_left_body_pages` 8.46 -> **91.92**, `374_org_chart` 5.47 -> 15.16 | 15 Dec | `THE-AUTOSLACK-ARM-FIRES-ON-ONE-DOCUMENT-AND-FIXING-ITS-SCOPE-COSTS-THREE-15DEC-fixer.md` §2 | REFUSED (pixel leg) |
| AutoSlack, ink-free gap only | `shaveTrailingGapThatCanPay()` — refuse any gap with a `w:t`/`w:drawing`/`w:pict`/`w:object`/`w:tbl` after it | **not measured** ("not carried to the Google leg") | changes **1 of 244**; score **not stated**; "closes nothing" | 15 Dec | same file, §3 | REFUSED |
| AutoSlack guard `> 0` | replace `googleExtraTwSeen > pageBudgetTw` with `googleExtraTwSeen > 0` | **2 cleared** (`300` 2 -> 1, `price-list-right-aligned-amounts` 2 -> 1), **3 worse** (12 -> 14, 12 -> 14, 12 -> 19) | **8 worse**: `302_radiology_report` 0.00 -> 6.08, `330` 7.08 -> 10.83, `342_packing_list` 0.27 -> 0.58, `352_certificate_ornate_border` 6.32 -> 8.21, `371_experience_certificate` 0.00 -> 2.56, `374_org_chart` 5.47 -> 15.16, `375_attendance_register` 2.03 -> 2.40, `gst-invoice-3line-items` 13.32 -> 17.01 | 16 Dec | `AUTO-SLACK-ARM-CLEARS-TWO-GOOGLE-REFUSALS-AND-COSTS-EIGHT-DOCUMENTS-16DEC-fixer.md` §2 | REFUSED |
| AutoSlack guard, single-page narrowed | same, gated `result.pages.size() == 1` | **2 cleared**; the three multi-page refusals become byte-IDENTICAL to HEAD | **the same 8 documents worse** | 16 Dec | same file, §2b | REFUSED |
| Auto-floor units correction | `240 * (beforeTw + lineTw) / boxTw` instead of emitting twips under `lineRule="auto"` | **0 cleared** (~31 pt better on `300`; still 2 pages) | blast radius **77 of 244**; **36 better and 14 worse**: `46_chart_coloured_labels_body_text` 7.30 -> **57.66**, `350_question_paper` 58.96 -> 66.46 | 16 Dec | same file, §4d | REFUSED |
| `AUTO_LINE_EM=1.45` at `LINE_MODE=2` | `auto` + `AUTO_LINE_EM=1.45` + the pinned abandon guard | **2 cleared** (`363_warranty_card` 2 -> 1, `59_landscape_mixed_portrait` 3 -> 2) | **deepens 197 of 243** in the LO table: `01_stamp_rotated_15deg_upright` 4.05 -> 20.60, `05_round_company_seal_curved_text` 0.78 -> 53.84, `09_stamp_font_not_embedded` 0.00 -> 59.94; `autoflow` deepens 187 | 13 Dec | `FINDINGS/AUTO-BOX-1.45-FIXES-2-GOOGLE-AND-BREAKS-197-LO-13DEC-relay.md`, quoted in `FIXER-BRIEF.md` §2b | REFUSED — see list 2 |
| `6fc88ecea`, the auto line box | auto line box applied to ONE page whose written height plus Google's excess passes the paper | **not stated** | "**92 documents worse, 14 better**" once the corpus was actually reconverted | 08 Dec | `FIXER-BRIEF.md` §"CORRECTED AGAIN 08 DEC 20:20" (1) | REFUSED |
| Anchored-drawing strip (`noanch`) | strip all 43 `<wp:anchor>` drawings from the page | **2 pages**, unchanged; drift only +79.1 -> +75.4 pt | **not stated** | 16 Dec | `FINDINGS/16DEC-THE-DOSE-IS-THE-DRIFT-AND-THE-HEIGHT-ARM-IS-BLIND-TO-ALL-NINE-fixer.md` §1 | REFUTED |
| `w:trHeight hRule` atLeast -> exact (`hruleD` / `hruleE`) | table `trHeight hRule` `atLeast` -> `exact`, one table then both tables | **2 pages**; render "identical to the control to 0.1 pt" (`Dr. Meera Krishnan` y 778.9 both) | 12 Dec LO leg: `exact` is a **hard clip** — at the 6.55 pt the engine writes, "the row loses the comma and the full stop from the page"; `atLeast` at 6.55 pt grows to 14.20 pt and loses nothing | 16 Dec (LO leg 12 Dec) | same 16 Dec drift file §1, plus `FIXER-BRIEF.md` §"STOP — THAT LIBREOFFICE LEG WAS RUN AT 03:54 ON 12 DEC" | REFUTED |
| `loFaceEm` face-table addition | add the 8 measured faces (DejaVu Sans/Serif 1.1650, Arial 1.1500, Courier New 1.1300, Noto Serif 1.3650, …) to `loFaceEm()` | **not stated** | **8 of the 9 refused documents byte-identical**; only `Prakashan` moves (one gap `w:before` 1348 -> 327, a 51 pt shave); `regress.py --check` REFUSED — "`bank-statement-horizontal-rules-only`: w:before-any 57 now, the mark has 56" | 16 Dec | same 16 Dec drift file §7–§8 | REFUSED (and already refuted 15 Dec) |
| `judgedSlackTw` / `cellUnpaidTw` body-gap arm, plus a guarded second build | add the cell term to the page's judged height at `DocxWriter.java:2496` | **not stated** | 244 compared, **17 changed, 0 of them a refusal**, "reverted whole" | 14 Dec | `FINDINGS/…THE-CLASS-CANNOT-CLOSE-14DEC-fixer.md` §8a, quoted in `FIXER-BRIEF.md` §13 DEC | REFUSED |
| `w:noWrap` on 40 cells | byte-level edit, no engine change | **2 pages**, "identical render" — "`w:noWrap` does nothing at all in Google Docs" | **not stated** | 16 Dec | `AUTO-SLACK-ARM-CLEARS-TWO-GOOGLE-REFUSALS-AND-COSTS-EIGHT-DOCUMENTS-16DEC-fixer.md` §4a | REFUTED |
| Tab-run decoupling | give the bare tab-separator run its own `w:spacing` in `w:rPr` so the advance and the line box separate | `<w:spacing w:val="19"/>` gives "a mean long-line width of 380.1 pt, identical to no spacing at all" | **not stated** | 11 Dec | `FINDINGS/THE-TAB-RUN-CANNOT-BE-DECOUPLED-11DEC-fixer.md`, quoted in `FIXER-BRIEF.md` §11 DEC 06:57 | REFUTED before a Drive round trip |

**One arm that was NOT refused and must not be read as closed.** `-Dp2w.autoBox=advance` +
`-Dp2w.autoFirst=0` + `-Dp2w.autoScope=single` cleared **6 Google refusals (13 -> 7)** with
"**LO refusals stay 5**" and 11 of 13 LO page counts matching the source identically. It was committed
**gated and OFF** because the full-corpus pixel leg was never measured — not because it failed. The
next run owes it `score-slice.py` -> `rank.py` -> `regress.py --check` on ~180 changed one-sheet
documents (`THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md` §5).

**PAID, AND IT IS REFUSED — measured on the full corpus 18 Dec.** The pixel leg was run
(`score-slice.py` until DONE on engine `5786b77f40f4dad6`, then `rank.py`): **182 documents worse,
19 better, 42 unchanged**, and **0 of 244 LibreOffice page counts moved**. `eq-matrix-05` did clear in
Google (2 -> 1, measured through Drive), and the arm still loses, because the construct changes where
the glyph sits inside its own line box (`LINE_BASE * box`) without changing `before + line/20`: page
counts are untouched and `share@5` collapses (`48_form_coloured_border_coloured_values` 0.00 -> 100.00,
`script-devanagari-heavy-08` 1.69 -> 87.10, `newsletter-3col-header-footer` 6.31 -> 90.39). Read this
row as REFUSED and do not rebuild it —
`FINDINGS/18DEC-THE-AUTOBOX-ADVANCE-ARM-CLEARS-EQ-MATRIX-IN-GOOGLE-AND-COSTS-182-DOCUMENTS-fixer.md`.
The lesson that generalises: **a page count that did not move is not evidence the pixel leg is safe.**

---

## 2. Cleared Google refusals, then refused on the LibreOffice leg — with the exact cost

| arm | Google result | exact LibreOffice cost |
|:--|:--|:--|
| Pitch-in-line, per-page scoped (09 Dec) | 3 of 3 recovered to 1 page | "**101 documents lost on the pixel leg**"; census content-loss 11, displacement 135, mixed 51, clean 46 |
| Pitch in `w:line`, `w:before`=0, cell call sites (12 Dec) | `320` 2 -> 1 CLEARED | LO page counts identical on all 7, but "**53 document(s) move the debt**" and "19 document(s) worse than baseline"; `electricity-bill` 28.83 -> 49.59 |
| `AUTO_LINE_EM=1.45` / `LINE_MODE=2` (13 Dec) | 2 cleared (`363` 2 -> 1, `59` 3 -> 2) | "**deepens 197 of 243 documents**"; `09_stamp_font_not_embedded` 0.00 -> 59.94 JOINED the debt |
| `atLeast` + reader-face guard (14 Dec) | 6 cleared, 0 worse | "**81 documents worse**", 24 better, 138 unchanged; worst `script-devanagari-heavy-08` 1.69 -> 47.62 (**+45.93**) |
| `w:before` shave at the measured dose (15 Dec) | 6 of 9 clear | LO page counts unmoved (1 -> 1 -> 1) but share@5 worse on 5 of 6; `script-devanagari-heavy-08` 1.69 -> **47.36** — "28x further from the source after a 20 pt shave than before it" |

---

## 3. What the findings say is STILL UNTRIED

- **Reader-side fragment merge.** "Named for the next run: reader-side fragment merge. Do not build
  another `w:lineRule` variant of this class." A floored fragment should be merged into the paragraph
  above at read time, so no line box is declared at all. (`THE-FLOORED-LINE-ARM-…-15DEC-fixer.md` §4)
- **Lifting `out[1] > 0` in `loAutoDeficitTw`** — charging every `lineRule="auto"` line whose charge
  exceeds its `w:line`, not only floored fragments — "**has no attempt anywhere in this repository**."
  Its dose was measured without building it: it pays 790 of the 1580 tw the page is over and "clears
  nothing" (Google still 2 pages, `Dr. Meera Krishnan` 778.9 -> 739.4). (`16DEC-THE-DOSE-IS-THE-DRIFT-…` §9–§10)
- **The three located writer defects on `300_prescription_rx`**, proven on the byte together at **1
  Google page** but never implemented in the engine: the `Rx`-to-medicine-table gap (80.1 / 90.1 pt
  against the source's 43.2), two space-only paragraphs that emit a full line in Google and none in
  LO (~22 pt), and the UHID cell wrap worth 10.4 pt. "The engine change that fixes them is the next
  run's work." (`AUTO-SLACK-ARM-CLEARS-TWO-…-16DEC-fixer.md` §4b–§4c)
- **The empty surplus sheet.** `300` at 60 pt has a page 2 with no text block at all. "Finding and
  removing that construct closes at least one refusal **without moving any ink**, and the census
  already flags which documents have it… That is the arm with no pixel cost, and **it has not been
  tried**." (`15DEC-W-BEFORE-SHAVE-…` §8)
- **Charging Google a full natural line for an `exact` cell box.** "A `w:line="9" exact` cell box
  costs Google 12.25 pt where the writer charges 0.45… That is the charge to build next, and it is
  sized." (`GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-SO-THE-ROW-CHARGE-ARMS-CHARGE-NOTHING-14DEC-fixer.md` §4–§5)
- **A store-scoped `SPILL-DOSE.json` step in the conversion pipeline** — "read the refusals, apply
  `SPILL-DOSE.json`, re-measure… the next run's work." (`15DEC-W-BEFORE-SHAVE-…` §4)
- **The per-document drift on the other eight refusals**, bisected the way `300` was: "~25 renders in
  total". (`16DEC-THE-DOSE-IS-THE-DRIFT-…` §11.2)
- **The ~170 one-sheet documents not yet rendered** under the advance construct — "the only remaining
  evidence gap". (`THE-AUTO-CONSTRUCT-…-15DEC-fixer.md` §5.4)

---

## 4. What all the refusals have in common, in the findings' own words

The arms do not fail on dose, scope or tuning; they fail because **Google and LibreOffice need opposite
declarations, and Google is primary.** "It is not that the arm is badly tuned. It is that the arm *must*
move the token into a construct Google ignores in order to fix LibreOffice, and Google is primary."
Every variant is "a choice of which renderer to break" — `w:line="13" auto` lays 7.50 pt in LO (clamped
to a fixed half-line) and 0.65 pt in Google; `w:line="13" exact` lays 0.65 pt in LO and 12.98 pt in
Google; "there is no third value." Inside a paragraph the freedom is exhausted: "`(before, line)` is
the ONLY freedom a paragraph has… Any construct that keeps the advance and moves the baseline is a
pixel cost on every document the arm touches; any construct that keeps the baseline is the identity.
**There is no third option inside the paragraph.**" So "the page count is bought with the placement",
and because the cost is per line rather than per page, "scoping cannot pay it down." The damage is not
a wrong constant but "the construct, applied to a document whose page did not need it." And the one
payer that does move the count — the page's own largest gap — must be dosed at the drift, because "the
drift is a renderer property that no term available on the XML side predicts… **the drift has to be
measured per document rather than derived.**" Hence the single rule the register reduces to: "**Every
arm that MOVES a page pays on the LibreOffice leg.** The one that does not move a page… is the only
shape that clears a Google refusal without a cost, and it is the shape this repo has not tried."

---

## Provenance note

The repository was not present in the sandbox at `/scratch/work/CS`; it was read read-only through the
GitHub contents API against `github.com/kavopdf/app` at `main`. Nothing was cloned, no `git` command
was run, nothing under the repository was modified, and no `soffice`, conversion, render or Drive call
was made. Two of the ten requested finding files do not exist in the tree and are flagged above;
`FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`, cited by
`FIXER-BRIEF.md` as an arm inventory, is also not present.
