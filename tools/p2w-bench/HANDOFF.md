# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 04:00 |
| ended | 05:14 |
| how it ended | forced |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md. IT CORRECTS THREE CARRIED ITEMS. (1) Do NOT open 59-C as the 25 Nov file writes it: _box_moved at HEAD (verify_google.py:2494-2496) is a size-class population test, not the extent test the note describes, so 2/45 -> 44/45 says nothing about this code. 59 is still worth 15.6 clean documents and its lever is unknown again. (2) The annotation /Contents instrument fix HAS ALREADY LANDED (verify_txt.py:735-760, FreeText+Stamp). The only open door on 600_reviewed_invoice_with_annotations is its /Text sticky note's 30 characters, and the fix CANNOT be txt-only: PdfToWord.writeTxt (10013-10015) is a one-line delegate with no PDPage, so the comment flag must be set in pageText (scope both), proven docx-byte-identical by scope.py --prove (4 corpus slices, ~450 s) before the .txt re-convert. Filtering annotationRuns() is still wrong - it would remove the string the .docx check 50_annotation_text asks for. Worth 1 document. (3) The 8 page_count_refused documents are two signatures: four add a page with 0 words + 1 drawing + 16-29 images, four are real text overflow. FALSIFIED: no anchored picture crosses the page box (worst 22.8 pt inside). The one live suspect is 401_trifold_brochure, whose picture is exactly page height (595.3 pt on a 595.3 pt page) - one Google round trip on that one document settles it. ALSO TRUE AT HEAD: 206 scored, 50 clean, 31 documents fail exactly one check (19 on 18 alone, 5 on 60 alone, 3 on 47 alone, 2 on 59 alone). 12 of those 31 are one check from clean on a class that is not 18. POD: a cold pod costs 4 corpus slices (53+53+53+6, ~450 s) after corpus-fetch + jdk-fetch + pod-prep; regress.py --check PASSED on this tree (b030e6edde531cbf).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-01 | 18_displacement | A | Term B: replace the 0.8*rowPitch ascent at PdfToWord.java:9502 with th | 22:01 | 21:49 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| 18_dB-01 | 18_displacement | B | ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run  | 22:01 | 20:15 | landed | FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md |
| 18_dA-02 | 18_displacement | A | which of the 19 solo documents fail which clause, and which DocxWriter | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| txtB-01 | txt | B | root-cause the documents not clean on the .txt half, and say which are | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/txtB-01-txt-half-28NOV-relay.md |
| txtA-01 | txt | A | root-cause the 5 txt-failing documents on a real build | 00:02 | 23:36 | running |  |
| 17_mB-01 | 17_matched_runs | B | measure which engine txt fix is regression-free | 00:02 | 23:52 | running |  |
| 18_dA-03 | 18_displacement | A | can a locally built .docx be scored in Google in one slot - the upload | 01:47 | 01:05 | landed | FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md |
| 18_dB-02 | 18_displacement | B | does clamp-to-top move any of the 19 solo documents - engine branch ce | 01:47 | 01:05 | running |  |
| 18_dA-04 | 18_displacement | A | can a locally built .docx be scored in Google in one slot - the upload | 01:05 |  | landed |  |
| 18_dB-03 | 18_displacement | B | does clamp-to-top move any of the 19 solo documents - engine branch ce | 01:05 |  | landed |  |
| 72WHVVHM1G8J9A44JC9K8F8VZX | txt | A | root-cause the 5 txt-failing documents on a real build - which documen | 02:30 |  | landed |  |
| 0K3CZA5V1E9A5AT051CEY213Z3 | 47_margins | B | root-cause 47_margins: what the check compares, which engine site coul | 02:47 |  | landed |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `22:01` agent deployed: 18_displacement / B - ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run whose beat
- `22:19` attempt 18 on 32_stroke_lines -> kept (1/1 moved)
- `23:37` agent deployed: 18_displacement / A - which of the 19 solo documents fail which clause, and which DocxWriter knob sets
- `23:37` agent deployed: txt / B - root-cause the documents not clean on the .txt half, and say which are checker p
- `23:37` agent landed: 18_displacement / A -> FINDINGS/AGENT-A-18clauses-28NOV-relay.md
- `23:37` agent landed: txt / B -> FINDINGS/AGENT-B-txt-28NOV-relay.md
- `23:50` agent landed: 18_displacement / A -> FINDINGS/18_dA-02-18clauses-28NOV-relay.md
- `23:50` attempt 137 on 18_displacement -> reverted (0/19 moved)
- `00:02` agent deployed: txt / A - root-cause the 5 txt-failing documents on a real build
- `00:02` agent deployed: 17_matched_runs / B - measure which engine txt fix is regression-free
- `00:05` attempt 138 on 18_displacement -> reverted (0/19 moved)
- `00:05` attempt 15 on t12_word_invention -> reverted (0/5 moved)
- `01:46` attempt 139 on 18_displacement -> lead
- `01:47` agent deployed: 18_displacement / A - can a locally built .docx be scored in Google in one slot - the upload s3key blo
- `01:47` agent deployed: 18_displacement / B - does clamp-to-top move any of the 19 solo documents - engine branch census
- `01:47` agent landed: 18_displacement / A -> FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md
- `01:47` agent landed: 18_displacement / B -> FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md
- `02:41` attempt 140 on 18_displacement -> lead
- `02:41` attempt 11 on 00_page_count -> lead
- `02:48` attempt 21 on 47_margins -> lead
- `03:02` attempt 141 on 18_displacement -> lead
<<<<<<< HEAD
- `04:51` attempt 22 on 47_margins -> lead
- `04:51` attempt 142 on 18_displacement -> lead
- `05:10` attempt 23 on 47_margins -> lead
- `05:13` attempt 24 on 47_margins -> lead
=======
- `05:38` attempt 142 on 18_displacement -> kept
>>>>>>> d32a14b (attempt: 18_displacement kept (1 moved))

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
