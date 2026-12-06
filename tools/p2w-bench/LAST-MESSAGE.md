# P2W Fixer - Run Report

**06 Dec 2026 · slot 10:28 → 11:59 IST · 1h 31m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t07_symbol_counts` - taken from the pending list (50 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t07_symbol_counts` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:40 | **lead** | 0/None | TeX CM faces: source side cannot name CMEX10 0x70 (radical). Table built and measured, no document moved, patch reverted |

## Why nothing moved, in this run's own words

> > One attempt, measured, reverted - and the measurement is the run's product.
>
> **The class was chosen on worth, and worth is why it was taken.** `classpick.py --leverage` puts
> `18_displacement` at 52.9 clean documents and `t07_symbol_counts` nowhere near the top, but the
> displacement lever was priced by the last two runs and refused twice: the whole-row rung restores
> 35 documents and costs 5 Google-clean ones, and this run's own sub-agent re-derived that trade from
> the 28 Nov rung0 table (46.58 -> 0.61 on the head document, `-5` clean). A change that makes a
> document worse is not available, so the docx side had nothing to buy in 90 minutes. The .txt side
> did: 13 documents fail, 9 of them on one check, and `.txt` scoring is seconds a document rather
> than a 43-minute corpus pass.
>
> **What the census found is that the .txt is right and the instrument is wrong.** On `eq-inline-01`
> the single "invented" symbol is U+221A. The page draws a square root - rendered at 300 dpi the line
> reads `T = 2π√(m/k)` - the embedded CMEX10 program says `dup 112 /radicalbig put` in cleartext, and
> the writer emits U+221A. `get_text()` reads that same code as the letter "p" and `get_texttrace()`
> returns U+FFFD, so the SOURCE side asserts a character the page never drew and charges the writer
> for one invented symbol plus the word boundaries it broke: `t01` 91.9, `t12` 1 invented word on the
> same document. One defect counted as three checks on five documents.
>
> **The repair was built, measured, and did not fire.** A static `TEX_ENCODING` table read out of the
> six corpus documents' own font programs (90 entries, no new dependency), a `_tex_table()` keyed like
> `_annex_d`, and a wildcard alignment for the glyphs the trace cannot name. Measured after: every
> one of the five documents unchanged, `eq-inline-01` still `source=7 txt=8`. Instrumentation showed
> `tex_by` populated and the face resolving, but the radical's span dropped between the
> `len(stext) != len(chars)` guard and the alignment block - 51 of 946 glyphs reach the mapped branch
> and none carries U+FFFD. The repair is one branch away; it was reverted rather than left in the tree
> as dead code, and the next run has the location.
>
> **What would have made this a landed attempt, said plainly:** the naming had to go BEFORE the length
> guard. That is a 20-minute edit and a 5-minute measurement. It was not reached because the first
> half of the slot went to the two refusals above and to reading the gate, and the second half to
> proving the patch wrong rather than shipping it.
>
> **The gate was not what refused this run.** `regress.py --check` and `measure_gate.py` were read
> first; nothing was committed that needed them to say no. The `.txt` store was re-scored for 20
> documents by `txt_rank.py`'s rotation during the slot and reads 244 scored, 231 clean, 13 failing
> before and after - no verdict moved.

### The run before this one said

