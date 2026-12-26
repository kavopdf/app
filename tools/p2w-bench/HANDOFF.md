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
| started | 05:01 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE B, refusals google 0 of 244 and libreoffice 0 of 244. Frozen snapshot: 68 frozen, 11 still open (was 12). 26 Dec run closed defect-group-big:header-footer at 10/10 (SKIPPED at limit) with attempt 10: the 0.90 band floor carried to the shave sites BELOW FOOTERGAP (AUTOSCOPE-PAY shaveLastGap, the owed-gap shaveGapThatCanPay, shaveToFit) - attempt 7's cap never bounded them. Variant A (engine 7546cb2ee2858d58, 16 docxml moved): 4 GAINED 44_header_footer (bank-statement-5-pages 43->44, form16-part-b 44->45, mutual-fund-statement 42->43, table-across-page-break-repeated-header 44->45) with 0 page-count change on those 4, but 3 NEW REFUSALS (041122-Account_Opening_Form 12p for 9, Account_Opening_Form_Fillable_filled 13p for 9, itr-computation-with-slab-table 2p for 1) and 382_architecture_diagram 40->39. Variant B (cap AUTOSCOPE-PAY + owed gap only; engine 2493c4306515db81): 2 gained, 0 lost, the same two nine-page forms still refused. Both reverted; engine 108b18688a15b3fc; regress.py --check PASS. Two agent reads landed: (1) the 13 single-page 44 documents fail the check's DROPPED clause (text never reaches Google's export) and footPart() already runs on all 13; (2) the scoped wps:txbx text hoist is the untried arm for defect-group-big:chars-missing (3/10) - FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch still applies cleanly at HEAD, site DocxWriter.java:8804 before 'int id = ctx.shapeSeq++', untried narrowings = the hoistable stamp flag (07DEC:68-73) and single-line/no-fill box (364_EVENT_TICKET 09DEC:136-137), ceiling 33 of 50 box-carriers clear 04 but 0 documents go clean on it alone. NEXT: that scoped hoist on defect-group-big:chars-missing (attempt 4/10).

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 144 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| defeA-07 | defect-group:colour | A | which of the 19 open frozen rows is closest to closable, and what is u | 21:49 | 22:12 | landed | FINDINGS/24DEC-defeA-07-gverB-01-TWO-AGENT-READS-FROZEN-ROW-READINESS-AND-THE-VERDICT-IDENTITY-AUDIT-24DEC-agent.md |
| gverB-01 | gverify:docxml | B | does collect() stamp the bytes it measured, and where else does the re | 21:49 | 22:12 | landed | FINDINGS/24DEC-defeA-07-gverB-01-TWO-AGENT-READS-FROZEN-ROW-READINESS-AND-THE-VERDICT-IDENTITY-AUDIT-24DEC-agent.md |
| defeA-08 | defect-group-big:text-position | A | the 8 refuted attempts and one untried arm (per-face em, cell path onl | 23:43 | 23:12 | running |  |
| defeB-08 | defect-group-big:ledger | B | all 7 attempts were instrument fixes; no corpus patch ever applied; 3  | 23:43 | 23:12 | running |  |
| defeB-01 | defect-group-big:gate | B | is the frozen snapshot count right and are any of the 18 open rows alr | 01:33 | split ledger keys found | landed | FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md |
| defeC-01 | defect-group-big:measurement | C | is the 18_displacement check measuring the right quantity on the 44 on | 01:33 | real defect with a 7-document fringe | running |  |
| defeA-01 | defect-group-big:ledger | A | are the 18 frozen rows' attempt counts keyed correctly - split keys, m | 04:39 |  | landed | two rows mis-keyed: defect-group-big:header-footer split 1+1 (gate reads 1); defect-group-big:margin has no defect-group-big: key (attempt sits under defect-group:margin); stamp no longer split |
| defeA-02 | defect-group-big:chars-missing | A | which of chars-missing/column/field/margin has a concrete untried engi | 04:39 |  | landed | levers named: GAPCAP re-derive (patch no longer applies at DocxWriter.java:395); TXT-P2-RAISED predicate narrowed off math faces; TXT-P3-JUSTIFIED (PdfToWord outlier floor) applies clean; margin class fix = w:lineRule=auto + first-line ink ascent (only hand-edited probes so far) |
| defeA-09 | defect-group-big:ledger | A | does the attempt tally count every attempt a re-keyed group row has ha | 05:17 | 05:00 | landed | FINDINGS/25DEC-defeA-09-THE-ATTEMPT-TALLY-READS-ONE-KEY-OF-A-REKEYED-ROW-25DEC-agent.md |
| defeB-02 | defect-group-big:header-footer | B | is the construct ratchet w:before-any a quality check or a proxy that  | 05:17 | 05:05 | landed | FINDINGS/25DEC-defeB-02-THE-CONSTRUCT-RATCHET-IS-A-PROXY-THAT-IGNORES-THE-VERDICT-25DEC-agent.md |
| defeA-03 | defect-group-big:gate | A | which check each of the 5 arm-loss documents lost, and whether one par | 08:11 | no single discriminator | landed | FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md |
| defeB-03 | defect-group-big:gate | B | why eq-matrix-05 renders 2 Google pages under the arm and whether a na | 08:11 | pitch-scoped arm (hairline <=13 tw) avoids it | landed | FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md |
| defeA-04 | defect-group-big:measurement | A | why does a fresh variant-convert build differ from the product on tabl | 09:48 | _pass_fit restore gate / stale cache key | running |  |
| defeB-04 | defect-group-big:chars-missing | B | what is the one unrefuted engine change in the chars-missing group | 09:48 | gap-cap-alone arm re-derived onto HEAD | running |  |
| measA-01 | measurement | A | is the page-fit decision record committed and does a fresh clone re-de | 12:34 | 06:33 | landed | tools/p2w-bench/FINDINGS/25DEC-MEASUREMENT-ATTEMPT-8-THE-DECISION-RECORD-IS-UNTRACKED-SO-EVERY-CLONE-RE-DERIVES-IT-25DEC-fixer.md |
| textB-01 | textposition | B | what is the one next unrefuted arm for defect-group-big:text-position | 12:34 | 06:33 | landed | tools/p2w-bench/FINDINGS/25DEC-TEXT-POSITION-ATTEMPT-9-THE-PER-FACE-BOX-WITH-THE-PAGE-SUM-CLEARS-THREE-AND-LOSES-ONE-25DEC-fixer.md |
| defeA-10 | defect-group-big:header-footer ratchet audit | A | does google_safe --check refuse the w:before-any rise 69->70 / 62->63  | 18:34 | 18:10 | running |  |
| headB-01 | header-footer cap discriminator | B | is there a Ctx field in the FOOTERGAP block that separates balance-she | 18:34 | 19:55 | running |  |
| headA-01 | header-footer | A | is there a Ctx field in the FOOTERGAP block that separates balance-she | 20:42 | 20:37 | landed | tools/p2w-bench/FINDINGS/25DEC-headA-01-HEADER-FOOTER-CAP-DISCRIMINATOR-pageNo-AND-PINNED-RATIO-25DEC-agent.md |
| gateB-01 | gate | B | is there a document-level property separating the 8 autoflow gainers f | 20:42 | 20:37 | landed | tools/p2w-bench/FINDINGS/25DEC-gateB-01-AUTOFLOW-GAIN-LOSS-SEPARATOR-NONE-IN-THE-RECORD-25DEC-agent.md |
| chargapcap-discriminator-01 | chars-missing | gapcap-discriminator | is there a Ctx field or page property separating the 7 gap-cap gainers | 04:32 | 04:22 | landed | tools/p2w-bench/FINDINGS/26DEC-gapcap-discriminator-agent.md |
| headnext-arm-01 | header-footer | next-arm | is there ONE untried lever left for the 29 documents still failing 44_ | 04:32 | 04:38 | landed | tools/p2w-bench/FINDINGS/26DEC-headerfooter-next-arm-agent.md |
| char44 single-page audit-01 | chars-missing | 44 single-page audit | what fails 44_header_footer on the 13 single-page documents of the 29 | 05:33 | dropped clause, footPart already runs, txbx hoist named | landed | FINDINGS/26DEC-44-HEADER-FOOTER-THE-13-SINGLE-PAGE-DOCS-FAIL-THE-DROPPED-CLAUSE-26DEC-agent.md |
| chartxbx hoist scope-01 | chars-missing | txbx hoist scope | is a scoped wps:txbx text hoist an untried evidence-backed arm | 05:33 | yes - 07DEC patch applies at HEAD, stamp flag + single-line scope untried | landed | FINDINGS/26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-26DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `08:11` agent deployed: defect-group-big:gate / A - which check each of the 5 arm-loss documents lost, and whether one paragraph pro
- `08:11` agent deployed: defect-group-big:gate / B - why eq-matrix-05 renders 2 Google pages under the arm and whether a narrower sco
- `08:11` agent landed: defect-group-big:gate / A -> FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md
- `08:12` agent landed: defect-group-big:gate / B -> FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md
- `08:12` agent landed: defeB-03 /  -> FINDINGS/25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md
- `09:48` agent deployed: defect-group-big:measurement / A - why does a fresh variant-convert build differ from the product on table-across-p
- `09:48` agent deployed: defect-group-big:chars-missing / B - what is the one unrefuted engine change in the chars-missing group
- `12:34` agent deployed: measurement / A - is the page-fit decision record committed and does a fresh clone re-derive it
- `12:34` agent deployed: textposition / B - what is the one next unrefuted arm for defect-group-big:text-position
- `12:34` agent landed: measA-01 /  -> tools/p2w-bench/FINDINGS/25DEC-MEASUREMENT-ATTEMPT-8-THE-DECISION-RECORD-IS-UNTRACKED-SO-EVERY-CLONE-RE-DERIVES-IT-25DEC-fixer.md
- `12:34` agent landed: textB-01 /  -> tools/p2w-bench/FINDINGS/25DEC-TEXT-POSITION-ATTEMPT-9-THE-PER-FACE-BOX-WITH-THE-PAGE-SUM-CLEARS-THREE-AND-LOSES-ONE-25DEC-fixer.md
- `18:34` agent deployed: defect-group-big:header-footer ratchet audit / A - does google_safe --check refuse the w:before-any rise 69->70 / 62->63 and is --m
- `18:34` agent deployed: header-footer cap discriminator / B - is there a Ctx field in the FOOTERGAP block that separates balance-sheet (gain) 
- `20:42` agent deployed: header-footer / A - is there a Ctx field in the FOOTERGAP block that separates balance-sheet-and-pro
- `20:42` agent deployed: gate / B - is there a document-level property separating the 8 autoflow gainers from the 5 
- `20:42` agent landed: header-footer / A -> tools/p2w-bench/FINDINGS/25DEC-headB-01-HEADER-FOOTER-CAP-DISCRIMINATOR-pageNo-AND-PINNED-RATIO-25DEC-agent.md
- `20:42` agent landed: gate / B -> tools/p2w-bench/FINDINGS/25DEC-gateB-01-AUTOFLOW-GAIN-LOSS-SEPARATOR-NONE-IN-THE-RECORD-25DEC-agent.md
- `04:32` agent deployed: chars-missing / gapcap-discriminator - is there a Ctx field or page property separating the 7 gap-cap gainers from its 
- `04:32` agent deployed: header-footer / next-arm - is there ONE untried lever left for the 29 documents still failing 44_header_foo
- `04:32` agent landed: chargapcap-discriminator-01 /  -> tools/p2w-bench/FINDINGS/26DEC-gapcap-discriminator-agent.md
- `04:32` agent landed: headnext-arm-01 /  -> tools/p2w-bench/FINDINGS/26DEC-headerfooter-next-arm-agent.md
- `05:33` agent deployed: chars-missing / 44 single-page audit - what fails 44_header_footer on the 13 single-page documents of the 29
- `05:33` agent deployed: chars-missing / txbx hoist scope - is a scoped wps:txbx text hoist an untried evidence-backed arm
- `05:33` agent landed: chars-missing / 44 single-page audit -> FINDINGS/26DEC-44-HEADER-FOOTER-THE-13-SINGLE-PAGE-DOCS-FAIL-THE-DROPPED-CLAUSE-26DEC-agent.md
- `05:33` agent landed: chars-missing / txbx hoist scope -> FINDINGS/26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-26DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
