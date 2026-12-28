# 18_displacement — what has been tried, and whether a lever is left

Read-only research on `kavopdf/app` (shallow clone, HEAD `d496dd9ea60e` "claim: fixer takes the slot",
28 Dec 2026 03:28 UTC). Nothing in the repository was modified, committed or pushed. No network beyond
the clone.

## 0. The numbers, re-read from the committed store this run

`benchmarks/gverify/*.json`, 244 records (measured by this run with a script, not quoted):

| quantity | value |
|---|---:|
| documents | 244 |
| clean (no failed check) | **30** |
| documents failing `18_displacement` | **206** |
| documents whose ONLY failing check is `18_displacement` | **53** |
| clean count if those 53 cleared | **83** |

Of the 53 solo documents (measured this run from `displacement.pages[].budget` and `n_out`):
50 are single-page; `med_dy` is positive on 46 and negative on 7; median `worst_dy` 32.7 pt; median
excess `n_out − budget` is **54** (min 0, max 258). Only **4** sit within 10 runs of the budget
(`334_patent_document` 2/2, `27_two_column_left_short_txtpos` 12/2, `29_dot_leaders_txtpos` 12/3,
`53_single_space_body_15_headings` 7/2) and 3 more fail on the `every_run_out` clause with only 2
runs matched (`413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`).

## 1. ATTEMPTS.json — `18_displacement`

Entry: `attempts: 43`, `state: skipped`, `status: PARKED`, `parked_at: 06 Dec 23:01`,
`skipped_at: 23 Dec 07:21`, `why: reached 10 attempts without closing (skip.py limit)`,
`ratchet_docs: 3`, `requeues: 0`, `last: 23 Dec 07:21`, `last_moved: 1`, `last_total: 244`.
`history` holds 20 entries (the last 20 only). `skip.py:82` is the limit (`'18_displacement': 10`).

The last ten history entries, in order (numbers exactly as recorded):

| at | outcome | changed | measured |
|---|---|---|---|
| 21 Dec 19:57 | reverted | rowgap arm default ON | 61 of 244 docxml move; LibreOffice 8 BETTER / 28 identical / **25 WORSE** (share5 e.g. 41_coloured 19.72→48.33, 50_invoice 3.36→119.52) |
| 21 Dec 20:02 | reverted | `P2W_ROWGAP_TRIM` sweep {0,10,20,30} | trim deepens 4 of the 5 worst (41_coloured 48.33→58.06/63.09/66.00); only 50_invoice improves (7.68→0.20 at trim 10) |
| 21 Dec 20:02 | reverted | construct gate for the arm | no separation: `<w:tbl>` count worse median 1 (1–3), better median 1 (1–3), identical 28 median 2 |
| 22 Dec 01:14 | reverted | `insideH` → `w:pBdr` | pitch 19.15→18.40 = source, 26 rules kept, but clears nothing: `n_out` 196→212 (table top +5.91 pt) |
| 22 Dec 01:19 | reverted | above + spacer `w:before` 172→55 | `n_out` 196→**4** of budget 11, med_dy 11.1→−1.2; still fails on a 211 pt run = page footer emitted as the last BODY paragraph |
| 22 Dec 04:10 | reverted | spacer `w:line` spend, 3 arms | 73_marksheet: before=233/line=101 → +7.89; before=333/line=1 → +4.08; before=74/line=260 → +17.88; Google charges ≈4.1 pt fixed + 0.088 pt/tw (2.4× LO); 0 documents closed |
| 22 Dec 08:14 | lead | body line box `w:line=13 exact` → 1.18 em with gap compensated | `415_inline_images` 40/42→41/42 in Google, LO 41/42 both arms; not landed (8002 paragraphs in 164 of 244 docs) |
| 22 Dec 10:13 | **kept** | linebox **tier 2** implemented (was dead code) | 7345 paragraphs in 112 of 244 docs below Google's floor; `415_inline_images` 41/42→**42/42**; the 6 heaviest solo docs drop in magnitude but clear none (purchase-order med 32.0→24.4, gst-invoice 31.3→17.4, insurance 24.9→17.4, two-tables 14.5→9.1, eway-bill 33.1→21.2, electricity worst 71.7→64.1); class corrected to **19 of 47** (28 have no exact line box) |
| 22 Dec 10:31 | reverted | tier 2 + top-margin ceiling, full corpus | 244 docs each rendered twice: **29 LO documents lose a check**, 7 gain one, net −29; landed dormant behind `P2W_LINEBOX_TIER2`, default off |
| 23 Dec 07:21 | reverted | census on 7 solo documents, no engine change | `rewind=0`, `rewindWorst=0.00`, `rewindWho` empty on every page, `overTw` negative on every page (e.g. flowTw 16228 / budgetTw 16836 / overTw −608) |

