# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 08:06 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 34 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18_dStatus-01 | 18_displacement | Explore | Determine the exact status of the guarded 30NOV row-pitch patch at HEA | 00:30 | a decision-ready apply/do-not-apply verdict | landed | FINDINGS/18_dStatus-01-ROW-PITCH-GUARDED-PATCH-STATUS-01DEC.md |
| 18_dHalfpair-02 | 18_displacement | general-purpose | Build and measure a half-pair, no-fill-back variant of the row-pitch p | 00:31 | a variant that satisfies both renderers, or the measurement proving none can | landed | FINDINGS/18_dHalfpair-02-HALFPAIR-VARIANT-REFUTED-01DEC.md |
| t12_B-01 | t12_word_invention | B | independent review of the annotation patch: /F bit 3 is the right disc | 07:36 | 07:59 | running |  |
| t12_A-01 | t12_word_invention | A | gate ratchet analysis - returned empty, sub-agent sandbox cannot see / | 07:36 | 07:27 | running |  |
| t12_t12_word_invention-01 | t12_C-01 | t12_word_invention | narrow the annotation patch to a subtype allow-list + print flag | 08:50 | proposed ANNOT-NARROWED-01DEC.patch; superseded by this run's measured patch | running |  |
| txt-txt_remaining_4-01 | txt-D-01 | txt_remaining_4 | root-cause the 4 remaining txt failures, engine vs check | 08:50 | wrote FINDINGS/TXT-REMAINING-4-01DEC.md: two are the check, two need two changes | running |  |
| T12--01 | T12-ANNOTATION-NARROWED-01DEC: rebuilt the annotationRuns patch, measured txt 209->210, one doc clean |  |  | 09:40 |  | landed | FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md |
| 18-D-01 | 18-DISPATCH-01DEC: 18_displacement code reading + 3-doc local measurement, ask already on baseline to 0.02pt |  |  | 09:40 |  | landed | FINDINGS/18-DISPATCH-01DEC.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `07:27` t12 half of 600 proven: 7/8 -> 8/8, blast radius 1 of 214 (annotation census). Lead, not landed: PdfToWord moves both formats, full rescore is 43 min from an empty store
- `07:27` attempt 17 on t12_word_invention -> lead
- `07:36` agent deployed: t12_word_invention / B - independent review of the annotation patch: /F bit 3 is the right discriminator,
- `07:36` agent deployed: t12_word_invention / A - gate ratchet analysis - returned empty, sub-agent sandbox cannot see /scratch/wo
- `08:50` attempt 175 on 18_displacement -> lead
- `09:30` attempt 20 on t12_word_invention -> lead (1/214 moved)
- `09:39` attempt 176 on 18_displacement -> lead (0/214 moved)
- `09:40` agent deployed: T12-ANNOTATION-NARROWED-01DEC: rebuilt the annotationRuns patch, measured txt 209->210, one doc clean /  - 
- `09:40` agent deployed: 18-DISPATCH-01DEC: 18_displacement code reading + 3-doc local measurement, ask already on baseline to 0.02pt /  - 
- `09:40` agent landed: T12--01 /  -> FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md
- `09:40` agent landed: 18-D-01 /  -> FINDINGS/18-DISPATCH-01DEC.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
