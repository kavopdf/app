# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 03:57 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. 

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| t09_B-01 | t09_page_furniture | B | complete or falsify the open t09 LEAD and say which documents it would | 06:23 | 07:20 | landed | FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md |
| 18_dA-01 | 18_displacement | A | which single engine mechanism explains 18_displacement on the docs tha | 07:26 | 08:20 | landed | FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md |
| 00_pB-01 | 00_page_count | B | what makes each page_count_refused document draw the wrong page count, | 07:26 | 08:20 | landed | FINDINGS/29NOV-PAGECOUNT-REFUSED-AGENT-B.md |
| 18_d-02 | 18_displacement census: 111 failers, 9 mechanisms, only the unruled row has a Google-honoured engine fix |  |  | 10:46 |  | running |  |
| 60 a-01 | 60 and font-metric family: only 2 of 5 solo-60 documents are earned; 04/45/13/17 are not one construct; 14 refutations tabulated |  |  | 10:46 |  | running |  |
| 60_tA-01 | 60_text_column_right_edge | A | font embedding path + insertion points + subset metrics | 12:49 | 13:05 | landed | FINDINGS/60-EMBED-IS-A-NO-OP-IN-GOOGLE-29NOV-fixer.md |
| 47_mB-01 | 47_margins | B | is the 3-unregistered-run failure a duplicate-key mispair on 380 | 12:51 | 14:11 | landed | FINDINGS/47-MARGINS-380-IS-A-FACE-NOT-A-MISPAIR-29NOV-fixer.md |
| 18_dcensus-01 | 18_displacement | census | for every document failing only 18_displacement, which mechanism and w | 14:01 | a census with a ranked mechanism and the fix site, in FINDINGS/ | running |  |
| gatethird leg-01 | gate | third leg | what does regress.py --check's engine stamp need, and why is there no  | 14:01 | a working producer with tests, in FINDINGS/ | running |  |
| 60_tcensus-01 | 60_text_column_right_edge | census | Which docs fail only 60 and which engine site sets the right edge | 15:08 | a census with the mechanism and the site, in FINDINGS/ | landed | FINDINGS/60_text_column_right_edge-census-144329-cc9f.md - 5 docs fail it alone; face rename fixes 60 but breaks 53 (exemption, not a fix) |
| 04_ccensus-01 | 04_chars_missing | census | Which docs lose characters and is the wps:txbx anchor rule the cause | 15:08 | a census with the mechanism and the site, in FINDINGS/ | landed | FINDINGS/04_chars_missing-census-144928-e7c1.md - 42 of 54 carry wps:txbx, 0 of 152 passes; zganchor=false removes 58.7% of boxed chars |
| 18_dA-02 | 18_displacement | A | consolidate one falsifiable engine change and prediction | 18:15 | 12:35 | landed | 2 docs 46/47->47/47 in Google; landing blocked by soffice |
| 60_tA-02 | 60_text_column_right_edge | A | audit right-tab patch against current DocxWriter | 18:15 | 12:35 | landed | right-tab refuted in Google |
| 00_pA-01 | 00_page_count | A | why does p2w.py --budget 250 score 0 of 213 on a fresh pod; trace the  | 20:30 | 19:35 | running |  |
| googResearch-01 | google-render-route | Research | prove a local .docx can reach Google render + 42 checks without an s3k | 21:18 | 14:45 | running |  |
| gateExplore-01 | gate-producer-leg | Explore | find why regress.py --check's third leg is starved and where rank.py m | 21:18 | 15:10 | landed | FINDINGS/GATE-PRODUCER-LEG-29NOV.md |
| 18_dResearch-01 | 18_displacement | Research | prove a local .docx reaches Google render without an s3key | 23:46 | 23:30 | landed | FINDINGS/GOOGLE-RENDER-ROUTE-29NOV.md |
| gateExplore-02 | gate-producer-leg | Explore | find why regress.py --check's third leg is starved and where rank.py i | 23:46 | 23:32 | running |  |
| 18_dA-03 | 18_displacement | A | measure the .txt half of the 18_displacement class: is it one construc | 01:37 | 01:05 | landed | FINDINGS/ROW-PITCH-CONDITION-CENSUS-30NOV.md |
| pendB-01 | pending | B | triage the 38 closeable items in pending.py against HEAD and say which | 01:37 | 01:07 | running |  |
| 18dA-01 | 18_displacement | A | root-cause 18_displacement across the whole class: which construct cos | 01:56 | 02:20 | landed | FINDINGS/18dA-01-AGENT-CENSUS-111-IN-GOOGLE-TWO-CONSTRUCTS-0200.md |
| 18_dA-04 | 18_displacement | A | what condition makes Google lay a w:trHeight row a border pair taller, | 03:47 | 03:45 | running |  |
| 18_dA-05 | 18_displacement | A | the corpus-wide condition under which the 15-twip row-pitch correction | 05:04 | 04:00 | running |  |
| 00_pB-02 | 00_page_count | B | why 8 documents draw the wrong page count in Google - cause per docume | 05:04 | 04:00 | landed | FINDINGS/PAGECOUNT-MISMATCH-30NOV.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:30` agent deployed: 00_page_count / A - why does p2w.py --budget 250 score 0 of 213 on a fresh pod; trace the run() prec
- `21:18` agent deployed: google-render-route / Research - prove a local .docx can reach Google render + 42 checks without an s3key
- `21:18` agent deployed: gate-producer-leg / Explore - find why regress.py --check's third leg is starved and where rank.py must be cal
- `22:48` attempt 16 on 00_page_count -> lead
- `22:54` attempt 17 on 00_page_count -> lead
- `23:46` agent deployed: 18_displacement / Research - prove a local .docx reaches Google render without an s3key
- `23:46` agent deployed: gate-producer-leg / Explore - find why regress.py --check's third leg is starved and where rank.py is called
- `23:46` agent landed: 18_displacement / Research -> FINDINGS/GOOGLE-RENDER-ROUTE-29NOV.md
- `23:46` agent landed: gate-producer-leg / Explore -> FINDINGS/GATE-PRODUCER-LEG-29NOV.md
- `23:47` attempt 25 on content-present-partly-displaced -> lead
- `00:27` attempt 148 on 18_displacement -> lead
- `01:36` attempt 149 on 18_displacement -> lead
- `01:37` agent deployed: 18_displacement / A - measure the .txt half of the 18_displacement class: is it one construct or sever
- `01:37` agent deployed: pending / B - triage the 38 closeable items in pending.py against HEAD and say which are stale
- `02:25` attempt 150 on 18_displacement -> lead
- `02:39` attempt 151 on 18_displacement -> lead
- `02:43` attempt 152 on 18_displacement -> lead
- `03:46` attempt 153 on 18_displacement -> lead
- `03:46` attempt 154 on 18_displacement -> lead
- `03:47` agent deployed: 18_displacement / A - what condition makes Google lay a w:trHeight row a border pair taller, and does 
- `05:03` attempt 155 on 18_displacement -> lead
- `05:04` agent deployed: 18_displacement / A - the corpus-wide condition under which the 15-twip row-pitch correction is owed -
- `05:04` agent deployed: 00_page_count / B - why 8 documents draw the wrong page count in Google - cause per document and the
- `05:04` agent landed: 18_displacement / A -> FINDINGS/ROW-PITCH-CONDITION-CENSUS-30NOV.md
- `05:04` agent landed: 00_page_count / B -> FINDINGS/PAGECOUNT-MISMATCH-30NOV.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