## 2. The most recent findings on the class

Most recent dedicated files (no 18_displacement-named file exists after 23 Dec; the row is skipped):

1. `tools/p2w-bench/FINDINGS/23DEC-THE-REWIND-HYPOTHESIS-IS-FALSIFIED-ON-THE-SOLO-CLASS-AND-THE-SPACER-ARM-IS-ALREADY-REJECTED-23DEC-fixer.md`
   (23 Dec). Mechanism named: **none — the standing hypothesis is falsified.** `cenSetY`
   (`DocxWriter.java:6872`) never fired on 7 of 7 solo documents, and the census can only see
   engine-side upward moves, not a reader-side placement error. The arm it led to
   (`SPACER_SPEND_FRAC` 0.70→1.00, `DocxWriter.java:160` / `:9200-9221`) is already measured on 131
   documents: **3 better, 7 worse, 121 unchanged** — while `med_dy` falls on 97 of the 131
   (15.80→14.10). "Do not rebuild this arm."
2. `tools/p2w-bench/FINDINGS/22DEC-LINEBOX-TIER2-WAS-DEAD-CODE-ONE-DOC-CLEAN-IN-GOOGLE-AND-THE-CLASS-IS-19-NOT-47-22DEC-fixer.md`
   (22 Dec). Mechanism named: **the exact line box, on 19 of the 47 solo documents only**; 28 of 47
   carry **no exact line box at all** and their "residual displacement is table row placement, not
   the line box".
3. `tools/p2w-bench/FINDINGS/18_dB-02-18-DISPLACEMENT-THE-RESIDUAL-IS-A-SCATTER-NOT-A-RAMP-31-FLAT-OFFSETS-4-NEAR-MISSES-22DEC-agent.md`
   (22 Dec). Mechanism named: **not one construct.** 217 failers classified 31 CONSTANT / 0 RAMP /
   186 MIXED; 62 of 217 carry out-runs of both signs; the dominant shape is a heavy-tailed scatter
   (median `worst/med` = 2.6); only 13 of 208 are consistent with one line-multiple, 95 incoherent.
   Leading (unproven) hypothesis for the mass: **cell/block vertical anchoring** —
   `DocxWriter.java:4774` writes `<w:vAlign w:val="top"/>` on every cell and `:4665-4668` zeroes
   `w:tblCellMar` top. Near-miss tail: flat, size-independent 3.6–8.9 pt offsets on 4–6 runs in
   terminal/framed blocks (signature block, title block, certificate frame, paired list rows).

Also read, as the most recent re-read of the class's lever space (26 Dec):
`26DEC-hairB-01-THE-HAIRLINE-FLOOR-ARM-WAS-MEASURED-FIVE-TIMES-26DEC-agent.md` — the hairline-floor
arm has been measured five times at four scales and is the most-measured unlanded lever in the
record (28 Nov LO-only; 16 Dec 10 docs; 09 Dec full corpus; 16 Dec Google page counts; 21–25 Dec
corpus-wide via `linebox.py`, `F_FACTOR = 11.5`, `enabled()` = `P2W_LINEBOX=1`, off at HEAD).

## 3. How an ordinary flow paragraph's box is written

- `DocxWriter.spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst)`,
  `DocxWriter.java:366`.
- Default mode: `LINE_MODE = lineMode()` (`:314`) reads `-Dp2w.lineRule`, default `"exact"` → 0.
- `autoFlowLines()` (`:354-361`) returns `widgetAuto()` = `LINE_MODE==0 && docWidgets>0 &&
  docSourcePages==1` — the auto construct, default on, **only on a one-sheet document carrying form
  widgets (3 of 244 documents)**.
