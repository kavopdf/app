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
| started | 08:24 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 193 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 4 of 5 attempts. DO NOT BUILD THE SOURCE ANCHOR AND DO NOT TOUCH THE FOOT BAND - the 20 Dec relay executed the section-6b probe and the premise is dead: the foot band is drawn in grey #5C5C5C (92) and position()'s ink mask is <68, so the source carries 0 ink pixels in the band's row band and share5 is IDENTICAL (9.2734, median 1.44, max 4.32) at w:before = 0, 1681, 2000, 2211 and 2314 - five values and 110.6 pt of travel that the metric cannot see. The probe also answers 6b: at before=1681 the band residual is -26.51 pt in LibreOffice and -4.63 pt in Google (spread 21.88), and the renderers' table bottoms are 647.20 vs 663.48 against a source 647.87 (spread 16.28), so 16.28 pt of the 21.88 is renderer table height and 5.65 pt is renderer line gap - no charge function closes it, and mutual-fund-statement already measured the anchor at 3 pages. The 9.27 is the EARNINGS TABLE: header text -2.02 pt, rows 1-8 -4.05 pt, row pitch identical at 13.40 in both. Byte arm: header row w:trHeight 320->360 (+40 tw) takes LibreOffice share5 9.27 -> 0.30 and the problem to 'none', but Google is unchanged at 38/42 with the same four failures, and the same +10 tw on every row makes it WORSE (9.27 -> 15.11), so it is a per-document constant and must not be landed as an engine rule. OPEN LEAD, arithmetic not a fit: ROW_RUNG_MAX_ROWS=10 is derived from a misread tolerance - its javadoc says the metric scores a pixel wrong at '5 pt' but the threshold is 5 PIXELS = 2.40 pt at DPI 150 (PT=0.48, max_pt = 9 px * 0.48 = 4.32), so 2.40/0.50 is 4.8 rows. This document has 8 runged rows accumulating 4.05 pt and fails at exactly 9.27. Do NOT change the constant before measuring a corpus sample with the rung withheld on 5-10 row tables on BOTH renderers - the naive form is refuted on this document. Also: -Dp2w.autoEm=1.10 is CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py deepens a shallow clone itself; the queue is 193. Evidence: FINDINGS/20DEC-ROW1-THE-FOOT-BAND-IS-GREY-AND-INVISIBLE-TO-THE-METRIC-20DEC-relay.md

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 00_pA-01 | 00_page_count | A | what page-count arms have NOT been tried, with the repo evidence for e | 05:45 | 05:41 | running |  |
| 00_pB-01 | 00_page_count | B | per-page-break geometry of Google's 12 pages against the docx rows and | 05:45 | 05:52 | running |  |
| 00_pA-02 | 00_page_count | A | why Google keeps 47% of Prakashan's characters and which construct to  | 06:29 | 06:05 | running |  |
| 00_pB-02 | 00_page_count | B | the exact page-by-page decomposition of 041122's 12 Google pages and t | 06:29 | 06:05 | running |  |
| pagesite-map-01 | page-count | site-map | map the writer's page/segment layout model for a gated page-fit pass - | 08:14 | 07:20 | running |  |
| pagecarrier-01 | page-count | carrier | locate the blank sheet in the .docx bytes and name the arm - found bod | 08:22 | 08:20 | running |  |
| explExplore-01 | explore | Explore | sweep 767 findings + ATTEMPTS.json + git log for every prior page-coun | 11:18 | 11:04 | running |  |
| explExplore-02 | explore | Explore | decompose page 7 of the HEAD Google export against word/document.xml - | 11:32 | 11:44 | running |  |
| pageExplore-01 | page-count | Explore | why three documents render one extra page in Google - the per-page dec | 12:52 | 12:20 | running |  |
| pageExplore-02 | page-count | Explore | a cell-wrap charge for page-fit.py - the per-face line box, the exact  | 12:58 | 13:36 | running |  |
| cach-01 | cache-key blast radius: a full 244 conversion through the real path moves exactly 2 documents (the two the gate restores); convert_one's _side NameError; _page_fit not idempotent; 246 s per full conversion at -j2 |  |  | 19:22 |  | running |  |
| fres-01 | fresh-pod table mismatch: not a pod artifact - the three documents are the page-fit post-pass, and the committed table's numbers for them are 15 Nov bytes |  |  | 19:22 |  | running |  |
| explAUDIT-01 | explore | AUDIT | is a byte-proof carry of the 17dec Google page count onto this engine  | 20:24 | 14:32 | running |  |
| explGATE-01 | explore | GATE | what do pending.py 196 and classpick.py 48 each count, and does regres | 20:24 | 14:40 | running |  |
| regrA-01 | regression:gst-invoice-multipage-item-table | A | the rewrite trigger's googleExtraTw charge on a table page - measured  | 21:38 | 21:40 | running |  |
| pipeB-01 | pipeline | B | sweep tools/p2w-bench for numbers printed against the wrong population | 21:38 | 21:41 | running |  |
| regrgeneral-purpose-01 | regression:mutual-fund-statement | general-purpose | fit the per-line Google charge against displacement.med_dy for all 244 | 02:36 | 02:29 | running |  |
| regrgeneral-purpose-02 | regression:mutual-fund-statement | general-purpose | split the 86 regression rows into document damage, instrument drift an | 02:43 | 02:38 | running |  |
| 18_dA-01 | 18_displacement | A | decompose the residual after the table row pitch is corrected, from th | 03:18 | 03:52 | running |  |
| 18_dB-01 | 18_displacement | B | read DocxWriter.java and price the w:after row-height arm, with line n | 03:18 | 03:56 | running |  |
| regrA-02 | regression:mutual-fund-statement | A | which commit made this document worse and is it a real engine regressi | 04:38 | 04:21 | running |  |
| regrB-01 | regression:mutual-fund-statement | B | how do the 194 pending rows break down and are the debt justifications | 04:38 | 04:22 | running |  |
| regrA-03 | regression:payslip-label-left-amount-right | A | independent audit of this run's arithmetic on the foot band - killed t | 05:33 | 05:55 | running |  |
| regrB-02 | regression:payslip-label-left-amount-right | B | charge model vs source anchor - named the anchor arm and the one probe | 05:33 | 05:56 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:24` agent deployed: explore / AUDIT - is a byte-proof carry of the 17dec Google page count onto this engine sound? - v
- `20:24` agent deployed: explore / GATE - what do pending.py 196 and classpick.py 48 each count, and does regress.py --che
- `21:38` agent deployed: regression:gst-invoice-multipage-item-table / A - the rewrite trigger's googleExtraTw charge on a table page - measured arm clears
- `21:38` agent deployed: pipeline / B - sweep tools/p2w-bench for numbers printed against the wrong population - no repo
- `22:39` attempt 2 on regression:59_landscape_mixed_portrait -> lead
- `22:42` attempt 2 on regression:59_landscape_mixed_portrait -> lead
- `02:14` attempt 5 on regression:59_landscape_mixed_portrait -> reverted
- `02:31` attempt 2 on regression:mutual-fund-statement -> reverted (0/42 moved)
- `02:36` agent deployed: regression:mutual-fund-statement / general-purpose - fit the per-line Google charge against displacement.med_dy for all 244
- `02:43` agent deployed: regression:mutual-fund-statement / general-purpose - split the 86 regression rows into document damage, instrument drift and undecida
- `02:44` attempt 1 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `02:45` attempt 1 on regression:06_rect_paid_stamp_red_transparent -> reverted (0/42 moved)
- `03:18` agent deployed: 18_displacement / A - decompose the residual after the table row pitch is corrected, from the committe
- `03:18` agent deployed: 18_displacement / B - read DocxWriter.java and price the w:after row-height arm, with line numbers
- `04:35` attempt 3 on regression:mutual-fund-statement -> lead
- `04:38` agent deployed: regression:mutual-fund-statement / A - which commit made this document worse and is it a real engine regression or an u
- `04:38` agent deployed: regression:mutual-fund-statement / B - how do the 194 pending rows break down and are the debt justifications still tru
- `04:39` attempt 4 on regression:mutual-fund-statement -> lead
- `04:39` attempt 5 on regression:mutual-fund-statement -> reverted
- `05:28` attempt 2 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `05:29` attempt 3 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `05:33` agent deployed: regression:payslip-label-left-amount-right / A - independent audit of this run's arithmetic on the foot band - killed the slack b
- `05:33` agent deployed: regression:payslip-label-left-amount-right / B - charge model vs source anchor - named the anchor arm and the one probe that deci
- `05:35` attempt 4 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `08:30` attempt 4 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
