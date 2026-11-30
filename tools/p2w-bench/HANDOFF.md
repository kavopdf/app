# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 22:57 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. LAND THE GUARDED PATCH — it is Google-verified and nothing else is this close. 30 Nov 22:18 run measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch in Google on 4 documents (FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md): 303_discharge_summary 46/47 -> 47/47 CLEAN, 342_packing_list 46/47 -> 47/47 CLEAN, 314_tender_rfp_boq 44/47 -> 44/47 UNCHANGED (the regr-01 claim that it falls to 41/47 is refuted for this patch - it measured the unguarded one), boq-tender-bill-of-quantities unchanged. Do NOT spend the slot re-verifying it. The price is the local rescore and nothing else: apply patch, build 53 s, corpus-slice 214 (~9.5 min, 3 slices), then score-slice.py until DONE (~43 min) starting by minute 10, then rank.py, regress.py --stamp --only docx, regress.py --check, commit, push. The Google leg needs NO corpus pass: regress.py:213/255 compare per-document failure COUNTS between HEAD and the working tree and never read the engine field, so an unmeasured document is neutral. If the slot cannot hold the 43 min, do not start it - a rescore killed mid-flight leaves the tree unmeasured.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| gate-01 | gate feasibility: measured pod-prep 73.5 s, found per_doc=4.5 under-estimate and one-JVM-per-document cost |  |  | 06:34 |  | running |  |
| regr-01 | regression probe: 14 docs unpatched vs patched in Google, found 314 at 44/47 -> 41/47, proved the 3 named regression classes byte-identical in trHeight |  |  | 06:34 |  | running |  |
| 18_dResearch-02 | 18_displacement | Research | root-cause 18_displacement and return one falsifiable engine change wi | 07:22 | 07:11 | running |  |
| 18_dExplore-01 | 18_displacement | Explore | independently falsify the 15-twip rung law against the corpus's own co | 07:22 | 07:28 | running |  |
| 18_dExplore-02 | 18_displacement | Explore | root-cause the 59_shape_anchor break on 314 under the row-pitch guard  | 09:01 | 09:05 | running |  |
| 18_dblast-radius-01 | 18_displacement | blast-radius | diff the emitted w:trHeight for all 214 documents under both engines;  | 09:13 | 09:00 | running |  |
| 18_dExplore-03 | 18_displacement | Explore | price every path to measuring a document Google reflows, and what the  | 09:14 | 10:15 | running |  |
| uploResearch-01 | upload-ceiling | Research | is the 120KB upload ceiling real, and how do the 3 over-ceiling docume | 11:17 | a tested route for every document | running |  |
| row-Explore-01 | row-pitch | Explore | measure what the guarded row-pitch patch buys and costs, document by d | 11:17 | the safe-to-land verdict | running |  |
| 18_dExplore-04 | 18_displacement | Explore | what 18_displacement measures, the measured gap law, the engine sites  | 12:38 | 12:22 | running |  |
| p2w Explore-01 | p2w 204 | Explore | why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that re | 12:38 | 12:31 | running |  |
| 18_dA-01 | 18_displacement | A | narrow the guarded row-border patch to the failing rows only | 21:16 | Read app/src/main/java + FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md section 4. Produce an exact Java patch that engages only when the source pitch is off Google's 0.75pt grid AND the row is the first after a page break. State how many of the 214 corpus docs it would touch and why. Write to FINDINGS/. | running |  |
| gateB-01 | gate | B | find or write the producer of benchmarks/RANKING.csv | 21:16 | The commit gate's third leg reads benchmarks/RANKING.csv and no script is known to write it. Find the producer in tools/ (grep for RANKING.csv), determine its exact command and inputs, and either run it or write the missing script. Report the exact command, its runtime, and whether regress.py --check then passes its third leg. | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `07:22` agent deployed: 18_displacement / Research - root-cause 18_displacement and return one falsifiable engine change with a falsi
- `07:22` agent deployed: 18_displacement / Explore - independently falsify the 15-twip rung law against the corpus's own committed da
- `09:00` attempt 159 on 18_displacement -> lead (2/3 moved)
- `09:01` agent deployed: 18_displacement / Explore - root-cause the 59_shape_anchor break on 314 under the row-pitch guard and name a
- `09:10` attempt 159 on 18_displacement -> lead
- `09:13` agent deployed: 18_displacement / blast-radius - diff the emitted w:trHeight for all 214 documents under both engines; 51 documen
- `09:14` agent deployed: 18_displacement / Explore - price every path to measuring a document Google reflows, and what the gate shoul
- `11:16` attempt 160 on 18_displacement -> lead
- `11:17` agent deployed: upload-ceiling / Research - is the 120KB upload ceiling real, and how do the 3 over-ceiling documents get me
- `11:17` agent deployed: row-pitch / Explore - measure what the guarded row-pitch patch buys and costs, document by document
- `12:36` attempt 161 on 18_displacement -> lead
- `12:38` agent deployed: 18_displacement / Explore - what 18_displacement measures, the measured gap law, the engine sites and the sm
- `12:38` agent deployed: p2w 204 / Explore - why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that records a fa
- `12:41` attempt 162 on 18_displacement -> lead
- `12:41` attempt 163 on 18_displacement -> lead
- `15:08` attempt 164 on 18_displacement -> lead
- `16:44` attempt 165 on 18_displacement -> lead
- `18:14` attempt 21 on content-missing-partly-replaced -> lead (0/1 moved)
- `18:34` attempt 26 on 60_text_column_right_edge -> lead
- `19:15` attempt 166 on 18_displacement -> lead
- `21:16` agent deployed: 18_displacement / A - narrow the guarded row-border patch to the failing rows only
- `21:16` agent deployed: gate / B - find or write the producer of benchmarks/RANKING.csv
- `21:45` attempt 167 on 18_displacement -> lead
- `22:34` attempt 168 on 18_displacement -> lead
- `23:58` attempt 169 on 18_displacement -> lead (0/213 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
