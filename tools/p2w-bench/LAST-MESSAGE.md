# P2W Fixer - Run Report

**30 Dec 2026 · slot 22:04 → running IST · 1h 23m**

## Stage

**Stage C (new document fixing).** Google refused **0 of 244**, LibreOffice refused **0 of 244**,
GATE-SNAPSHOT **CLEAR** (68 frozen, 0 still open).

| | |
|---|---:|
| **Documents clean in Google (gverify.py --report)** | **41 of 244** (was 40) |
| **Documents clean in LibreOffice** | **76 of 244** |
| .txt | 243 of 244 |
| Refused (page count), Google / LibreOffice | 0 / 0 |
| classpick ceiling, skipped classes stay skipped | **244 of 244** (was 49) |
| documents held back by a skipped class | **0** (was 195) |

## Patch in hand: landed

**Attempt 81 on `18_displacement`, KEPT.** The box-exact line box's face table widened to the three
substituted faces the corpus carries (Arial 1.1499, Times New Roman 1.1499, Courier New 1.1328),
scoped to the arm's own widened document scope (`boxExactWideOnly`) and to a document with no
`w:tbl` (`boxExactWideFaceOk`). Commit `956a7a839`, engine `49ac8ef1d5b9c21b`.

* **1 of 244 `word/document.xml` moved**: checkbox-blank-05, Google 39/42 -> **42/42 CLEAN**
  (-17_matched_runs, -18_displacement, -23_line_pitch). Google clean 40 -> 41.
* LibreOffice 42/42 unchanged; share@5 0.00 -> 2.08, justified in DEBT-JUSTIFIED.json, debt frozen
  at 175. **0 documents worse, 0 refused.**
* Build 1 of the same arm (no anchored text, no table) moved 5 of 244 and was fully measured:
  checkbox-blank-05 CLEAN, 412 39->41, 416 39->41, 602 39->40, 417 unchanged 41/42 in Google - but
  417's LO share@5 rose 5.50 -> 13.06 with no Google gain, a regression with no allowance, so
  build 2 added `boxExactWideOnly`, which excludes 417 (no `wps:wsp`) and 412/416/602 with it.
* Table re-measured 243/243 on the new engine (rank.py + p2w.py --budget, 243 scored),
  measure_gate READY, `regress.py --stamp --only docx` and `--check` PASS, txt gate PASS,
  corpus-changed recorded (1 of 244 changed).

## Rows closed

* `18_displacement` — skip reset at the start of the run (the classpick ceiling of 49 while it was
  skipped was the whole blocker), then attempt 81 landed. The class is OPEN, not parked, and the
  classpick ceiling is 244 of 244 with 0 documents held back by a skipped class.

## Attempts

1 attempt, 1 kept: **attempt 81 on `18_displacement`** (two builds, 5 documents then 1 document
measured in Google, 5 measured in LibreOffice, 244 reconverted twice, table re-measured).

## Sub-agents: 2

* **A — the ceiling re-derived independently.** Read `classpick.py`'s `_ceiling()` and recomputed
  from the store: 244 records, 40 clean, 195 fail `18_displacement`, 50 fail only it, 49 reachable
  = 244 - 195. Ceiling 49 is arithmetically right, and `18_displacement` is the only skipped
  ledger key that ever appears in a `failed` list (the other 90 are `defect-group:*`,
  `regression:*`, `page-count:*`, `TXT_*`). It also flagged that the 9 reachable-but-unclean
  documents each fail 2-8 checks, so no single check closes any of them.
* **B — the closest near-miss, `334_patent_document` (41/42, n_out 2, budget 2).** Its one out-run
  (dy -25.93, "Dated this 18th day of March 2024") is an absolutely positioned paragraph whose
  `w:before` is 555 twips (27.75 pt) short of the solver's value; the page's gaps are uniformly
  0.97129 of the solver's value (ctx.squeeze) and the last gap is a further ~393 twips below that
  (TRAILING_PAY_MAX_TW = 400, DocxWriter.java:2171). Predicted 23.8 pt against 25.93 measured.
  Which shave arm fired is not determined (needs a build with -Dp2w.debugFlow=1). The other 49 are
  page-wide ladders, so this is one document, not the class.

