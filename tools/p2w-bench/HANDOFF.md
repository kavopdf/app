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
| started | 08:22 |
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
| openA-03 | open:bank-statement-5-pages | A | is 18_displacement measuring displacement or matching | 01:05 | 00:55 | landed | FINDINGS/18DIS-POPULATION-AND-DENOMINATOR-22DEC-agent.md |
| openB-01 | open:bank-statement-5-pages | B | what trHeight schedule tracks an arbitrary pitch in both renderers | 01:05 | 00:55 | landed | FINDINGS/ROW-PITCH-DITHER-15TWIP-PERIOD-22DEC-agent.md |
| tablA-01 | txt:Prakashan_Print_Fidelity_Handbook | A | locate the PdfToWord code that turns one visual table into two - the p | 01:28 | 01:28 | landed | no result: it ran with an empty sandbox, no repo files passed, and reported that instead of inventing line numbers |
| tablB-01 | txt:Prakashan_Print_Fidelity_Handbook | B | given the 712-line table-detector excerpt, which builder emits table B | 01:31 | 01:31 | landed | proved table B cannot come from the row-table detector: buildRowTable returns null below 2 columns, keyValuePanels returns t below 4, and i=max(j,i+1) forbids overlapping runs; named the hole - the input filter checks `ruled` but never the `claimed` glyphs the detector records, and `claimed` is local to rowTables |
| Tami1-01 | Tamil glyph diff | 1 | which of the 2 missing Tamil characters is a real .txt loss - no corpu | 05:53 | 05:31 | running |  |
| Tami2-01 | Tamil deficit verdict | 2 | both missing chars are census false positives: /ActualText naming a cl | 05:53 | 05:44 | running |  |
| txt:writer or check?-01 | txt:eq-inline-01 | is the .txt failure on eq-inline-01 a writer defect or a check defect | is the .txt failure on eq-inline-01 a TxtWriter defect or a verify_txt | 08:54 | 09:02 | landed | the check is right; the loss is upstream in PdfToWord.toParagraphs - a claimed row-mate marked and never attached. Named the mate claim/attach split that became both arms; refuted the ligature and superscript hypotheses. |
| openGoogle drops text in the .docx-01 | open:401_trifold_brochure | which construct makes Google drop text that IS in the .docx | which construct makes Google drop text that IS in the docx, and the mi | 08:54 | 09:01 | landed | Google drops text carried in a wps:txbx DrawingML text box, not behindDoc and not w:line exact; 45 of 45 documents carrying one fail 04_chars_missing. Refuted its own first candidate by experiment in LibreOffice. |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `19:40` agent landed: txt / B -> tools/p2w-bench/txt/RANKING-TXT.csv
- `22:18` attempt 1 on t09_page_furniture -> kept (2/2 moved)
- `23:09` attempt 1 on t06_encoding -> kept (2/2 moved)
- `00:52` attempt 3 on open:bank-statement-5-pages -> kept (1/1 moved)
- `01:05` agent deployed: open:bank-statement-5-pages / A - is 18_displacement measuring displacement or matching
- `01:05` agent deployed: open:bank-statement-5-pages / B - what trHeight schedule tracks an arbitrary pitch in both renderers
- `01:05` agent landed: open:bank-statement-5-pages / A -> FINDINGS/18DIS-POPULATION-AND-DENOMINATOR-22DEC-agent.md
- `01:05` agent landed: open:bank-statement-5-pages / B -> FINDINGS/ROW-PITCH-DITHER-15TWIP-PERIOD-22DEC-agent.md
- `01:08` attempt 1 on txt:script-tamil-01 -> error
- `01:08` txt row localised: TxtWriter.appendPara's row join splits Indic words the docx keeps whole (FINDINGS/TXT-INDIC-WORD-SPLIT-IN-TXTWRITER-22DEC-fixer.md); second defect found - சென்னை arrives in the docx as செ்னனை, marks reordered, shared model not TxtWriter
- `01:34` agent deployed: table-split-root-cause /  - 
- `01:34` agent deployed: duplicate-table-path / Explore - which builder emits table B from the right-hand column of the page-10 record blo
- `01:34` agent deployed: table-split-root-cause / Explore - locate the PdfToWord code that turns one visual table into two
- `01:37` attempt 2 on txt:Prakashan_Print_Fidelity_Handbook -> reverted
- `01:41` attempt 1 on txt:eq-matrix-05 -> reverted
- `03:20` attempt 2 on open:401_trifold_brochure -> reverted (0/1 moved)
- `03:21` attempt 2 on open:401_trifold_brochure -> reverted (0/1 moved)
- `05:41` attempt 4 on t01_word_accuracy -> kept
- `05:53` agent deployed: Tamil glyph diff / 1 - which of the 2 missing Tamil characters is a real .txt loss - no corpus files in
- `05:53` agent deployed: Tamil deficit verdict / 2 - both missing chars are census false positives: /ActualText naming a cluster base
- `05:58` attempt 1 on t12_word_invention -> kept
- `08:46` attempt 1 on txt:eq-inline-01 -> lead
- `08:46` attempt 1 on txt:eq-inline-01 -> lead
- `09:08` agent deployed: txt:eq-inline-01 / writer or check? - is the .txt failure on eq-inline-01 a TxtWriter defect or a verify_txt check def
- `09:08` agent deployed: open:401_trifold_brochure / Google drops text in the .docx - which construct makes Google drop text that IS in the docx, and the minimal gene

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
