# P2W Fixer - Run Report

**30 Dec 2026 · slot 20:19 → running IST · 29 min**
## Stage

| | |
|---|---:|
| Stage | **C** — new document fixing |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| GATE-SNAPSHOT.json | **CLEAR** — 68 frozen, 0 still open, 112 deferred |
| .txt | **243 of 244** clean — 1 failing (`t01_word_accuracy`) |
| Patches in hand | **1 landed** (Stage D, `59ead8f3c`) · 0 document patches · 1 attempt, reverted |



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **40** |
| **Clean - every check offered, derived by truthnow.py** | **40** of 244 |
| Engine the count describes | 617f6a1e08ffe11c |
| Age of that measurement | 333 min |
| Clean across **all** engines | **40** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9914** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **725** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **40** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **40** of those 40 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries StagB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (76 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.90%** — mean 6.71 → 14.70 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **40** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:45 | **reverted** | 1/244 | attempt 79: the table-gap moved from the empty spacer paragraph into w:after of the preceding paragraph (303_discharge_summary only, one-doc byte probe). Google HONOURS w:after 1:1: med_dy 15.0 -> 10.5, worst_dy 15.6 -> 11.2, i.e. the 4.4 pt the spacer paragraph's 1.87 pt floor costs is removed exac |

## Why nothing moved, in this run's own words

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
>    document), and do not re-run the `w:after` carrier - it is measured exact and it did not clear.
> 2. The residual is inside the table's rows. The next arm has to change what a row lays, not what
>    sits above it. `rowgap.py` (w:before on the row's first paragraph) is closed at corpus scale
>    (25 worse) and `trHeight` tuning is refuted - so it needs a construct that has not been tried.
> 3. `18_displacement` is the only class that can finish a document (50 solo-18, every other class 0
>    one-check-away). Nothing else in the .docx half can move the clean count.

### The run before this one said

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

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 17:00** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | shape of the 50 solo-18 documents: uniform offset or | 20:48 | - | - |
| `StagB-01` | is selfcheck.py a real detector or blind - import pr | 20:48 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 20:19 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 35 |
| Longest silence | **20.5 min** — from 20:23:25, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **23 min of 28 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `Stage D selfcheck import probe landed`
- `18_displacement -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 113 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## What landed this run — Stage D, `59ead8f3c`

`selfcheck.py` examined **5 of 221** tools: its gate is `if "--help" not in _src`, a substring
search over the source, and 216 tools do not contain it. It now imports every tool it cannot ask
(own process, `sys.argv` cleared, `exec_module` — never main, the 25 Dec lesson kept). Headline
unchanged (`221 tool(s), 5 start, 0 do not`), 35 s against 1 s, 216 more tools examined. Control:
an injected `import definitely_not_a_module_xyz` reads `(False, ModuleNotFoundError)` where the old
detector read "0 do not". It found exactly one broken tool — `tail-check-probes.py`
(`KeyError: '42_alignment_mix'`, a check retired at `verify_google.py:4159`) — fixed in the same
commit. `regress.py --check` PASS.

## Attempt 79 on `18_displacement` — reverted, 1 of 244 moved

`w:after` on the paragraph before the table carrying the whole gap, spacer paragraph deleted, on
`303_discharge_summary` (byte probe, `gone.py --allow-foreign`): med_dy 15.0 → **10.5**, worst_dy
15.6 → **11.2**, n_out 37 → 37, verdict 46/47 → 46/47, LO 47/47. Google honours `w:after` 1:1 and
the construct removes exactly the 4.4 pt the spacer's floor costs — the residual is not the spacer.

## Subagents — 2 deployed, both returned

| id | question | what it found |
|---|---|---|
| A | shape of the 50 solo-18 documents | **38 uniform offset, 10 ramp**; median +9.9 pt; failing runs **28 INSIDE the table, 16 below, 2 above**; a single constant lever clears at most **4 of 50, robustly 2**. Store check: 244 of 244 docxml hashes match the built corpus. |
| B | is `selfcheck.py` a real detector? | It is blind — 5 of 221 examined. Import probe over all 221: 208 clean, 11 raise, 10 of those argv/environment, **1 real: tail-check-probes.py**. Both halves became the Stage D fix above. |

## What remains

- `18_displacement`: 50 documents one check from clean, 195 failing it. The residual is inside the
  table's own rows (28 of 50), not the spacer above it. Spacer constants (0.70, 1.00), the `w:after`
  carrier, `trHeight`, the wrap-charge and the cell-box arms are all measured and closed.
- Nothing else in the .docx half is one-check-away; the .txt half is 243 of 244.
- `selfcheck.py`: 2 of the 5 `--help`-mentioning tools only mention it in a comment and run their
  main (exit 1, read as "working"). Left as a finding for the next run.
