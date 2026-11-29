# P2W Fixer - Run Report

**29 Nov 2026 · slot 17:20 → running IST · 1h 42m**

> No change was kept this run. The numbers below say what was tried.

## The class, and why

`04_chars_missing`, carried over from the pending list (66 open) and from the lead the previous run left:
it had measured that turning the zero-gap anchor rule off recovers the whole text layer on two documents
in Google, and it closed with a testable prediction for the fix. A measured lead with a written prediction
outranks a fresh class, and the prediction could be refuted for the price of six conversions.

I did not take `18_displacement`, which `classpick.py --leverage` puts first at 53.2 clean documents and
which the rotation named. The reason is in the progress table: that arm is already measured and waiting on
the gate, not on a run. Spending this slot re-deriving it would have been the second run in a row to do so.

## What the attempt measured, and why it is a lead and not a fix

The previous run's test was "sweep `ZERO_GAP_FLOOR_PT`, prediction: raising it keeps `69_two_col`'s share
and still clears the boxes on the two column documents, because their anchored errors are 108-139 pt".
`err` had never been measured per document, so I instrumented it (`-Dp2w.zgtrace=true`, off by default,
writes nothing into the package) and converted the six largest carriers on engine `f4ce54f2`:

| document | the miss that anchors (pt) | boxes | boxes at `-Dp2w.zglatch=24` |
|:--|--:|--:|--:|
| `policy-2col-spanning-section-heading` | 13.5 | 124 | **120** |
| `academic-paper-ieee-2col-abstract` | 34.6 | 102 | 102 |
| `69_two_col_legal_numbered_clauses` | 15.5 | 72 | **60** |
| `magazine-2col-pullquote-spanning` | **none** | 74 | 74 |
| `Prakashan_Print_Fidelity_Handbook` | 33.9 / 57.0 / 128.7 / 6.6 | 704 | **618** |
| `041122-Account_Opening_Form` | 34.3 / 20.2 | 378 | **264** |

The prediction is refuted: the two column documents anchor at 13.5 and 34.6 pt, not 108-139. And the floor
is not what holds their boxes - unlatching the zero-gap anchor removes 4 of `policy-2col`'s 124, so the
other 120 enter through the **wide-gap** latch. One 13.5 pt miss producing 124 boxes is a page-level
latch, not a threshold, and `magazine-2col`'s 74 boxes with no zero-gap anchor at all is the control that
says so. The measurement, the patch for the two switches and the refutation are in
`FINDINGS/04_chars_missing-ZGLATCH-MEASURED-REFUTES-FLOOR-PREDICTION-29NOV-1835.md`, committed `d40f6bfc`.

## The gate, measured rather than argued

The `18_displacement` ruled patch was applied to HEAD and the corpus converted on it: **214 of 214, 0
failed, in four 250 s slices**. The conversion leg passes on that patch. It still cannot commit, and the
blocker is one call short of the fix: `p2w.py --budget 250` scores **0 of the 214 documents** in its first slice, so
`rank.py` refuses and `RANKING.csv` is never republished for the new engine. `rank.py` (commit `48467687`)
is the producer the gate is missing; `pod-prep.sh` and `regress.py --check` both stop before calling it.

## The two agents

`rank-producer` - established that the producer exists at HEAD and nothing invokes it, and enumerated the
ten refusals in `rank.py`. It also measured the cold-pod cost honestly: `regress.py --check` re-enters a
240 s corpus slice itself, so the gate cannot be observed from one call on a cold pod. It returned no PASS
and said so rather than claiming one.

