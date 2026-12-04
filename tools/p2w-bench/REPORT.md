# Fixer report - 2026-12-04 04:59

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 04:59 → running IST · 39 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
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
| Working on | `18_displacement` - taken from the pending list (1 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:32 | **lead** | 0/None | carry-over decision made: the Verdana rename converts 60 into 53 on the 5 blocked docs (41/42 either way) and costs a check on 7 docs that pass today; check 53 compares the declared family, not the re |
| 05:36 | **lead** | 0/None | table-with-no-header-row measured 47/47 in Google (n_out 28->0, share@5px 94.31->98.03) by charging the lower 365-tw rung to 4 of 10 tall rows; 320_balance_sheet_statutory 280->270 tw cuts n_out 54->1 |

## Why nothing moved, in this run's own words

> Two attempts, no engine change landed. Both attempts were decided and measured in Google, and the second
> one moved a document all the way to clean on the build it was measured on — the reason it is a lead and not
> a kept change is that the construct lives in the .docx XML, not yet in the engine, and landing it needs a
> corpus-wide regression pass this slot did not have left.
>
> **Attempt 1 — the carry-over, decided.** The previous run left one question: is a face rename that gains
> 11.7 pt of share@5px in Google and loses ~8% of width in the LibreOffice proxy a regression? Measured on 12
> documents in Google, the answer is yes, and not for the LibreOffice reason. The rename does not fix the
> five documents it was aimed at — it converts `60_text_column_right_edge` into `53_embedded_faces` and they
> stay 41/42 — and it costs a check on 7 documents that pass today. The mechanism is in the instrument's own
> comment (`verify_google.py:2171`): the .docx side of check 53 is not bucketed, so a declared family is
> taken for what it says. Three of the seven regressions are pixel-identical renders that lost a check
> anyway. That closes the whole face-rename family and parks 60 with numbers.
>
> **Attempt 2 — 18_displacement, and the mechanism is not the one four previous arms were testing.** The
> control's 28 out-of-tolerance runs on `table-with-no-header-row` are the running footer (3.99 pt against a
> 2.24 pt tolerance) and the four lowest table rows (2.68–3.18 against 2.59) — the drift accumulates down the
> table because ten rows declared at 370 tw lay 18.98 pt against a page that draws a uniform 18.40. Charging
> the lower 365-tw rung to four of the ten tall rows: 47/47, `n_out` 28 → 0, and the independent ink metric
> moves 94.31 → 98.03 at 5 px and 59.66 → 67.97 at 1 px. The page moved, not just the number.
> `320_balance_sheet_statutory` is the same shape on two tables: 280 → 270 tw takes `n_out` 54 → 11, and
> putting its second table's five `atLeast` rows at `exact` 250 takes it to 7 against a budget of 4. The
> seven survivors are one block — the signature lines — 3.6 pt low, which is a gap, not a pitch.
>
> **What stopped it being a kept change.** The arm is an XML edit on a built .docx. To land it the engine has
> to bound the cumulative row excess itself, and that is a corpus-wide change: every table in 244 documents
> would move, and non-negotiable 3 requires a full regression pass before it can be committed. The rule is
> written down precisely in `FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md`
> and in HANDOFF.md, with the exact arm and the exact commands, so the next run implements rather than
> re-derives.
>
> **One instrument defect found and fixed in the record.** RUN.json and ROUND.json carried the claim start as
> 05:36 while TIMELINE.jsonl records the claim at 04:59:27; the run window was therefore 37 minutes short and
> the report counted 1 attempt over a run that made 2. Both files were aligned to the TIMELINE claim, which
> is the record written at the moment the slot was taken. The report's self-check is clean on that field now.

### The run before this one said

