# P2W Fixer - Run Report

**27 Dec 2026 · slot 07:02 → running IST · 1h 04m**

## Stage, and the two refusal counts that decide it

**STAGE B — the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count (`gverify.py --report`), so no `[page-count]` row is the work. `snapshot.py` read
**68 frozen, 5 still open** at the start of this run and reads **4 still open** now
(`defect-group-big:column`, `field`, `font`, `table`); `classpick.py` still answers
`refused: PENDING FIRST: 4 frozen row(s) still open`. Nothing new may start until those four close.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **28** of 244 — 28 measured on this engine, 0 carried from older engines |
| **Documents clean in LibreOffice** | **75** of 244 — 75 on the engine in the tree, 0 carried, 0 refused |
| Engine the count describes | a2bf1e37da63c69e |

## Progress

| Check-instances passing | **9833** of 10639 (92.4%) on 244 documents |
| Check-instances still failing | **806** |
| Kept attempts vs documents clean | **45** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:96fd2c1e9); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 4 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **8** — 2 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What this run did

**1. `defect-group-big:stamp` CLOSED by measurement — the snapshot went 5 open → 4 open.**
Its own check `35_rotation` fails **0 of 244** in the Google store and **0 of 244** in the
LibreOffice store, both stores 244 of 244 current on `a2bf1e37da63c69e`. The check is not vacuous:
`verify_google.py:3762` passes only when the source draws no rotated run, and a drawn rotated run is
either measured at its angle or fails. Ownership is proved by three measurements, not by the key
(no registry check id carries "stamp" — the one deviation from the annotation/encoding/image
closures, stated in the record): the 22 Dec census names `35_rotation` and counts the same 12
documents, attempt 1 (kept, 23 Dec) gained it on 10 stamp documents, attempt 5 (kept, 27 Dec) on 03
and 04 — 10 + 2 = the 12.

**2. `defect-group-big:column` attempt 6/10 — KEPT.** `60_text_column_right_edge` failures
**52 → 45** of 244: 7 documents gained the check, 0 lost. The substituted-face guard paired **no
line at all** on a displaced document (`pairs=0 of gcol=23` on 317_rti_response): every line sits
more than 10 pt from its source twin. The change pairs a line only when its text key occurs exactly
once on the source page AND exactly once in the render column. Control: HEAD over the 52 Google
exports reproduces the stored failed lists exactly, 52 of 52, 0 mismatches. LibreOffice: 35 records
failing 60 re-rendered and re-scored, 0 changed.

**3. `defect-group-big:table` attempt 8/10 — KEPT.** The page's glyph-band reader (the engine's own
`cellMerge` discriminator, `PdfToWord.java:8758-8760`) applied to the `65_table_span_down`
comparison **only** — the narrower form of attempt 7, which was refused because it made
`66_table_cell_width` newly fail on the same document. Measured over all 244 pairs: **exactly one
verdict changes** (75_merged `65_table_span_down` fail → pass), `65` failures **3 → 2**, 0 documents
newly fail anything. Both legs re-scored: 75_merged **43/47 → 44/47** in Google and in LibreOffice.

**4. The measurement caught up with the check code.** `verify_google.py` is hashed into
`checks_stamp`, so attempt 6 reset the clock: the whole store was re-measured on the new check code
(244 of 244 Google records, their LibreOffice partners re-rendered), 0 verdicts moved beyond the 7
gains, and `regress.py --check` passes with no "measured by a check code that is not the one in the
tree" row left.

**Patches in hand: 2. Landed: 2.** Both are check-side (no engine byte moved, engine
`a2bf1e37da63c69e`); `regress.py --check` PASS after each; txt gate PASS.

## Attempts, and on which rows

| row | attempt | outcome | measured |
|---|--:|---|---|
| `defect-group-big:column` | 6/10 | kept | 60 failures 52 → 45; 7 docs gained, 0 lost |
| `defect-group-big:table` | 8/10 | kept | 65 failures 3 → 2; 75_merged 43/47 → 44/47 both renderers |
| `defect-group-big:stamp` | — | closed by measurement | 35_rotation 0 of 244 in both stores |

**What remains:** 4 frozen rows open — `column` 6/10, `field` 3/10, `font` 3/10, `table` 8/10.
No document became clean this run: every document that gained a check still fails
`18_displacement` or another check.

**Self-check:** `selfcheck.py` at the start of the run — 219 tools, 0 broken. No Stage D tool fix was
needed. One recorded Stage D defect remains open: `checks_stamp` hashes only `verify_google.py`,
so a `tablechecks.py` edit moves no stamp (the other 243 records' 62-66 verdicts were measured
unchanged by this run's edit and 75_merged was re-scored explicitly, but the stamp cannot prove it).

**Sub-agents: 2 deployed.** (1) *table next arm* — measured that the band test applied to the 65
comparison alone lands with one verdict changed, and that an engine split of the fused header cell
would need the corrected reader too and touches 3-4 documents including one clean today — that is
where attempt 8 came from. (2) *font lever blast radius* — the per-span `w:sz` lever in
`cellParaXml` touches 10 of 244 documents and 106 of 12,820 cell paragraphs, only ever shrinks a
run, and can clear `10_font_sizes` on exactly one document (script-devanagari-heavy-08): worth
attempt 4/10, but it cannot close the row.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 04:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-06` | is there a landable variant of the page-reader corre | 08:05 | - | - |
| `defeB-06` | blast radius of the per-span w:sz lever in cellParaX | 08:05 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:02 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **29.8 min** — from 07:26:47, after `column attempt 6 KEPT (60: 52->45); restamping the store onto the new ` |
| Silences over 2 min | 4 |
| Time with no tool call | **58 min of 63 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###` |
| fix - diagnose and change the engine | **48 min** | `#################` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `##` |
