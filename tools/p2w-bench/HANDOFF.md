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
| started | 21:18 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage B, row 1 open:bank-statement-5-pages, attempt 1 of 3, reverted. MEASURED: 115 of its 117 lines are within 2.9 pt; the running foot is 196.11 pt high (source 811.41, render 615.30). The page draws a 219.69 pt gap to that foot; the engine measures the pitch correctly (ROW2 pitch=219.69), writes beforeTw=4385, fitPage returns it unchanged (room 4645), spacing() emits 4247, and the FOOTERGAP arm's shaveLastGap(3775) takes it to 472. THE ARM IS RIGHT: restoring the gap cleared 44_header_footer in LibreOffice (45/47 -> 46/47, foot 196.11 pt -> 10.9 pt out) and made Google answer with a 6th page on a 5-page document, plus 3 -> 4 pages on table-across-page-break-repeated-header. Reverted. THE DEFECT IS THE INSTRUMENT: cellGrowPinnedTw reads 0 on a page where Google applies about 189 pt of table growth; it is computed as if the renderer were LibreOffice, which absorbs the atLeast slack into the row. NEXT: measure cellGrowPinnedTw against Google's own render of the table. Do not spend an attempt on the shave dose, fitPage or GAP_CAP_TW - all three measured this run, none moves this line. Evidence: FINDINGS/22DEC-THE-FOOTERGAP-ARM-IS-RIGHT-AND-THE-PINNED-GROWTH-IS-THE-BROKEN-INSTRUMENT-22DEC-fixer.md. Google measurement instrument that works: gh release create + upload + gcheck.py --tag --suffix --stems-from, 5 documents in ~60 s.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 180 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| Expl5PG5FY0T7Y9BE8AFDQ08K21FD8-01 | Explore | 5PG5FY0T7Y9BE8AFDQ08K21FD8 | every reader that takes a document name from a JSON field | 21:06 | 22:58 | landed | FINDINGS/21DEC-THE-LO-STORE-HAS-NO-NAME-FIELD-AND-ONE-READER-DIED-ON-IT-21DEC-explore.md |
| pendExplore-01 | pending-list leverage analysis | Explore | ranked the 177 pending rows by failing check and named the rows that f | 23:02 | 22:30 | running |  |
| 18_dA-01 | 18_displacement | A | root cause of 18_displacement: 217/244 fail, 47 fail only it; three ca | 01:22 | 01:09 | running |  |
| measB-01 | measurement | B | the exact copy-pasteable measure loop: pod-prep, build-engine, corpus- | 01:22 | 01:10 | running |  |
| 0411A-01 | 041122 page count | A | does a page-count-neutral variant of the tmScale size fix exist - repr | 02:44 | 21:10 | running |  |
| 18_dB-02 | 18_displacement residual | B | shape of the 217-document residual from the committed store - 31 flat  | 02:44 | 21:40 | running |  |
| regrA-01 | regression:041122-Account_Opening_Form | A | diagnose the +83 line wrap and the 1 pt body, and propose a patch | 03:38 | 03:36 | running |  |
| regrA-03 | regr | A | what each regression row already tried, and whether the 15 Nov baselin | 04:13 | 04:05 | landed | FINDINGS/21DEC-THE-SPACER-W-LINE-CHARGE-IS-2.4X-LO-NOT-A-FIFTH-AND-THE-HAIRLINE-STILL-LEAVES-4.08PT-21DEC-fixer.md |
| 18diB-01 | 18di | B | is the 18_displacement population instrument-artefact or real damage,  | 04:13 | 04:08 | running |  |
| regrbisect which commit moved the score, read-only-01 | regression:041122-Account_Opening_Form | bisect which commit moved the score, read-only | git archaeology over 105 RANKING revisions and 149 engine commits; nam | 04:52 | 23:05 | running |  |
| regraudit DEBT-JUSTIFIED.json for expired grounds, read-only-01 | regression:22_invoice_four_columns_txtpos | audit DEBT-JUSTIFIED.json for expired grounds, read-only | found 151 entries are free text with no ground field; 50 lean on a Goo | 04:52 | 23:44 | running |  |
| read18_displacement: group the 39 class-level attempts by mechanism family, state what the check measures, rank 3-5 untried mechanisms with code sites-01 | read-only-01 | 18_displacement: group the 39 class-level attempts by mechanism family, state what the check measures, rank 3-5 untried mechanisms with code sites | completed | 05:52 | 05:22 | running |  |
| readpending-list audit: rank rows, test the share5 blindness claim against benchmarks/p2w.py, count stale verdicts-01 | read-only-02 | pending-list audit: rank rows, test the share5 blindness claim against benchmarks/p2w.py, count stale verdicts | completed | 05:52 | 05:26 | running |  |
| deadA-01 | dead-ends | A | what has already been refuted on the top 25 pending rows | 09:27 | 09:20 | landed | FINDINGS/22DEC-DEAD-ENDS-BRIEF-WHAT-IS-ALREADY-REFUTED-ON-THE-TOP-25-PENDING-ROWS-22DEC-agent.md |
| regrA-02 | regression-rows | A | are the top 8 [regression] rows real damage or instrument | 09:27 | 09:26 | landed | FINDINGS/22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md |
| corpA-02 | corpus-build | A | how to build the converted corpus on a fresh pod from cold, and the ve | 12:02 | 11:23 | running |  |
| regrA-04 | regression:02_stamp_rotated_15deg_upleft | A | every attempt already recorded on this row, what 35_rotation measures, | 12:02 | 11:26 | running |  |
| regrB-01 | regression:02_stamp_rotated_15deg_upleft | B | landed: the stamp angle written in a:xfrm rot - 10 docs +35_rotation i | 12:02 | 12:00 | running |  |
| 18_dExplore-03 | 18_displacement | Explore | is 18_displacement (216 documents) a real rendering defect or a measur | 16:38 | 11:01 | running |  |
| openA-01 | open:balance-sheet-and-profit-loss | A | which engine code places the header band, the body table start and the | 17:50 | 17:26 | landed | FINDINGS/22DEC-ROW1-THREE-NEGATIVE-ARMS-AND-SELFCHECK-EXIT3-22DEC-fixer.md |
| openA-02 | open:balance-sheet-and-profit-loss | A | which XML construct makes Google lay a taller table row than the write | 19:39 | 14:20 | running |  |
| txtB-01 | txt | B | inventory of the 11 failing .txt documents | 19:40 | 14:35 | landed | tools/p2w-bench/txt/RANKING-TXT.csv |
| 44_hA-01 | 44_header_footer | A | is the check a true positive on bank-statement-5-pages | 22:03 | 22:05 | landed | TRUE POSITIVE. Source really carries 9 header lines (y 45.60-81.57) and 2 footer lines (y 811.41) repeated on all 5 pages; the check's rule (repeat across >=2 pages, digits normalised) picks up exactly that. Reproduced the miss independently: 10 of 55 band lines, the two foot lines on each page, landing 196.1 pt high. |
| 18_dB-01 | 18_displacement | B | which term inside fitPage turns a 4385-tw gap into 472 | 22:03 | 22:10 | landed | CORRECTED MY READING: fitPage reduces nothing (4385 tw in, 4385 tw out; room 4645). spacing() emits 4247 = before + line - box(147), and the FOOTERGAP arm's shaveLastGap(3775) takes it to 472. Also: -Dp2w.noshave=1 does NOT gate that arm. |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `09:27` agent deployed: regression-rows / A - are the top 8 [regression] rows real damage or instrument
- `09:28` agent landed: dead-ends / A -> FINDINGS/22DEC-DEAD-ENDS-BRIEF-WHAT-IS-ALREADY-REFUTED-ON-THE-TOP-25-PENDING-ROWS-22DEC-agent.md
- `09:28` agent landed: regression-rows / A -> FINDINGS/22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md
- `10:13` attempt 41 on 18_displacement -> kept
- `10:31` attempt 42 on 18_displacement -> reverted
- `12:00` attempt 5 on regression:02_stamp_rotated_15deg_upleft -> lead (10/244 moved)
- `12:02` agent deployed: corpus-build / A - how to build the converted corpus on a fresh pod from cold, and the verified doc
- `12:02` agent deployed: regression:02_stamp_rotated_15deg_upleft / A - every attempt already recorded on this row, what 35_rotation measures, and the u
- `12:02` agent deployed: regression:02_stamp_rotated_15deg_upleft / B - landed: the stamp angle written in a:xfrm rot - 10 docs +35_rotation in Google, 
- `12:04` attempt 1 on 02_stamp_rotated_15deg_upleft -> reverted (0/244 moved)
- `12:04` attempt 1 on 02_stamp_rotated_15deg_upleft -> reverted (0/244 moved)
- `15:08` attempt 3 on open:Prakashan_Print_Fidelity_Handbook -> reverted (0/1 moved)
- `15:19` attempt 2 on open:form16-part-b -> reverted (0/1 moved)
- `16:24` attempt 3 on open:form16-part-b -> reverted (0/47 moved)
- `16:38` agent deployed: 18_displacement / Explore - is 18_displacement (216 documents) a real rendering defect or a measurement arti
- `17:48` attempt 1 on open:balance-sheet-and-profit-loss -> reverted (1/1 moved)
- `17:50` agent deployed: open:balance-sheet-and-profit-loss / A - which engine code places the header band, the body table start and the foot line
- `19:39` agent deployed: open:balance-sheet-and-profit-loss / A - which XML construct makes Google lay a taller table row than the writer declares
- `19:40` agent deployed: txt / B - inventory of the 11 failing .txt documents
- `19:40` agent landed: open:balance-sheet-and-profit-loss / A -> FINDINGS/22DEC-ROW1-THREE-NEGATIVE-ARMS-AND-SELFCHECK-EXIT3-22DEC-fixer.md
- `19:40` agent landed: txt / B -> tools/p2w-bench/txt/RANKING-TXT.csv
- `22:03` agent deployed: 44_header_footer / A - is the check a true positive on bank-statement-5-pages
- `22:03` agent deployed: 18_displacement / B - which term inside fitPage turns a 4385-tw gap into 472
- `22:03` agent landed: 44_hA-01 /  -> TRUE POSITIVE. Source really carries 9 header lines (y 45.60-81.57) and 2 footer lines (y 811.41) repeated on all 5 pages; the check's rule (repeat across >=2 pages, digits normalised) picks up exactly that. Reproduced the miss independently: 10 of 55 band lines, the two foot lines on each page, landing 196.1 pt high.
- `22:03` agent landed: 18_dB-01 /  -> CORRECTED MY READING: fitPage reduces nothing (4385 tw in, 4385 tw out; room 4645). spacing() emits 4247 = before + line - box(147), and the FOOTERGAP arm's shaveLastGap(3775) takes it to 472. Also: -Dp2w.noshave=1 does NOT gate that arm.

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
