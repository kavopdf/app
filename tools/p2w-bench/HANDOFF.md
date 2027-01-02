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
| started | 15:31 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C, class 18_displacement. Google 49 of 244 clean, LibreOffice 81 of 244, page-count refused 0/0 both, snapshot CLEAR. THIS RUN: attempt 123 (139) REVERTED - rungRepairs() asked of every table and only where the runged bucket is nearer the page's pitch (DocxWriter.java:132 and :11516): 30 of 244 docx moved, LibreOffice 81 -> 82 clean (2 up, 0 down: insurance-policy-schedule 46/47 -> 47/47, gst-invoice-with-qr-code 43/47 -> 44/47), Google 0 improved and 1 WORSE (script-tamil-01 40/47 -> 39/47, gained 25_invisible_text). Refused, engine reverted, corpus reconverted at 2b499e4bd64c16df, store restored. THE RUNG IS THE CARRIER OF THE LIBREOFFICE ROW-PITCH SHORTFALL: sub-agent LO18-01 measured that LibreOffice honours the declaration and that the declared row pitch = trHeight/20 + (before[k+1]-before[k])/20 is 17.90 against a source 18.40 on electricity-bill table 1, marksheet-university-consolidated table 1 and salary-slip-corporate table 1 (0.50 pt per row, accumulating). Sub-agent STAMPFAMILY-01: the 7 documents that fail a Google check without 18_displacement are all w:txbxContent (anchored text box) text that Google does not export - 52 of 244 carry a text box with >=1 char, all 52 failing, no docx-visible predicate separates the 9. ALSO MEASURED, NEGATIVE: extending attempt 138's row-0 cell w:before cut from the FIRST table to ANY table admits exactly the same 4 documents (36, 42, 73_marksheet, two-tables-stacked-with-no-gap) - no new document. AND: 8 store records (hand-note-01..04, scan-form-clean-05, scan-form-shadow-06, scan-receipt-07, scan-tilted-08) are queued for re-measure because the corpus build emits an image-only docx (word/document.xml 2578c1fe for six of them) where the store measured an OCR-text docx; all 8 were clean.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the LibreOffice leg is now measured and the rung is its carrier. A rung change that keeps script-tamil-01's 25_invisible_text is the open question - do NOT re-take attempt 123 unchanged. Do NOT extend attempt 138 to other tables (measured: same 4 documents). The 43 solo-18 Google documents have a measured compensation ceiling of 2 of 44 (73_marksheet landed, 303_discharge_summary left).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dlevers-01 | 18_displacement | levers | which of the 44 solo 18_displacement documents each lever (exact-line  | 01:32 | 20:20 | landed | FINDINGS/02JAN-SOLO-18-NEITHER-LEVER-ALONE-CLEARS-ANY-02JAN-agent.md |
| 18_dwline-01 | 18_displacement | wline | does Google honour w:line under lineRule=auto, and can it close the Go | 01:32 | 20:22 | landed | FINDINGS/02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-02JAN-agent.md |
| 18_dA-03 | 18_displacement | A | exact-line family decomposed on bs and table-with-merged-cells to 0.1  | 02:31 | 02:12 | landed | the 8 image-only scan docs pass 41/41 BY SILENCE: source has no text layer, s_runs empty, 18_displacement loop never iterates; 33 of 41 checks have no subject; honest count 41 measured + 8 unjudged |
| 18_dB-03 | 18_displacement | B | CEILING of the exact-line family over the 44 solo docs: removing all t | 02:31 | 02:22 | landed | its pod had no tessdata/tesserocr; corrected on the fixer pod: tesserocr imports, tessdata exists, all 8 have .ocr.json sidecars and the built docx carries 336-494 chars - the silence is the source, not the build |
| 18_drowstair-01-01 | 18_displacement | rowstair-01 | Independently quantify the Google laid-height staircase term on the 44 | 03:13 | a number: documents cleared | landed | staircase excess 449.6pt over 648 rows across 43 docs, ~36% of mean |dy|, but per-row bucket tracking clears 0 of 44; Pearson(excess,med_dy)=0.12 |
| 18_dresid-02-01 | 18_displacement | resid-02 | Find the dominant residual term on the 44 solo-18 docs after the stair | 03:17 | the shape and the top mechanism | landed | residual = constant page offset +5.5pt median + page-foot block (-83 to -192pt); the huge tail is the greedy nearest _match pairing repeated cell text to the wrong row (dy wraps by whole row pitches: 328.3 = 29.3 + 23x13.0) |
| 18_dpage-foot trailing gap-01 | 18_displacement | page-foot trailing gap | whether the engine spends the page-foot gap before the trailing body p | 04:34 | 22:40 | landed | page-foot gap measured: gap is measured right then removed by the FOOTERGAP shave (3614-3672); suppressing it in the foot band moves the foot line -215.5 -> -1.01 pt and clears 1 of 6 in the LibreOffice leg, but only 2 of 196 Google out-runs are negative, so predicted Google clears 0 of 44 |
| 18_dconstant page offset-01 | 18_displacement | constant page offset | where the per-document med_dy of +10..20 pt comes from and whether one | 04:34 | 22:50 | landed | dy_first -2.2..-4.8 pt on all 44 so the offset is acquired below line 1; slope median +0.028 pt/pt; no docx-visible quantity carries it (r with med_dy: pgMar top -0.018, box excess +0.099, sum trHeight -0.190, dy_first -0.129); uniform-shift optimistic ceiling 19 of 44 but no construct |
| 18_dd365-render-01 | 18_displacement | d365-render | measure the REAL Google render of 365_recipe_card and name the term be | 05:35 | 05:20 | landed | FINDINGS/18_d365-render-01-REAL-GOOGLE-RENDER-OF-365-RECIPE-CARD-02JAN-agent.md |
| 18_ddbefore-trheight-01 | 18_displacement | dbefore-trheight | synthetic Google probes: is w:before honoured 1:1, and does w:trHeight | 05:35 | 05:30 | landed | FINDINGS/18_dbefore-trheight-probe-02JAN-agent.md |
| 18_d303-decomp-01 | 18_displacement | 303-decomp | where is the +15 pt shift on 303_discharge_summary acquired, from a re | 06:20 | one named term with the arithmetic | running |  |
| 18_dclean-vs-solo18-01 | 18_displacement | clean-vs-solo18 | what separates the 48 clean documents from the 44 solo-18 in the emitt | 06:20 | a predicate with counts | running |  |
| 18_dtopgap-reserve-01 | 18_displacement | topgap-reserve | is the page-top ascent reserve (pgMar top vs source first baseline) a  | 07:29 | 07:35 | running |  |
| 18_dnorpr-inherit-01 | 18_displacement | norpr-inherit | does a run with no w:rPr in an auto-line paragraph (inherits 11pt docD | 07:30 | 07:55 | running |  |
| 18_ddeclared-vs-source-01 | 18_displacement | declared-vs-source | does the engine's own declared layout already drift from the source PD | 08:46 | 08:52 | landed | FINDINGS/18_ddeclared-vs-source-01-DECLARED-LAYOUT-IS-AT-THE-SOURCE-THE-DRIFT-IS-GOOGLE-ONLY-02JAN-agent.md |
| 18_dtrheight-exact-01 | 18_displacement | trheight-exact | does Google honour w:trHeight hRule=exact, and what row height does it | 08:47 | 09:05 | landed | FINDINGS/18_dtrheight-exact-01-TRHEIGHT-HRULE-EXACT-IS-LAID-AS-ATLEAST-NO-ARM-02JAN-agent.md |
| 18_dvertprof-01 | 18_displacement | vertprof | complete per-run vertical profile of a live Google render on 3 solo-18 | 09:46 | 09:25 | running |  |
| 18_dcompen-01 | 18_displacement | compen | compensation ceiling: how many of the 44 clear if the three measured G | 09:46 | 09:30 | running |  |
| 18_dmarksheetbefore-01 | 18_displacement | marksheetbefore | the exact vertical charge of 73_marksheet's table header row in Google | 10:38 | 05:00 | landed | FINDINGS/18_dmarksheetbefore-01-73-MARKSHEET-HEADER-WBEFORE-200-TO-120-CLEARS-IT-02JAN-agent.md |
| 18_dheaderbefore-01 | 18_displacement | headerbefore | is the table-header cell w:before systematically too large over the 44 | 10:38 | 05:00 | landed | FINDINGS/18_dheaderbefore-01-HEADER-WBEFORE-NOT-SYSTEMATIC-NO-PREDICATE-02JAN-agent.md |
| 18_dLO18-01-01 | 18_displacement | LO18-01 | where the engine's declared layout diverges from the source PDF in Lib | 15:13 | 14:40 | landed | FINDINGS/LO18-01-WHERE-THE-DECLARED-LAYOUT-DIVERGES-IN-LIBREOFFICE-02JAN-agent.md |
| 18_dSTAMPFAMILY-01-01 | 18_displacement | STAMPFAMILY-01 | the mechanism behind the documents that fail a Google check without 18 | 15:13 | 14:40 | landed | FINDINGS/STAMPFAMILY-01-THE-9-DOCS-WITHOUT-18-DISPLACEMENT-02JAN-agent.md |
| 18_dA-01 | 18_displacement | A | are the 8 image-only scan documents a genuine 41/41 clean or do they p | 15:39 | verdict + numbers | running |  |
| 18_dB-01 | 18_displacement | B | why does the scan build carry 0 characters when the pipeline's OCR pat | 15:40 | the missing gate | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `06:20` agent deployed: 18_displacement / clean-vs-solo18 - what separates the 48 clean documents from the 44 solo-18 in the emitted docx
- `07:28` attempt 120 on 18_displacement -> reverted
- `07:29` agent deployed: 18_displacement / topgap-reserve - is the page-top ascent reserve (pgMar top vs source first baseline) a construct 
- `07:30` agent deployed: 18_displacement / norpr-inherit - does a run with no w:rPr in an auto-line paragraph (inherits 11pt docDefaults) o
- `08:19` attempt 120 on 18_displacement -> reverted (0/244 moved)
- `08:46` agent deployed: 18_displacement / declared-vs-source - does the engine's own declared layout already drift from the source PDF on the 4
- `08:47` agent deployed: 18_displacement / trheight-exact - does Google honour w:trHeight hRule=exact, and what row height does it lay
- `08:47` agent landed: 18_displacement / declared-vs-source -> FINDINGS/18_ddeclared-vs-source-01-DECLARED-LAYOUT-IS-AT-THE-SOURCE-THE-DRIFT-IS-GOOGLE-ONLY-02JAN-agent.md
- `08:47` agent landed: 18_displacement / trheight-exact -> FINDINGS/18_dtrheight-exact-01-TRHEIGHT-HRULE-EXACT-IS-LAID-AS-ATLEAST-NO-ARM-02JAN-agent.md
- `09:46` agent deployed: 18_displacement / vertprof - complete per-run vertical profile of a live Google render on 3 solo-18 docs: the
- `09:46` agent deployed: 18_displacement / compen - compensation ceiling: how many of the 44 clear if the three measured Google laws
- `10:21` attempt 122 on 18_displacement -> kept
- `10:38` agent deployed: 18_displacement / marksheetbefore - the exact vertical charge of 73_marksheet's table header row in Google and the o
- `10:38` agent deployed: 18_displacement / headerbefore - is the table-header cell w:before systematically too large over the 44 solo-18 d
- `10:38` agent landed: 18_displacement / marksheetbefore -> FINDINGS/18_dmarksheetbefore-01-73-MARKSHEET-HEADER-WBEFORE-200-TO-120-CLEARS-IT-02JAN-agent.md
- `10:38` agent landed: 18_displacement / headerbefore -> FINDINGS/18_dheaderbefore-01-HEADER-WBEFORE-NOT-SYSTEMATIC-NO-PREDICATE-02JAN-agent.md
- `15:07` attempt 123 on 18_displacement -> reverted (30/43 moved)
- `15:13` agent deployed: 18_displacement / LO18-01 - where the engine's declared layout diverges from the source PDF in LibreOffice (
- `15:13` agent landed: 18_displacement / LO18-01 -> FINDINGS/LO18-01-WHERE-THE-DECLARED-LAYOUT-DIVERGES-IN-LIBREOFFICE-02JAN-agent.md
- `15:13` agent deployed: 18_displacement / STAMPFAMILY-01 - the mechanism behind the documents that fail a Google check without 18_displacem
- `15:13` agent landed: 18_displacement / STAMPFAMILY-01 -> FINDINGS/STAMPFAMILY-01-THE-9-DOCS-WITHOUT-18-DISPLACEMENT-02JAN-agent.md
- `15:39` agent deployed: 18_displacement / A - are the 8 image-only scan documents a genuine 41/41 clean or do they pass by sil
- `15:40` agent deployed: 18_displacement / B - why does the scan build carry 0 characters when the pipeline's OCR path emits 51
- `15:40` agent landed: 18_displacement / A -> the 8 image-only scan docs pass 41/41 BY SILENCE: source has no text layer, s_runs empty, 18_displacement loop never iterates; 33 of 41 checks have no subject; honest count 41 measured + 8 unjudged
- `15:40` agent landed: 18_displacement / B -> its pod had no tessdata/tesserocr; corrected on the fixer pod: tesserocr imports, tessdata exists, all 8 have .ocr.json sidecars and the built docx carries 336-494 chars - the silence is the source, not the build

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