>
>
> Nothing was kept, and for once that is not a story about a class that would not move. It is a story about
> a class whose mechanism is now closed in four directions, and about the gate that stands between the one
> remaining fix and the corpus.
>
> Four constructs were measured in Google on 313_power_of_attorney and excluded, each by its own probe:
>
> 1. A right-aligned tab stop. Four variants, one change each - the stop at 595.30, 540.60 and 538.63 pt,
> with and without `w:ind w:right`, with `w:jc` both and left. Every variant lands at 480.71 pt against
> a baseline of 480.14 and a source of 538.63. The +0.57 is the advance of the appended run's own
> space: it scales with the run's size (10 pt gives +0.30) and is uniform on all 30 body lines. Google
> turns `<w:tab/>` into `U+200B` that advances like a space - 3.06 pt where the widest line needed
> 260.06. The tab stop's position is inert.
>
> 2. `w:ind w:right`, already excluded by the run before this one, re-confirmed inside variant C: 1094 tw
> asking for 540.60 pt renders identically to no indent.
>
> 3. An embedded TrueType face - the construct the check is named after, and the one nobody had actually
> built. DejaVu Serif regular/bold/italic/boldItalic, ECMA-376 obfuscation, `w:embedRegular` and
> `w:fontKey` in a new `word/fontTable.xml`. The obfuscation round-trips byte-identically, and
> LibreOffice draws the embedded face: `DejaVuSerif`, right edge 539.85 pt, within 1.2 pt of the
> source's 538.63. Google draws `ArialMT` at 477.66 pt and returns the same 41/42, check 60 only, as
> the identical file with no font parts at all. The package is valid and reaches the renderer that
> honours it; Google's import drops it.
>
> 4. So the right edge is set by the face Google draws and by nothing else, and Google has no DejaVu Serif:
> it substitutes Arial, whose advances are 1.151x narrower (fontTools, 78 characters,
> unitsPerEm-normalised). 58 documents fail check 60; 29 of them are DejaVu-dominant.
>
> The fix that follows from that is two lines in `DocxWriter.BASE14` - `dejavuserif -> Verdana`, the same
> shape as the existing Liberation entries - and it is real, measured against the pipeline's own ink metric
> rather than against the check it is meant to move: the Google export's share@5px goes 0.8266 -> 0.9432 on
> 313 and 0.8318 -> 0.9517 on 321. Eleven and twelve points of ink landing where the source's ink lands,
> page-wide. Verdana over Arial is 1.157 measured in Google; DejaVu Serif over Arial is 1.151 by fontTools.
> Half a percent apart - closer than the `liberationserif -> timesnewroman` entry already in the table is to
> anything measured here.
>
> It is not committed, and the reason is a measurement, not a shortage of time. This box has no Verdana:
> `fc-match Verdana` resolves to Noto Sans, which is 1.056x Arial against DejaVu Serif's 1.151 - eight
> percent narrower than the source, where LibreOffice today draws DejaVu Serif exactly. So the same two
> lines that gain 11.7 points in the renderer the user opens lose eight percent of width in the proxy, and
> `regress.py --check` refuses a document that gets worse in either. One `w:rFonts` string has to serve two
> renderers whose font catalogues are disjoint, and no single value serves both. The charter already says
> which side is the truth - Google is, and LibreOffice is "a proxy that hides what the phone shows" - but
> turning that sentence into a gate decision is not a two-line commit, and committing the engine change
> without it would have been a change the gate refuses for a reason nobody had written down.
>
> The second cost is check 53, and it is worth stating plainly because it is the interesting finding: 53
> passes when the .docx declares the face Google destroys (82.66% ink) and fails when it declares the face
> Google reproduces (94.32%). Its comment says its purpose is "whether the metrics ... survive". On this
> corpus the declared name is anti-correlated with that, because the engine's only lever over Google's
> metrics is the name it declares.
>
> What the run bought: the mechanism, closed in four directions with numbers; the population sized (58 fail,
> 5 blocked by 60 alone, 29 DejaVu-dominant); the candidate fix measured in Google and in the independent
> metric; and the wall named precisely, so the next run spends its slot on a decision instead of on another
> probe of a tab stop.
>
>
>
>
> Nothing was kept because the one patch that worked in the proxy was measured in the truth renderer
> and moved zero documents there. The run's value is the exclusion, and it is sharp: Google Docs reads
> a paragraph's LEFT edge in points and ignores its RIGHT edge entirely.
>
> Three attempts, each measured before and after.
>
> 1. The 18_displacement per-row ramp, handed over by the previous run as "take the per-row ramp, not
> another constant". Built literally, three modes, measured on table-with-no-header-row with
> probe-docx.sh. Control reproduces n_out 28 exactly; the three ramp arms score 148, 156 and 140.
> It is refuted algebraically as well: the ledger reads its own declaration back
> (`laidTw = max(rowHeightTw, rowContentTw + ruleTwHere)`), so the residual is a constant +10 tw at
> every row rather than a drift, and the ramp is identical to deleting the rung. The arm that holds
> cumulative row height to +-0.75 pt at all 26 rows - the drift the class names, nulled - is the
> one that scores 140. Nulling the drift makes it five times worse. What survives is a location:
> the four worst runs sit ABOVE the table, in the page header band, at +3.99 pt.
>
> 2. An agent found a plausible engine cause for 60_text_column_right_edge and a patch for it: the
> writer leaves the paragraph's right boundary at the paper edge (595.28 pt) and pays the page's
> justification shortfall as run-level w:spacing, which Google ignores. State the drawn edge as
> w:ind w:right + w:jc="distribute". In LibreOffice it moved four of the five solo documents from
> FAIL to PASS, with no other check moving - 313, 321, 316, 370 all cleared, 302 correctly unchanged
> because its body block is ragged right.
>
> In Google it moved nothing. Four patched documents, three shapes (a stamped deed, a contract with
> schedules, an audit report, an offer letter with a salary table), each uploaded, converted and
> exported by Google Docs and scored against its own source PDF: 41/42, 46/47, 41/42, 46/47 - the
> same passed count and the same single failure as the store on every one. The construct reached
> the output (7, 4, 10 and 1 distribute paragraphs in the emitted .docx), so this is not a build
> that failed to apply. It is category 2: the construct reached the output and Google ignored it.
>
> 3. So I isolated the variable on one document rather than trusting the first probe. Same patched
> 313, all 7 w:jc="distribute" rewritten to w:jc="both", nothing else touched, re-uploaded. The
> PDF differs (md5 47692c8e vs e8bd4a9a), so the change reached the render - and the right edge is
> identical to the hundredth: 477.66 pt in both, against a source that draws 538.63 and a declared
> w:ind w:right asking for 540.6.
>
> That is the sentence worth the run: Google does not honour the right edge at all, in either
> alignment. The body text stops 60.97 pt short because the face Google resolves is narrower than
> the face the page was drawn with, and no paragraph property can change that.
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
>
>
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
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `face-01` | does declaring Verdana where the engine declares Dej | 05:00 | 05:32 | 32 min |