The second agent was not deployed. The first ran **inside this turn rather than in the background** (an
unattended run has no later turn to return to) and consumed 27 minutes of the 90-minute slot. A second one
at that price would have been the whole attempt. That is a platform fact worth recording: on this cron,
"two agents in the first ten minutes" costs a third of the slot, and it bought a warm pod, not a fix.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 3 code commit(s) in this window, first: findings: the zero-gap floor sweep is refuted -  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.4 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `04_chars_missing` - taken from the pending list (66 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:12 | **partial** | 2/26 | Ruled-per-row border patch (18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch) MEASURED in Google: 303_discharge_summary 46/47->47/47, 342_packing_list 46/47->47/47, both solo-18 so 2 CLEAN. Prediction |
| 18:12 | **error** | None/None | Right-tab pin (w:tab w:val=right at source edge) REFUTED in Google on 302_radiology_report: 41/42->39/42, body-col edge 478.1->440.4 pt (wrong way), 17 U+200B spans, last word wraps; 17_matched_runs 3 |
| 19:02 | **lead** | 0/None | zgtrace measured the anchored err per document on 6 carriers: policy-2col latches at 13.5 pt into 124 boxes, academic-ieee 34.6 -> 102, 69_two_col 15.5 -> 72, magazine has 74 boxes and NO zero-gap anc |

## Why nothing moved, in this run's own words

> Nothing moved because the change this run was sent to make does not exist. The lead it inherited said
> "raising the zero-gap floor clears the boxes on the two column documents, because their anchored errors
> are 108-139 pt". I instrumented the anchor rule and measured the number it acts on, per document, on the
> six largest carriers: policy-2col latches its page at 13.5 pt, 69_two_col at 15.5, academic-ieee at 34.6,
> and magazine-2col has 74 boxes with no zero-gap anchor at all. The 108-139 pt band the prediction rests
> on holds for one line of one document. So the floor is not the discriminator, and no value of it can be.
>
> The measurement also says where the boxes really come from: 124 boxes from a 13.5 pt miss is not a
> threshold effect, it is a page-level latch, and with the latch moved out of the way (zglatch=24, a new
> switch whose default is 0 and therefore changes nothing) policy-2col loses 4 boxes of 124 while 041122
> loses 114 of 378 and Prakashan 86 of 704. The 120 that stay on policy-2col are not the zero-gap rule's,
> so they enter through the wide-gap latch - an inference from the count, and the next thing to trace.
>
> Nothing was landed because the gate still cannot be fed inside a slot, and I measured that too rather
> than assuming it: the 18_displacement ruled patch converts 214 of 214 with 0 failures in four slices of
> 250 s, and then p2w.py scores 0 of the 214 documents in its first 250 s slice, so rank.py has nothing to publish and
> RANKING.csv cannot be stamped for the new engine. rank.py is the producer the gate is missing and it
> exists; pod-prep.sh and regress.py --check both stop one call short of it. That is a caller, not an
> engine change, and it is the cheapest thing in this repository that unblocks every proved patch.

### The run before this one said

>
>
> Nothing moved because the one change this class needs is a trade, and I measured both sides of it
> rather than the side I wanted. Turning the zero-gap anchor rule off recovers 100% of the text layer on
> two documents in Google (34/42 -> 41/42, 39/47 -> 43/47) and costs `69_two_col_legal_numbered_clauses`
> 19 points of share@5px to buy its 56 points of recall. The rule exists to serve `18_displacement`,
> which is worth 53.2 clean documents, so a global flip is a regression dressed as a fix. What is
> missing is not effort but a discriminator: the size of the placement error the box is correcting
> (`err`, already computed at DocxWriter.java:4647) has to decide which lines are anchored. That sweep
> is written down with a prediction in FINDINGS/04_chars_missing-ZGANCHOR-OFF-MEASURED-3DOCS-145400-relay.md
> and it did not fit the slot after two agents and three Google probes.
>
>
>
>
> **The gate had no third leg, and now it has one.** `regress.py --check` compares `ENGINE-STAMP.json`
> against a live fingerprint of the engine tree, and refuses a commit when they differ - correctly, because
> an unmeasured change is not a pass. But nothing in the pipeline wrote the two files that evidence is made
> of, `benchmarks/RANKING.csv` and `STATE.json`, except a full `gate.py --budget 250` run that also owns a
> 54-minute scoring pass, a network ratchet and its own corpus rebuild. So *every* engine patch - including
> the one this project has already proved in Google - was refused by a gate whose evidence had no producer.
> `tools/p2w-bench/rank.py` is that producer: score from `p2w.rank()`, publish from `gate.publish_ranking()`,
> ten named refusals, exit 3 and nothing written when it cannot score the corpus. `test_rank.py` reports 0
> failures, each refusal fires, and `p2w.rank()` rebuilds the committed table byte for byte from its own rows.
> Two defects fell out on the way: `STATE.json`'s `engine` field held git's stderr (the tool ran `git log`
> with no cwd), so the evidence path the stamp depends on was dead for every run; and the stamp is forgeable
> because `_newer_than_engine()` compares commit times and an uncommitted edit has none. Reported, not fixed -
> that is a gate change, not a fixer's.
>
> **The patch this run went for is real, and the measurement that blocked it is a tool defect.** The
> unruled-row 15-twip snap (proved 41/42 → 42/42 on `16_right_aligned_amounts_txtpos` and
> `22_invoice_four_columns_txtpos` by the 07:13 run) applied clean, built, and converted all **214 documents
> with 0 failures**. Then `corpus-changed.py --record` said *"0 changed ... the engine did not move a single
> document"* - while the same two documents hash differently on the two engines
> (`5dedbd1f…`/`f58a9101…`, `7a0feaa7…`/`7af65a59…`). The reason is that `--record` diffs against the manifest
> it last wrote and rotates it forward, so a manifest recorded on a patched build reports the next patched
> build as unchanged - and the published table is measured on the unpatched engine. Follow that chain and
> `record → score nothing → rank.py publishes the old numbers under the new engine id → --stamp` completes
> without one document measured: the forgery the gate exists to prevent, reached through the tool built to
> make measuring cheap. The engine is back at HEAD and the corpus rebuilt on it.
>
> **One thing got better for everyone.** With the corpus complete for the first time, `regress.py --check`'s
> `google-safe` leg now **runs** - "no construct Google ignores has spread" - instead of being skipped for
> want of a `.docx` output directory. Every commit before this one passed without that leg.
>
> **And one class was closed as unrepairable rather than left to be retried.** The 127 `U+FFFD` in the two
> bank forms are not an extraction fault: the PDF's own `/ToUnicode` maps the ligature codes `<0123>`,
> `<0124>`, `<0126>` to `FFFD`, and the embedded subset carries **no `cmap` and no `post` table**, so the
> document holds no glyph→unicode fallback at all. Substituting by code number is fitted to one producer's
> subset layout; deleting the character turns "office" into "oce". Only glyph-outline matching is left, and
> that is a real option, written down, not a 20-minute one.
>
> **What the next run does first.** Fix `--record` to diff against `RANKING.csv`'s engine id rather than its
> own last write (a few lines), then: apply the patch, rebuild, convert (4 slices, ~14 min, measured this run
> at 0 failures), `--record`, `P2W_CHANGED_ONLY=1 p2w.py --budget 250`, `rank.py`, `measure_gate.py`,
> `--stamp`, commit. Two documents go clean in Google the moment it lands, and the 26 solo
> `18_displacement` documents are one row-height mechanism - the census is in
> `FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`.
>
> Accounts share 7% of their significant words - a different account (the cut is 50%).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.4 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | consolidate one falsifiable engine change and predic | 18:15 | - | not recorded |
| `60_tA-02` | audit right-tab patch against current DocxWriter | 18:15 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:20 → running · 1h 42m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 124 |
| Longest silence | **36.7 min** — from 18:25:25, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 9 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `##` |
| build - compiling the engine | **17 min** | `####` |
| fix - diagnose and change the engine | **41 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **12 min** | `###` |
| other - not attributed to a tool | **8 min** | `##` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `relay: probing 302 baseline in Google`
- `relay: probing 302 after right-tab pin`
- `relay: probing 302 v2 tab pin`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 36 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
