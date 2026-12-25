# P2W Fixer - Run Report

**26 Dec 2026 · slot 04:00 → running IST · 39 min**

## Stage

**STAGE B.** Both refusal counts read **0** (`gverify.py --report`: "refused (page count), both
gates: google 0 of 244, libreoffice 0 of 244"), so Stage A is clear. `classpick.py` answers
`PENDING FIRST: 12 frozen row(s) still open`; the gate is `snapshot.py`: **68 frozen, 12 still
open** — the same twelve as the run before: chars-missing, column, encoding, field, font, table,
audit, colour, header-footer, image, margin, stamp.

## The attempts this run — two, both reverted

**1. `defect-group-big:chars-missing` attempt 3/10 — the bandRow-gated gap-cap arm.** `gapCapTwEff`
(`-Dp2w.gapcap=20000`, re-derived onto HEAD) plus a new `Ctx.bandRow` latched in `columnPage()`;
`gapCapTwEff` returns the old `GAP_CAP_TW` on a band-row page. Engine `8bde57489fa5a25a`, 244
converted. **Only 2 of 244 `word/document.xml` moved** — the gate blocks 8 of the 10 carriers,
because the gainers are band-row pages too. Google (`gcheck` `p2w-gapcap-bandrow-26dec`, suffix
`gcapbr26`, 2 of 2 scored, 0 refused): `330_cad_drawing_sheet` 43/47 → **45/47**;
`Prakashan_Print_Fidelity_Handbook` 29/47 → **28/47** (LOST `23_line_pitch`). One document worse →
reverted.

**2. `defect-group-big:header-footer` attempt 9/10 — the multi-page section-footer hoist** (the
lever the 26 Dec agent read named). `footPartMulti()`: per page, the last flow-text paragraph is a
running foot when its digit-normalised text repeats on every page and it sits in the foot band; all
are removed from the body and one footer part is emitted. Engine `68e2e26dceefaf72`, 4 of 244 moved.
Google (`gcheck` `p2w-footpart-multi-26dec`, suffix `fpm26a`, 4 of 4 scored, 0 refused): **all four
gained `44_header_footer` and all four lost `04_chars_missing` + `05_chars_extra`** —
`form16-part-b` 44/47 → 43/47, `gst-invoice-multipage-item-table` 44/47 → 43/47,
`mutual-fund-statement` 42/47 → 41/47, `table-across-page-break-repeated-header` 44/47 → 43/47.
The footer part's text is not in Google's export text layer. Net −1 check on each → reverted.

**A duplicate attempt, recorded and then undone.** Before attempt 3 this run rebuilt the **ungated**
gap-cap arm — exactly attempt 2/10 (25 Dec 19:36). I had read the 25 Dec agent finding, which
predates attempt 2, and did not check the ledger's last history entry first. Same result at doses
20000 and 4800 (`20_numbered_list` 6 → **0 CLEAN**; `newspaper-2col-fullwidth-headline` 1 → 2 pages
and `Prakashan` 10 → 11 pages **REFUSED** at both doses). `skip.py --attempt` was called and undone
(`git checkout HEAD -- ATTEMPTS.json`): the ledger stayed at 2 before attempt 3. Written up in
`FINDINGS/26DEC-CHARS-MISSING-GAP-CAP-ARM-REPLICATED-SAME-AS-ATTEMPT-2-26DEC-fixer.md`.

Both arms reverted; the tree is at HEAD (`108b18688a15b3fc`), `regress.py --check` PASS.

## Subagents — two, both read-only, both landed

| Agent | Question | What it found |
|---|---|---|
| `chargapcap-discriminator-01` | is there a Ctx field / page property that separates the 7 gainers of the gap-cap arm from its 2 refusers? | **YES: the page is written by `columnPage()` as a fixed-height column-band layout-table row** (`w:cantSplit` + `w:hRule="exact"`), needs one `Ctx.bandRow`. Measured false by attempt 3 — the gainers are band-row pages too. |
| `headnext-arm-01` | `defect-group-big:header-footer` — is there ONE untried lever left for the 29 documents still failing `44_header_footer`? | **YES: the multi-page section-footer hoist** — widen `footPart()` past its single-page guard with a per-page measured foot band. Acted on as attempt 9/10: it clears `44_header_footer` on 4 of 4 and costs `04`/`05` on the same 4. |

## What remains

12 frozen rows still open (unchanged). Attempts: chars-missing 3/10, column 3/10, encoding 1/10,
field 3/10, font 3/10, table 5/10, audit 3/6, colour 3/6, header-footer 9/10, image 2/6,
margin 5/10, stamp 1/10. Named next arms: the header-footer hoist must keep the foot text in the
body (a body paragraph placed by a measured per-page `w:before`, not a footer part);
`chars-missing` must not re-spend the ungated gap-cap (attempt 2), its dose sweep, or the bandRow
gate (attempt 3).




## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 152 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries chargapcap-discr, headnext-arm-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 202 restamped row(s): 202 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (50 h ago); gate watermark: 12 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:28 | **reverted** | None/None | ATTEMPT 3/10 (26 Dec, this run) - THE BANDROW-GATED GAP-CAP ARM (new approach; attempt 2's ungated gap-cap refused 2 docs at every dose). Change: gapCapTwEff reading -Dp2w.gapcap plus a new Ctx.bandRow latched true in columnPage() (n>=2) and cleared in the per-page reset; gapCapTwEff returns the old |
| 04:39 | **reverted** | None/None | ATTEMPT 8/10 (26 Dec, this run) - THE MULTI-PAGE SECTION-FOOTER HOIST (the lever the 26 Dec agent read named as the one untried arm; attempts 1-7 were all shave-cap variants). Change: footPartMulti() - for a multi-page document, split the body at the w:br w:type=page paragraphs, take each page's las |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Why nothing moved this run.
>
> I took the smallest own-check set among the twelve frozen rows - the field row, whose check
> `51_field_values` fails on the fewest documents - and asked the one question that decides whether
> that row can close by measurement: is a field value actually missing from the render? It is not.
> The value is in the Google export on every failing document; it is simply not inside the source
> rectangle any more, because the whole page flows differently there. On one document the paragraph
> is written as a pitch in `w:before` plus a sub-point "hairline" in `w:line` with `lineRule=exact`,
> and Google will not lay a sub-point exact line as the tiny value the writer asks for - so the
> pitch grows and every line, the field values among them, drifts down the page. On the other two
> documents it is the one-point font size defect of that pair, which has already been built and
> measured twice on the font row and refused in both renderers at both doses.
>
> So the field row has no field lever: its own check is downstream of a displacement construct that
> is already refuted in every form I or the two agents could find in the record. I did not spend an
> attempt pretending otherwise, and I did not record the measurement as an attempt - a measurement
> is not an attempt.
>
> What I would do differently: nothing on this row. The next run should not open the field group
> looking for a value to put back.
>
> What would have to be true for the next run to move a document: one of the twelve frozen rows
> needs a change that clears its own check on every document that fails it without losing a check
> anywhere else - and for the field row that means a fix to the hairline construct that does not
> cost the documents the auto-box and line-box arms already cost, or the row runs out its attempts
> and closes by its limit.
>
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 04:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `chargapcap-discriminator-01` | is there a Ctx field or page property separating the | 04:32 | 04:32 | not recorded |
| `headnext-arm-01` | is there ONE untried lever left for the 29 documents | 04:32 | 04:32 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 04:00 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **15.0 min** — from 04:13:13, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **33 min of 38 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 145. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 145 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
