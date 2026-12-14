> Produced by a sub-agent of the 15 Dec 23:18 relay slot, from the repository alone (engine not built,
> nothing converted or uploaded). Read it as a map, not as a measurement: the per-document mechanisms
> are the agent's reading of past FINDINGS, and the page counts in its "G store" column are the store's.
>
> TWO CORRECTIONS FROM THE RUN THAT DEPLOYED IT, so this file cannot be read as saying more than it does:
>
> 1. Its companion document (`PAGECOUNT-CONTRADICTION-15DEC.md`) concluded that the store's 12/12/13
>    page counts for the three multi-sheet forms may be a stale-byte artefact. **That premise was
>    tested and disproved in the same run**: `corpus-convert.py --force` on the tree engine is
>    `word/document.xml` content-identical to the inherited cache on 244 of 244, so the store's rows
>    are on the bytes the tree writes. What survives from that document is the hazard, not the
>    conclusion: `corpus-convert.py:650-679` (`adopt_legacy`) admits an unkeyed `.docx` on
>    engine-name + mtime keyed by file size, and `gpage.py` recorded no hash of what it uploaded.
>    The second half is fixed - see `A-RENDER-THAT-CANNOT-NAME-ITS-BYTES-IS-A-RUMOUR-15DEC-relay.md`.
> 2. The refusal counts it quotes are the store's; the run re-derived them and they agree
>    (google 15 refused, libreoffice 6 refused, both on `ee5a5b45773ee07f`).

# REFUSAL MAP — the 15 Google page-count refusals on engine `ee5a5b45773ee07f`

