# P2W Fixer - Run Report

**26 Dec 2026 · slot 18:56 → running IST · 34 min**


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
| Patches in hand | **1** - the Stage D fix to `regress.py` (59 lines, committed `d13aac094`). **Landed: that one.** The engine arm (margin attempt 8) was reverted |
| Rows closed | **0** of the 9 open frozen rows |
| Attempts | **1** - `defect-group-big:margin`, attempt **8/10** (reverted) |
| What remains | the same 9 frozen rows: chars-missing, column, encoding, field, font, table, image, margin, stamp |


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 115 min |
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
| Self-check | **every field agrees with its second source** |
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
| The rotation says | `18_displacement` - the run chose `defect-group-big:margin` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:26 | **reverted** | 2/None | ATTEMPT 8/10 (26 Dec, 18:5x IST slot) - THE LEAD-TAB STOP ON THE PARAGRAPH'S OWN FIRST RUN (i==0). The landed attempt 7 required i>0; a paragraph whose FIRST run opens with spaces has the same defect with no earlier run: the pen is w:ind w:left, the renderer advances it by the substituted face's spa |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
> FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch.
>
> A second read-only sub-agent found a gate hole while auditing that loss: regress.py --check drops the
> baseline of a document whose bytes moved (google_failed_committed -> HEAD_STALE -> g_before.pop, and
> "docx: NO BASELINE ... the new number is the first true one, not a regression"), and the only Google
> clause left compares check COUNTS (g_after > g_before), never check names. So a moved document that
> loses a check name - here 29 -> 28 with 13_text_colours newly failing - would be committed by the gate
> as soon as the engine tables are stamped. Written up with the smallest fix in
> FINDINGS/26DEC-regrB-01-REGRESS-DROPS-THE-BASELINE-OF-A-MOVED-DOCUMENT-AND-CANNOT-SEE-A-LOST-GOOGLE-CHECK-26DEC-fixer.md.
>
> Reverted cleanly: PdfToWord.java to HEAD, engine rebuilt 658d89848a3cca19, corpus reconverted 244/244,
> corpus-changed --record 0 changed, both gverify records restored from git, restamp_txt 0 newly clean,
> gverify --report google 28 / LO 75 / refused 0 of 244 both gates, regress.py --check PASS, txt gate
> PASS, selfcheck --save clean (219 tools, 0 broken).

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:56 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **22.6 min** — from 19:00:50, after `stage B: read gate + last attempts; auditing regress.py baseline hole` |
| Silences over 2 min | 3 |
| Time with no tool call | **27 min of 33 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `######` |
| fix - diagnose and change the engine | **25 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## What this run did

**1. Stage D — the regression gate could not see a Google check a MOVED document lost. FIXED, committed `d13aac094`.**

`regress.py` popped every document whose `word/document.xml` this build does not emit (`HEAD_STALE`)
out of `g_before`, and the only Google clause left compares COUNTS. So every document a change
moved was outside "no document gets worse" by construction, and a document that lost one check while
gaining another was invisible even to the count. Fixed: `HEAD_FAILED_NAMES` / `NOW_FAILED_NAMES`
carry the failed-name sets beside the counts, and a new clause refuses a `HEAD_STALE` row whose name
set gained a check — compared only when both records carry the same `checks_stamp`, and named and
skipped when they do not. Tested three ways on `365_recipe_card` with `_docxml_sha` monkeypatched to
make that HEAD row stale: swap-in name -> REFUSED; count-down gain -> pass; differing stamp -> skipped.
`regress.py --check` PASS on the clean tree.

**2. Stage B — `defect-group-big:margin` attempt 8/10: the lead-tab stop on the paragraph's OWN first run. REVERTED.**

The landed attempt 7 required `i > 0`; this arm drops `b.runs.size() > 1` and uses a 0.5 pt floor at
`i == 0`. A probe counted 62 paragraphs whose first run opens with whitespace (39 qualify). Engine
`ff8ea754e8e870c1`, corpus 244/244, **10 of 244** `word/document.xml` moved. Google measured on all
10 (release `p2w-leadtab0-26dec`, 10 of 10 scored, 0 refused):
`380_runbook_terminal_output` 37->39 (+47_margins, +59_shape_anchor), `392_statistical_console_output`
39->40 (+47_margins), `71_invoice_space_aligned_no_rules` 40->40 (+26_text_overlap, -43_within_10pt_x),
`script-mixed-indian-07` 37->36 (-43_within_10pt_x), and **`26_footnote_marker_bottom_note_txtpos`
42/42 -> 41/42 (-18_displacement): a Google-clean document lost a check.** Net +3 / -2 and one clean
document broken -> reverted; engine back at `658d89848a3cca19`, corpus 244/244, stores restored,
`regress.py --check` PASS.

## Subagents

**0 subagents deployed** - no blocker; the two questions of this run (the `regress.py` hole and the
`i == 0` population) were answered by reading the code and by a probe built into the engine.

## Next run

**Stage B.** Google refused 0, LibreOffice refused 0 of 244; snapshot 68 frozen, **9 still open**
(chars-missing 7/10, column 3/10, encoding 3/10, field 3/10, font 3/10, table 5/10, image 2/6,
margin 8/10, stamp 4/10); `classpick.py` refuses with PENDING FIRST.

* **margin is now 8/10 (tally 9/10)** - two attempts left; the lead-tab lever is closed at the i>0
  form (this attempt's refutation).
* The other rows' named next arms are unchanged: `defect-group-big:chars-missing` 7/10 (the
  per-line placement test inside the hoist flush), `defect-group-big:stamp` 4/10 (quarter-turn
  `wps:bodyPr vert` construct - untried; the xfrm-rot arms are blocked by the construct ratchet),
  `defect-group-big:encoding` 3/10 (`.txt` t12 Prakashan).
* `regress.py` now refuses a moved document that newly fails a Google check name - an arm that
  swaps a check for another no longer passes the gate silently.

---

**How long this run took:** claimed 18:52 IST, report written about 19:30 IST - roughly 38 minutes.
One engine attempt built, converted (244/244), measured in Google on all 10 moved documents, and
reverted; one Stage D fix to `regress.py` landed, committed and pushed; no sub-agents deployed.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
