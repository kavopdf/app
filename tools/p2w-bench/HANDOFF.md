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
| started | 03:08 |
| ended | 03:10 |
| how it ended | forced |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> STAGE A is still the only work: Google refused 16, LibreOffice refused 7, Google clean 13 of 244, LibreOffice clean 66 of 228. DO NOT RE-TRY THE atLeast ARM AS A PAGE-WIDE DEFAULT. It was run through the full-corpus ink gate on 13 Dec and refused: 153 of 244 bodies differ from HEAD and rank.py returns REGRESSION 19 documents worse (script-devanagari-heavy-08 1.69 -> 47.62 - the identical number the descriptor-guarded arm produced, so the per-family reader-height table is NOT the missing piece; it is already in that patch and changes nothing). Read FINDINGS/THE-ATLEAST-ARM-MEASURED-ON-THE-INK-GATE-19-WORSE-AND-ITS-PAGE-FIRST-LEAD-IS-DEAD-13DEC-relay.md before touching the class. The mechanism is measured: under lineRule=atLeast LibreOffice puts the baseline the face's descent ABOVE the bottom of its advance, so a box of the drawn pitch advances by the pitch but places the page 6.7 pt high - one offset per page, not per line, so the pitch is right and only the page's first line is wrong. The arm's own page-first lead is dead code (ctx.newPage is cleared 77 lines before the spacing() call that reads it, so it fired on 0 of 153 documents) and its formula is wrong (0.2 x pitch where the quantity to return is 0.4 x naturalEm(face) x size). Both are fixed in FINDINGS/patches/atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch (228 lines, applies to a8562a56b, builds) - with them the arm is still 19 worse, so it was not landed. NEXT ATTEMPT, in order: give the construct a page-first signal true on BOTH flow paths (DocxWriter.java:5595 and :6522) and check it on script-devanagari-heavy-08 ALONE - render the arm's .docx and HEAD's and diff every line's y; the first line must land within 0.5 pt - before any corpus build. If that offset does not go to zero, the flow line box is not this class's lever and the work is the row/cell content box. ALSO CLOSED BY MEASUREMENT, do not build it: the 'partial payment' band-gap arm (bus-timetable band gap 414 twips against 4224 owed, price-list-right-aligned 1898 against 6128 - 10% and 31%). CORPUS: python3 tools/p2w-bench/corpus-convert.py --force -j 4 converts all 244 in 1.5 minutes; score-slice.py --budget 240 then rank.py gives the ink verdict. That is a full corpus build plus a verdict in about 6 minutes, and it is how this arm was measured.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| pageLO-trHeight-probe-01 | page-count:341_shipping_manifest | LO-trHeight-probe | LibreOffice side of the trHeight probe: does hRule=exact clip a row de | 04:25 | 04:06 | running |  |
| pagepage-fit-1-18em-spec-01 | page-count:300_prescription_rx | page-fit-1-18em-spec | Read DocxWriter's page-fit model and produce a line-numbered spec for  | 04:25 | 04:05 | running |  |
| rewrA-01 | rewrite-reserve | A | why a rewritten page's Google excess is dropped and which gap can pay  | 10:12 | 09:40 | running |  |
| lo-rB-01 | lo-refusals | B | the fit test charges the XML, not the reader: lineRule=auto and hRule= | 10:12 | 10:20 | running |  |
| pageA-02 | page-count | A | reconstruct the reverted one-sheet auto arm's exact engine diff and th | 16:54 | 16:22 | running |  |
| pageA-03 | page-count | A | what exactly is the rewrite-abandon guard's condition and what makes i | 03:18 | the exact file, function and lines, and a replacement condition that separates the 2 winners from the 11 losers | running |  |
| pageB-01 | page-count | B | is the proposed guard patch sound - accumulator complete, arithmetic i | 03:18 | a verdict with file:line evidence and the single most dangerous thing about it | running |  |
| row--01 | row-height spec: trHeight is written before the cells; buffer one row |  |  | 06:08 |  | running |  |
| pageA-04 | page-count | A | row-height spec: trHeight is written before the cells that decide it;  | 06:09 | 06:15 | running |  |
| pageB-02 | page-count | B | next-run decision tree with the stop/go line for each cheap measuremen | 06:09 | 06:16 | running |  |
| pageplus-one-cause-01 | page-count | plus-one-cause | what is the last block element and the page height budget on the 13 Go | 08:30 | 08:19 | running |  |
| pageattempt-ledger-01 | page-count | attempt-ledger | what has already been tried on the page-count class and what was refut | 08:30 | 08:19 | running |  |
| explA-03 | explore | A | which of the 16 page-count refusals the mechanism map calls PIN and EX | 10:39 | 09:15 | running |  |
| geneB-01 | general-purpose | B | a verified patch to round.py so a run's clock is its own claim and a d | 10:39 | 09:15 | running |  |
| lineA-01 | line-box | A | Google's real line advance per face - r is 1.555 on Devanagari, and Go | 13:38 | 13:50 | running |  |
| plusA-01 | plus-three | A | byte bisection of the 9/10-page forms - the group is +1 in LO, a 196 p | 13:38 | 14:05 | running |  |
| pageA-05 | page-count:300_prescription_rx | A | byte-level census of all 16 Google-refused documents: what each body c | 16:50 | 16:31 | running |  |
| pageB-03 | page-count:300_prescription_rx | B | Drive render of all 16 refused documents through gpage.py to confirm t | 16:50 | 16:37 | running |  |
| 00_ppage-count band geometry: why four documents are refused on BOTH renderers-01 | 00_page_count | page-count band geometry: why four documents are refused on BOTH renderers | completed | 21:53 | 21:26 | running |  |
| 00_pverify the lineRule=atLeast patch with a reader-line-height guard-01 | 00_page_count | verify the lineRule=atLeast patch with a reader-line-height guard | partial | 22:16 | 21:59 | running |  |
| 00_pLibreOffice refusal root causes-01 | 00_page_count | LibreOffice refusal root causes | Which engine lever clears each of the 7 LibreOffice page-count refusal | 01:10 | measured table: 3 share the floored-line-box mechanism, 4 are three singletons (two account forms = font-size carry, newsletter = foot band, newspaper = band-row top model) | running |  |
| 00_pAccount form page surplus-01 | 00_page_count | Account form page surplus | Is the 1 pt font-size carry the cause of the 12-Google/10-LO page surp | 01:20 | refuted: the 1 pt carry is real but suppresses pages (10 at 1 pt, 12 at 6 pt, 19 at style sizes); the surplus page is a 24-row table with w:ind left 9452/4610 inside a 532 pt cell. General rule proposed: w:sz = max(drawn point size, Tf operand), fires on 2 of 244, closes no refusal | running |  |
| pageA-01 | page-count | A | inventory the 16 Google page-count refusals, their mechanism, and the  | 03:09 | 02:20 | running |  |
| pageA-06 | page-count | A | audit FINDINGS/patches - which apply, which already landed, which are  | 03:09 | 02:22 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `10:11` attempt 32 on 00_page_count -> reverted (4/16 moved)
- `10:38` attempt 33 on 00_page_count -> reverted (4/16 moved)
- `10:39` agent deployed: explore / A - which of the 16 page-count refusals the mechanism map calls PIN and EXTRA, with 
- `10:39` agent deployed: general-purpose / B - a verified patch to round.py so a run's clock is its own claim and a dead claim 
- `12:32` attempt 5 on page-count:041122-Account_Opening_Form -> reverted (0/30 moved)
- `12:38` attempt 3 on page-count:401_trifold_brochure -> reverted (0/2 moved)
- `12:42` attempt 1 on page-count:330_cad_drawing_sheet -> reverted (0/1 moved)
- `12:45` attempt 3 on page-count:Account_Opening_Form_Fillable_filled -> reverted (0/2 moved)
- `13:38` agent deployed: line-box / A - Google's real line advance per face - r is 1.555 on Devanagari, and Google disca
- `13:38` agent deployed: plus-three / A - byte bisection of the 9/10-page forms - the group is +1 in LO, a 196 pt table in
- `15:28` attempt 1 on page-count:newsletter-3col-header-footer -> reverted
- `16:49` attempt 4 on page-count:300_prescription_rx -> reverted
- `16:50` agent deployed: page-count:300_prescription_rx / A - byte-level census of all 16 Google-refused documents: what each body carries aft
- `16:50` agent deployed: page-count:300_prescription_rx / B - Drive render of all 16 refused documents through gpage.py to confirm the page co
- `16:57` attempt 5 on page-count:300_prescription_rx -> reverted
- `16:57` attempt 3 on page-count:newsletter-3col-header-footer -> reverted
- `17:04` attempt 4 on page-count:newsletter-3col-header-footer -> reverted
- `21:53` agent deployed: 00_page_count / page-count band geometry: why four documents are refused on BOTH renderers - completed
- `22:16` agent deployed: 00_page_count / verify the lineRule=atLeast patch with a reader-line-height guard - partial
- `01:09` attempt 36 on 00_page_count -> reverted
- `01:09` attempt 37 on 00_page_count -> reverted
- `01:10` agent deployed: 00_page_count / LibreOffice refusal root causes - Which engine lever clears each of the 7 LibreOffice page-count refusals, and whi
- `01:20` agent deployed: 00_page_count / Account form page surplus - Is the 1 pt font-size carry the cause of the 12-Google/10-LO page surplus on the
- `03:09` agent deployed: page-count / A - inventory the 16 Google page-count refusals, their mechanism, and the two BAND d
- `03:09` agent deployed: page-count / A - audit FINDINGS/patches - which apply, which already landed, which are refuted; q

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