> Two attempts, both measured, both refused - and each refusal is a fact the next run can use.
>
> **The whole-row charge was the run's real shot, and it was paid for.** The relay had proved it on 12
> documents and could not afford the corpus pass. This run converted all 244 and scored all 243 on the
> patched engine. The patch does what it promised: price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27,
> 74_balance_sheet 4.80 -> 0.03, eight documents better. But it regresses six, and the two large ones are
> not drift: the HEAD engine, rebuilt and re-scored on this pod, gives marksheet 10.71 and 68_journal 5.29
> exactly - so 10.71 -> 17.93 and 5.29 -> 9.60 belong to the diff. `regress.py --check` refused, and the
> patch has no sub-part to drop, so it was reverted rather than half-landed. The discriminator is already
> in the numbers: both broken documents are cells where the trailing paragraph pushes content past the row
> height, and both fixed ones are not.
>
> **Word placement was closed on both named blockers and still cannot pay.** TXT_CHARW now measures 3.60
> (the glyph-count prescan gave 4.8), the space-glyph trigger fires, and 406's own header lands OF at 27
> and INDIA at 32 where the page drew 27 and 33. displaced_gt3 falls on four of six documents and no
> document's words change. It closes no document because no check charges word position - the same
> finding the relay wrote on 05 Dec - and the change sits in `PdfToWord.textOf`, which `scope.py` maps to
> "both", so it would demand a docx corpus pass for a .txt-only gain.
>
> The pattern is the one the handoff names: the number that decided each attempt was the one printed
> before the change was trusted - TXT_CHARW=3.6000001, OF@27, marksheet HEAD=10.71.
>
>
> The repair this run reached is in the shared glyph -> character path, so `scope.py` puts it in
> **docx** scope, and a docx commit needs a full-corpus re-measure. The census that bounded the
> class finished at 08:20; the 06 Dec finding measured that pass at ~43 minutes and the slot had
> 28. An unmeasured engine change is not landable, so none was made.
>
> `regress.py --check` and `measure_gate.py` were both run first, at 07:52, and both pass - the
> gate is not what refused this run. `regress.py --check` prints PASS (nothing worse in the .txt,
> the table matches engine `ebbffd9f8191d9ca`); `measure_gate.py` prints READY, 243 of 244 scored.
>
> **The U+FFFD class is worth exactly 2 documents, and its premise was wrong.** Every one of the
> 244 converted `.txt` and `.docx` was read and counted: 2 documents carry U+FFFD, 254 characters
> in the `.txt` and 282 in the `.docx`, 127 and 141 each, both the account-opening form pair, both
> already at 8/10 in the `.txt` store. The 03 Dec finding says the writer fails to turn an `fi`
> ligature back into two letters; the source PDF does not declare an `fi` ligature at all. PyMuPDF
> reads that glyph as **U+0124** and the engine writes **U+FFFD** - three answers for one glyph,
> and neither reader is authoritative. Expanding on one side only moves the defect into
> `t01`/`t03`/`t07`, which is what the 03 Dec run measured when it stripped the character. The
> independent evidence is the glyph name in `Effra-Regular`'s embedded font, and this run did not
> extract it. Write-up: `FINDINGS/FFFD-CENSUS-IS-TWO-DOCUMENTS-AND-BOTH-READERS-DISAGREE-06DEC-relay.md`.
>
> **The whole-row-charge patch was re-tested at HEAD and its blast radius refuted.** It still
> applies cleanly and compiles, but it changes `word/document.xml` on **58 of 244** documents, not
> the 12 the 06 Dec finding sampled, and no AFTER score was produced, so "nothing got worse" is
> unmeasured across 58 documents while `benchmarks/RANKING.csv` still holds the pre-patch number.
>
> **The class ledger has no txt in it.** `attempt.py` refused `FFFD_LIGATURE`: the ledger is keyed
> by `benchmarks/DEFECT-CLASSES.md`, built from `RANKING.csv` (docx, 243 of 244). No `.txt` check is
> a class there, so the 13 failing `.txt` documents can never be recorded as an attempt on their own
> class and never reach `classpick.py`'s rotation. This attempt was filed under `04_chars_missing`,
> the Google check the same U+FFFD damages - a misfiling the ledger forced.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `t07_aA-01` | why a U+FFFD span never reaches the alignment block | 11:57 | yes | 1.3 min |
| `t01_aB-01` | are the four Indic .txt failures the writer or the source | 11:58 | yes | 3.5 min |

Both ran inside the turn, so the release gate counted zero and needed `--force`.

## Timing

| | |
|:--|:--|
| Slot window | 10:28 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **6.5 min** — from 10:28:25, after `gaps.py: reading the timeline` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `###########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `relay: TEX_ENCODING patch in verify_txt, measuring`
- `t07_symbol_counts -> lead`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## The agents, and what they landed

Two read-only agents ran inside the turn. Neither is counted by the release gate, and both
returned something the next run can use:

**Agent 1 - the head "regression" is not one.** `table-with-no-header-row` has **one** member,
it is the document itself, and `benchmarks/gverify/table-with-no-header-row.json` records it
**47/47 CLEAN** on this engine. The +45.97 is a `[regression-proxy]`, pending item 40, not
work. Of the 84 share5 regressions, **53 are proxies and 31 are real**. The rung change that
would restore its share5 (`ROW_RUNG_UNDER_TW = 10 -> 0`) restores **35** documents to baseline
and costs **5 Google-clean ones** - it is not landable, and it is the same trade the last two
runs refused. There is **no table-header logic in the engine at all**: `tblHeader` appears
**0** times, `Table.header` is a row-COUNT test, and the displacement is
`pointKey()` rounding 18.40 pt row edges to whole points plus the 350/370 tw rung rendering at
17.48/18.98 pt - **+0.58 pt a row, 5.81 pt by the foot**.

**Agent 2 - the four Indic .txt failures are the source side too.** It rebuilt the engine and
reproduced all four scores exactly (tamil 60.5, malayalam 65.5). In tamil, kannada and
malayalam the .txt character multiset **equals** the page's - 0 missing, 0 extra - and bengali
reads `ছোট` correctly where the source reads `ছছোট`. One to five invented source characters
break t01's lost-word cap at `verify_txt.py:1790-1793`, so every boundary disagreement is
charged. The mechanism is PyMuPDF emitting `/ActualText` **plus** the `/ToUnicode` decode;
`glyph_truth()` never reads `/ActualText`. In-corpus control: `script-telugu-03` carries the
same writer cluster-splits and scores **100.0**.

Together the two agents name **9 of the 13 .txt failures** and both fixes sit on the source side
of one function.

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 51 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
