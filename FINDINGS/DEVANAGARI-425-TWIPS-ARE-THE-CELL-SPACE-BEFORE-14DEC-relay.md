# script-devanagari-heavy-08 — the term the page-height prediction does not charge

Static read of `benchmarks/gv-auto/script-devanagari-heavy-08.docx` against
`engine/DocxWriter.java` @ HEAD (`git clone --depth 1`, read-only; nothing built, pushed or uploaded).
Census numbers used as given: written 12791 + extra 2717 = 15508 against a 16836 budget.

## 0. What is on the page (from `word/document.xml`)

12 top-level `w:p` · 1 `w:tbl` = 7 rows x 3 cells = 21 cell `w:p` (33 paragraphs, matching the 14 Dec
census) · 8 `w:drawing`, all anchored inside paragraph 0 · `w:pgMar top="1101"` (the first paragraph's
`w:before`, moved there by `foldTopGapIntoMargin` **after** the page test) · 7 x `w:trHeight 580
hRule="atLeast"` + `w:cantSplit` · no `w:header`/`w:footer` part · `w:lineRule` is `auto` on every
paragraph except one spacer, which is `exact`.

Answering the checklist at task step 4 directly: **there is no uncharged empty paragraph other than
the table spacer (and that one is charged), no paragraph that carries only a drawing (all 8 drawings
sit in paragraph 0, which carries text and is charged), no section-break paragraph (the `w:sectPr` is
a bare child of `w:body`), exactly one paragraph after the last `</w:tbl>` (charged 359 tw), and no
`w:pStyle` that escapes the sum (only `TableText`, on the 21 cells).**

## 1. (a) The accounting

What `spacingTw` (`:633`) actually sums, plus what `googleExtraTw` (`:5769`) adds:

| term | where | count | twips |
|:--|:--|--:|--:|
| top-level `w:before` | `:649`, `depth == 0` | 12 | 4688 (incl. the 1101 later folded to `w:pgMar`) |
| top-level `w:line` | `:649` | 12 | 2798 (10x240 + 158 + 240) |
| `w:trHeight` | `:660`, no depth test | 7 | 4060 |
| **sum = written** | | | **12647** from these bytes; census 12791 (see (d)) |
| Google line excess | `:5468`, `:6394` | 11 x 247 | **2717** |
| **judged height** | | | **15508 of 16836 -> 1328 tw of slack** |

What is on the page and is charged by **neither** half:

| # | term | count | twips | why it is not charged |
|:--|:--|--:|--:|:--|
| 1 | **cell `w:before`** (20/22/24/26/28/30/32) | 21 | **546** | dropped by `depth == 0` at `:649`; `:9409` adds only `cellLines * googleLineExcessTw`, never the space-before |
| 2 | cell `w:line` (240 each) | 21 | 5040 | same; and Google ignores a cell's `w:line` (12 Dec Drive probe, 0->300 tw moved nothing) |
| 3 | ruled-row quantum `rowExcessTw = 15 * pageRuledRowCount` | 7 rows | 105 | computed at `:8179`, spent only on the spacer's room test, never added to `writtenTw` |
| 4 | anchored drawings in p0 (6 x 28.85 pt + 2 x 1 pt) | 8 | 3502 | `behindDoc="1"` + `wrapNone`, floats; see the corpus test below |
| 5 | the spacer paragraph's own excess | 1 | 247 | 2717 = 11 x 247 for 12 paragraphs: the spacer is the one paragraph the flow's excess never reaches |
| 6 | the spacer's `w:line="158" exact` on an `sz=2` mark | 1 | **-124** | Google lays it at 2.5873*max(L/240,0.06) = 34 tw, so this paragraph is *over*-charged (`:8182`) |

## 2. (b) The unnamed term

**The 21 table-cell paragraphs' `w:before` — 546 twips, of which the model sees only 182.**

It is the only positive term on the page that (i) is declared in the bytes, (ii) no term of the
prediction reads, and (iii) is large enough to close the 425. It is invisible for a structural
reason, not a constant one: every path by which a cell's space-before could reach the page goes
through a **per-row `Math.max`** — `rowContentTw` (`:9410`), `rowGrowTw`/`rowPinnedExcessTw`
(`:9411-9412`) — so the row is charged the *tallest* cell's gap (32, 30, 28, 26, 24, 22, 20 = 182 tw)
and the other 364 tw of declared space-before reach nothing at all. Then `rowHeightTw` (580, the
drawn pitch, `:8764`) is larger than `rowContentTw` (285), so even the 182 is absorbed by the
`hRule="atLeast"` floor and `cellGrowPinnedTw` reads 0.

