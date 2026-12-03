# Fixer report - 2026-12-04 03:23

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 03:23 → running IST · 17 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-06, 18_dB-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:40 | **lead** | 0/None | Two engine arms built and scored in Google via probe-docx.sh. Arm 1 (shortfall in w:after, text on the page's own baseline) fixes 18_displacement on bus-timetable in Google (18 fails -> passes) but ex |

## Why nothing moved, in this run's own words

> Nothing was kept, and the reason is not that the class is hard - it is that this run found the mechanism,
> proved it in Google, and then found the one document that refuses it.
> >
> The carried-over item was the `!cellPlaced` guard on the table-cell deficit raise. I did not argue about
> it: I built it. It produces **byte-identical `document.xml`** on all four probe documents, because the
> cells it was written to exclude are `cellPlaced` already - the page's own baseline is inside the row and
> inside the cap, so the predicate never fires. A corpus census puts the branch at **75 documents, 3437
> cells, 3312 of them (96.4 %) already placed**. `!cellPlaced` does not refine the guard; it switches it off
> on 72 documents and forfeits the Google row fill those documents need.
> >
> What does work is the other half of the same idea. The raise exists because Google lays a row at the
> cell's own content height and drops `w:trHeight`, so a cell short of its row ramps the table. Today it
> fills that shortfall by pushing `w:before` down to the row's foot, which drags the text with it. Putting
> the same 63 tw in **`w:after`** instead leaves the cell exactly one row tall - `w:trHeight` is
> byte-identical between the arms on every document - and leaves the text on the baseline the page drew.
> Measured in Google with `probe-docx.sh`, not in LibreOffice: on **bus-timetable**, `18_displacement` goes
> from failing to **passing**. That is the first time the within-row sag has been cleared in the renderer
> the user opens rather than in the proxy.
> >
> It is still refused, and the refusal is measured: **`362_price_list_dense` goes 42/42 → 41/42**. One
> check, one run out, but a clean document that stops being clean. The arm also exposes
> `46_text_crossing_rule` on bus-timetable - 13 runs cross a rule the source does not cross, now that the
> text sits where the page put it, which means the render draws that rule lower than the page does and the
> old foot placement was hiding it.
> >
> So the deficit raise is two constructs wearing one block: on 362 it is the *placement* and the row's foot
> is right; on bus it is a *fill* that corrupts a placement that was already right. The two documents are
> the same shape - single-line cells, page baseline at 80 % of the row, shortfall 19 % of the row, every
> cell `cellPlaced` - so none of the numbers in the cell separates them. That is why three runs have now
> failed on this block with a constant and a bound: the discriminator is not in the cell.
> >
> Two measurements came back from the agents and both redirect the class rather than the engine. Of the
> **21 documents that fail only `18_displacement`** - the largest single lever in the corpus at 51.8 clean
> documents - **11 are genuinely displaced in Google, 5 are under 1 pt, and on 5 more LibreOffice passes 18
> while Google shows 2.0–7.2 pt**. So the LibreOffice leg is the wrong instrument on 17 of the 21, and the
> Google store already holds the number that matters.
> >
> The engine is reverted; `app/` is clean. What carries forward is the XML before/after table, the Google
> probe results, and the closure of the carried-over item.

### The run before this one said

> The run had a proven mechanism in hand and could not land it, so the honest answer is not "the class was
> hard" - it is "the measurement survived and the code did not".
>
> `04_chars_missing` fails on nearly every open document because **Google Docs discards the text inside a
> `<wps:txbx>` text box on import**. The document is complete; the renderer is not. Agent A proved a hoist
> that moves the box's text into the document flow, in Google, on `65_two_col_full_width_figure_caption`:
> 35/42 -> **42/42**, rendered non-space characters 1059 -> **1605** against a source of **1593**. Seven
> checks cleared at once: `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `44_header_footer`,
> `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge`. I did not take the agent's word for
> it: I read the two verdict JSONs (`passed 35, total 42` / `passed 42, failed []`) and the two PDFs myself.
>
> Four routes were refuted on the way and should not be re-tried: carrier merge (identical render),
> `behindDoc="1"`->`"0"` on all 74 anchors (identical 1305 chars), `<wp:anchor>`->`<wp:inline>` (still
> 1305, and added a page), and an `mc:AlternateContent` + VML `<w:textbox>` fallback (35/42, 1305 chars -
> Google takes the DrawingML choice and throws the text away). Only moving the text out of the shape
> recovers it.
>
> **The patch was written in the agent's sandbox and that sandbox is gone.** `files_returned` carried the
> probe `.docx`/`.pdf`/`.json` but not `DocxWriter.java`, and no branch or stash holds it (`git branch -r`
> checked). Re-writing ~310 lines of Java from prose, compiling, re-verifying 42/42 and then a full
> 244-document reconversion did not fit the slot with room to verify - and an unverified engine change
> breaks non-negotiables 2 and 3. So it is a **lead** with the measurement attached, and the spec is
> committed at `FINDINGS/txbx-01-TEXTBOX-HOIST-PROVEN-AND-CENSUS-04DEC-fixer.md` so the next run
> implements rather than rediscovers.
>
> Agent B then priced the mechanism, and it is worth more than one document. Of the 51 `.docx` carrying a
> `<wps:txbx>` (1410 shapes), **1128 shapes are upright-body boxes (80 %)**; the refusal is *entirely*
> rotation or vertical text - **zero** boxes contain a `w:tbl`, and only 5 sit in a table cell, all in an
> unscored document, so two of the three guards are vacuous here. **45 are scored and all 45 fail `04`.**
> **38 have at least one hoistable box; 31 have every box hoistable**, which is the subset where `04` can
> be *cleared* rather than merely reduced. No document fails `04` alone, so the hoist buys 0 clean
> documents by itself - what it does is put four documents **one check** from clean:
> `legal-pleading-us-02` (`27_text_off_page`), `newspaper-2col-fullwidth-headline` (`26_text_overlap`),
> `311_fir_police_form` (`60_text_column_right_edge`), `330_cad_drawing_sheet` (`47_margins`).
>
> So the run turned to the gates, on the principle that a blocked gate is work. It found two defects, and
> the second is the reason the first mattered.
>
> **Defect 1 - the `google-safe` leg had not run, and said the wrong reason why.** `regress.py` printed
> `SKIPPED - no .docx output directory` for *every* exit 3, but `google_safe.py` returns 3 for that **and**
> for "cannot compare: the mark was recorded over N documents, this corpus is M". The mark was recorded
> over **214** documents and the corpus is **243**, so the leg printed a missing corpus while 243 `.docx`
> sat in the output dir, and had not run since the corpus grew. It now prints the tool's own reason:
> before, `SKIPPED - no .docx output directory`; after, `SKIPPED - Carrier counts are a property of the
> population. Run --mark to re-base it.` The mark is re-based 214 -> 243, as the tool instructs.
>
> **Defect 2 - the ratchet counted documents and not instances.** With the mark's `w:drawing` total
> injected as 13000 against a corpus holding 13983, the check returned 0 and printed "no construct spread
> beyond the mark". Only a *document-carrier* rise refused. So an engine change that turned one floating
> drawing into five hundred in the same document passed the gate that exists to stop exactly that. Now:
> `REFUSED - w:drawing: 13983 instances, the mark is 13000`. Applied only when `corpus_docs` is unchanged,
> since across a re-base the totals are confounded by the added documents. Both directions proven by
> injection, and the clean tree still passes.
>
> **What that blindness was hiding.** Diffing `benchmarks/GOOGLE-PREDICT.json` (25 Nov, per-document)
> against a fresh scan of today's 243 `.docx`: 212 documents are in both, and **6 pre-existing documents
> gained `w:drawing`/`wp:anchor` instances, +205 in total** - `policy-2col-spanning-section-heading`
> **3 -> 65**, `69_two_col_legal_numbered_clauses` 10 -> 39, `041122-Account_Opening_Form` and its fillable
> twin 2599 -> 2653. Those are the *same* documents the census found packed with text boxes (62 and 36).
> The engine gained the ability to emit a `wps:txbx`, that emitted +205 floating drawings, and Google drops
> the text inside every one - which is the mechanism behind `04_chars_missing` on 31 documents. **No
> document-carrier count moved, because those documents already carried drawings.** The gate could not see
> the spread that created the defect class this run was working on, for two independent reasons at once.
>
> One thing I checked and it did *not* apply: the before-gap key was split on 25 Nov (`8d5a3eb4`), which
> would have made the totals incomparable - but the mark was written 27 Nov, after the split, so both sides
> use the same counting and `w:before-any` falling 22815 -> 21602 is a real fall, not a rename.
>
> The run did **not** chase the `lo-leg`, which still reports `BLIND - no LibreOffice result carries the
> engine in the tree`. That is correctly a warning: it needs a 244-document LibreOffice restamp, and
> LibreOffice is the proxy the user never opens. Non-negotiable 1 puts it last and the slot was worth more
> elsewhere.
>
> Two things I could not close. The hoist is proven on one document and does **not** yet generalise: on
> `364_event_ticket`, `property-tax-receipt` and `344_customs_declaration` the guards refused and the hoist
> produced byte-identical renders and identical check sets. And two of its constants (`hoistreorder` = 24 pt,
> the 0.6 pt row-match tolerance) are hand-tuned to doc 65 and unswept - worth sweeping, because 7
> documents are refused entirely by an 8/352 degree `a:xfrm/@rot` on the shape and a hoist that reproduced
> rotation would reach them, though the engine does no rotation at all (`35_rotation` fails on 12 of 45).
>
> The run's bookkeeping moved under it: `attempt.py` rewrote the window start to 02:36, so `runclock.py`
> reports a 1-minute run with 59 minutes remaining. The true window is the claim at 01:52 that
> `round.py --claim-fixer` recorded on origin. The Timing table below is the tool's, not mine, and the
> self-check row names the same disagreement.
>
>
> Nothing was kept because the only change that recovers the text is also a change that has not been
> placed yet, and I would rather hand over a proven mechanism than a patch that costs two checks.
>
> The run took the pending item first. The carry-over said: land the carrier-merge patch, then re-test the
> sub-floor 0.069 em box charge on a body paragraph. I did both, and both came back negative, measured in
> Google rather than in the proxy.
>
> The carrier merge is already wired into the build. `convert_one()` and `convert_shard()` in
> `corpus-convert.py` both merge before they write a key. What was still open was the cache key, which
> could not see the post-processor move, so `adopt_legacy()` could certify a document the merge had never
> touched. That is a real defect and the patch for it is correct — it is saved at
> `FINDINGS/carrA-02-carrier-merge-key-v2-04DEC.patch` — but I measured what it buys before landing it.
> `65_two_col_full_width_figure_caption` is the one document in the corpus where 24 carriers can still
> fold. Folding them took it from 25 carriers to 1 and its Google verdict from 35/42 to 35/42, with the
> identical failure set. A guard that moves no document is not progress on the goal, and landing it makes
> every key and the corpus stamp stale by design — a full 244-document reconversion to buy nothing. So it
> is a patch, not a commit.
>
> The sub-floor question was answered by an agent before I got to it: Google charges a body paragraph's
> sub-floor exact line box at 0.069 em, the same floor as a table cell, measured across a 9.5 to 18 pt
> sweep on `57_centred_title_page_left_body_pages`. `DocxWriter.hairlinePt()` already writes
> `min(0.069*size, 0.6485)`, so the engine's own floor is right; the residual is 0.04 pt per line at 10 pt,
> which is under every tolerance. Nothing to change there.
>
> Then the run turned to what the census had put in front of it and nobody had followed: `04_chars_missing`
> sits on nearly every open document. I asked which construct separates the documents that fail it from
> the documents that do not, and got a clean split from the committed store joined to the `.docx` — 45 of
> 45 scored documents carrying a `<wps:txbx>` text box fail it and none is clean, while 60 of 190 without
> one are clean. That is 100 % of the population and 25 % of every open document.
>
> I then tested that in Google on `65_two_col_full_width_figure_caption`, which loses 627 of its 1932
> source characters, and checked each variant against the source PDF rather than against the file I had
> just edited. Three hypotheses died: the carrier merge (identical 35/42), `behindDoc="1"` — which is the
> engine's own stated cause at `DocxWriter.java:412` — flipped to `0` on all 74 anchors (identical 35/42,
> identical 1305 rendered characters), and `<wp:anchor>` rewritten to `<wp:inline>` (still 1305
> characters, and it added a page). The fourth worked: replacing each drawing-bearing run with the text of
> its box gave 1937 rendered characters against the source's 1932, and `04_chars_missing`,
> `45_char_accuracy` and `18_displacement` all cleared while `59_shape_anchor` stopped judging.
> A fifth variant closed the last route that would have kept the layout: an `mc:AlternateContent` with a
> VML `<v:textbox>` fallback around the same content came back 35/42 with the same 1305 characters, so
> Google takes the DrawingML choice and throws the text away. Every way of keeping the shape is now
> refuted; only moving the text out of the shape recovers it.
>
> It still scores 33/42 against 35/42, because I dumped the text into the flow at the carrier's position
> and the lines landed on top of each other — `26_text_overlap` 7, `28_clipped_at_edge` 6, `47_margins`,
> `32_stroke_lines`. That is a placement failure, not a mechanism failure, and the mechanism is what the
> next run needs. The fix is to place the box's text as an ordinary paragraph carrying the box's own
> `w:before` and `w:line`, which is the trade the engine already makes in exactly one band: `inFootBand()`
> keeps the foot as text instead of an anchor because "in the bottom tenth the gap is spent as space".
> This finding asks for that band one wider, at `anchorShape()`.
>
> Two things I could not close. My first two hoist probes were invalid — one captured escaped markup, one
> left the replacement nested inside the original `<w:r>` and Google dropped the run — and I only found
> that by reading the rendered character count instead of the exit code. A run that trusts a variant's exit
> code here measures its own edit, not Google.
>
> The run's own bookkeeping moved under it twice. `attempt.py` re-wrote the window start to 01:30 and the
> force-release wrote an end at 01:32, so the first version of this report described a 2-minute run that
> had deployed nobody. I put the window back to the claim `TIMELINE.jsonl` records at 00:59:26 and recorded
> the two agents against it, because TIMELINE is append-only and the claim event is the second source the
> report's own self-check points at. The duration and the agent table above are that corrected record, not
> a number typed in to look better. The `google-safe` leg of the commit gate did not run — it reports "no
> .docx output directory" — which for a findings-only commit is moot, but it is a gate leg that has been
> silent for this class of commit and the next run should not read its PASS as covering it.
>
> Accounts share 25% of their significant words - a different account (the cut is 50%).

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-06` | does the deficit raise fire on cells that are alread | 03:40 | - | - |
| `18_dB-06` | is 18_displacement a faithful predictor of Google on | 03:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 03:23 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **11.0 min** — from 03:24:58, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `###############` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `relay: patching deficit raise to fill the row below the text, not above it`
- `relay: Google probe of the w:after arm (bus-timetable)`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

THE CARRIED-OVER ITEM IS CLOSED, WITH A MEASUREMENT. The pending list asked for the !cellPlaced guard on the table-cell deficit raise. It is refuted by building it: !cellPlaced produces BYTE-IDENTICAL document.xml on all four probe documents, because the cells it was meant to exclude are cellPlaced already. A corpus census puts the branch at 75 documents / 3437 cells, 3312 (96.4%) already placed from a real page baseline - the predicate does not refine the guard, it switches it off on 72 documents and forfeits the Google row fill they need. See FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md, which also records the arm that DOES work (the shortfall spent in w:after instead of w:before) and why it is still refused (362_price_list_dense 42/42 -> 41/42). NEXT, IN ORDER. 1. 46_text_crossing_rule on bus-timetable: 13 runs cross a rule the source does not cross, once the text is put back on the page's own baseline; the Google export that shows it is /scratch/work/p2w/probe-docx/bus-timetable-*.google.pdf - that is a rule-position defect the old foot placement was hiding and it is now the only thing between that document and 42/42. 2. Rank check 18 by the GOOGLE med_dy the store already holds, not by the LibreOffice leg: of the 21 documents that fail only 18, 11 are genuinely displaced in Google, 5 are under 1 pt, and on 5 more LibreOffice passes 18 while Google shows 2.0-7.2 pt. Table in FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md. 3. Corpus: regress.py --check builds the converted corpus itself (corpus-slice.py, 240 s a slice; a cold pod needs two calls). Do not convert by hand.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
