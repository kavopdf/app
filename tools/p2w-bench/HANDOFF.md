# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 03:19 |
| ended | 06:57 |
| how it ended | forced |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: run pending.py and take its order before the class below. *** DO NOT LAND THE GUARDED PATCH. THIS SUPERSEDES THE 30 NOV INSTRUCTION. *** 01 Dec measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch with the gate's own scorer (benchmarks/p2w.py::measure_doc, harness validated - HEAD reproduces RANKING.csv for 303 exactly at 1.31/0.0/1.92) on the 6 documents that fail 18_displacement alone on engine a05b20eb05fe0fc8: share@5px went UP on 5 of 6 and down on none - 303 0.00->0.62, 320 0.00->0.47, 342 0.00->2.08 (leaves the clean band), 341 0.00->7.55 (max_pt 2.40->23.52), 306 1.11->1.64, 325 0.00->0.00. regress.py refuses "share@5px went UP for any document", so the 43-minute rescore the 30 Nov note budgeted for will end in REFUSED, not in a commit. The +2 Google cleans (303, 342) are real but they are bought with 5 LibreOffice regressions, which is 0 documents clean at the gate. The 30 Nov note's price was wrong: the rescore is not the only cost, it is the cost that finds the regression. A HALF-PAIR, NO-FILL-BACK variant was built and also refuted: PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch (104 lines, applies clean to HEAD) gives 3 worse, 0 better, 3 unchanged over the same 6 (324 0.00->4.81, 341 0.00->6.92, 306 1.11->1.74). Its one-document result on 303 is 3x better than the 30NOV patch and no better than HEAD (share1 1.31->2.10, share5 0.0, max_pt 1.92). THE LINE IS CLOSED, and here is why, so nobody reopens it: LibreOffice charges half the border pair only when the cell CONTENT is the binding term and nothing when the w:trHeight floor binds; Google charges the full pair always. With M = max(trHeight, content) the two renderers differ by at least half a pair per row whatever the engine writes, so no w:trHeight value satisfies both. HEAD's floor binds on 303, which is why HEAD is already exact in LibreOffice (pitch 15.00 pt = the source's own) and any subtraction is a pure loss there. Full measurement: FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md. THE OPEN LEAD is a different construct, not a different constant: remove the border pair from the row's border-box entirely - a borderless row plus a drawn rule - so there is no pair for either renderer to charge. Nobody has tested it. Ask before you start: if it works, which documents become clean? Also unmeasured and worth one document: whether 303 and 342 are still clean in Google on the CURRENT engine. The only Google evidence is on the deleted engine 072b500a4f61de28, and HEAD's b78ac1bf reverted the cellBeforeTw line the 30NOV patch fed (303's cell w:before is 274 tw at HEAD+patch against 219 tw on that old base), so the recorded Google result describes a .docx HEAD can no longer produce.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18_dA-02 | 18_displacement | A | Name the five documents that newly fail 01_page_count under ROW-BORDER | 00:25 | expected by 01:20 | running |  |
| 18_dB-01 | 18_displacement | B | Can the row-pitch correction be gated on magnitude - fire only where c | 00:25 | expected by 01:20 | running |  |
| 18_dR-01 | 18_displacement | R | 18_displacement root cause: definition, 111-document population, 3 ran | 03:45 | 03:20 | running |  |
| 18_dStatus-01 | 18_displacement | Explore | Determine the exact status of the guarded 30NOV row-pitch patch at HEA | 00:30 | a decision-ready apply/do-not-apply verdict | landed | FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md |
| 18_dHalfpair-02 | 18_displacement | general-purpose | Build and measure a half-pair, no-fill-back variant of the row-pitch p | 00:31 | a variant that satisfies both renderers, or the measurement proving none can | landed | PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch (built, refuted, not applied) - see FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `00:25` agent deployed: 18_displacement / A - Name the five documents that newly fail 01_page_count under ROW-BORDER-PAIR-GUAR
- `00:25` agent deployed: 18_displacement / B - Can the row-pitch correction be gated on magnitude - fire only where ctx.flowTw 
- `01:31` attempt 171 on 18_displacement -> lead (0/31 moved)
- `03:44` attempt 172 on 18_displacement -> lead (0/9 moved)
- `03:45` agent deployed: 18_displacement / R - 18_displacement root cause: definition, 111-document population, 3 ranked engine
- `04:33` attempt 173 on 18_displacement -> kept
- `05:29` attempt 15 on 04_chars_missing -> lead
- `06:53` attempt 174 on 18_displacement -> lead
- `07:0x` 01 Dec fixer released with --force for a reason that is not this run's change. The release gate said 'the engine changed this run (f6814b7a -> b78ac1bf) and no attempt was kept'. This run touched no file under app/ at all (git log --name-only d8f829d2..HEAD -- app/ is empty). b78ac1bf is another run's commit, 'engine: revert the cell-before LINE_BASE change - measured as a 9-document regression on all 213', and it arrived in this clone by git pull. The delta is real and already measured by the run that made it; what is missing is the kept ATTEMPTS.json record that would let the ratchet see it. The next run should record it rather than re-measure the engine. regress.py --check passes on the tree at HEAD (fingerprint b030e6edde531cbf, table matches this engine, no document worse in either format).

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