- So an ordinary flow paragraph on a solo-18 document takes the exact branch (`:374-393`):
  `<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="<beforeTw>" w:after="0"
  w:line="<lineTw>" w:lineRule="exact"/>`, with `lineTw` from `hairlinePt(size)`
  (`:6849-6861`) = `min(0.069*size, 0.6485)` pt, i.e. ≤ 13 twips. The pitch lives in `w:before`.
- Written at two flow call sites: `:6514` (flowRow) and `:7555` (flowFromBox); cells at `:10955`
  and `:11325` (`autoCellBoxes()`, `LINE_MODE==2` only).
- `google_safe.py`'s IGNORED list is the Google-safety filter: `w:framePr`, `w:drawing`,
  `wp:anchor`, `w:w`, `w:spacing` letter-spacing, **`w:position`**, `w:jc=distribute`, `w:before`
  at a page top, embedded fonts. Its docstring records the measured laws this rests on.

The record's own named-but-untried / remaining items, and their status:

| construct / parameter | record status |
|---|---|
| `w:position` (moves ink inside an unchanged box) — named as "the next move" in `FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X-THE-FONT-SIZE-...-21DEC-fixer.md:201` | **not Google-safe**: `google_safe.py:81-83` "Google ignores w:position"; refused by the ratchet (`27DEC-FIELD-NO-UNTRIED-LEVER-...:123`) |
| `w:trHeight` (`atLeast`/`exact`) | Google ignores it: `18_displacement-GOOGLE-IGNORES-TRHEIGHT-1045-relay.md` §1/§3 (Google normalises `exact`→`atLeast`; read back from its own export) |
| `w:tcMar` (cell top margin) | refuted, Google ignores cell margins (`24DEC-AGENT-TABLE-TXT-READ.md:47`, `PITCHBOX-...-11DEC-refused.md:105`) |
| `w:vAlign` | refuted, "moves nothing" (`22DEC-THE-075PT-CHARGE-IS-INSIDEH-...:32`, `24DEC-AGENT-TABLE-TXT-READ.md:59`) |
| `insideH`→`w:pBdr` + spacer `w:before` | measured, n_out 196→4, but a body-emitted footer (211 pt) blocks; the border arm also costs `60_text_column_right_edge` on 370_offer_letter |
| spacer `SPACER_SPEND_FRAC` 0.70→1.00 | measured net loss on 131 docs (3 better / 7 worse) |
| hairline floor / raised `w:line` (`linebox.py`, `F_FACTOR 11.5`) | measured five times; as a default 25 Dec: clean 28→29, 35 checks gained, 4 lost, LO 4 gain 3 lose, reverted |
| `lineRule=autoflow`, first-line ink ascent, `autoEm=1.20`, `autoEmFace`, 1.18-em box, pitch-scoped autoflow | all measured/refused (`27DEC-fielB-01-...`, `28DEC-fielC-01-...` row 12) |
| the ascent box (`spacing()`'s `if (widgetAuto())` branch) widened off the one-sheet form scope | measured/refuted: 9-page form loses `25_invisible_text` (28 Dec attempts 6, 7); page-1-only refused by the page-1 top-gap guard (attempt 8) |
| `w:before` "rect pin" | named and rejected as not defensible (`27DEC-FIELD-NO-UNTRIED-LEVER-...:122`) |

## 4. Answer: is there an untried, Google-safe lever? — **No**

No untried, Google-safe lever for `18_displacement` on the 53 solo documents is named anywhere in the
record, and every construct family that can move a flow paragraph's vertical placement has been
built and measured at class scale and refused: the line box (five hairline-floor scales, `lineRule`
exact/auto/autoflow, `autoEm` sweeps, the 1.18-em box, the ascent box), the before-gap
(`SPACER_SPEND_FRAC`), the cell (trHeight, tcMar, vAlign, hRule), the table border (insideH→pBdr),
the footer band, and the absolute-position constructs (`w:framePr`, `w:position`, `wp:anchor`,
`w:drawing`) which `google_safe.py` records as constructs Google ignores. The one construct the
record still points at, `w:position`, is on that ignored list and is refused by the ratchet. The row
itself is `PARKED` / `skipped` at the attempt limit (`skip.py:82` → 10), last touched 23 Dec 07:21,
and the last dedicated run closed with a negative: `rewindWho` empty on 7 of 7 solo documents.

Two qualifications, stated so they are not read as levers:

- The record's population numbers are from an older store (26 Dec: 208 fail / 45 solo / clean 28).
  Today's store reads 206 / 53 / 30. No finding has re-derived the residual on the 53 since the
  23 Dec census, so the mechanism statement for the 53 is the 22 Dec classification, not a new one.
- The ascent box is the only construct that has *never* been written to a non-form flow paragraph,
  because it is gated inside `widgetAuto()` (3 of 244 documents). Widening it would re-open
  `defect-group-big:gate`, closed at 10 of 10 on 27 Dec with "no document gets worse" as the
  blocker, and its plain-auto predecessor on the flow was measured at 8 clean / 18 gained / 6 lost
  on 44 documents. That is a re-opening of a closed row, not an untried lever, and its corpus-wide
  behaviour is **not verified** here (the corpus `.docx` are not in the repository, and no Drive
  render was possible).

## Files read

- `tools/p2w-bench/ATTEMPTS.json` (entry `18_displacement`; also `defect-group-big:header-footer`)
- `tools/p2w-bench/skip.py`
- `tools/p2w-bench/google_safe.py`
- `tools/p2w-bench/linebox.py`
- `tools/p2w-bench/FINDINGS/23DEC-THE-REWIND-HYPOTHESIS-IS-FALSIFIED-ON-THE-SOLO-CLASS-AND-THE-SPACER-ARM-IS-ALREADY-REJECTED-23DEC-fixer.md`
- `tools/p2w-bench/FINDINGS/22DEC-LINEBOX-TIER2-WAS-DEAD-CODE-ONE-DOC-CLEAN-IN-GOOGLE-AND-THE-CLASS-IS-19-NOT-47-22DEC-fixer.md`
- `tools/p2w-bench/FINDINGS/18_dB-02-18-DISPLACEMENT-THE-RESIDUAL-IS-A-SCATTER-NOT-A-RAMP-31-FLAT-OFFSETS-4-NEAR-MISSES-22DEC-agent.md`
- `tools/p2w-bench/FINDINGS/18DIS-POPULATION-AND-DENOMINATOR-22DEC-agent.md`
- `tools/p2w-bench/FINDINGS/22DEC-THE-075PT-CHARGE-IS-INSIDEH-AND-THE-TABLE-TOP-IS-A-SEPARATE-591PT-22DEC-fixer.md`
- `tools/p2w-bench/FINDINGS/26DEC-hairB-01-THE-HAIRLINE-FLOOR-ARM-WAS-MEASURED-FIVE-TIMES-26DEC-agent.md`
- `tools/p2w-bench/FINDINGS/27DEC-GATE-ATTEMPT-10-THE-DOCUMENT-LEVEL-SCOPE-IN-THE-ENGINE-SELECTS-21-AND-LOSES-TWO-27DEC-fixer.md`
- `tools/p2w-bench/FINDINGS/28DEC-FIELD-ATTEMPT-5-THE-ASCENT-BOX-CLEARS-BOTH-FORM-DOCS-IN-GOOGLE-AT-A-0-61-LO-COST-28DEC-fixer.md`
- `tools/p2w-bench/FINDINGS/28DEC-fielC-01-FIELD-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-6-28DEC-agent.md`
- `tools/p2w-bench/FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md`
- `tools/p2w-bench/FINDINGS/26DEC-defeB-03-WHICH-FROZEN-ROW-CAN-MAKE-A-DOCUMENT-CLEAN-26DEC-agent.md`
- `tools/p2w-bench/FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md`
- `tools/p2w-bench/FINDINGS/18_displacement-GOOGLE-IGNORES-TRHEIGHT-1045-relay.md`
- `tools/p2w-bench/FINDINGS/18_displacement-FOUR-MECHANISMS-AND-THE-ROWPITCH-REFUTATION-1750-agent.md`
- `FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X-THE-FONT-SIZE-AND-THE-ARM-IS-NOT-LO-NEUTRAL-21DEC-fixer.md`
- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (`spacing()` :366, `hairlinePt()` :6849,
  `LINE_MODE` :314, `autoFlowLines()` :354, `widgetAuto()` :360, `SPACER_SPEND_FRAC` :160,
  `LINE_BASE` :463, call sites :6514 / :7555 / :10955 / :11325, `footPart()` :3715)
- `benchmarks/gverify/*.json` (244 records, counted this run)
- `BLOCKERS.md`, `LAST-MESSAGE.md`
