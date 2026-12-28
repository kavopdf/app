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
| started | 12:04 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE C IS OPEN. snapshot.py: 68 frozen, 0 still open, 132 deferred - CLEAR. Google refused 0 of 244, LibreOffice refused 0 of 244. Google clean 30 of 244, LibreOffice clean 75 of 244, .txt 242 of 244. This slot closed the last frozen row: defect-group-big:field attempt 9 (page-1 ascent box with the first body paragraph excluded, forced exact) and attempt 10 (same box, first paragraph left on HEAD's auto path) were both refused by the page-1 top-gap guard (w:before-first-para 1 vs mark 0) and reverted - the row is 10/10 SKIPPED. Engine 2adf93eb9e144e04 unchanged, corpus 244/244 reconverted, 244 docxml hashes equal to the store, regress PASS, selfcheck 0 broken.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 130 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| coluA-01 | column | A | falsify the n=2 face-group relaxation: does it excuse a column that ge | 11:20 | 10:20 | landed | RISKY, not refuted: the three clearances (301/326/373) are corroborated by the LO control, but at n=2 med=rr[1]=max(r0,r1) makes abs(r0-med)=0 and the predicted edge collapse onto the render's own edge; concrete counterexample shows a 45pt-narrow column clearing. Prescribed the two-pair agreement test (rr[1]-rr[0] <= SUBST_SPREAD, midpoint) which this run adopted. |
| coluB-01 | column | B | next untried arm after attempt 7, and is there any untried engine leve | 11:20 | 11:20 | landed | column next arm: drop the +-10pt y window in _subst_explains pairing (verify_google.py:3138), exact-text pairs at any baseline distance; untried (attempts 5-7 went around the window). font: no lever left - 3 engine-fault docs are the Tf-vs-drawn-size field already reverted twice, 6 are renderer-fault (text inside w:txbxContent dropped by Google). |
| defeA-07 | defect-group-big:column | A | next untried arm after attempt 7 and whether any engine lever is left | 12:45 | 12:10 | landed | tools/p2w-bench/FINDINGS/27DEC-COLUMN-NEXT-ARM-AFTER-ATTEMPT-7-27DEC-agent.md |
| defeB-07 | defect-group-big:table | B | is any remaining table-check failure a provable checker false positive | 12:45 | 12:10 | landed | tools/p2w-bench/FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md |
| clas60page-01-01 | class | 60page-01 | 60_page_border: Google failures are the 47 anchored text boxes (53 cha | 14:07 | 13:25 | running |  |
| clas326slab-01-01 | class | 326slab-01 | where the ruled pass loses the 326 slab lattice: PdfToWord.java:9087 w | 14:07 | 14:10 | running |  |
| fontA-01 | font | A | is the near-half-point glyph size truncated by halfPointsDown and what | 15:51 | Prakashan only: engine holds 15.999756 for a page that drew 16.0 (Tf 21.333008 under 0.75 cm); 1 of 244 docx moves; 10_font_sizes would go common 10 -> 13 of need 12 | running |  |
| coluB-02 | column | B | is the 22-document over leg of 60_text_column_right_edge a true overru | 15:51 | false positive on eq-display-02 (source column edge is a heading, not the column) and 600 (page draws an annotation the text layer lacks); eq-inline-01 is a TRUE overrun; arm: source-side gutter split at max(2.0, 0.5*span size) clears 60 on 2 docs, 0 lost | running |  |
| coluB-03 | column | B | falsify the check-60 source-side gutter split: can it excuse a genuine | 17:53 | read-only audit | landed | FINDINGS/27DEC-coluB-03-CHECK60-GUTTER-SPLIT-FALSIFIED-SOURCE-SELF-PAIR-11-OF-24-27DEC-agent.md |
| fielB-01 | field | B | is there any untried lever left in defect-group-big:field or is the ro | 17:54 | read-only audit | landed | FINDINGS/27DEC-fielB-01-DEFECT-GROUP-BIG-FIELD-HAS-NO-LEVER-ATTEMPT-LIMIT-WORK-27DEC-agent.md |
| gateA-01 | gate | A | what separates the 8 autoflow winners from the 6 losers | 22:03 | 22:0x | running |  |
| gateB-01 | gate | B | what moved on 76_devanagari_table and is there a mechanism gate | 22:03 | 22:0x | running |  |
| defeA-01 | defect-group-big:gate | A | minimal DocxWriter source change making the autoflow construct documen | 22:57 | 17:25 | landed | FINDINGS/27DEC-AGENT-DOCLEVEL-SCOPE-IMPLEMENTATION-READING-27DEC-agent.md |
| defeB-01 | defect-group-big:field | B | does any document fail 51_field_values for a field-specific reason | 22:57 | 17:40 | landed | FINDINGS/27DEC-AGENT-FIELD-ROW-PRESENCE-AUDIT-ZERO-DOCS-FAIL-FOR-A-FIELD-REASON-27DEC-agent.md |
| fielfielC-01-01 | field | fielC-01 | which levers remain for 51_field_values on Account_Opening_Form_Fillab | 03:45 | 28DEC 03:50 | landed | FINDINGS/28DEC-fielC-01-FIELD-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-6-28DEC-agent.md |
| fontfontC-01-01 | font | fontC-01 | which levers remain for 10_font_sizes after attempt 8 | 03:45 | 28DEC 03:50 | landed | FINDINGS/28DEC-fontC-01-FONT-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-8-28DEC-agent.md |
| fielC2-01 | field | C2 | is the widened floor-guard widget scope a defensible next arm | 04:42 | no - guard is a no-op on both one-sheet forms, finding self-contradictory | landed | FINDINGS/28DEC-fielC-02-WIDENED-FLOOR-GUARD-WIDGET-SCOPE-IS-NOT-A-DEFENSIBLE-ARM-28DEC-agent.md |
| fontC2-01 | font | C2 | is any defensible arm left for attempts 9 and 10 | 04:42 | yes - the tblpPr narrowing scoped to three upright docs | landed | FINDINGS/28DEC-fontC-02-ONE-ARM-LEFT-THE-TBLPR-NARROWING-SCOPED-TO-THREE-DOCS-28DEC-agent.md |
| defeA-02 | defect-group-big:field | A | is there a guard-safe page-1 variant and any untried lever for 51_fiel | 08:10 | 08:30 | landed | FINDINGS/28DEC-FIELD-ATTEMPT-8-PAGE-1-SCOPED-ASCENT-BOX-IS-REFUSED-BY-THE-PAGE-1-TOP-GAP-GUARD-28DEC-fixer.md |
| defeB-02 | defect-group-big:field | B | what run becomes 25_invisible_text and is it a checker artifact | 08:10 | 08:30 | landed | FINDINGS/28DEC-FIELD-ATTEMPT-7-THE-ASCENT-BOX-WITHOUT-THE-FOUR-GATES-LOSES-THE-SAME-25-INVISIBLE-TEXT-28DEC-fixer.md |
| defeC-01 | stage-c | C | from benchmarks/gverify/*.json, which failing check has the most docum | 10:12 | 10:20 | landed | FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md |
| defeD-01 | 18_displacement | D | what has been tried on 18_displacement and is there an untried google- | 10:12 | 10:20 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md |
| 04_cA-01 | 04_chars_missing | A | characterise the 61 04_chars_missing failures: overprint vs writer los | 12:24 | 13:10 | landed | FINDINGS/28DEC-04chars-AGENT-CENSUS-61-THE-DEFICIT-IS-OVERPRINT-5-AND-TEXTBOX-49-28DEC-agent.md |
| txtA-01 | txt | A | the two remaining .txt t01_word_accuracy failures: mechanism and wheth | 12:25 | 13:05 | landed | FINDINGS/28DEC-TXT-AGENT-THE-TWO-REMAINING-FAILURES-ARE-MODEL-AND-CAP-28DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `17:54` agent landed: column / B -> FINDINGS/27DEC-coluB-03-CHECK60-GUTTER-SPLIT-FALSIFIED-SOURCE-SELF-PAIR-11-OF-24-27DEC-agent.md
- `17:54` agent landed: field / B -> FINDINGS/27DEC-fieldB-04-DEFECT-GROUP-BIG-FIELD-HAS-NO-LEVER-ATTEMPT-LIMIT-WORK-27DEC-agent.md
- `22:03` agent deployed: gate / A - what separates the 8 autoflow winners from the 6 losers
- `22:03` agent deployed: gate / B - what moved on 76_devanagari_table and is there a mechanism gate
- `22:57` agent deployed: defect-group-big:gate / A - minimal DocxWriter source change making the autoflow construct document-scoped
- `22:57` agent deployed: defect-group-big:field / B - does any document fail 51_field_values for a field-specific reason
- `22:57` agent landed: defect-group-big:gate / A -> FINDINGS/27DEC-AGENT-DOCLEVEL-SCOPE-IMPLEMENTATION-READING-27DEC-agent.md
- `22:57` agent landed: defect-group-big:field / B -> FINDINGS/27DEC-AGENT-FIELD-ROW-PRESENCE-AUDIT-ZERO-DOCS-FAIL-FOR-A-FIELD-REASON-27DEC-agent.md
- `23:07` 27 Dec fixer: gate row closed at 10/10 (reverted). The document-level autoflow scope was built in the engine (DocxWriter: Ctx.autoFlowOff probe + docWithholdsAuto: hairline flow, no multi-row table) and measured on 21 docs: 7 clean, 12 gained, 2 LOST - not landable. Instrument re-applied behind -Dp2w.docScope=1 default OFF and reverted (regress needs an LO re-measure for an inert engine change). field audit: 0 docs fail 51_field_values for a field-specific reason.
- `03:45` agent deployed: field / fielC-01 - which levers remain for 51_field_values on Account_Opening_Form_Fillable_filled
- `03:45` agent deployed: font / fontC-01 - which levers remain for 10_font_sizes after attempt 8
- `03:45` agent landed: field / fielC-01 -> FINDINGS/28DEC-fielC-01-FIELD-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-6-28DEC-agent.md
- `03:45` agent landed: font / fontC-01 -> FINDINGS/28DEC-fontC-01-FONT-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-8-28DEC-agent.md
- `04:42` agent deployed: field / C2 - is the widened floor-guard widget scope a defensible next arm
- `04:42` agent deployed: font / C2 - is any defensible arm left for attempts 9 and 10
- `04:42` agent landed: field / C2 -> FINDINGS/28DEC-fielC-02-WIDENED-FLOOR-GUARD-WIDGET-SCOPE-IS-NOT-A-DEFENSIBLE-ARM-28DEC-agent.md
- `04:42` agent landed: font / C2 -> FINDINGS/28DEC-fontC-02-ONE-ARM-LEFT-THE-TBLPR-NARROWING-SCOPED-TO-THREE-DOCS-28DEC-agent.md
- `08:10` agent deployed: defect-group-big:field / A - is there a guard-safe page-1 variant and any untried lever for 51_field_values a
- `08:10` agent deployed: defect-group-big:field / B - what run becomes 25_invisible_text and is it a checker artifact
- `08:10` 28dec fixer: defect-group-big:field 8/10. Attempt 7 (ascent box on the 9-page form, gates at HEAD) reverted: Google 24/47 -> 23/47, lost 25_invisible_text, med_dy -38.7 -> -10.3. Attempt 8 (box scoped to page 1 only) reverted: Google 24/47 unchanged, med_dy -19.5, but regress.py --check refuses 'w:before-first-para 1 now' (google_safe page-1 top gap). Sub-agent A: the guard-safe variant is to gate the auto argument at DocxWriter.java:6514 and :7555 with !(widgetBox() && ctx.newPage) so the first body paragraph of page 1 keeps HEAD's exact box; it is a strict subset of attempt 8 (0 checks gained) and no other untried lever for 51_field_values exists. Sub-agent B: the 25_invisible_text loss is navy #2A2076 text over the navy #2A2076 logo blocks on page 1 - a real occlusion, not a checker artifact. Engine 2adf93eb9e144e04 unchanged.
- `10:05` 28dec fixer: STAGE B CLOSED - defect-group-big:field attempt 9/10 and 10/10 both REVERTED by the page-1 top-gap guard (w:before-first-para 1); row 10/10 SKIPPED; snapshot CLEAR (68 frozen, 0 open); classpick open -> Stage C. Two sub-agents: Stage C target ranking (18_displacement sole failure on 53 docs, clean 30 -> 83) and 18_displacement lever audit (no untried google-safe lever). Google clean 30, LO 75, txt 242, refused 0/0, engine 2adf93eb9e144e04.
- `12:24` agent deployed: 04_chars_missing / A - characterise the 61 04_chars_missing failures: overprint vs writer loss, and whe
- `12:25` agent deployed: txt / A - the two remaining .txt t01_word_accuracy failures: mechanism and whether a narro
- `12:25` agent landed: 04_chars_missing / A -> FINDINGS/28DEC-04chars-AGENT-CENSUS-61-THE-DEFICIT-IS-OVERPRINT-5-AND-TEXTBOX-49-28DEC-agent.md
- `12:25` agent landed: txt / A -> FINDINGS/28DEC-TXT-AGENT-THE-TWO-REMAINING-FAILURES-ARE-MODEL-AND-CAP-28DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
