# P2W Fixer - Run Report

**21 Dec 2026 · slot 04:59 → running IST · 43 min**

## Stage

**Stage B — the pending list.** The two numbers that decide it, read from the tools this run:

| | |
|---|---:|
| Google refused (page count) | **0 of 243** |
| LibreOffice refused (page count) | **0 of 244** |
| Pending rows | **183** |

Refusals are zero on both renderers, so Stage A is closed and nothing new may start until the pending
list prints zero. Row 1 is `regression:14_stamp_chars_positioned_td`; this run took its text arm, the
one the last run named as the arm to build.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Documents clean in LibreOffice | **70** |
| Why the two are side by side | a document clean in LibreOffice and broken in Google is broken — Google is the renderer the user opens |
| Corpus | 244, one exempt (`416_many_tiny_pages`) |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (63 h ago) vs the oldest verdict in the store is a day or more old |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose the text arm of row 1 by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:41 | **reverted** | None/None | attempt 3: built the floating-table construct (w:tblpPr) for upright anchored text — the only construct Google keeps as real text (5 probes: text kept, delta 0.2/0.3 pt; rotation ignored; 2nd table per page stacks). Engine `b39e93d11eba7402`, 26 of 244 .docx moved, 25 carry tblpPr. LibreOffice instrument on all 26: **WORSE 7, BETTER 1, SAME 18** — `Prakashan` 68.08 → 98.71 and 10 → 11 pages, `admit-card` 31.93 → 37.64, `20_numbered_list` 0.02 → 3.75, `69_two_col` 17.71 → 20.16, `353_admit_card` 1.22 → 1.62, `330` 13.18 → 13.38, `eq-matrix-05` 32.78 → 32.85. Reverted under 4d: engine back to `52aee07e3fb0f26f`, corpus restored, `regress.py --check` PASS, debt 170. |

## What this run found, in its own words

**The `04_chars_missing` class is one construct, and this run measured its size.** A `wps:txbx`
inside a `wp:anchor` comes back from Drive as pixels with no text layer, so every character in a
positioned box is missing from Google's export while LibreOffice keeps all of them. Over the store:
**51 of 243** documents carry the construct, **50 of them fail `04_chars_missing`**, and the whole
store has **61** `04` failures — so this one construct is **82 % of the class**. That is why it was
worth a slot.

**The replacement was measured in Google before anything was built.** Five probe documents, one
Drive round trip each (upload → convert to a Google Doc → export PDF → extract text): a floating
table keeps its text as real selectable text in all five, lands within **0.2 pt in x and 0.3 pt in
y** of the requested offset, and keeps colour exactly. Three limits came out of the same five
probes and every one of them was written into the engine as a refusal: Google **ignores**
`w:textDirection` (a rotated cell comes out upright) and LibreOffice 7.4 drops that content
entirely; a **second** floating table on a page has its absolute offset ignored and stacks under the
first (350 pt of x lost); and a floating table that is the last block in the body is **dropped whole
by LibreOffice** unless a paragraph follows it.

**The change was built, and then the renderer the user does not open refuted it.** 26 documents
moved; all 26 measured with the gate's own instrument: **WORSE 7, BETTER 1, SAME 18**. On 18
documents the construct lands the text exactly where the text box had it (18 × 0.00), and on
`newspaper-2col-fullwidth-headline` it is better by 7.72. But `Prakashan` — 352 boxes, 11 pages —
**gains a page**, and a page is the one thing a reader cannot edit around. Under OWNERSHIP 4d that
is not a trade, it is a revert, and it came out in the same run: engine back to
`52aee07e3fb0f26f`, corpus restored from the HEAD build, `regress.py --check` **PASS**, debt **170**
unchanged.

**The Google leg was deliberately not spent on it.** A change already worse on LibreOffice cannot
land however good Google is, and Drive calls are the scarce thing here. The construct is not
refuted in Google — it is refuted as a wholesale swap.

**What the next run should try, in this order.** (1) Widen the cell so a long label cannot wrap: the
box is written `wrap="none"` and a table cell wraps at its own width, which is exactly the drift
`20_numbered_list` (0.02 → 3.75) and `69_two_col` (+2.45) show, and the table's borders are `nil` so
widening it costs nothing visually. (2) Convert only where the page has room below the box — the same
"what the page drew between the row's text and the row's foot" test the rung has now needed for two
runs. Neither could have landed this run: the page regression blocks the change on its own.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 05:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Took |
|:--|:--|--:|--:|
| `regrA-02` | how many documents carry the anchored text box, and how they score in Google | 04:56 | 62 s |
| `regrB-01` | does a floating table keep its text in Google — five variants, five Drive round trips | 04:57 | 490 s |

Both returned before the engine change was written, and the first one is what made the construct
worth building: 51 carriers, 50 failing `04`, 82 % of the class.

## Timing

| | |
|:--|:--|
| Slot window | 04:59 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **9.9 min** — from 05:00:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **26 min of 43 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

**The slot window row above is the tool's, and it understates the run.** Claim at 04:59, this report
at 07:2x: about **2 h 25 m** of wall clock. That is the defect
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` describes — `round.py` restamps
the start when it inherits a record — and it is why every report this pipeline writes claims a
shorter run than the one that happened. It is named here, not fixed here.

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##############` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: cloned, about to claim`
- `read txbx writer, two agents returned: floating table keeps text in Google (delta 0.2/0.3pt), rotation ignored`
- `heartbeat from a run that does not hold fixer: gverify: measuring final 2 documents through Google`

## Next run

**Live stage now: B — the pending list.** Google refused **0 of 243**, LibreOffice refused **0 of
244**, pending **183**. Read from the store by this report, not from HANDOFF.

READ FIRST: `FINDINGS/21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md`
— it carries the five Google probes, the three limits, the 26-document measurement and the two arms
that remain. Do not rebuild the wholesale swap.

NEW TOOL: `tools/p2w-bench/measure-moved.py --from-json <list>` measures only the documents whose
`.docx` bytes moved, with the old `RANKING.csv` row beside the new number and a WORSE/BETTER/SAME
verdict each. `p2w.py` has no subset option and the full corpus is ~28 minutes for a 26-document
change; `grestamp.py --prove` already covers the other 218 by byte proof.

ROW 1 is still `regression:14_stamp_chars_positioned_td` at **3 of 5 attempts**. Its stamp is two
lines at **7 degrees** in a `wps:txbx` inside a `wp:anchor` — Google's export carries that shape as a
raster with no text layer, so `04_chars_missing` and `13_text_colours` cannot be reached by any
construct that preserves the angle. The rung is a separate defect on the same document and the last
run falsified its law (`round(d/15)*15`, ten of ten) and measured that the rung is a general −0.5 pt
row correction 26 documents rest on, so it cannot be corrected alone.