Read-only analysis. Repository cloned at `--depth 1` of `kavopdf/app` into `/scratch/work/CS`.
Nothing built, nothing converted, nothing uploaded, nothing modified. Every number below is quoted
from a file in the clone and named with that file; every code line number was re-read in this clone
(`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, 10,276 lines) rather than copied from a
finding, because the findings' line numbers drift with the tree.

There are **two** findings directories in the clone and both were searched:

* `FINDINGS/` — 491 files (the older, class-level record).
* `tools/p2w-bench/FINDINGS/` — 926 files (the per-run record; this is where the 13/14 Dec work and
  `THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md` live).

`FINDINGS/THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md` **does not exist** at that
path; the file of that name is `tools/p2w-bench/FINDINGS/THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md`
and it was read in full. Every other file the brief named was found and read.

---

## 0. Three corrections the reader needs before the table

These are not opinions; each is a measurement that contradicts a number in the brief or in the store.

**(0.1) The Google page counts for the three multi-sheet forms do not agree between runs, and the
14 Dec re-render wins.** `tools/p2w-bench/FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md`
rendered all 16 refusals from the tree and got 13 agreeing with the store and three not:

    document                           want   Google today   store said
    041122-Account_Opening_Form          9        14              12
    Account_Opening_Form_Fillable_filled 9        14              12
    Prakashan_Print_Fidelity_Handbook   10        19              13

and then re-rendered `041122` five times under fresh suffixes: "**14, 14, 14, 14, 14**. So the render
IS stable within a day, and yesterday's single 12 / 12 / 13 is the outlier." The `word/document.xml`
md5 is byte-identical between the 13 Dec asset and the 14 Dec build
(`d630223987a8ce25b04cfd80148501b8`, `036d731247242c7f0503c8fadd123ae4`).
Against that, `FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE-MEASURED-NOT-LANDED-14DEC-relay.md`
and `FINDINGS/14DEC-THE-FLOORED-EXACT-ARM-ADDS-17-GOOGLE-REFUSALS-…-14DEC-relay.md` both carry
12 / 12 / 13, the second saying "Re-measured three times each through uniquely-named uploads: 12, 12,
12 and 13, 13, 13." **Two 14 Dec runs on the same bytes disagree.** This map reports both numbers and
does not choose: the mechanism sections do not depend on which is right.

**(0.2) The store's surplus for those three is stale either way.** `benchmarks/gverify/*.json` carries
`pages=12, pages_previous=14` and `pages=13, pages_previous=19`; the 14/14/19 in the 12 Dec tables is
`pages_previous`, not a measurement.

**(0.3) The 12 Dec "the auto line box clears 10 of 23" table does not reproduce and must not be used
as a target list.** `tools/p2w-bench/FINDINGS/THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md`
§4: "On this engine every one of those is still refused (2 pages, or 3 for `59`). That block was
measured on `fd52b32025558764`… **Nothing in it is a target on today's tree.**" The same file §2 records
that the `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` arm was "Uploaded, then overwritten in the folder by
arm C before any render read it" — i.e. that specific arm was never actually measured on that engine.

---

## 1. Summary table

`G` = Google pages, `src` = source pages, `LO` = LibreOffice pages.
`G store` is what the brief and the store say; `G re-render` is the 14 Dec tree-engine render.
"Refuted" counts distinct fix axes that have been measured and failed **on this document**;
"unlanded" counts axes measured to *work* on this document but not landed for cost or blast radius.

| # | document | src | G store | G re-render | LO | mechanism | refuted | unlanded |
|--:|:--|--:|--:|--:|--:|:--|--:|--:|
| 1 | 041122-Account_Opening_Form | 9 | 12 | **14** | 10 | multi-sheet: 777 × 0.05 pt line boxes Google re-lays at ~1.5 pt, δ≈0.3 pt/box, + two indent-choked table rows | 12 | 1 |
| 2 | 300_prescription_rx | 1 | 2 | 2 | 1 | tail-spill: LO page is 3.7 pt short of paper, Google puts the 31.9 pt disclaimer on sheet 2 | 8 | 1 |
| 3 | 330_cad_drawing_sheet | 1 | 2 | 2 | 1 | `cantSplit` table at `w:tblInd="10840"`; 6 of 8 rows (17 words) spill past 586.5 pt with 8.8 pt left | 6 | 1 |
| 4 | 363_warranty_card | 1 | 2 | 2 | 1 | G-expands 1.64 (worst ratio in the set); surplus = 16 words | 7 | 2 |
| 5 | 401_trifold_brochure | 1 | 2 | 2 | 1 | page-relative anchors become inline content in Google: 27 paragraphs × ~22 pt = 594 pt on a 595.3 pt sheet; the 27th carries 21 anchors | 13 | 0 |
| 6 | 59_landscape_mixed_portrait | 2 | 3 | 3 | 2 | G-expands 1.21; surplus sheet carries only the landscape running header (14 words) | 6 | 3 |
| 7 | Account_Opening_Form_Fillable_filled | 9 | 12 | **14** | 10 | same as #1 (774 boxes, 2,656 anchors) | 12 | 1 |
| 8 | Prakashan_Print_Fidelity_Handbook | 10 | 13 | **19** | 10 | G-expands 1.21; the one genuine band-row overflow in the set (5.8 pt) + 403 × 0.05 pt boxes | 6 | 2 |
| 9 | bus-timetable-station-left-times-right | 1 | 2 | 2 | 1 | G-expands 1.39; 166 of 173 paragraphs are cells written `exact`, so the page rewrite re-lays 7 and Google does not move | 5 | 1 |
| 10 | eq-matrix-05 | 1 | 2 | 2 | 1 | G-expands 2.09 (worst); rewrite ABANDONED; trigger reads 8307 against a 11904 budget = 40 % of the renderer | 4 | 0 |
| 11 | itr-computation-with-slab-table | 1 | 2 | 2 | 1 | G-expands 1.18; cellGrow 6619 vs pinned 1657; the squeeze returns 5 of 8 spilled lines and still spills | 4 | 0 |
| 12 | newspaper-2col-fullwidth-headline | 1 | 2 | 2 | 2 | band row placed at rowTop 169.80 where Google starts it at 288.0 → 864.60 on 842, row moves whole to sheet 2 | 6 | 1 |
| 13 | price-list-2col-dense-right-aligned | 1 | 2 | 2 | 1 | G-expands 1.29; row pitch declared exactly right (`trHeight 328 atLeast` = 16.40 pt = source pitch) | 6 | 1 |
| 14 | price-list-right-aligned-amounts | 1 | 2 | 2 | 1 | G-expands 1.29; pinned 6128 and cellGrow 7448, the largest table debt in the set | 5 | 2 |
| 15 | script-devanagari-heavy-08 | 1 | 2 | 2 | 1 | G-expands 1.44; surplus is ONE line; prediction uses 1.18 em where Noto Serif Devanagari measures 1.555 em | 5 | 0 |

The mechanism column's `G-expands` / `tail-spill` labels and the ratios are from
`FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md`, measured
with `tools/p2w-bench/refusal-map.py` on engine `a8562a56bb5e7cb3` (text ink only, drawings excluded
on purpose). That map's own summary: "**G-expands 10, tail-spill 2, equal 4**" of 16.

---

## 2. Per-document sections

Each section gives (i) the mechanism with the measurement that establishes it, (ii) the model's own
numbers for that page, (iii) the axes already measured and refuted, with a one-line reason, and
(iv) axes measured to work but not landed, kept separate because they are **not** refuted.

Model numbers are the `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` table printed on all 15 in
`tools/p2w-bench/FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md`
§3 (`written` / `extra` / `pinned` / `cellGrow` / `budget` / `auto`), which agrees with the
independent table in
`tools/p2w-bench/FINDINGS/ANCHOR-LINE-TERM-REFUTED-FOR-THE-15-AND-THE-MODEL-VS-GOOGLE-TABLE-14DEC-agent.md`
on every value it repeats.

---

### 1. 041122-Account_Opening_Form — 9 → 12 (store) / 14 (re-render); LO 10

**Mechanism: multi-sheet forms; accumulated line-box drift inside sections, not a misplaced break.**
The document carries 8 `w:br w:type="page"` and 9 sections, and the sections map 1:1 onto the source
pages. What overflows is *inside* a section:

> "**777 / 774 / 403 paragraphs whose entire line box is declared 0.05 pt** (`w:line="1"
> w:lineRule="exact"`) while their runs are 1 pt text. … Google does not implement
> `lineRule="exact"` … so every one of them becomes a real line. A per-box charge δ on a document with
> n boxes per page adds δ·n to that page."
> — `tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md`

The δ window is closed arithmetically from the three documents: "The three windows intersect at
δ ∈ (0.274, 0.395) pt per 0.05 pt box — one number, about **0.3 pt per line box**, reproduces
12 / 12 / 13 from a single construct."

The second, smaller mechanism is a table: two rows of the FORM NO.60 annexure carry a cell indent
measured from a right-hand span — row 1 "declared `trHeight 1682 atLeast` = 84.1 pt, rendered
**280.2 pt**" because the cell is 10,636 twips (531.8 pt) wide and "its paragraph has
`w:ind w:left="9452"` (472.6 pt) → **59.2 pt of text width**"
(`FINDINGS/THE-1PT-BODY-IS-A-SIZE-CARRY-AND-THE-SURPLUS-PAGE-IS-AN-INDENT-13DEC-fixer.md`).
The engine's own ledger confirms a third contributor on two pages:

> `page 5 … AUTOPAGE, SHAVE left=2074 … 18510 OVER by 1674` / `page 6 … left=1799 … 18240 OVER by 1399`
> — `tools/p2w-bench/FINDINGS/THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md`

Model on this page: `written 16646 / extra 237 / auto 16644 / budget 16841` → +42 twips over.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| hard page break landing wrong | the 8 breaks sit exactly on source page boundaries; each of the 9 sections matches exactly one source page at 73–100 % shingle overlap | THREE-BIG-FORMS §3(a) |
| empty paragraphs / empty table rows | deleting all 25 empty body paragraphs and 4 empty rows leaves LO at 10 — not one sheet moves | THREE-BIG-FORMS §3(b) |
| anchored drawings as the carrier | inlining all 2,653 gives 36 sheets, inlining only the 18 full-sheet ones gives 27 — not 12 | THREE-BIG-FORMS §3(c) |
| footer / foot-band overflow | the package contains **no** `word/footer*.xml` and `w:pgMar` is 0 on all sides; there is no footer band | THREE-BIG-FORMS §3(d) |
| 1 pt size carry (`w:sz=2`) as the cause | correcting it to 6 pt gives **12** LO pages and to style sizes **19** — the carry is the only thing holding it near 9 | 1PT-BODY §4 |
| corpus-wide auto line box (`lineRule=auto`, `autoEm 1.18`) | 12 → **14** (and 15 under `autoflow`); it moves where Google breaks the page | FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC-fixer.md |
| `autoEm` constant (1.28, 1.30, 1.45) | 1.28 identical to 1.18 (14/14/19 both); 1.45 corpus-wide 2 fixed / 11 broken | FINDINGS/AUTO-BOX-RAISE-TRADES-2-FOR-11-12DEC-relay.md |
| even shave (`shaveEvenly`) ungated | 26 of 244 documents move, 1 cleared; reverted whole for blast radius | FINDINGS/EVEN-SHAVE-SCOPED-…-14DEC-relay.md |
| even shave scoped to last body page | 21 of 244 still move; "the SIGN of the model's excess is not a property of the page" | same file, §"second measurement" |
| cell-gap / `cellGrow` credit and trigger widening | `cellGrow` is 553 and 395 twips on the two over-budget pages, "an order of magnitude below the debt" | MULTI-SHEET-FORMS |
| anchor-line term (`-Dp2w.anchorLine=1`) | computes 248 twips on 401; on this document the model is +42 twips over and the term does not change the verdict | ANCHOR-LINE-TERM-REFUTED-…-14DEC-agent.md |
| reserve on every rewritten page | clears zero refusals in Google | FINDINGS/RESERVE-ON-EVERY-REWRITTEN-PAGE-CLEARS-ZERO-IN-GOOGLE-14DEC-relay.md |

**Measured, not landed:** `AUTO-CELL-ON-REWRITE` takes it 9 → 11 pages ("one sheet back, still
refused", 22/47) — `tools/p2w-bench/FINDINGS/AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-CLOSES-5-GOOGLE-REFUSALS-COSTS-7-LO-14DEC-agent.md`.
The arm that clears the most here is none: stripping all 2,653 drawings gives 12 → 11, "one page of
the three" (MULTI-SHEET-FORMS).

---

### 2. 300_prescription_rx — 1 → 2; LO 1

**Mechanism: tail-spill.** The only document of the 15 where LibreOffice's page 1 already reaches the
paper:

> "`300_prescription_rx` is 3.7 pt short of the paper in LibreOffice and Google puts its 2-line
> disclaimer (31.9 pt) on sheet 2. This is the one document a gap shave can pay"
> — `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-…-13DEC-relay.md`

Model: `written 16002 / extra 2751 / pinned 927 / cellGrow 1535 / budget 16836 / auto 16664` —
"**172 twips (8.6 pt, one line) of slack** — and Google answers with two pages. So the auto
construct's own sum is **not** the height Google lays; it is short by at least one line"
(THE-HEAD-CONTROL §3).

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| one-sheet auto line box | costs it its LibreOffice page (1 → 2): "the cell paragraphs carry a hairline box (`w:line="10" exact`, 0.5 pt) and LibreOffice honours `exact`" | FINDINGS/ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-AND-COSTS-300-IN-LO-12DEC-fixer.md |
| one-sheet auto with tight-pitch guard (v3/v4/v5/v6) | every variant that removes the guard on rewritten pages breaks it; v5 (cells only) still breaks it | FINDINGS/THE-LO-SAFE-ONE-SHEET-ARM-CLEARS-6-AND-CANNOT-BE-SCOPED-12DEC-relay.md |
| even shave (`EVEN_SHAVE_MAX_TW` = 1200 tw = 60 pt, debt 31.9 pt) | never sees the page: "the page already overruns the writer's own model, so the later squeeze owns the page" | FINDINGS/EVEN-SHAVE-SCOPED-…-14DEC-relay.md |
| floored line unit declared `exact` | 2 → 2, unchanged | FINDINGS/14DEC-FLOORED-BOX-…-14DEC-relay.md |
| `autoSlack` at `GOOGLE_UNDERCOUNT_TW` = 1531 | the shave fired (slack 172, want 1359, gave 1359) and the page went to 15305 twips and **still** spilled | FINDINGS/THE-REWRITE-STOPS-AT-ZERO-SLACK-AND-ZERO-IS-NOT-THE-BOUNDARY-14DEC-fixer.md |
| `autoSlack` gate fixed to compare slack with the boundary | "rendered as an explicit arm/control pair in one batch and answered 2 pages both ways" | FINDINGS/TWO-DEAD-GATES-IN-THE-PAGE-MODEL-…-14DEC-relay.md |
| pinned/unpaid cell growth into the rewrite budget | "unchanged" (unpaid 927) | FINDINGS/THE-PINNED-GROWTH-IN-THE-LADDER-CLEARS-ONE-AND-COSTS-TWELVE-12DEC-relay.md |
| row-height / `trHeight` levers | cell box is not the lever: Google and LO charge the same cell row height (r ≈ 1.10–1.29, `GOOGLE_LINE_EM` 1.18 is correct) | FINDINGS/GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC-fixer.md |

**Measured, not landed:** the same shave at `-Dp2w.autoSlackTw=4000` **clears it 2 → 1** with
LibreOffice share@5 unchanged at 4.76/4.78/28.8 on all three builds — but 50 of 244 documents change
and 48 of those are not refused: "Landing it would be the same trade the broad 1531 arm was refused
for, at four times the size"
(`tools/p2w-bench/FINDINGS/1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md`).

---

### 3. 330_cad_drawing_sheet — 1 → 2; LO 1

**Mechanism: table row growth on a `cantSplit` block that cannot be split, so the remainder is
pushed whole.**

> "The right-hand block is a `cantSplit` table at `w:tblInd="10840"` (542 pt) — not a frame and not a
> text box. The spacer chain plus the same row inflation puts its first row at y 551.5, so only 2 of
> its 8 rows fit and the remaining 6 (17 words) spill past the 8.8 pt left below the last rule at
> 586.5 pt."
> — `FINDINGS/WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md`

Ratio 1.25 (`Gtot 728.2` vs `LOtot 582.4`), surplus 132.2 pt (13DEC map). Model:
`written 11339 / extra 766 / pinned 654 / cellGrow 1640 / budget 11904 / auto 11746` — 158 twips of
slack and still two pages (HEAD-CONTROL §3).

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| flow `lineRule` arms (`auto`, `autoflow`, `autoEm=1.28`) | "2 pages before and 2 pages after, under `auto`, `autoflow` and `autoEm=1.28` alike" | WHY-GOOGLE-BREAKS-EARLY §"What to measure next" |
| `trHeight hRule="exact"` (the row arm) | Google honours it, LibreOffice **hard-clips** below the natural line height: asked 6.55 pt it lays 6.60 and the descender ink falls 18 → 6 | FINDINGS/LO-TRHEIGHT-EXACT-IS-A-HARD-CLIP-AND-KILLS-THE-ROW-ARM-12DEC-fixer.md |
| foot band as section footer (`footPart`) | `FOOTPART 261.36 prev=155.37 … bottomTw=5238` — declines, the line is 261 pt down a 595 pt sheet | ANCHOR-LINE-TERM-REFUTED-…-14DEC-agent.md |
| `autoSlack` at 1531 and at 4000 | "did not fire: no single top-level gap could hold 3.4–3.8k twips" | 1531-IS-NOT-THE-BOUNDARY-…-14DEC-fixer.md |
| pinned cell growth into the rewrite budget | 654 twips is below the `FOOTER_SHAVE_MIN_TW` = 1500 floor, so the arm cannot fire | FINDINGS/THE-PINNED-GROWTH-…-12DEC-relay.md |
| corpus-wide one-sheet auto box | unchanged (2) | FINDINGS/ONE-SHEET-AUTO-CLEARS-10-…-12DEC-fixer.md |

**Measured, not landed:** `AUTO-CELL-ON-REWRITE` — 38/47, still 1 → 2 (AUTO-CELL-BOX-…-14DEC-agent).

---

### 4. 363_warranty_card — 1 → 2; LO 1

**Mechanism: Google lays the same single-sheet content 1.64× taller (the worst ratio in the 15) and
16 words spill.** `Gtot 1284.2` against `LOtot 785.3`, surplus 442.2 pt (13DEC map — the largest
surplus of any single-sheet document). Model: `written 15681 / extra 2985 / pinned 927 / cellGrow
1035 / budget 16836 / auto 16465` — 371 twips of slack, two pages.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| `trHeight hRule="exact"` | LibreOffice clip (see 330) | LO-TRHEIGHT-EXACT-…-12DEC-fixer.md |
| `atLeast`→`exact` byte-patch | "exported PDF position-for-position identical (73 lines, same y) … Google does not read `hRule`" | FINDINGS/18-displacement-DOMINANT-SUBCAUSE-27NOV-agent.md (R2) |
| `autoSlack` 1531 | "shave never fired: no gap could pay" | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC-fixer.md |
| `autoSlack` 4000 | "did not fire: no single top-level gap could hold 3.4–3.8k twips" | 1531-IS-NOT-THE-BOUNDARY-…-14DEC-fixer.md |
| pinned/unpaid cell growth | unchanged (2) | THE-PINNED-GROWTH-…-12DEC-relay.md |
| band-row model | its band row does not overflow the sheet (`rowband.py`: only Prakashan does) | FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-…-12DEC-relay.md |
| per-family `atLeast` lead | a lead sweep on four faces moves LibreOffice ink, not Google's page count | PAGE-COUNT-THE-PER-FAMILY-LEAD-…-14DEC-relay.md |

**Measured, not landed (two):** `autoEm` ≥ 1.45 takes it **2 → 1** (the sweep: 1.15/1.30 → 2,
1.45/1.60/1.75 → 1) — but the corpus-wide arm is 2 fixed / 11 broken, and the guard-pinned version,
which cleared it with 0 page-count regressions, is **refuted on the 42-check Google leg: 73 documents
worse, clean count 13 → 0**
(`tools/p2w-bench/FINDINGS/THE-GUARD-PINNED-1.45-ARM-IS-REFUTED-ON-THE-LEG-IT-WAS-NEVER-MEASURED-14DEC-fixer.md`).
Second: `AUTO-CELL-ON-REWRITE` → 39/42 PASS (AUTO-CELL-BOX-…-14DEC-agent).
This row reached 5 of 5 attempts and is skipped by the queue's own rule.

---

### 5. 401_trifold_brochure — 1 → 2; LO 1

**Mechanism: an anchored, page-relative drawing costs Google a body line, and this page has less than
one line of slack.** Not a height overrun at all — the model judges half a page:

> `401` "judges 6233 of 11904" (HEAD-CONTROL §3) and "Google lays a full sheet"
> (ANCHOR-LINE-TERM-REFUTED-…-14DEC-agent.md). The 13 Dec map measured the surplus page at
> **0.0 pt of text** — "Google emits an EMPTY second sheet" — with `Gtot 596.0` against `LOtot 545.0`
> on a 595.3 pt page.

The arithmetic that fits:

> "Its body is **27 paragraphs**, every one of which asks for an exact line box of 1–45 twips …
> Summed as written, the flow is **9020 twips = 451 pt** — **144 pt of slack** … Let Google lay one
> font-sized line box per paragraph instead. At an average of ~22 pt: 27 paragraphs x 22 pt = 594 pt
> against a 595.3 pt page. **The page is full to within a point, and the 27th paragraph is the one
> carrying the 21 anchored shapes.**"
> — `tools/p2w-bench/FINDINGS/GOOGLE-TURNS-EXACT-INTO-A-MULTIPLE-OF-THE-FONT-SO-27-LINE-BOXES-FILL-THE-SHEET-14DEC-fixer.md`

Behaviourally confirmed: in HEAD the 21 images sit on **page 2**, "Google did not place them at their
`relativeFrom="page"` offsets at all, it flowed them", and "a page-relative anchored object becomes
inline content in Google, and inline content costs at least one line of body flow"
(`tools/p2w-bench/FINDINGS/401-SHAPES-CAUSE-THE-BLANK-SHEET-…-14DEC-fixer.md` §9).

**Axes measured and refuted — 13 of them**

| axis | why it failed | source |
|:--|:--|:--|
| trailing anchor-only paragraph (delete it) | "trailing paragraph deleted outright: 2 pages"; the last two arms are "**byte-identical geometry**" | WHY-GOOGLE-BREAKS-EARLY, addendum |
| trailing paragraph given a character | same geometry, still 2 pages | same |
| move the 21 anchors into `word/header1.xml` | "the images now appear on page 1 **and** on page 2, because a header repeats on every page — and the body still spills" | 401-SHAPES-CAUSE-…-14DEC §9 |
| move the anchors into an existing table cell | page 2 empty of images but still 2 pages | 401-SHAPES-CAUSE-…-14DEC §10 |
| shrink the anchor extent to 1×1 | "the charge is not the extent and not the geometry: **it is the presence of a `w:drawing` in the body at all**" | same, §8 |
| `relativeFrom="page"` → paragraph | same conclusion, it is flowed either way | same |
| count bisection (remove k anchors) | 0 anchors → **1 page**; every k ≥ 1 → 2 pages, so the construct is the anchor, and no count reduction is available | same, §10 table |
| merge the carrier paragraphs | refuted as the mechanism on this document (`corpus-convert.py`'s `_merge_carriers` already merges; measured to matter on `60_page_border`, not here) | ANCHOR-LINE-TERM-REFUTED-… §"A pipeline defect" |
| anchor-line term `-Dp2w.anchorLine=1` | computes `ANCHORLINE tw=248 written=6233 budget=11904` — 248 twips against 5671 twips of model slack, so "the judgement does not move and the bytes do not change" | ANCHOR-LINE-TERM-REFUTED-… |
| foot band / `footPart` | 13 of 15 never reach the guard; 401 is one of them | same |
| flow `lineRule` arms | unchanged at 2 under `auto` and `autoflow` | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |
| body-gap shave (`autoSlack`) | the document's largest `w:before` is 1469 twips and the arm needs 1606: "the body-gap lead … is **dead on that document**" | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC-fixer.md |
| reserve on every rewritten page | clears zero | RESERVE-ON-EVERY-REWRITTEN-PAGE-…-14DEC |

**Not established:** which of the two remaining constructs is right — see §3 U5/U6.

---

### 6. 59_landscape_mixed_portrait — 2 → 3; LO 2

**Mechanism: a full-height anchored frame plus a running-header block that Google puts on a sheet of
its own.** Ratio 1.21 (`1697.4` vs `1399.3`), surplus 13.4 pt (13DEC map). The 11 Dec probe read the
surplus sheet's text:

> "its 14 words are `SVIT · Civil · Engineering · • · Site · visit · report · • · Page · 2 ·
> (landscape) · Page · 2` — the landscape page's **running header**, placed alone at the very top of
> sheet 3. Both Google pages end in a drawing at exactly the sheet edge (595.5 of 595.3), i.e. a
> full-height frame/band. … its overrun is **an anchored full-sheet frame plus a header block that
> Google puts on a sheet of its own**, not the flow line box."
> — `FINDINGS/THE-AUTO-CONSTRUCT-WAS-NOT-SCOPED-TO-THE-PAGE-11DEC-relay.md`, addendum

Model: page 1 `written 11138 / extra 1458 / auto 11310 / budget 11904`, page 2 `16313 / … / 523 slack`;
page 2's `AUTOSLACK slack=594 want=3406`.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| line-box arms (the family built for the 10 that cleared in 12 Dec) | "The line-box arm is the wrong arm for it" | THE-AUTO-CONSTRUCT-WAS-NOT-SCOPED-TO-THE-PAGE-11DEC |
| `autoEm` 1.45 / guard-pinned 1.45 | clears it (3 → 2) but the arm is refuted on the 42-check Google leg (73 worse, clean 13 → 0) | THE-GUARD-PINNED-1.45-ARM-IS-REFUTED-…-14DEC-fixer.md |
| even shave ungated | clears it — and moves 26 of 244 documents; "That is displacement bought for one page" | EVEN-SHAVE-SCOPED-…-14DEC-relay.md |
| even shave scoped to the last body page | 21 of 244 still move; the scope does not discriminate | same, §"second measurement" |
| `autoSlack` at 1531 | 2 → 2, "both still refused", and share@5 moved 0.01 → 14.67 for no page | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC-fixer.md |
| pinned/unpaid cell growth | 3 → 3 unchanged | THE-PINNED-GROWTH-…-12DEC-relay.md |

**Measured, not landed (three):** `autoSlackTw=4000` → **3 → 2 CLEARED**, LibreOffice share@5
identical to three significant figures (14.67/16.23/4.8) at both shave depths (1531-IS-NOT-THE-BOUNDARY);
the gate-fixed `autoSlack` → **CLEARED** (TWO-DEAD-GATES §1); `AUTO-CELL-ON-REWRITE` → 40/42 PASS
(AUTO-CELL-BOX-…-14DEC-agent). All three were withheld for blast radius, not for measurement.

---

### 7. Account_Opening_Form_Fillable_filled — 9 → 12 (store) / 14 (re-render); LO 10

**Mechanism: the same as #1.** Same docx plus form values: `774` × 0.05 pt boxes (vs 777), 2,656
anchors (vs 2,653), the same 8 breaks and 9 sections, the same two indent-choked rows
(`w:ind 472.6 pt` in a 531.8 pt cell). Model `16646 / 237 / auto 16644 / budget 16841` — identical to
041122 to the twip. The 13DEC map gives it `LOedge 433.5` (against 041122's 581.6), which is the only
number that separates them.

**Axes measured and refuted:** the same twelve as #1 (hard breaks, empty paragraphs/rows, anchors as
carrier, footer — none exists, 1 pt size carry, corpus-wide auto box 12 → 14/15, `autoEm` constants,
even shave, last-page scope, anchor-line term). The 1 pt carry's own prediction is explicit: "the two
documents go from 10 to 12 LibreOffice pages, so their page-count refusal does **not** close"
(1PT-BODY §(d)).

**Measured, not landed:** `AUTO-CELL-ON-REWRITE` → 9 → 11 (one sheet back, still refused, 22/47).

---

### 8. Prakashan_Print_Fidelity_Handbook — 10 → 13 (store) / 19 (re-render); LO 10

**Mechanism: line-box drift (403 × 0.05 pt boxes) plus the only genuine band-row overflow in the
class.**

> "`Prakashan_Print_Fidelity_Handbook` over by 5.8 pt (top 214.6 + row 633.2 = 847.7 on 842)"
> — `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-…-12DEC-relay.md`

and the positive control for the drift mechanism:

> "apply **only** that rewrite in LibreOffice and the page count goes **10 → 13**, which is Google's
> measured 13 to the sheet. Nothing else was changed."
> — THREE-BIG-FORMS §3(e)

The surplus sheet carries 46.4 pt of real 8 pt text (THREE-BIG-FORMS), against 041122's 1.1 pt — the
13DEC map's `surplus 45.2` agrees. Its sections 2, 3 and 6 are the three that overflow.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| corpus-wide auto box / `autoflow` | 13 → **19** under both; 2 to 6 pages longer | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |
| empty paragraphs and empty rows | deleting all 13 + 1 leaves LO at 10 | THREE-BIG-FORMS §3(b) |
| anchors (502) | inlining them leaves 13, i.e. the count does not move | THREE-BIG-FORMS §3(c) |
| band-row model as the class explanation | it is the only document of 23 whose band row overflows; "The band row is not the class's explanation" | BAND-ROW-HYPOTHESIS |
| footer / foot band | no `word/footer*.xml` in the package | THREE-BIG-FORMS §3(d) |
| `autoSlack` / gap shaves | the page's debt is in rows and boxes, not in gaps (`cellGrow` 1376 in the model) | THE-HEAD-CONTROL §3 |

**Measured, not landed (two):** the floored line unit declared `exact` → **19 → 13** (improved, still
refused) — but corpus-wide that arm adds 17 Google refusals (15 → 31 over 84 documents)
(`FINDINGS/14DEC-THE-FLOORED-EXACT-ARM-ADDS-17-GOOGLE-REFUSALS-…-14DEC-relay.md`);
`AUTO-CELL-ON-REWRITE` → 10 → 11, two sheets back (27/47).

---

### 9. bus-timetable-station-left-times-right — 1 → 2; LO 1

**Mechanism: Google lays it 1.39× taller (surplus 114.4 pt) and the page is a table, so the page
rewrite cannot reach it.**

> "the rewrite fires (exact 16159, google 17458, budget 16836) and the emitted `word/document.xml`
> carries **7 auto paragraphs against 166 exact ones** — 166 of the page's 173 paragraphs are cells.
> The rewrite pays 2224 twips of its own model height and Google's render does not move at all."
> — `tools/p2w-bench/FINDINGS/AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-…-14DEC-agent.md`

Model: `written 16159 / extra 1299 / pinned 4224 / cellGrow 6303 / auto 13935` — the rewrite lands
**2901 twips under** the budget and Google still answers two pages, so the model is low by ≥ 622 twips
(ANCHOR-LINE-TERM table: `over in Google +622`).

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| pinned/unpaid cell growth into the budget | 2 → 2 unchanged (unpaid 4224) | THE-PINNED-GROWTH-…-12DEC-relay.md |
| flow-only auto box (`autoflow`) | 2 → 2 | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |
| `autoSlack` at 1531 | not in the seven the rewrite writes at 158–649 twips of slack; the arm cannot reach a page whose excess is not the whole sheet | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC |
| `trHeight` exact / cell `w:line` | Google ignores `w:line` in a cell (0–300 tw flat at 12.4–12.5 pt) and `exact` clips LibreOffice | GOOGLE-IGNORES-W-LINE-…-12DEC + LO-TRHEIGHT-EXACT-…-12DEC |
| row-charge arms generally | "Google and LibreOffice charge the same row height inside a cell — the row-height lever is dead" | GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC |

**Measured, not landed:** `AUTO-CELL-ON-REWRITE` → **41/42, PASS** (cleared), at the cost of 7
LibreOffice documents across the corpus.

---

### 10. eq-matrix-05 — 1 → 2; LO 1

**Mechanism: model under-prediction, at the largest ratio in the set (2.09).** `Gtot 1035.8` against
`LOtot 496.6`; the surplus page holds 193.8 pt of the equation matrix (13DEC map). The rewrite is
abandoned and the trigger is not reachable:

> "the arm that should fire on these does not fire, because its trigger is
> `writtenTw + googleExtraTw > pageBudgetTw` and on `eq-matrix-05` that reads 6233 + 2074 = 8307
> against a 11904 budget — the writer's own sum is 40 percent of the height Google actually lays."
> — `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-…-13DEC-relay.md`

HEAD-CONTROL §3 prints the same page as `written 8447 / extra 4560 / pinned 3904 / cellGrow 3904 /
auto 8324 (ABANDONED)`.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| the table rows as the shortfall | "The 11 rows are 1305 tw of an 8447 tw page model and their charge (3760 tw from the emitted bytes) already exceeds the 12 Dec probe's prediction for what Google lays in them (4454 tw). The rows explain none of the 12392 tw shortfall" | `FINDINGS/EQ-MATRIX-SHORTFALL-IS-NOT-IN-ITS-ROWS-14DEC-relay.md` |
| `cellGrow` vs shortfall comparison | "compares a row charge against a whole page's shortfall and is not two measurements of one quantity" | EVEN-SHAVE-SCOPED-…-14DEC-relay.md |
| body-gap shave | "the whole document's largest `w:before` is 1469 twips and the arm needs 1606 … it is a measured zero" | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC |
| flow `lineRule` arms | 2 → 2 under `auto` and `autoflow` | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |

**Not established:** where the ~650 pt sits — the finding names "the 25 prose/equation paragraphs,
whose declared boxes are 5655 tw" as the remaining candidate and does not measure it.

---

### 11. itr-computation-with-slab-table — 1 → 2; LO 1

**Mechanism: table row growth the rewrite cannot pay, with a partial squeeze measured.** Ratio 1.18,
surplus 107.6 pt (13DEC map). Model: `written 16773 / extra 866 / pinned 1657 / cellGrow 6619 /
budget 16836 / auto 17081` — the rewrite lands **over** budget by 245 twips.

The one arm that moved it at all:

> "`itr-computation-with-slab-table` | 1657 | 2 | 2 | unchanged, but page 1 moved 38 -> 43 of the
> source's 46 lines" — and "on `itr` the squeeze returned five of the eight lines that had spilled"
> — `FINDINGS/THE-PINNED-GROWTH-IN-THE-LADDER-CLEARS-ONE-AND-COSTS-TWELVE-12DEC-relay.md`

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| pinned/unpaid cell growth into the budget | 2 → 2; five lines returned of eight | THE-PINNED-GROWTH-…-12DEC |
| flow `lineRule` arms | 2 → 2 | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |
| `AUTO-CELL-ON-REWRITE` | 40/47, "still 1→2" | AUTO-CELL-BOX-…-14DEC-agent |
| `autoSlack` gap shave | not among the pages the rewrite writes with 158–649 twips of slack; `auto 17081` is already over budget so the shave has no boundary to reach | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC |

---

### 12. newspaper-2col-fullwidth-headline — 1 → 2; LO 2

**Mechanism: a band row placed from a model that is 118 pt optimistic about the content above it, so a
576.6 pt row that does not fit moves whole to sheet 2.**

> "the writer places the band row at rowTop = 169.80 pt / Google's masthead + headline ink ends at
> 288.0 pt … 288.00 + 576.60 = 864.60 pt on an 842 pt sheet — 22.6 pt over. So the row does not fit
> where Google actually starts it, and Google moves it whole to page 2 … **The writer's model is 118 pt
> optimistic about the height of everything above the columns.**"
> — `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-…-12DEC-relay.md`

The 13 Dec map measured it `equal` (`Gtot 1661.7 = LOtot 1661.7`) with a surplus of **819.7 pt** — the
largest surplus in the table, consistent with a whole band row moving. Model: `written 16389 /
extra 12863 / budget 16836` — "0.76× the sheet" (THE-REWRITE-STOPS §3), the second-worst model error
in the class.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| flow line box (`auto`, `autoflow`, `autoEm 1.18`) | "measured twice now, both times unchanged, and the pitch is already correct" (Google 12.1 pt vs source 12.4 pt) | BAND-ROW-HYPOTHESIS §1, §5 |
| band-row model as a class-wide change | 19 of 23 refusals have no band row at all | BAND-ROW-HYPOTHESIS §3 |
| `footPart` (foot band as section footer) | `FOOTPART 819.32 … fires` — "and this document is refused anyway: Google lays 29252 tw of height against a 16836 tw budget" | ANCHOR-LINE-TERM-REFUTED-…-14DEC-agent |
| `autoSlack` at 1531 | no gap could hold the debt (part of the six the broad arm failed to clear) | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC |
| pinned growth | pinned = 0 in the model; the debt is the band row, not a table | HEAD-CONTROL §3 |
| column-width defect | "The columns are also the same width in both renders … so the extra lines are Google's own wrapping of the substitute face, not a column-width defect the writer can fix" | BAND-ROW-HYPOTHESIS §2 |

**Measured, not landed:** the floored line unit declared `exact` clears it **2 → 1** — the single
Google win of that arm, at a corpus cost of 17 new refusals.

---

### 13. price-list-2col-dense-right-aligned — 1 → 2; LO 1

**Mechanism: table row growth downstream of the engine — the declaration is already exactly the
source's pitch.**

> "the shipped `.docx` writes `w:trHeight 328 atLeast` (16.40 pt) and, in every cell, `w:before="317"
> w:line="11" w:lineRule="exact"` — `before + line = 328 tw` exactly. The source PDF's own row pitch is
> **16.40 pt**. The engine asks for precisely what the page drew. The defect is downstream of the
> engine."
> — `FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md`

Ratio 1.29, surplus 135.9 pt (13DEC map). Model: `written 16215 / extra 933 / pinned 5561 /
cellGrow 7262 / auto 15231`.

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| ten spacing declarations in Google (incl. the natural-line-box form) | "Google's table row advance is not controllable by any spacing declaration" | TABLE-ROW-PITCH-8-VARIANTS |
| blanket −10 twips on every row | 41/42 → 40/42 by turning `46_text_crossing_rule` 0 → 2 | DocxWriter row-height note, `:8805` region (measured 27 Nov) |
| `trHeight` exact / `atLeast`→`exact` | LO clip; and the byte-patch is position-identical in Google | LO-TRHEIGHT-EXACT-…-12DEC; 18-displacement-DOMINANT-SUBCAUSE-27NOV (R2) |
| pinned/unpaid cell growth | 2 → 2 (unpaid 5561) | THE-PINNED-GROWTH-…-12DEC |
| `autoSlack` 1531 | "price-list-2col: `gave=1088`, then `AUTOSCOPE total=6241` and no `AUTOSCOPE-PAY` line at all — the last gap had nothing left to give" | HEAD-CONTROL §3 fact 3 |
| flow `lineRule` arms | 2 → 2 | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |

**Measured, not landed:** `AUTO-CELL-ON-REWRITE` → **40/42 PASS** (cleared), at 7 LO documents'
cost corpus-wide.

---

### 14. price-list-right-aligned-amounts — 1 → 2; LO 1

**Mechanism: the largest table debt in the set — pinned 6128, cellGrow 7448 on a 16836 budget — with
only 1077 twips of predicted line excess.** Ratio 1.29, surplus 199.0 pt (13DEC map). Model:
`written 16056 / extra 1077 / pinned 6128 / cellGrow 7448 / auto 16187` (649 twips of slack).

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| `autoSlack` at 1531 | in the six the broad arm failed to clear; share@5 moved for no page | THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC |
| even shave | one of the six documents the ungated shave changed without clearing | EVEN-SHAVE-SCOPED-…-14DEC |
| `trHeight` / cell `w:line` | row-height lever dead (same probe as #9) | GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC |
| flow `lineRule` arms | 2 → 2 | AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC |
| `atLeast`→`exact` byte-patch | position-identical in Google | 18-displacement-DOMINANT-SUBCAUSE-27NOV (R2) |

**Measured, not landed (two):** the pinned-growth arm **clears it 2 → 1** (unpaid 6128) but "17
documents rose, and 12 of them are not refused in Google at all" → refused by the gate
(THE-PINNED-GROWTH-…-12DEC); and `AUTO-CELL-ON-REWRITE` → **39/42 PASS** but "it buys a page count
with ink" — LibreOffice share@5 2.08 → 15.46 on this very document.

---

### 15. script-devanagari-heavy-08 — 1 → 2; LO 1

**Mechanism: the model charges 1.18 em on a face that lays 1.555 em, so ~0.375 em per line is never
charged; the surplus is one line.**

> "the surplus page carries **one line** — 73 characters, the exercise line
> `अभ्यास: उपर्युक्त शब्दोंं को तीन बार लिखिए...`"
> — `tools/p2w-bench/FINDINGS/401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md`

Model: `written 12791 / extra 2717 / pinned 0 / cellGrow 1729 / budget 16836` → "**1328 twips of
SLACK** … A page with 1328 twips (66 pt) of slack in the writer's own model, no rewrite and no
squeeze, and Google lays a second sheet" (HEAD-CONTROL §3–4). The face is measured in the engine's
own debug: `LEADDBG face=BAAAAA+NotoSerifDevanagari-Regular natEm=1.555 size=11.0`
(PAGE-COUNT-THE-PER-FAMILY-LEAD-…-14DEC-relay.md §5).

Second, smaller debt: "**425 missing twips are the cell paragraphs' `w:before`**. 546 tw are declared
across the 21 cell paragraphs and only 182 survive, because every route from a cell's space-before to
the page runs through a per-row `Math.max` … and then the row's `w:trHeight 580 atLeast` floor"
(`FINDINGS/DEVANAGARI-425-TWIPS-ARE-THE-CELL-SPACE-BEFORE-14DEC-relay.md`).

**Axes measured and refuted**

| axis | why it failed | source |
|:--|:--|:--|
| one-sheet auto box | LibreOffice share@5 **1.69 → 93.21** | FINDINGS/THE-ONE-SHEET-AUTO-BOX-IS-NOT-FREE-…-12DEC-relay.md |
| widening the cell-grow gate | 1.69 → 93.31 (the field's own javadoc records this document by name) | GOOGLE-HONOURS-A-CELLS-W-BEFORE-…-12DEC-fixer.md |
| per-family `atLeast` lead | best value 12.10 against HEAD's 1.69; "destroyed on either side" (47.04 at lead 0, 44.59 at 0.7) | PAGE-COUNT-THE-PER-FAMILY-LEAD-…-14DEC |
| cell wrap counted by the run's advance | `cellWrapLines` is inert — it changes no page count and no ink | CELLWRAP-INERT-AND-THE-LINE-HEIGHT-IS-PER-FACE-14DEC-agent |
| `auto`/`autoflow` box | no rewrite is emitted at all ("— no rewrite" in the HEAD-CONTROL table) | HEAD-CONTROL §3 |

**Not established:** the per-face **prediction** (as opposed to the written box) has been analysed and
partly built but never carried to a corpus-wide Google leg — see §3 U1.

---

## 3. What no run has measured

Only axes that (a) no finding in either directory reports a measurement of, and (b) I can point at
code for. Each entry names the file and line the axis would touch, re-read in this clone.

---

### U1. The face's own line height as the *prediction*, carried from the font descriptor

The engine predicts Google's excess as `1.18 em − hairline` for every face (`GOOGLE_LINE_EM`,
`DocxWriter.java:192`; `googleLineExcessTw`, `:5824`; call sites `:5516`, `:6447`, `:9459`, `:9570`;
`autoBoxDeficitOfParagraph` `:775`). The measured value for Noto Serif Devanagari is **1.555 em**
(LEADDBG line above), and the engine knows the face — it simply does not pass it:
`googleLineExcessTw(float size)` takes size only.

What has been measured is *widening the constant*: attempts 2–4 of
`tools/p2w-bench/FINDINGS/11DEC-THE-LINE-BOX-PREDICTION-IS-ONE-FACE-AND-WIDENING-IT-IS-REFUTED-fixer.md`
swept `gem` 1.18 → 1.277 and showed "there is no value that catches 370 and spares 317, because 370's
requirement is above 317's threshold". The same file names the descriptor route and states plainly:
"It is not attempted here … The ratio has to come from the font descriptor (ascent + descent +
lineGap), which `PdfToWord.Box` does not carry today — it exposes `size`, `y` and `bottom`, and
`bottom - y` is the glyph box, not the line box."
`tools/p2w-bench/FINDINGS/LINE-HEIGHT-IS-PER-FACE-AND-NEITHER-RENDERER-AGREES-14DEC-agent.md` takes
this further as a read-only investigation ("achievable, and where it breaks") and does not build it.
**No corpus-wide arm with a per-face prediction has been rendered in Google.**

Code it would touch: `PdfToWord.Box` (to carry the metric), `DocxWriter.java:5824`
(`googleLineExcessTw`), `:192` (`GOOGLE_LINE_EM`), `:775`, `:9459`, `:9570`.

---

### U2. Scope the auto path's first-line correction

`DocxWriter.java:302` (inside `spacing()`): `if (pageFirst) b += Math.round((1f - LINE_BASE) * (boxTw - lineTw));`
with `LINE_BASE = 0.8f` at `:364`. The 13 Dec capture of `ctx.newPage` on the second flow path
turned this correction on for the first time on a path where the layout was already correct, and it
is worth **+12.37 points on `316_contract_with_schedules`** (2.60 → 14.97) against **−35 on the Indic
pair**. The finding's own words: "**A scope for that correction — not a lead constant — is the next
attempt**, and the discriminator is measurable without a corpus build … **That is the one unmeasured
combination**" (`PAGE-COUNT-THE-PER-FAMILY-LEAD-…-14DEC-relay.md` §5b). No run has built it.

Code: `DocxWriter.java:302` and the `pageFirst` argument threaded from `:6601` region.

---

### U3. A geometric predicate that separates "page already fits" from "page needs the shave"

Every shave arm in this class dies on the same rock: the arm cannot tell a refused page from a clean
one. Measured counts of documents moved for one page bought: 26 of 244 (even shave), 21 (last-page
scope), 28 (gate-fixed autoSlack), 50 (autoSlack 4000), 29 (broad autoSlack), 77 (floored exact).
`tools/p2w-bench/FINDINGS/1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md` §4 states
the requirement and states that it is unmet: "the arm should fire only on a page whose *source* page
count is already known to be violated, which is a fact about the Google render and not about the
model — so the scope has to come from the refusal list, not from a threshold in `DocxWriter`. Until
something can scope it that way, 4000 stays a probe."

Code: the guards themselves — `DocxWriter.java:2175–2184` (CELLGAP), `:2217` (the AUTOPAGE trigger),
`:2450–2453` (autoSlack gate), `:2536–2545` (even shave + `EVEN_SHAVE_MAX_TW` at `:1335`).

---

### U4. Emit one shape per drawn path instead of one per fragment

`041122` carries 2,653 anchored shapes for **one** image in the source (`08_image_count` render 2653,
source 1). Stripping every `<w:drawing>` takes Google from 12 to **11** — one page of the three — and
the finding's conclusion is explicit about what was and was not tried:

> "Removing the drawings is not a fix — the rules are the form. The fix is emitting one shape per
> drawn path instead of one per fragment, or grouping them, and it needs a 244-document convert,
> `p2w.py` scoring and `regress.py --check` before it can land. It is the next run's first job on this
> class."
> — `tools/p2w-bench/FINDINGS/THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md`

Nothing has measured a coalescing arm. (The `_merge_carriers` Python post-pass at
`corpus-convert.py:712` merges carrier *paragraphs*, not shapes, and the finding above measures it as
mattering on `60_page_border`, not on these.)

Code: the shape emitter and `flushShapes`; `Ctx.anchorCount` (`DocxWriter.java:1571`, incremented at
`:7814`), and the carrier path around `:3062` (`wp:positionH/V relativeFrom="page"`).

---

### U5. 401: a full-sheet background drawn as cell shading or a paragraph border instead of an anchored rectangle

All nine anchor constructs fail (see §2.5). The finding names the two it could not run:

> "1. **Do not draw a full-sheet background as an anchored rectangle.** A single-cell table with cell
> shading (or a paragraph with a full-page border) is honoured by Word, LibreOffice and Google at zero
> flow height. This is the construct that would clear the shape-heavy population in section 6.
> 2. **Charge the anchor line exactly, in the layout model.** … A term of `lineHeightTw *
> anchorParagraphs` is exact and would let the existing shave fire only on pages that genuinely
> overflow. … Both are engine changes and both need the full-corpus regression, which is the correct
> next step and is not something this run had the slot to measure honestly."
> — `tools/p2w-bench/FINDINGS/401-SHAPES-CAUSE-THE-BLANK-SHEET-…-14DEC-fixer.md` §9

The finding also states the population it would apply to: "it applies to the shape-heavy population in
section 6 — 14 of the 15 Google refusals."

Code for (2): the page model's `googleExtraTw` (`DocxWriter.java:1632`, incremented at `:5516` and
`:6447`) has no anchor-paragraph term; `anchorCount` (`:1571`, `:7814`) is the count that would feed
it. Code for (1): the anchor emission at `:3062`.

---

### U6. Where `eq-matrix-05`'s ~650 pt actually sits

The one document of the 15 whose model is at 40 % of the renderer and where the rewrite is abandoned.
The static measurement is exact about what it *excludes* and explicitly does not locate the debt:

> "The rows explain none of the 12392 tw shortfall; ~650 pt has to sit in the 25 prose/equation
> paragraphs, whose declared boxes are 5655 tw."
> — `FINDINGS/EQ-MATRIX-SHORTFALL-IS-NOT-IN-ITS-ROWS-14DEC-relay.md`

No run has measured those 25 paragraphs against a Google render.

Code: the flow paragraph emitter (`googleExtraTw` at `:6447`) and the equation/`w:sz`-mixed path
(`autoBoxDeficitOfParagraph`, `:775`, which returns 0 unless a paragraph carries two different sizes —
`if (!auto || !mixed || line < 0 || maxSz <= 0) return 0;`).

---

### U7. The `w:trHeight` is written before the cells that decide it

`tools/p2w-bench/FINDINGS/ROW-HEIGHT-SPEC-THE-TRHEIGHT-IS-WRITTEN-BEFORE-THE-CELLS-THAT-DECIDE-IT-13DEC-agent.md`
names a structural ordering defect in the row emitter. It is a spec/analysis finding; no arm is
reported against it in either directory, and no page count is attributed to it. I record it as
unmeasured and flag that I did not verify its claim line by line.

Code: `DocxWriter.java:9038–9039` (ordinary table path, `hRule="atLeast"`) and `:3952` (band/column
path, `hRule="exact"`), with the row charge computed at `:3935` and `:9459`.

---

### Axes the brief listed that are **not** in this section, and why

Every axis named in the brief has been measured — none of them is unmeasured:

* **auto line box 1.18 / 1.45** — measured (12 Dec sweeps; 14 Dec guard-pinned refutation on the
  42-check leg).
* **autoflow** — measured (12 Dec, and `THE-FLOW-ONLY-AUTO-BOX-COSTS-41-DOCUMENTS-ON-THE-LO-LEG-14DEC-fixer.md`).
* **trHeight exact / atLeast** — measured both directions (Google honours `exact`; LibreOffice clips;
  `atLeast`→`exact` is position-identical in Google).
* **even shave** — measured ungated and last-page-scoped.
* **cell gap** — measured (`CELLGAP` credit legitimate; Google honours a cell's `w:before` 1:1).
* **last-page scope** — measured (21 of 244; "the SIGN of the model's excess is not a property of the
  page").
* **floored line unit** — measured (77 of 244; +17 Google refusals).
* **abandon-test arm** — measured and refuted on the Google 42-check leg (73 worse, clean 13 → 0).

---

## 4. What is not established, stated as such

1. **The Google page count of the three multi-sheet forms.** Two 14 Dec runs on byte-identical docx
   disagree (14/14/19 × 5 vs 12/12/13 × 3). Not established which is right; the mechanism sections do
   not depend on it.
2. **Whether the 12 Dec "auto clears 10 of 23" per-document wins are reproducible at all.** The
   staging-folder finding says no, and says one of those arms was never rendered. The per-document
   claims in `AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC-fixer.md` are therefore quoted here only as
   *refutations* (where the documents got worse), never as clearances.
3. **Which construct should clear 401.** Two are named and neither is measured (§3 U5).
4. **Where eq-matrix-05's shortfall sits** (§3 U6).
5. **Whether Google's `exact`→percentage floor is absolute or proportional to font size.** Named in
   `GOOGLE-TURNS-EXACT-INTO-A-MULTIPLE-OF-THE-FONT-…-14DEC-fixer.md` as "**That test has not been
   run**" (one import of the same 0.65 pt exact spacing at 10 / 20 / 40 pt).
6. **`ROW-HEIGHT-SPEC-…-13DEC-agent.md`'s ordering claim** — recorded as unmeasured, not verified here.
