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
| started | 02:01 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Landed this run: separator-run rPr (Google clean 21->26, LO 70->70, refusals 0/0, regress PASS) and drive-sweep.py (killed two false page-count refusals from stale Drive uploads). Next: pending row 1 is open:401_trifold_brochure with three arms already falsified by the previous run (lineRule exact vs auto is a complement, anchoring lever already spent); the txt cluster script-{bengali,kannada,malayalam,tamil} is ONE mechanism in TxtWriter's row assembly, localised but not fixed, and it is offline to measure.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 160 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| openA-03 | open:bank-statement-5-pages | A | is 18_displacement measuring displacement or matching | 01:05 | 00:55 | landed | FINDINGS/18DIS-POPULATION-AND-DENOMINATOR-22DEC-agent.md |
| openB-01 | open:bank-statement-5-pages | B | what trHeight schedule tracks an arbitrary pitch in both renderers | 01:05 | 00:55 | landed | FINDINGS/ROW-PITCH-DITHER-15TWIP-PERIOD-22DEC-agent.md |
| tablA-01 | txt:Prakashan_Print_Fidelity_Handbook | A | locate the PdfToWord code that turns one visual table into two - the p | 01:28 | 01:28 | landed | no result: it ran with an empty sandbox, no repo files passed, and reported that instead of inventing line numbers |
| tablB-01 | txt:Prakashan_Print_Fidelity_Handbook | B | given the 712-line table-detector excerpt, which builder emits table B | 01:31 | 01:31 | landed | proved table B cannot come from the row-table detector: buildRowTable returns null below 2 columns, keyValuePanels returns t below 4, and i=max(j,i+1) forbids overlapping runs; named the hole - the input filter checks `ruled` but never the `claimed` glyphs the detector records, and `claimed` is local to rowTables |
| Tami1-01 | Tamil glyph diff | 1 | which of the 2 missing Tamil characters is a real .txt loss - no corpu | 05:53 | 05:31 | running |  |
| Tami2-01 | Tamil deficit verdict | 2 | both missing chars are census false positives: /ActualText naming a cl | 05:53 | 05:44 | running |  |
| txt-eq-inline-01-A | txt:eq-inline-01 | SUBAGENT-ROW-MATE-CLAIM | is the .txt failure on eq-inline-01 a TxtWriter defect or a verify_txt | 08:54 | 09:02 | landed | FINDINGS/SUBAGENT-ROW-MATE-CLAIM-23DEC-fixer.md |
| open-401-trifold-B | open:401_trifold_brochure | SUBAGENT-ROW-MATE-CLAIM | which construct makes Google drop text that IS in the docx, and the mi | 08:54 | 09:01 | landed | FINDINGS/SUBAGENT-ROW-MATE-CLAIM-23DEC-fixer.md |
| 18_dA-01 | 18_displacement mechanism census | A | which of the 44 one-check-away documents can the live face-box lever c | 11:55 | 12:18 | running |  |
| GoogA-01 | Google-leg regression cost | A | can a Google-only engine change be regression-checked cheaply - answer | 11:55 | 12:24 | running |  |
| grouA-01 | group | A | which of the 14 undecided frozen defect-groups has a landable patch, a | 12:54 | 12:33 | running |  |
| gateB-01 | gate | B | falsify the snapshot proxy-excuse change - is it kind-blind or non-dur | 12:54 | 12:40 | running |  |
| margwhich of the 14 undecided defect groups has a live landable fix-01 | margin | which of the 14 undecided defect groups has a live landable fix | read 1163 findings; rank the 14 groups by leverage and name the one wi | 14:19 | 15 min | landed | FINDINGS/23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md |
| 0411why an in-cell indent reduction adds two Google sheets-01 | 041122 | why an in-cell indent reduction adds two Google sheets | read the Account Opening Form census files; name the surplus sheets an | 14:19 | 15 min | landed | FINDINGS/23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md |
| stagA-01 | stageB | A | which of the 12 undecided frozen rows can actually be closed, and in w | 15:41 | 15:20 | running |  |
| txtcB-01 | txtcount | B | is the txt leg at 149, 233 or something else, and which tool owns the  | 15:41 | 15:24 | running |  |
| textA-01 | text-position | A | is the auto rewrite what displaces the lines on a rewritten page | 20:50 | 14:50 | running |  |
| tablB-02 | table | B | which single check clears the most documents besides 18_displacement | 20:50 | 15:40 | running |  |
| charA-01 | chars-missing | A | which hypotheses the 33 recorded findings already measured and refuted | 22:09 | 21:20 | running |  |
| eighB-01 | eight-frozen-rows | B | is each of the 8 undecided rows already decided, and its cheapest deci | 22:09 | 21:22 | running |  |
| defeA-01 | defect-group-big:chars-missing | A | which group of chars-missing/column/encoding/ledger has an unrefuted l | 23:54 | 23:20 | landed | FINDINGS/23DEC-THE-ROW-MATE-ARM-IS-INERT-THE-TEXT-IS-LOST-AT-THE-PROSE-BOUNDARY-23DEC-fixer.md |
| defeB-01 | defect-group-big:measurement | B | does the Google render leg run from this pod, and what does one docume | 23:54 | 23:25 | running |  |
| defeA-02 | defect-group-big:encoding | A | whether t12_word_invention measures a real defect or an instrument art | 01:13 | 00:20 | running |  |
| defeB-02 | defect-group:header-footer | B | whether the group is mis-named, empty or undecidable, and which docume | 01:13 | 00:20 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `08:46` attempt 1 on txt:eq-inline-01 -> lead
- `09:08` agent deployed: txt:eq-inline-01 / writer or check? - is the .txt failure on eq-inline-01 a TxtWriter defect or a verify_txt check def
- `09:08` agent deployed: open:401_trifold_brochure / Google drops text in the .docx - which construct makes Google drop text that IS in the docx, and the minimal gene
- `11:55` agent deployed: 18_displacement mechanism census / A - which of the 44 one-check-away documents can the live face-box lever close - ans
- `11:55` agent deployed: Google-leg regression cost / A - can a Google-only engine change be regression-checked cheaply - answer: yes via 
- `12:54` agent deployed: group / A - which of the 14 undecided frozen defect-groups has a landable patch, and the mec
- `12:54` agent deployed: gate / B - falsify the snapshot proxy-excuse change - is it kind-blind or non-durable
- `14:19` agent deployed: margin / which of the 14 undecided defect groups has a live landable fix - read 1163 findings; rank the 14 groups by leverage and name the one with an unla
- `14:19` agent deployed: 041122 / why an in-cell indent reduction adds two Google sheets - read the Account Opening Form census files; name the surplus sheets and the untr
- `14:19` agent landed: margwhich of the 14 undecided defect groups has a live landable fix-01 /  -> FINDINGS/23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md
- `14:20` agent landed: 0411why an in-cell indent reduction adds two Google sheets-01 /  -> FINDINGS/23DEC-THE-MARGIN-GROUP-CARRIES-A-MEASURED-UNLANDED-PATCH-23DEC-fixer.md
- `15:41` agent deployed: stageB / A - which of the 12 undecided frozen rows can actually be closed, and in what order
- `15:41` agent deployed: txtcount / B - is the txt leg at 149, 233 or something else, and which tool owns the true numbe
- `19:08` attempt 1 on 35_rotation -> kept (10/244 moved)
- `20:50` agent deployed: text-position / A - is the auto rewrite what displaces the lines on a rewritten page
- `20:50` agent deployed: table / B - which single check clears the most documents besides 18_displacement
- `22:09` agent deployed: chars-missing / A - which hypotheses the 33 recorded findings already measured and refuted
- `22:09` agent deployed: eight-frozen-rows / B - is each of the 8 undecided rows already decided, and its cheapest decisive attem
- `23:54` agent deployed: defect-group-big:chars-missing / A - which group of chars-missing/column/encoding/ledger has an unrefuted lever, and 
- `23:54` agent deployed: defect-group-big:measurement / B - does the Google render leg run from this pod, and what does one document cost in
- `23:54` agent landed: defect-group-big:chars-missing / A -> FINDINGS/23DEC-THE-ROW-MATE-ARM-IS-INERT-THE-TEXT-IS-LOST-AT-THE-PROSE-BOUNDARY-23DEC-fixer.md
- `01:12` attempt 2 on defect-group:image -> lead (0/6 moved)
- `01:13` agent deployed: defect-group-big:encoding / A - whether t12_word_invention measures a real defect or an instrument artefact
- `01:13` agent deployed: defect-group:header-footer / B - whether the group is mis-named, empty or undecidable, and which document decides
- `02:56` attempt 5 on defect-group-big:text-position -> reverted (3/244 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