## Stage D

`selfcheck.py` at the start: 221 tools, 5 start, 0 do not, every one of the 221 parses clean. `--save` after
the commits: exit 0. Nothing broken, no revert leg needed.

## What remains

Google 41 of 244, LibreOffice 76 of 244, .txt 243 of 244 - 202 documents still failing at least
one check. 50 documents fail ONLY `18_displacement`, which is now open again; the class is the
largest single lever (195 documents fail it at all). Next: reopen the class with the next construct
- the box-exact face table now covers the substituted faces only on the widened scope, so the
anchor-free documents (412/416/602, which build 1 gained on) still need a scope that does not also
write 417. The 334 lead (trailing-gap shave, 400 twips) is one document and needs a debug build.

**Run: 1 attempt, 1 kept, 2 sub-agents, 1 document clean.**


---

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **41** |
| **Clean - every check offered, derived by truthnow.py** | **41** of 244 |
| Engine the count describes | 49ac8ef1d5b9c21b |
| Age of that measurement | 60 min |
| Clean across **all** engines | **41** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9917** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **722** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **41** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **41** of those 41 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (78 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.03%** — mean 6.71 → 14.71 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **41** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:14 | **kept** | None/None | attempt 81 (30 Dec, this run): THE BOX-EXACT FACE TABLE WIDENED TO THE SUBSTITUTED FACES, SCOPED TO THE ARM'S WIDENED DOCUMENT SCOPE. DocxWriter.boxExactExactEm now returns Arial 1.1499 / Times New Roman 1.1499 / Courier New 1.1328 where boxExactWideOnly && boxExactWideFaceOk (no anchored text, no w |

## Why nothing moved, in this run's own words

> # What moved, and why
>
> **Stage C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR.
> Google clean 40 -> 41 of 244, LibreOffice 76 of 244, .txt 243 of 244. One document became clean.**
>
> ## The blocker this run started with
>
> `classpick.py` said the ceiling was 49 of 244 while `18_displacement` stayed skipped: 195 of 244
> documents fail a check a skipped class owns, and 50 fail ONLY that check. A sub-agent re-derived
> that ceiling from the store and confirmed the arithmetic (244 - 195 = 49), and confirmed that
> `18_displacement` is the only skipped key that ever appears in a `failed` list. So the only path
> to 243 was to reopen the class with a construct that had not been tried.
>
> ## The attempt: 81, on 18_displacement, KEPT
>
> The face table of the box-exact line box (attempts 55-71) only knew DejaVuSerif / DejaVuSans /
> DejaVuSansMono. Attempt 72 widened it to the three substituted faces the corpus carries (Arial
> 1.1499, Times New Roman 1.1499, Courier New 1.1328) and was reverted: 8 documents gained, 4 got
> worse (600 +59_shape_anchor, 65 +23_line_pitch, magazine +47_margins, legal-lineno +59_shape_anchor).
>
> Read back off those 12 built .docx this run: 3 of the 4 losers (65, magazine, legal-lineno) carry
> ANCHORED TEXT - which the arm's own document scope (attempt 71) already excludes - and the fourth
> (600) carries two `w:tbl`, the cell path the cell arm owns. The one CLEAN gain (checkbox-blank-05)
> carries 25 anchors and no anchored text and no table.
>
> **Build 1** (no anchored text, no table) moved 5 of 244 and all 5 were measured in Google:
> checkbox-blank-05 39/42 -> 42/42 CLEAN, 412 39 -> 41, 416 39 -> 41, 602 39 -> 40, 417 unchanged
> 41/42. But 417's LibreOffice share@5 rose 5.50 -> 13.06 with no Google gain - a regression with no
> allowance - so **build 2** also requires the arm's widened scope flag (`boxExactWideOnly`), which
> excludes 417 (it carries no `wps:wsp`) and 412/416/602 with it.
>
> Build 2: 1 of 244 `word/document.xml` moved (checkbox-blank-05), Google 39/42 -> 42/42
> (-17_matched_runs, -18_displacement, -23_line_pitch), LibreOffice 42/42 unchanged (share@5
> 0.00 -> 2.08 justified in DEBT-JUSTIFIED.json, debt frozen at 175), 0 documents worse, 0 refused.
> Google clean 40 -> 41 of 244. Table re-measured 243/243 on engine 49ac8ef1d5b9c21b, measure_gate
> READY, regress --stamp/--check PASS, txt gate PASS.
>
> The ceiling is no longer 49: with `18_displacement` open again classpick prints ceiling 244 of 244
> and 0 documents held back by a skipped class.

### The run before this one said

> # Why nothing moved this run
>
> **Stage C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR.
> Google clean 40 of 244, LibreOffice 76 of 244, .txt 243 of 244. No document became clean.**
>
> ## The attempt: 80, on 18_displacement, reverted
>
> The floored auto line's advance, coupled to the page model. Two edits:
>
> 1. `DocxWriter.spacing()`, floored branch: `lineOut = round(pitchTw * 240 / boxTw)` instead of
> the pitch in twips. Under `lineRule="auto"` a reader advances `line/240` of its own line box,
> so a 10 pt line with a 9.98 pt pitch written `w:line="200"` lays 9.58 pt - 0.40 pt a line,
> 4.8 pt by the foot of the page. That is the whole of `53_single_space_body_15_headings`'
> `18_displacement` tail (worst 4.83, n_out 7, budget 2).
> 2. `pageSpacingTw(xml) = spacingTw(xml) + autoFloorAdvanceTw(xml)` charges back what the reader
> lays, so the page sum does not move - the 20 Dec attempt (`20DEC-FLOORSOLVE`) failed on
> exactly that cascade.
>
> Engine `345d3b6b9574bce3`, 244/244 converted, **78 of 244 `word/document.xml` moved**, **all 78
> measured in Google** (release `p2w-att80-flooradv-30dec`, suffix `att80flooradv30decA`):
>
> | | count |
> |---|---:|
> | unchanged | 57 |
> | gained a check | 11 |
> | **lost a check** | **9** |
> | **page-count refusal** | **1** (Prakashan_Print_Fidelity_Handbook 10 -> 11) |
>
> `53_single_space_body_15_headings` became CLEAN; `70_magazine_drop_cap_photo_caption` LOST its
> clean status. Clean count 40 -> 40.
>
> **Why it could not be narrowed.** Losers and winners do not separate on any document feature:
> floored-paragraph count, total delta in twips, or size. LOST deltas -483, -124, -90, -88, +7,
> +24, +48, +211, +827; GAIN deltas -655, -320, -285, -280, -99, -96, -81, -56, -55, 0. Both signs
> in both sets. `67_two_col_with_sidebar` moved with zero floored paragraphs - the change reaches
> documents through the page sum and the squeeze decision, not only through a line it solved.
>
> Reverted: engine `617f6a1e08ffe11c` restored, 244/244 reconverted, docx-moved 0/244, both stores
> restored from git, `regress.py --check` PASS, txt gate PASS.
>
> ## The class is now SKIPPED
>
> `skip.py --attempt 18_displacement` recorded this as the 10th attempt since the last landing, so
> `18_displacement` is now in the skipped set. classpick's ceiling reads **49 of 244** while it is
> skipped, and says so out loud: 195 documents fail a check a skipped class owns. That is the
> honest statement of the situation, not a regression - the only work that raises the clean count
> past 49 is reopening the class with a construct that has not been tried.
>
> ## Stage D
>
> `selfcheck.py` after the run: 221 tools, 5 start, 0 do not, 221 of 221 parse clean. No tool
> broke, so nothing to revert. Two sub-agents were deployed and both answered:
>
> - **A (floor/resync)**: the floored branch is `DocxWriter.java:734-741`; `resync()` is NOT the
> cascade carrier (it is called with the nominal beforeTw/lineTw); the cascade is the height sum
> through `spacingTw` -> squeeze factor / shave. It named the coupled fix this run then measured,
> and the 16 solo-18 documents it touches.
> - **B (store currency)**: the committed Google store is current - 4 records by engine id, 240 by
> `docx` hash, 0 match neither, 0 stale; all 244 carry the current `checks_stamp`. So the
> "clean 40 of 244" is a number about the current tree.
>
>
> # Why nothing moved this run
>
> **Stage C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR.
> Google clean 40 of 244, LibreOffice 76 of 244, .txt 243 of 244. No document became clean.**
>
> ## What landed: Stage D, not a document
>
> `selfcheck.py` - the detector that is supposed to say which of the pipeline's own tools are broken -
> examined **5 of 221** tools. Its gate is `if "--help" not in _src`, a substring search over the
> source, and 216 tools do not contain it. It now IMPORTS every tool it cannot ask (own process,
> `sys.argv` cleared, `exec_module`, never main). Same headline (`221 tool(s), 5 start, 0 do not`),
> 35 s against 1 s, and 216 more tools actually examined. Control: an injected
> `import definitely_not_a_module_xyz` now reads `(False, ModuleNotFoundError)` where the old detector
> read "0 do not".
>
> It found exactly one genuinely broken tool - `tail-check-probes.py`, `KeyError: '42_alignment_mix'`
> at line 55, a check retired at `verify_google.py:4159`. Fixed in the same commit (a claim about a
> retired check is SKIPPED, not passed and not failed).
>
> ## The attempt: 79, on `18_displacement`, reverted
>
> `w:after` on the paragraph before the table, carrying the whole table gap, the spacer paragraph
> deleted (one document, `303_discharge_summary`, a byte probe through `gone.py`):
>
> | | HEAD | w:after=227 |
> |---|---:|---:|
> | verdict | 46/47 | 46/47 |
> | med_dy | 15.0 pt | **10.5 pt** |
> | worst_dy | 15.6 pt | **11.2 pt** |
> | n_out / runs | 37 / 45 | 37 / 45 |
>
> Google honours `w:after` **1:1** and the construct removes exactly the 4.4 pt the empty spacer
> paragraph's floor costs - the LO leg did not move (47/47 both). It does not clear the document:
> `n_out` is unchanged.
>
> ## Why the class did not move, and what the next run should take
>
> Subagent A re-measured the 50 one-check-away documents from the source PDFs: **38 UNIFORM OFFSET,
> 10 RAMP**; median offset +9.9 pt; and by side of the first table **28 INSIDE, 16 BELOW, 2 ABOVE** -
> the failing runs are the table's **own rows**, not the spacer above it. Simulating the check after
> subtracting each document's own `med_dy`: a single constant lever clears **at most 4 of 50,
> robustly 2**. So neither a spacer constant nor a heading constant can carry this class.
>
> 1. Do not re-run the spacer at any value (0.70 and 1.00 bracket it; the error is signed per
> document), and do not re-run the `w:after` carrier - it is measured exact and it did not clear.
> 2. The residual is inside the table's rows. The next arm has to change what a row lays, not what
> sits above it. `rowgap.py` (w:before on the row's first paragraph) is closed at corpus scale
> (25 worse) and `trHeight` tuning is refuted - so it needs a construct that has not been tried.
> 3. `18_displacement` is the only class that can finish a document (50 solo-18, every other class 0
> one-check-away). Nothing else in the .docx half can move the clean count.
>
>
> # Why nothing moved this run
>
> **Stage C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR. Google clean
> 40 of 244, LibreOffice 76 of 244, txt 243 of 244. Three attempts on `18_displacement`, all three
> REVERTED. No document became clean.**
>
> ## The row
>
> `18_displacement` is the only class in the .docx half that can finish a document: **50 documents
> fail it and nothing else** (classpick --leverage: 50, every other check 0). Attempt 75 closed arm 15
> and left a question, and this run answered it.
>
> ## Attempt 76 — the table spacer paragraph (3 byte-edit probes, 3 live Google renders)
>
> `303_discharge_summary`, HEAD build, `gcheck.py --allow-foreign`, one document per release.
>
> | probe | Google | med_dy | n_out | table header dy |
> |---|---|---:|---:|---:|
> | HEAD | 46/47 | 15.0 | 37 | +14.96 |
> | A `w:before` 158→0 | 46/47 | **7.1** | 37 | +7.06 |
> | B spacer paragraph DELETED | 46/47 | **−0.8** | **12** | **−0.79** |
> | C `w:line` 69→1 (hairline) | 46/47 | 9.8 | 37 | +9.86 |
>
> `w:before` is laid 1:1 by Google (exactly 7.90 pt). The **empty** spacer paragraph costs Google
> **7.85 pt** for a 3.45 pt declaration — the `SPACER_SPEND_FRAC` comment in `DocxWriter.java` models
> that as 0.744 pt (21.6 % of what is asked), a 10× error — and it scales: 1.87 + 1.73·L. Deleting the
> spacer is the ceiling of the construct and it still leaves **12 runs out** (budget 3), so the spacer
> is not the class's dominant term.
>
> ## Attempt 77 — the ramp above the table is the heading's `w:before`
>
> The 12 survivors of probe B are a ramp: −1.21 at the page top, +8.10 at `MEDICATION ON DISCHARGE`.
> Every heading→body step is exact; every body→next-7-pt-heading step is **+1.00 pt**. Probe D
> (`w:before` −20 tw on the five 7 pt headings): MEDICATION dy 8.05→3.05, table 14.96→9.96, med_dy
> 15.0→10.0, n_out 37→35 — **both fell by exactly 5.00 = 5 headings × 1.00**. So it is a dose, not a
> line-box drift. Still 35 out; nothing landed.
>
> ## Attempt 78 — `SPACER_SPEND_FRAC` 0.70 → 1.00, the one arm that was big enough to land
>
> LO-neutral by construction (`before + line` still equals the gap to the twip). Built, corpus
> reconverted 244/244, **131 of 244** `word/document.xml` moved, **all 131 measured in Google**:
>
> * **5 gained a check** — including `29_dot_leaders_txtpos` gaining `18_displacement`, which would
> have been the **41st clean document**;
> * **8 LOST a check** — six `59_shape_anchor` (306, 374, 390, 393, gst-invoice-multipage-item-table,
> purchase-order) and two `25_invisible_text` (script-devanagari-heavy-08, script-tamil-01);
> * 0 page-count refusals.
>
> Eight documents made worse against one clean gained is the trade the hard rule forbids. Engine
> reverted to `617f6a1e08ffe11c`, corpus reconverted (docx-moved 0 of 244), store restored,
> `regress.py --check` PASS.
>
> ## What the next run should take
>
> 1. **Do not re-run the spacer constant at any value.** 0.70 and 1.00 bracket it and the error is
> signed per document, not a constant. `59_shape_anchor` is the check that pays for it (6 of 8).
> 2. **The next arm is the heading's `w:before`** — measured 1.0 pt too large on 5 headings of 303
> (attempt 77), and it is the ramp, not the spacer, that dominates. It needs a corpus-wide screen
> before it is built: the same +1.00 has not yet been measured on any document but 303.
> 3. **The measurement loop is now cheap enough**: 131 documents through Google in five ~290 s
> `gcheck.py --stems-from` calls, release `p2w-att78-spacerfrac-30dec` still holds the arm builds.
>
> ## Subagents (2, both landed)
>
> * **A — store currency of the 50 solo-18 records.** They are **current on bytes**: all 50 `docxml`
> values equal the committed `benchmarks/DOCX-HASHES.json`. The `engine` stamp is mixed (39 on
> `dc5072e4a11656a6`, 3 on `a4814b5246bc0114`, 6 on `6766bc0114fdab3b`, 2 on the tree's
> `617f6a1e08ffe11c`) — a label, not stale evidence. Nothing to re-measure.
> `FINDINGS/30DEC-SUBAGENTS-…-30DEC-fixer.md`, `30DEC-SOLO-18-STORE-50.csv`.
> * **B — the spacer census across the 50.** **43 of 50** carry an empty spacer paragraph before their
> first `<w:tbl>`, all one shape (`w:after=0`, `lineRule=exact`, `rPr sz=2`, `w:before` ≈ 2.3×`w:line`);
> 4 have a text paragraph there; 3 have no table. `w:before` does not track the displacement
> (`374_org_chart` 52.35 pt before / worst_dy 52.2 against `price-list-right-aligned-amounts`
> 3.75 pt / worst_dy 565.9). `30DEC-SPACER-CENSUS-50-SOLO-18.csv`.
>
> ## Time
>
> Slot claimed 19:03 IST; this report written at ~19:56, 53 minutes in. The slot continues past the
> checkpoint.
>
>
>
>
> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
> **After the revert — the margin scope, tested read-only.** `-Dp2w.debugFlow` on the patched build
> gives the corrected page sum as a fraction of the budget: 300_prescription_rx 94.5 % (refused),
> 332_bom_on_drawing 96.6 % (refused), 52_one_cm_margin_wide_body 89.9 % (refused),
> 334_patent_document 94.5 % (gained 18_displacement, lost 59_shape_anchor), 382_architecture_diagram
> 74.4 % (lost 59_shape_anchor). 300 and 334 sit at the same ratio and one refused while the other
> did not, so no margin threshold on the corrected sum separates them.
>
>
> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
> **After the revert — the margin scope, tested read-only.** `-Dp2w.debugFlow` on the patched build
> gives the corrected page sum as a fraction of the budget: 300_prescription_rx 94.5 % (refused),
> 332_bom_on_drawing 96.6 % (refused), 52_one_cm_margin_wide_body 89.9 % (refused),
> 334_patent_document 94.5 % (gained 18_displacement, lost 59_shape_anchor), 382_architecture_diagram
> 74.4 % (lost 59_shape_anchor). 300 and 334 sit at the same ratio and one refused while the other
> did not, so no margin threshold on the corrected sum separates them.
>
>
> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
>
> # Why nothing moved this run
>
> One attempt, measured end to end, reverted: attempt 72 widened the box-exact FLOW arm's face
> table from the DejaVu three to the substituted faces the corpus carries (Arial 1.1499, Times New
> Roman 1.1499, Courier New 1.1328, the 03 Dec measured Google line boxes).
>
> The census that motivated it (sub-agent A, 1629 listed out_runs over the 50 documents that fail
> ONLY 18_displacement) found Arial 700 runs, DejaVuSans 502, Times New Roman 340, DejaVuSerif 36,
> Courier New 35, DejaVuSansMono 16, other 0 - so 32 of those 50 carry their out-of-tolerance runs
> on a face the arm's table never returned an em for.
>
> Measured: 16 of 244 word/document.xml moved, all 16 through Google and LibreOffice. 8 gained a
> check, checkbox-blank-05 went 39/42 -> 42/42 CLEAN, and THREE documents got worse:
> 600_reviewed_invoice_with_annotations 39/44 -> 38/44 (+59_shape_anchor),
> 65_two_col_full_width_figure_caption 34/42 -> 33/42 (+23_line_pitch),
> magazine-2col-pullquote-spanning 33/42 -> 32/42 (+47_margins). regress.py --check REFUSED.
>
> Nothing could be narrowed out: the losers span both document scopes the arm has (wide and
> excluded), three face combinations (Arial-only, TNR+Arial, TNR+Courier) and 6.5-20 pt, while the
> winners span the same three axes. So the change is one indivisible thing that costs as much as it
> buys, and the engine is back at 617f6a1e08ffe11c with 0 of 244 documents differing from HEAD.
>
> What the next run should take from it: the face table is a real lever but the construct's
> first-line shift is not one-directional, so the next attempt at this arm needs a per-paragraph
> direction guard (does HEAD put the paragraph's first line BELOW the source position?) rather than
> a wider table.
>
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).
>
> Accounts share 65% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 70% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 23:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-10` | verify the classpick ceiling of 49 from the store an | 23:26 | - | - |
| `18_dB-04` | trace 334_patent_document's 25.93 pt out-run to a co | 23:26 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 22:04 → running · 1h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 215 |
| Longest silence | **20.6 min** — from 22:10:26, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 5 |
| Time with no tool call | **36 min of 82 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **18 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 02m** | `#################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 66 min, found dead, no beat`
- `attempt 81 LANDED in tree: widened face table scoped to no-anchored-text and no-table; checkbox-blank-05 CLEAN`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 111 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 111 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
