# P2W Fixer - Run Report

**26 Dec 2026 · slot 17:54 → running IST · 29 min**


## Stage

**Stage B - the frozen rows.** The two refusal counts that decide it, from `gverify.py --report`:

| | |
|:--|:--|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

So the gate is the frozen snapshot: **68 frozen, 9 still open** before this run and 9 after it
(`snapshot.py`); `classpick.py` refuses with PENDING FIRST. Stage C is not open.

| | |
|:--|:--|
| Google clean | **28 of 244** (engine 658d89848a3cca19, 28 measured on THIS engine + 0 carried) |
| LibreOffice clean | **75 of 244**, 0 refused |
| .txt clean | **241 of 244**, 3 failing |
| Patches in hand | **1** - `FINDINGS/26DEC-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch` (+74 lines, PdfToWord.java). **Landed: none** - it lost a Google check and was reverted |
| Rows closed | **0** of the 9 open frozen rows |
| Attempts | **1** - `defect-group-big:encoding`, attempt **3/10** (reverted) |
| What remains | the same 9 frozen rows: chars-missing, column, encoding, field, font, table, image, margin, stamp |


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 49 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries encoA-01, regrB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 9 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:20 | **reverted** | None/None | ATTEMPT 3/10 (26 Dec, 17:50 IST slot) - THE TABLE-ROW RE-TELLING: a table row whose every line is already inside another kept table is a second reading of the same glyphs and is dropped (PdfToWord.dropRetellings, after the outer-box drop; drops whole tables fully held elsewhere and rows of a partial |

## Why nothing moved, in this run's own words

> Stage B. Google refused 0 of 244 and LibreOffice refused 0 of 244 (gverify.py --report), so the gate
> is the frozen snapshot: 68 frozen, 9 still open before this run and 9 after it. classpick.py refuses
> with PENDING FIRST. Google clean 28 of 244 on the engine in the tree (658d89848a3cca19), LibreOffice
> clean 75 of 244, .txt clean 241 of 244.
>
> One frozen row was worked and its attempt did not land: defect-group-big:encoding, attempt 3/10.
>
> What it was. Prakashan_Print_Fidelity_Handbook page 10 writes its RECORD OF ISSUE right-hand field
> column twice - the 8x2 field grid and a 6x3 table the other whitespace reader built over the same
> band. TableDump with a debug print showed the 6x3 table owns 10 lines, 8 of them already inside the
> 8x2 grid and 2 its own (the "Seal. Circular, 41 mm ..." caption). The change: a dropRetellings()
> pass in PdfToWord after the outer-box drop - walk tables largest-ink-first, drop a table whose every
> line is already inside a kept table, and for a partial re-telling drop the rows whose every line is
> held elsewhere (dropRow keeps rows/paras/spanC/spanR/cellX/cellR/cellXPage/cellY/fonts/sizes/colors/
> bolds/italics aligned). Built engine e071e5f47a3d6cd9, corpus 244/244, word/document.xml moved on
> exactly 1 of 244 (Prakashan, 8180b764 -> 8d7091b1).
>
> Measured. The .txt gain is real: verify_txt on Prakashan takes t12_word_invention from 89 surplus
> characters to 0 (restamp_txt --run: 244 scored, 0 newly failing, Prakashan no longer fails t12; .txt
> clean stays 241 because the document still fails t01_word_accuracy at 98.6). Google: Prakashan
> 29/47 -> 28/47, 13_text_colours newly FAILING - "the share of the text a colour carries moved by
> more than 10 % of the document: #1A1A1A -10.8 %". LibreOffice 30/47 unchanged. Google clean 28,
> LO clean 75, refused 0/0 both, unchanged. NOT LANDED: a Google check was lost, and Google is primary.
>
> A read-only sub-agent took the 13_text_colours clause apart: the render holds 11,740 of the source's
> 22,333 characters; #1A1A1A is 52.24 % of the source and 41.41 % of the arm render (-10.83 points
> against a 10 % floor); reconstructing HEAD by adding the 106 removed characters back gives -10.69, so
> the loss is not the removed text itself - the arm's render changed more than the text it dropped.
> No narrower variant clears it (keeping the caption in a cell is 0.00 points). The patch is kept at
> FINDINGS/26DEC-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch.
>
> A second read-only sub-agent found a gate hole while auditing that loss: regress.py --check drops the
> baseline of a document whose bytes moved (google_failed_committed -> HEAD_STALE -> g_before.pop, and
> "docx: NO BASELINE ... the new number is the first true one, not a regression"), and the only Google
> clause left compares check COUNTS (g_after > g_before), never check names. So a moved document that
> loses a check name - here 29 -> 28 with 13_text_colours newly failing - would be committed by the gate
> as soon as the engine tables are stamped. Written up with the smallest fix in
> FINDINGS/26DEC-REGRESS-DROPS-THE-BASELINE-OF-A-MOVED-DOCUMENT-AND-CANNOT-SEE-A-LOST-GOOGLE-CHECK-26DEC-fixer.md.
>
> Reverted cleanly: PdfToWord.java to HEAD, engine rebuilt 658d89848a3cca19, corpus reconverted 244/244,
> corpus-changed --record 0 changed, both gverify records restored from git, restamp_txt 0 newly clean,
> gverify --report google 28 / LO 75 / refused 0 of 244 both gates, regress.py --check PASS, txt gate
> PASS, selfcheck --save clean (219 tools, 0 broken).

