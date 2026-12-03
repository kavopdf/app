# Fixer report - 2026-12-04 03:52

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 03:52 → running IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 03:52 vs TIMELINE.jsonl records the claim at 03:23, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:51 | **lead** | 0/None | w:jc=distribute + w:ind w:right states the page's drawn right edge; it moves 4/5 solo documents from FAIL to PASS in LibreOffice and 0/4 in Google Docs (identical verdicts). Construct measured ignored |
| 03:52 | **lead** | 0/None | w:jc=distribute + w:ind w:right states the page's drawn right edge: 4/5 solo documents FAIL->PASS in LibreOffice, 0/4 in Google (identical verdicts). Construct measured ignored in the truth renderer; |

## Why nothing moved, in this run's own words

> Nothing was kept because the one patch that worked in the proxy was measured in the truth renderer
> and moved zero documents there. The run's value is the exclusion, and it is sharp: Google Docs reads
> a paragraph's LEFT edge in points and ignores its RIGHT edge entirely.
>
> Three attempts, each measured before and after.
>
> 1. The 18_displacement per-row ramp, handed over by the previous run as "take the per-row ramp, not
>    another constant". Built literally, three modes, measured on table-with-no-header-row with
>    probe-docx.sh. Control reproduces n_out 28 exactly; the three ramp arms score 148, 156 and 140.
>    It is refuted algebraically as well: the ledger reads its own declaration back
>    (`laidTw = max(rowHeightTw, rowContentTw + ruleTwHere)`), so the residual is a constant +10 tw at
>    every row rather than a drift, and the ramp is identical to deleting the rung. The arm that holds
>    cumulative row height to +-0.75 pt at all 26 rows - the drift the class names, nulled - is the
>    one that scores 140. Nulling the drift makes it five times worse. What survives is a location:
>    the four worst runs sit ABOVE the table, in the page header band, at +3.99 pt.
>
> 2. An agent found a plausible engine cause for 60_text_column_right_edge and a patch for it: the
>    writer leaves the paragraph's right boundary at the paper edge (595.28 pt) and pays the page's
>    justification shortfall as run-level w:spacing, which Google ignores. State the drawn edge as
>    w:ind w:right + w:jc="distribute". In LibreOffice it moved four of the five solo documents from
>    FAIL to PASS, with no other check moving - 313, 321, 316, 370 all cleared, 302 correctly unchanged
>    because its body block is ragged right.
>
>    In Google it moved nothing. Four patched documents, three shapes (a stamped deed, a contract with
>    schedules, an audit report, an offer letter with a salary table), each uploaded, converted and
>    exported by Google Docs and scored against its own source PDF: 41/42, 46/47, 41/42, 46/47 - the
>    same passed count and the same single failure as the store on every one. The construct reached
>    the output (7, 4, 10 and 1 distribute paragraphs in the emitted .docx), so this is not a build
>    that failed to apply. It is category 2: the construct reached the output and Google ignored it.
>
> 3. So I isolated the variable on one document rather than trusting the first probe. Same patched
>    313, all 7 w:jc="distribute" rewritten to w:jc="both", nothing else touched, re-uploaded. The
>    PDF differs (md5 47692c8e vs e8bd4a9a), so the change reached the render - and the right edge is
>    identical to the hundredth: 477.66 pt in both, against a source that draws 538.63 and a declared
>    w:ind w:right asking for 540.6.
>
>    That is the sentence worth the run: Google does not honour the right edge at all, in either
>    alignment. The body text stops 60.97 pt short because the face Google resolves is narrower than
>    the face the page was drawn with, and no paragraph property can change that.
>
> This is non-negotiable 1 firing in its purest form. A patch that would have been committed as four
> documents had it been measured in LibreOffice, measured at zero in the renderer the user opens. The
> proxy said yes; Google said no; Google is the truth.
>
> What I committed is therefore not the patch but the exclusion: w:jc="distribute" is now in
> google_safe.py's IGNORED list, so the gate refuses any future commit that spreads a construct I have
> measured Google dropping. The current corpus carries 0 instances across 243 .docx, so the entry costs
> nothing and closes the hole. Both findings are written with the numbers and with what would prove
> them wrong.
>
> One repair: a stash pop during the rebase left a conflict marker committed into TIMELINE.jsonl at
> line 3520. The pre-commit hook refused the next commit for it, which is the gate working. Both sides
> kept, three marker lines removed, 0 unparseable lines remain, and the file is committed and pushed.
>
> I did not get to the right-aligned tab stop, which is the next candidate and is named in the
> hand-off. It is the one construct Google demonstrably honours for numbers in this engine, and it is
> the only remaining route that is not a font change.

### The run before this one said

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

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18ra-01` | 18ramp / A / 2S96KFRGWH88XAQWHY286CYMZJ - per-row ra | 03:53 | - | not recorded |
| `60ed-01` | 60edge / B / 2NH5PQR5PR8FVA9R3SBM5WEYT3 - 60 right e | 03:53 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 03:52 → running · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `##########` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. 60_text_column_right_edge: STOP writing paragraph properties - measured, Google ignores both w:jc=distribute and w:ind w:right (right edge 477.66 pt identical to the hundredth on 313 with either). The line ends where Google's substituted face runs out of text, 60.97 pt short of the source. Next test: a right-aligned w:tabs tab stop, which the engine already emits for right-aligned numbers, plus 53_embedded_faces - does Google honour a right tab on import? Second lead, 18_displacement: the residual on table-with-no-header-row is ABOVE the table (header 'Vehicle log sheet', 'Page 1 of 1', intro line, all +3.99 pt) - do not spend another slot on the row ladder.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