## Timing

| | |
|:--|:--|
| Slot window | 04:59 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 60 |
| Longest silence | **24.2 min** — from 05:07:32, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **7 min** | `####` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `checking gate + corpus`
- `gate passes, picking class`
- `recording 60 decision`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

18_displacement is a MEASURED construct now, not a mystery. On table-with-no-header-row the failing runs are the running footer (3.99 pt against a 2.24 tolerance) and the four lowest table rows (2.68-3.18 against 2.59), because ten rows declared at 370 tw lay 18.98 pt against a page that draws 18.40 and the excess ACCUMULATES down the table. Charging the lower 365-tw rung to four of the ten tall rows takes it 46/47 -> 47/47 in Google: n_out 28 -> 0, share@5px 94.31 -> 98.03 on the independent ink metric. Implement that as an engine rule - BOUND the cumulative excess, do not shift it: when a table's declared heights alternate across 8 or more rows and the accumulated excess over the page's own row edges passes about 1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory is the same shape on two tables: 280 -> 270 tw takes n_out 54 -> 11 against a budget of 4, and the eleven survivors are the SECOND table (rows 16-20, which carry no w:trHeight at all) plus the signature block under it. 60 is CLOSED - the face rename is a regression (0 documents gain, 7 lose; check 53 reads the declared name, not the render) - do not reopen it. Arms, numbers and the exact repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