Line numbers: emitted `:9412` (`cellParaXml(inner, cp, beforeTw, boxTw, ...)`), dropped `:649`,
absorbed `:8764`/`:9516`, and read by the page test only at `:2216` (which reads `cellUnpaidTw`, 0).

## 3. (c) The arithmetic, and the one-line change

    15508 judged  +  902 (1.18 -> 1.555 em on 11 lines: 247 -> 329 tw each)  =  16410
    16836 - 16410 = 426   <- the 425 the 14 Dec relay leaves open

Three declared terms on this page are >= 426 and uncharged: #2 (5040), #4 (3502), #1 (546).
#2 is refuted by measurement (Google ignores a cell's `w:line`). #4 is refuted corpus-wide — I summed
every `<wp:extent cy>` in the 15 refused `.docx` and the drawing total does not track the Google-minus-
LibreOffice gap (041122: 48417 pt of shapes against an 845.8 pt gap; 363_warranty_card: 453.7 against
498.9; script-devanagari: 175.1 against 283.2). #1 is what is left, and it brackets the number:
**182 (row max) < 426 < 546 (sum)** — which is why a change written in the row-max idiom cannot fire
this page and a change that charges the sum can.

**The change:** at `:9516`, charge the row's cell space-before *sum* to the page instead of letting
the row's `Math.max` and its `atLeast` floor swallow it —
`ctx.cellGrowTw += rowGrowTw + rowBeforeTw;` (new `rowBeforeTw` = `Σ beforeTw` over the row's cells,
reset per row next to `rowGrowTw` at `:9409`).

**What would falsify it:** (1) build it, render this document through Drive — if the page test fires
and Google still answers 2 sheets, the rewrite runs and fails and the height Google lays is elsewhere;
(2) the 12 Dec cell probe used a table with **no** `w:trHeight`; repeat it with
`w:trHeight hRule="atLeast"` above the cell's content height — if the row does not grow by the
declared `w:before`, the `atLeast` floor absorbs it, 0 tw is really owed, and this answer is dead.

**Blast radius:** I can count the committed bytes only. 39 `.docx` are in `benchmarks/gv-auto/` and
**28 of them carry a cell `w:before`** (546 to 94364 tw; `script-devanagari-heavy-08` is the smallest
of the 28). The exact number of the 244 documents that change needs a full-corpus build — the change
moves every page whose rows carry a cell space-before, which is a superset of the 16 Google refusals.

## 4. (d) What static analysis could not settle

- **Where Google's extra 228 pt sits.** Google lays 925.6 pt (Gtot) against LibreOffice's 642.4 on
  the same bytes; that is 228 pt of flow beyond what LO lays. No Google export exists in the repo and
  I may not upload, so I could not split that 228 pt between the rows and the prose. Note `Gtot` is
  `(pages-1)*paper + last_page_ink`, so it over-states the true flow by the unused bottom of page 1:
  the real Google flow is <= 815.4 pt, and the model charges 720.4 pt of flow, so the true deficit is
  somewhere in 53-95 pt (1060-1901 tw) — the 425 sits comfortably inside that, but it is a budget
  number, not a measured height.
- **Whether Google honours a cell's `w:before` on top of an `hRule="atLeast"` row height.** The 12 Dec
  probe proved 1:1 honouring only for a table with no `w:trHeight`. That is the mechanism my answer
  rests on, and it is the single experiment that would settle it.
- **The 144-twip gap between the census's `written` (12791) and these bytes (12647 incl. the folded
  1101).** The same drift appears on six other committed copies (363: 15681 vs 16465, 390: 11227 vs
  11498, 341: 11507 vs 11755, 300: 16002 vs 16664, 320: 15640 vs 16008, 360: 15441 vs 15434), so
  `benchmarks/gv-auto/` is not the byte-set the 12 Dec census was taken on. All figures here are from
  the committed bytes; the census numbers are quoted, not re-derived, and the 144 tw is not explained.
- **Whether any paragraph wraps in Google.** The source's longest body line ends at x = 538.7 pt in a
  538.5 pt column (595.3 - the 1136-tw indent), i.e. exactly full; one wrap costs one uncharged
  1.555 em box (342 tw) per paragraph. Not determinable without a render.
- **Whether the 8 anchored drawings consume flow in Google.** They do not in LibreOffice, and the
  corpus-wide sum refutes them as a general term, but on this page alone 6 x 28.85 pt = 173.1 pt fits
  the deficit to within 7 twips, so I cannot rule them out for this document specifically.
- The table's `w:cantSplit` on all 7 rows is consistent with page 2 carrying one whole block, but I
  could not confirm which block it carries.

## Open questions:
- Does Google add a cell's `w:before` on top of a row's `w:trHeight hRule="atLeast"`? (one probe)
- Is the 12 Dec census's `.docx` available anywhere, so the 144-twip reconciliation can be closed?
