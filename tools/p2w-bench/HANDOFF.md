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
| started | 00:03 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE B, refusals google 0 of 244 and libreoffice 0 of 244. Frozen snapshot: 68 frozen, 7 still open (was 8). 26 Dec 16:22 UTC run closed defect-group-big:chars-missing at 10/10 (SKIPPED at limit) with attempt 10: the hoist as a PAGE-FIT decision - after the page's ctx.measuring pass, a page that hoisted a box and does not fit the paper (needTw or writtenTw > pageBudgetTw) is measured again with Ctx.hoistOff and written as HEAD writes it. Engine d473ca2f9d66d6d3, 29 of 244 docxml moved, Google all 29 measured (release p2w-hoist-pagefit-26dec, suffix hp26a/hp26b): 24 documents GAIN, 2 LOSE (60_page_border -18_displacement, eq-matrix-05 -26_text_overlap), Google clean 28 -> 29, Google refused 0 -> 2 (330_cad_drawing_sheet, magazine-2col-pullquote-spanning), LO refused 0 -> 1 (Prakashan 11 for 10). PRAKASHAN CLEARED IN GOOGLE (11 -> 10 pages, 29/47) - the page's own measured flow IS the discriminator. regress.py --check REFUSED. Reverted; engine 658d89848a3cca19; regress PASS. Next: any of the 7 remaining frozen rows - defect-group-big:column 3/10, encoding 3/10, field 3/10, font 3/10, table 5/10, defect-group:image 2/6, stamp 4/10.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 139 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| measA-01 | measurement | A | is the page-fit decision record committed and does a fresh clone re-de | 12:34 | 06:33 | landed | tools/p2w-bench/FINDINGS/25DEC-MEASUREMENT-ATTEMPT-8-THE-DECISION-RECORD-IS-UNTRACKED-SO-EVERY-CLONE-RE-DERIVES-IT-25DEC-fixer.md |
| textB-01 | textposition | B | what is the one next unrefuted arm for defect-group-big:text-position | 12:34 | 06:33 | landed | tools/p2w-bench/FINDINGS/25DEC-TEXT-POSITION-ATTEMPT-9-THE-PER-FACE-BOX-WITH-THE-PAGE-SUM-CLEARS-THREE-AND-LOSES-ONE-25DEC-fixer.md |
| defeA-10 | defect-group-big:header-footer ratchet audit | A | does google_safe --check refuse the w:before-any rise 69->70 / 62->63  | 18:34 | 18:10 | running |  |
| headB-01 | header-footer cap discriminator | B | is there a Ctx field in the FOOTERGAP block that separates balance-she | 18:34 | 19:55 | running |  |
| headA-01 | header-footer | A | is there a Ctx field in the FOOTERGAP block that separates balance-she | 20:42 | 20:37 | landed | tools/p2w-bench/FINDINGS/25DEC-headA-01-HEADER-FOOTER-CAP-DISCRIMINATOR-pageNo-AND-PINNED-RATIO-25DEC-agent.md |
| gateB-01 | gate | B | is there a document-level property separating the 8 autoflow gainers f | 20:42 | 20:37 | landed | tools/p2w-bench/FINDINGS/25DEC-gateB-01-AUTOFLOW-GAIN-LOSS-SEPARATOR-NONE-IN-THE-RECORD-25DEC-agent.md |
| chargapcap-discriminator-01 | chars-missing | gapcap-discriminator | is there a Ctx field or page property separating the 7 gap-cap gainers | 04:32 | 04:22 | landed | tools/p2w-bench/FINDINGS/26DEC-gapcap-discriminator-agent.md |
| headnext-arm-01 | header-footer | next-arm | is there ONE untried lever left for the 29 documents still failing 44_ | 04:32 | 04:38 | landed | tools/p2w-bench/FINDINGS/26DEC-headerfooter-next-arm-agent.md |
| char44audit-01 | chars-missing | 44 single-page audit | what fails 44_header_footer on the 13 single-page documents of the 29 | 05:33 | dropped clause, footPart already runs, txbx hoist named | landed | FINDINGS/26DEC-44-HEADER-FOOTER-THE-13-SINGLE-PAGE-DOCS-FAIL-THE-DROPPED-CLAUSE-26DEC-agent.md |
| chartxbxhoist-01 | chars-missing | txbx hoist scope | is a scoped wps:txbx text hoist an untried evidence-backed arm | 05:33 | yes - 07DEC patch applies at HEAD, stamp flag + single-line scope untried | landed | FINDINGS/26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-26DEC-agent.md |
| charA-01 | chars-missing | A | is there one guard (page-slack gate and/or placement guard) that makes | 12:26 | 12:10 | landed | FINDINGS/26DEC-charsmissing-attempt-7-guard-read-agent.md |
| encoB-01 | encoding | B | is the /ActualText census rewrite one change to verify_txt.py, and is  | 12:26 | 12:10 | landed | FINDINGS/26DEC-encoding-actualtext-insertion-rule-agent.md |
| frozA-01 | frozen-rows | A | is any of the 11 frozen rows closable without an engine build or a Goo | 13:14 | 13:03 | landed | FINDINGS/frozA-01-26DEC-CLOSABILITY-ELEVEN-FROZEN-ROWS-NO-MEASUREMENT-ROUTE-EXCEPT-BOOKKEEPING-agent.md |
| tallB-01 | tally | B | does any tool read an attempt tally from one ledger key instead of the | 13:14 | 13:03 | landed | FINDINGS/tallB-01-26DEC-SPLIT-KEY-ATTEMPT-TALLY-AUDIT-ONE-LIVE-DEFECT-AT-PENDING-2137-agent.md |
| defecolourA-01 | defect-group:colour | colourA | why share@5 rose after the per-baseline colour pick, and a narrower ru | 15:29 | 15:20 | landed | tools/p2w-bench/FINDINGS/26DEC-COLOUR-ATTEMPT-5-THE-1PT-MARK-SEPARATION-LANDS-AND-THE-RATCHET-PASSES-26DEC-fixer.md |
| defestampA-01 | defect-group-big:stamp | stampA | what a landable rotation arm for 35_rotation would look like | 15:30 | 15:26 | landed | tools/p2w-bench/FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md |
| defeA-05 | defect-group-big:stamp | A | which of the 9 open frozen rows closes by a measurement already in the | 17:32 | 17:20 | landed | defeA-05-26DEC-WHICH-FROZEN-ROW-CLOSES-BY-MEASUREMENT-26DEC-agent.md |
| defeB-01 | defect-group-big:stamp | B | is the split-anchor stamp arm sound: 35_rotation, LO text, Google risk | 17:32 | 17:35 | landed | defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md |
| encoA-01 | encoding | A | which clause of 13_text_colours fires on the Prakashan dropRetellings  | 18:23 | 18:40 | landed |  |
| regrB-01 | regress | B | does regress.py --check catch a moved document that loses a Google che | 18:23 | 19:15 | landed |  |
| defeA-01 | defect-group-big:margin | A | is there ONE untried evidence-backed engine lever for 47_margins on th | 20:34 | no - all 42 Google 47_margins failures also fail 18_displacement or 43_within_10pt_x; only untouched construct is the off-centre centred line | landed | FINDINGS/26DEC-AGENT-MARGIN-NEXT-LEVER-THE-LEVER-SPACE-IS-CLOSED-26DEC-agent.md |
| defeB-02 | defect-group-big:chars-missing | B | which open frozen row has an untried lever, and does any row close by  | 20:34 | chars-missing is the only row with an untried engine lever (per-line placement test in the hoist flush); no row closes by measurement; stamp NOT closable on the gate's rules | landed | FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md |
| defeA-02 | defect-group-big:chars-missing | A | which box predicate separates the 3 hoist page-count refusers | 22:29 | 22:05 | landed | FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md |
| defeB-03 | defect-group-big:table | B | rank the 7 remaining frozen rows by untried engine lever | 22:29 | 22:40 | landed | FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `15:29` agent deployed: defect-group:colour / colourA - why share@5 rose after the per-baseline colour pick, and a narrower rule
- `15:30` agent deployed: defect-group-big:stamp / stampA - what a landable rotation arm for 35_rotation would look like
- `15:30` attempt 5/6 defect-group:colour LANDED (kept): 1.0 pt mark-separation margin; Google 42->43/47, LO 42->44/47, share@5 56.12->46.33; corpus re-measured 244/244 both legs; regress PASS
- `15:31` agent landed: defect-group:colour / colourA -> tools/p2w-bench/FINDINGS/26DEC-COLOUR-ATTEMPT-5-THE-1PT-MARK-SEPARATION-LANDS-AND-THE-RATCHET-PASSES-26DEC-fixer.md
- `15:31` agent landed: defect-group-big:stamp / stampA -> tools/p2w-bench/FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md
- `17:32` agent deployed: defect-group-big:stamp / A - which of the 9 open frozen rows closes by a measurement already in the stores (a
- `17:32` agent deployed: defect-group-big:stamp / B - is the split-anchor stamp arm sound: 35_rotation, LO text, Google risks, the goo
- `17:39` agent landed: defeA-05 /  -> defeA-05-26DEC-WHICH-FROZEN-ROW-CLOSES-BY-MEASUREMENT-26DEC-agent.md
- `17:39` agent landed: defeB-01 /  -> defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md
- `18:23` agent deployed: encoding / A - which clause of 13_text_colours fires on the Prakashan dropRetellings arm, and c
- `18:23` agent deployed: regress / B - does regress.py --check catch a moved document that loses a Google check name
- `18:23` agent landed: encoding / A -> (no file)
- `18:23` agent landed: regress / B -> (no file)
- `19:26` attempt 7 on defect-group-big:margin -> reverted
- `20:34` agent deployed: defect-group-big:margin / A - is there ONE untried evidence-backed engine lever for 47_margins on this row
- `20:34` agent deployed: defect-group-big:chars-missing / B - which open frozen row has an untried lever, and does any row close by measuremen
- `20:35` agent landed: defect-group-big:margin / A -> FINDINGS/26DEC-AGENT-MARGIN-NEXT-LEVER-THE-LEVER-SPACE-IS-CLOSED-26DEC-agent.md
- `20:35` agent landed: defect-group-big:chars-missing / B -> FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md
- `20:35` agent landed: defeB-02 /  -> FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md
- `22:28` agent landed: defect-group-big:chars-missing / hoist refuser discriminator -> FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md (no box predicate separates the 3 refusers; Prakashan page 10 = 15252 tw HEAD -> 17446 with the hoist vs 16836 budget)
- `22:28` agent landed: 7 frozen rows / row rank -> FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md (NO untried engine lever recorded for any of the 7: encoding 3/10, table 5/10, stamp 4/10, column 3/10, font 3/10, field 3/10, image 2/6; closing them is now attempt-limit work, ~40 attempts at 1 per run)
- `22:29` agent deployed: defect-group-big:chars-missing / A - which box predicate separates the 3 hoist page-count refusers
- `22:29` agent deployed: defect-group-big:table / B - rank the 7 remaining frozen rows by untried engine lever
- `22:30` agent landed: defeA-02 /  -> FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md
- `22:30` agent landed: defeB-03 /  -> FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
