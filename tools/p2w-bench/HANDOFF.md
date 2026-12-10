# HANDOFF - read this before you pick a class

## PARKED - what was tried, and what would re-open it

A run tried these and could not get through. That is a record of one approach, not a
verdict on the problem: the next run may take any of them again with a genuinely
different idea. What is not worth repeating is the attempt listed below.

| # | what it is | what was tried | what would re-open it | when |
|---|---|---|---|---|
| 0 | engine fingerprint moved under this run | b8447c4a (another run's TxtWriter commit) landed on main during this r | the release guard compares the run's start fingerprint to the tree, so | 23:42 |

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 01:53 |
| ended | still running |
| how it ended | - |
| plan | Stage A. Google page-count refused 22, LibreOffice 8. NEXT: footPart() must move the whole trailing foot band into the section footer, not just its last paragraph - it picks the last flow paragraph and reads that paragraph's OWN w:before (31 tw on 300_prescription_rx), while the gap that puts the band in the foot band is 7754 tw on the FIRST member of the group. Measured this run as a byte arm in Google: 300_prescription_rx as written is 2 pages, the same bytes with that one gap zeroed are 1 page. Read FINDINGS/11DEC-THE-FOOT-BAND-IS-A-GROUP-AND-FOOTPART-JUDGES-ITS-LAST-MEMBER-fixer.md before touching it; it carries the guards that must still hold and what would overturn the fix. Measure the way this run did: entry-content hash of all 244 .docx before and after, every moved document rendered through Drive on BOTH byte sets, regress.py --check on the full corpus. |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 212 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-04 | 18_displacement | A | propose a discriminator for the whole-row-charge patch from code | 17:40 | slack-side guard: fire tail only if rowEdge[r+1]-cellBaseY > deficitTw | landed | FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md |
| ROW_B-01 | ROW_RUNG | B | pin the engine commit that regressed very-long-single-column-table | 17:40 | 8fb4f503 ROW_RUNG_UNDER_TW=10 | landed | FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md |
| 47_M-A | 47_margins | A | triage every pending item: patch on disk, already refuted, one measure | 07:10 | a ranked shortlist for the next run | landed |  |
| 47_M-B | 47_margins | B | confirm rank.py's mtime refusal and the conversion cache's freshness t | 07:24 | file and line for each | landed |  |
| pendA-01 | pending-queue-audit | A | audit 9 unlanded-finding rows vs git log; 5 STALE 2 LANDED 1 genuinely | 08:31 | 08:20 | running |  |
| stagB-01 | stage0-regression-diff | B | per-document share5 join RANKING vs RANKING-BASELINE: 84 worse 56 bett | 08:32 | 08:35 | running |  |
| ExplA-01 | Explore | A | patch landing map: 131 .patch files triaged against HEAD, 28 apply, 92 | 10:20 | 09:30 | running |  |
| ExplA-02 | Explore | A | regression suspect map: 88 engine commits since 14 Nov, top-12 regress | 10:20 | 09:35 | running |  |
| regrA-01 | regression:very-long-single-column-table | A | which engine commit between 15 Nov and HEAD made the worst 14 share5 r | 14:37 | done 14:30 | running |  |
| 18_dB-02 | 18_displacement | B | is one construct behind 18_displacement/27_text_off_page/04_chars_miss | 14:37 | done 14:35 | running |  |
| regrA-02 | regression:360_restaurant_menu | A | bisect which commit moved share5 34.43->50.18 and 41 0.00->14.14 | 22:53 | measured: 41 pinned to accfd263 (2.16->14.14), 360 bracketed f6ab6874..33863086 (50.18 already at 33863086), lead 8fb4f503 | running |  |
| regrA-03 | regression:price-list-2col-dense-right-aligned | A | which engine commit regressed price-list-2col-dense-right-aligned and  | 03:43 | 04:10 | running |  |
| Expl-01 | Explore: 33_sans bisect, 5b0480b29 then 6fc88ecea |  |  | 16:36 |  | running |  |
| eq-dA-01 | eq-display-02 | A | which commit after 15 Nov moved 10_stamp_as_image | 19:55 | 19:40 | landed | FINDINGS/eq-dA-01-08DEC-10_STAMP_AS_IMAGE-BISECT.md |
| eq-dB-01 | eq-display-02 | B | which commit after 15 Nov moved eq-display-02 4.35->9.45 and can a min | 19:56 | 19:45 | landed | FINDINGS/eq-dB-01-08DEC-EQ-DISPLAY-02-BISECT.md |
| 364_Explore-01 | 364_event_ticket | Explore | root-caused the four failing checks to two constructs; measured that t | 05:04 | 04:52 | running |  |
| 311_Explore-01 | 311_fir_police_form | Explore | bisected the 5.59 regression to 8fb4f5035 (27 Nov, 10-twip row rung),  | 05:04 | 05:15 | running |  |
| fielA-01 | field | A | does gating readAnnotationAppearances on a text widget's non-empty /V  | 05:38 | 05:22 | landed | FINDINGS/09DEC-FORM-VALUE-WORDS-PLACE-THE-ANSWER-2-DOCS-CLEAN-ON-LO-THE-MARK-REFUSES-IT-fixer.md |
| 01_sA-01 | 01_stamp_rotated_15deg_upright | A | census of the 121 refusals: 108 are one drawing on one surplus sheet | 23:36 | 22:58 | landed | FINDINGS/09DEC-THE-LADDER-SQUEEZED-THE-LAYOUT-THE-PAGE-HAD-JUST-REFUSED-fixer.md |
| 01_sB-01 | 01_stamp_rotated_15deg_upright | B | ranked lever list for the extra-sheet class, with the refuted arms | 23:36 | 22:58 | running |  |
| pagepitch rung + refusal census-01 | page-count:30_mixed | pitch rung + refusal census | which of the 60 refused can the >10-row rung gate even touch, and the  | 12:38 | 11:58 | running |  |
| pagemixed-font page overflow-01 | page-count:30_mixed | mixed-font page overflow | why 30_mixed draws 2 pages in Google and the scoped auto line box that | 12:38 | 11:58 | running |  |
| --ro-01 | --role |  |  | 16:46 |  | running |  |
| Explcompleted-01 | Explore | completed | what distinguishes the 57 page-count refusals: all are OVER, 54 by exa | 17:37 | 17:24 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `05:04` agent deployed: 311_fir_police_form / Explore - bisected the 5.59 regression to 8fb4f5035 (27 Nov, 10-twip row rung), reproduced
- `05:38` agent deployed: field / A - does gating readAnnotationAppearances on a text widget's non-empty /V place the 
- `05:38` agent landed: field / A -> FINDINGS/09DEC-FORM-VALUE-WORDS-PLACE-THE-ANSWER-2-DOCS-CLEAN-ON-LO-THE-MARK-REFUSES-IT-fixer.md
- `06:11` attempt 1 on 51_field_values -> kept (2/243 moved)
- `06:44` attempt 2 on content-partly-lost-and-displaced -> kept (1/1 moved)
- `23:35` attempt 1 on 01_stamp_rotated_15deg_upright -> reverted (0/1 moved)
- `23:36` agent deployed: 01_stamp_rotated_15deg_upright / A - census of the 121 refusals: 108 are one drawing on one surplus sheet
- `23:36` agent deployed: 01_stamp_rotated_15deg_upright / B - ranked lever list for the extra-sheet class, with the refuted arms
- `23:36` agent landed: 01_stamp_rotated_15deg_upright / A -> FINDINGS/09DEC-THE-LADDER-SQUEEZED-THE-LAYOUT-THE-PAGE-HAD-JUST-REFUSED-fixer.md
- `12:37` attempt 5 on 00_page_count -> kept
- `12:38` agent deployed: page-count:30_mixed / pitch rung + refusal census - which of the 60 refused can the >10-row rung gate even touch, and the exact narr
- `12:38` agent deployed: page-count:30_mixed / mixed-font page overflow - why 30_mixed draws 2 pages in Google and the scoped auto line box that closes it
- `13:14` attempt 1 on 07_stamp_over_table -> reverted
- `16:45` attempt 6 on 00_page_count -> reverted (4/6 moved)
- `16:46` agent deployed: --role /  - 
- `16:59` attempt 7 on 00_page_count -> reverted (0/2 moved)
- `17:01` attempt 8 on 00_page_count -> reverted (0/5 moved)
- `17:33` attempt 9 on 00_page_count -> reverted
- `17:37` agent deployed: Explore / completed - what distinguishes the 57 page-count refusals: all are OVER, 54 by exactly +1, t
- `17:42` attempt 10 on 00_page_count -> reverted
- `17:49` attempt 11 on 00_page_count -> lead
- `18:58` attempt 1 on 36_embedded_subset_font -> reverted
- `18:58` attempt 2 on 36_embedded_subset_font -> reverted (0/12 moved)
- `20:22` attempt 12 on 00_page_count -> reverted
- `01:49` attempt 13 on 00_page_count -> kept (23/244 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
