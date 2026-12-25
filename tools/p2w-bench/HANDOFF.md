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
| started | 04:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE B (refusals google 0 of 244, libreoffice 0 of 244). Frozen snapshot: 68 frozen, 20 still open, 1 undecided (defect-group:header-footer) - that undecided row now has attempt 1 (24 Dec, reverted) and is decided. 24 Dec run: header-footer attempt 1 measured the FOOTERGAP shave in Google on balance-sheet-and-profit-loss - the shave gives cellGrowTw=4000 tw out of the foot band gap and Google lays the foot at 635.8 instead of 811.4 (frac 0.75), 4 band lines lost, 44_header_footer FAIL while the page count is 2. Byte arms through Drive: shave removed -> 3 pages REFUSED; page 1 capped to 940 tw + page 2 unshaved -> 2 pages, 44 PASS. Engine band cap (gaveTw capped at footBottomPt - 0.90*pageBudgetTw) built, 244 converted, 31 docx changed, balance-sheet measured: page 1 foot 782.0 in band (2 lines CLEARED), page 2 foot 740.7 frac 0.879 (2 lines still lost) - because ctx.footBottomPt is 816.46625 on BOTH pages while Google lays the continuation page 17 pt higher. Reverted (does not close the row, 31 docs on an unmeasured engine, regress refuses); corpus reconverted at HEAD f909929be1cbc03c, regress.py --check PASS. NEXT: the same cap plus a continuation-page top-gap term; FINDINGS/defect-group:header-footer-24DEC-THE-SHAVE-LIFTS-THE-FOOT-OUT-OF-THE-BAND-24DEC-fixer.md. Also measured: 58_header_rule_footer_rule's 44 failure is a DIFFERENT mechanism (page-2 footer 36 pt high from the dropped page-top gap, not the shave).

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 146 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| defeA-06 | defect-group-big:annotation | A | is there a landable candidate left in the annotation group | 17:31 | no landable candidate: .txt side and markup ink already in the tree | running |  |
| defeB-07 | defect-group-big:ledger | B | independent verification of the checks_stamp claim | 17:31 | claim TRUE: 28 of 28 clean carry the current stamp | running |  |
| txt-A-01 | txt-structure | A | is the .txt row-integrity metric structurally in conflict with any two | 19:39 | 10:05 | landed | FINDINGS/24DEC-AGENT-T16-ROW-INTEGRITY-IS-NOT-IN-CONFLICT-WITH-COLUMN-MAJOR-24DEC-agent.md |
| fielA-01 | field | A | is there a landable change in defect-group-big:field that clears a Goo | 19:40 | 10:05 | landed | FINDINGS/24DEC-AGENT-FIELD-GROUP-OWNS-NO-GOOGLE-CHECK-24DEC-agent.md |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `04:39` agent deployed: defect-group-big:ledger / A - are the 18 frozen rows' attempt counts keyed correctly - split keys, missing key
- `04:39` agent deployed: defect-group-big:chars-missing / A - which of chars-missing/column/field/margin has a concrete untried engine lever i
- `04:39` agent landed: defect-group-big:ledger / A -> two rows mis-keyed: defect-group-big:header-footer split 1+1 (gate reads 1); defect-group-big:margin has no defect-group-big: key (attempt sits under defect-group:margin); stamp no longer split
- `04:39` agent landed: defect-group-big:chars-missing / A -> levers named: GAPCAP re-derive (patch no longer applies at DocxWriter.java:395); TXT-P2-RAISED predicate narrowed off math faces; TXT-P3-JUSTIFIED (PdfToWord outlier floor) applies clean; margin class fix = w:lineRule=auto + first-line ink ascent (only hand-edited probes so far)
- `05:17` agent deployed: defect-group-big:ledger / A - does the attempt tally count every attempt a re-keyed group row has had, or are 
- `05:17` agent deployed: defect-group-big:header-footer / B - is the construct ratchet w:before-any a quality check or a proxy that ignores th
- `05:17` agent landed: defect-group-big:ledger / A -> FINDINGS/25DEC-defeA-09-THE-ATTEMPT-TALLY-READS-ONE-KEY-OF-A-REKEYED-ROW-25DEC-agent.md
- `05:17` agent landed: defect-group-big:header-footer / B -> FINDINGS/25DEC-defeB-02-THE-CONSTRUCT-RATCHET-IS-A-PROXY-THAT-IGNORES-THE-VERDICT-25DEC-agent.md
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