### The run before this one said

> Stage B, and nothing was landed this run.
>
> Refusals are zero on both renderers: Google 0 of 244, LibreOffice 0 of 244 (gverify.py --report).
> The gate is the frozen snapshot: 68 frozen, 9 still open (snapshot.py), classpick.py refuses with
> PENDING FIRST. Google clean 28 of 244 on the engine in the tree (86cd59adce42ed88), 28 across all
> engines; LibreOffice clean 75 on the engine in the tree, 75 across all engines.
>
> Two engine forms were built, converted and measured for defect-group-big:stamp (2/10 -> 4/10); both
> were refused and reverted.
>
> Attempt 3/10, the split-anchor arm. For a quarter or half turn stampBox() writes two wps:wsp anchors
> at the same page position and extent: anchor A the existing custGeom outline with no rot and no
> text (no wps:txbx at all), anchor B a rect prstGeom with a:noFill, no line, the same txbxContent and
> a:xfrm rot=lineAngle. Engine 1eebd5fe7f18bf15, corpus 244/244, word/document.xml moved on exactly 2
> of 244 (03_stamp_vertical_90deg, 04_stamp_180deg_upside_down; w:drawing 22->23, 16->17). Google
> (gcheck, release p2w-stampsplit-26dec): 03 36/44 -> 37/44 and 04 36/42 -> 37/42, +35_rotation on
> both, 0 lost, 0 refused. LibreOffice (gverify --lo): 03 38/44 -> 39/44 and 04 39/42 -> 40/42, 0
> lost. share@5 (benchmarks/p2w.py measure_doc on the arm's own .docx): 03 22.64 -> 22.64 and 04
> 3.28 -> 3.28 - the ink is exactly HEAD's, which is the point of splitting the outline off the
> rotated box. regress.py --check passes the debt ratchet ("no document got worse, and no new one
> joined the debt") and REFUSES on the construct ratchet: 03 w:drawing/wp:anchor 22 -> 23, 04 16 ->
> 17 against GOOGLE-SAFE-MARK.json. google_safe.py --mark --reason exists for a mark that is WRONG
> ("what proves the old number was measured on something other than this engine's output"); this mark
> is right about HEAD and the arm deliberately adds an anchor per stamp, so the mark was not raised
> and the arm was reverted. That decision is the one thing this row now needs from the ratchet's
> owner: the measurement says one extra anchor per quarter/half-turn stamp costs no page, loses no
> check, and 35_rotation flips to PASS in both renderers.
>
> Attempt 4/10, the single-anchor pre-turned outline: one box with rot=lineAngle and the custGeom
> outline turned by -lineAngle about the box centre so the renderer's own rotation puts the outline
> back. Engine 80d34ca90b6f56ae, corpus 244/244, 2 of 244 moved, w:drawing unchanged. LibreOffice 03
> 38/44 -> 39/44, 04 39/42 -> 40/42, 0 lost; share@5 04 3.28 -> 3.28 exact but 03 22.64 -> 23.89: the
> box is the AABB of the turned frame (108.45 x 121.5 pt) and the un-turned frame (121.5 x 108.45 pt)
> does not fit inside it, so pt() clamps the outline to [0,cx]x[0,cy] (render diff: ink 94938 HEAD vs
> 94023 arm, 7041 xor px in the stamp region). The extent cannot be widened without moving the
> rotation centre. Dead end; reverted.
>
> Sub-agent A answered the frozen-row closability question: under the annotation precedent's rule
> (the group's own check, named in its files and carrying the group key, failing on 0 of 244 in a
> current store) only defect-group-big:encoding closes - t06_encoding, 0 of 244 in the current .txt
> store - but the group's files are largely about t12_word_invention, which still fails on
> Prakashan_Print_Fidelity_Handbook (1 of 244), so the row was not closed on it this run. Sub-agent B
> reviewed the split-anchor arm, confirmed 35_rotation would pass (docx_rot_anchors on a hand-built
> split), named the google_safe mark as the blocker, and wrote the patch this run built.
>
> The tree is at HEAD 86cd59adce42ed88: corpus 244/244 reconverted, 03/04 re-measured at HEAD (Google
> 36/44 and 36/42, LO 38/44 and 39/42), DOCX-HASHES.json and DOCX-CHANGED.json recorded, regress.py
> --check PASS, txt gate PASS.
>
>
>
>
>
>
>
>
>
>
> Stage B: Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 10 still open at the start of the run and 10 at the end.
>
> One frozen row was worked and its attempt LANDED. defect-group:colour attempt 5/6, kept.
>
> What it was. Attempt 4 (26 Dec 05:20) ranked the "behind" colour marks in
> PdfToWord.ColourWalker.colourAt() by across-baseline distance |perp| and cleared 13_text_colours
> on text-held-twice-shadow-text in both renderers, but the p2w table read share@5 56.12 -> 59.95
> and regress.py --check refused it. A read-only sub-agent this run isolated the cause by
> rebuilding the HEAD word/document.xml with one subset of the six w:color flips at a time: the
> 14 pt heading is drawn twice 0.35 pt along / 0.20 pt across the baseline (one operator redrawn,
> not two lines). The bare perp rule flips run 6 #111111 -> #FFFFFF, the two heading copies are
> adjacent inline runs of ONE paragraph, so the visible heading moves 291 pt right and wraps.
> Heading flip alone reads share@5 69.74; body flips alone 46.33; heading + body 59.95.
>
> The landed change: colourAt() keeps behindPerp / samePerp (and their |perp|) and prefers the perp
> answer only when the mark it prefers and the mark the along rule prefers are more than 1.0 pt
> apart on the page - two marks closer than that are one mark redrawn. The three pairs this
> document turns on: heading 0.40 pt (must not fire), price block 1.58 pt, body block 2.83 pt
> (both must fire). Engine 86cd59adce42ed88, corpus 244/244, word/document.xml moved on 5 of 244.
>
> Measured. Google (gcheck on release p2w-colour5-26dec, 5 of 5 scored, 0 refused):
> text-held-twice-shadow-text 42/47 -> 43/47 (+13_text_colours), other four unchanged, 0 lost.
> LibreOffice (244/244 restamped): text-held-twice-shadow-text 42/47 -> 44/47 (+13_text_colours,
> +25_invisible_text), 305_vaccination_certificate 45/47 -> 46/47 (+59_shape_anchor), 0 lost.
> p2w table (gate.py, 243 of 243 scored on the arm engine): share@5 56.12 -> 46.33 (-9.79),
> regressions [], verdict OK. regress.py --check PASS, txt gate PASS.
>
> Then the measurement was carried to the engine it describes: LO store restamped for all 244
> (gverify --lo-stale 239 -> 0 stale) and the Google leg re-measured for all 244 (gcheck on
> p2w-restamp-26dec, suffix rs26dec-a, 8 chunks). Before that gverify read "0 measured on this
> engine + 28 carried"; now it reads 28 measured on THIS engine + 0 carried, and truthnow.py
> agrees (clean 28 of 244, engine 86cd59adce42ed88).
>
> What remains: the 10 frozen rows. defect-group:colour is at 5/6 - one attempt left, and 33 of
> the 34 13_text_colours failures are the anchored-wps:wsp text-box text Google does not export
> (every construct that puts it back has been measured and refused). The second sub-agent read the
> stamp row (defect-group-big:stamp, 1/10): the rot_only arm (carry the angle in wps:spPr/a:xfrm
> @rot on the existing AABB box, 2-line change in DocxWriter.stampBox) clears 35_rotation on
> 03/04 with zero LibreOffice check lost (03 38 -> 39/44, 04 39 -> 40/42, measured), but Google
> honours a:xfrm rot on a text box and LibreOffice does not, so the box would turn about its
> centre in Google (text displaced 32.9/72.0/82.4 pt on 03, 106.9/169.0 pt on 04, all still
> on-page, and both documents already fail 18_displacement in Google). That arm is NOT landed -
> it is named for the next run with its falsifier (a Google round trip of the rot_only bytes).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 17:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `encoA-01` | which clause of 13_text_colours fires on the Prakash | 18:23 | 18:23 | not recorded |
| `regrB-01` | does regress.py --check catch a moved document that  | 18:23 | 18:23 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:54 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **19.7 min** — from 18:00:48, after `stage B: defect-group-big:encoding attempt 3 - the dropRetellings tabl` |
| Silences over 2 min | 2 |
| Time with no tool call | **23 min of 28 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#######` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 143. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 143 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

**How long this run took:** claimed 17:55 IST, report written about 19:35 IST - roughly 100 minutes.
One attempt built, converted (244/244 twice), measured in Google and LibreOffice, and reverted; two
read-only sub-agents deployed (one on the 13_text_colours clause, one on the regress.py baseline hole).
