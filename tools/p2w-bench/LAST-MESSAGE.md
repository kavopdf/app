# P2W Fixer - Run Report

**14 Dec 2026 · slot 15:20 → 16:11 IST · 50 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (53 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (167 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:02 | **reverted** | 0/15 | floored box declared exact: 244 converted, 77/244 document.xml changed, all 84 affected measured in Google against a clean-HEAD control - 19 worse, 17 of those refused that were not, 1 cleared; LO 6->2 from the 09:4 |

## Stage

**Stage A**, and both counts are still above zero, so `[page-count]` was the only row this run could
take. Read live at 09:50Z, from the tools:

| | |
|---|---:|
| **Google refused** (page count, `pagecount.py`) | **15** of 244 |
| **LibreOffice refused** (page count, `pagecount.py`) | **6** of 244 |
| **Google clean** — pass every check offered (`gverify.py --report`) | **13** of 244 |
| **LibreOffice clean** — pass every check offered (`gverify.py --matrix`) | **66** documents, from the 229 that carry a Google pair |
| Pending rows (`pending.py`) | **232** |

Google is the primary number. 13 clean in Google against 66 in LibreOffice is the same split the
corpus has shown all week: the secondary renderer hides what the phone shows.

## Patches in hand, and which landed

**One arm built, measured on both renderers, and NOT landed — refuted by measurement.** The 09:43Z
run ended with "**Land this arm**" for the floored-box-declared-`exact` patch, on six documents.
This run rebuilt it from scratch (engine `a865d75bedf3c122`, 244 of 244 converted in 1.6 min, **77 of
244 `word/document.xml` changed**) and measured **all 84 documents the construct can touch** — the
union of the 17 page-count rows and the 77 changed — in Google, against a **clean-HEAD control build
of the same corpus**.

**19 documents get worse in Google. 17 of them were refused after the arm and were not before.**

| document | source | HEAD | arm |
|---|---:|---:|---:|
| `12_stamp_across_page_break` | 2 | 2 | **4** |
| `78_mixed_english_devanagari_line` | 1 | 1 | **2** |
| `legal-indian-court-03` | 2 | 2 | **3** |
| `script-tamil-01` | 1 | 1 | **2** |
| `350_question_paper`, `353_admit_card`, `382_architecture_diagram`, `eq-fraction-03`, `eq-mixed-06`, `gst-invoice-3line-items`, `newsletter-3col-header-footer`, `payslip-label-left-amount-right`, `table-of-contents-dot-leaders`, `text-held-twice-shadow-text`, `bank-statement-horizontal-rules-only` | 1 | 1 | **2** |
| `legal-pleading-us-01`, `legal-pleading-us-02` | 2 | 2 | **3** |
| `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` | 9 | 12 | **13** |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **1** — the only one cleared |

It buys **four LibreOffice refusals** (6 → 2 on the decisive set, the 09:43Z run's measurement) with
**seventeen Google ones**, and Google is primary. That is the trade the brief forbids in both
directions, so the patch is kept and not landed:
`PATCHES/14DEC-FLOORED-BOX-EXACT-ADDS-17-GOOGLE-REFUSALS.patch`.

The two documents that break are exactly the two the recommendation never measured: `78_mixed` and
`legal-indian-court-03` had **no Google page count in the store at all**, so on six documents the arm
looked like "1 cleared, nothing worse".

**Landed instead (4 things):**

1. **`tools/p2w-bench/gpage-all.py`** — the whole-corpus Google page-count leg. Unique upload name per
   document, the Drive copy deleted after export, a JSONL flushed as each document lands, and a
   wall-clock budget checked *between* documents instead of being killed mid-flight.
2. **`benchmarks/GOOGLE-PAGES.json`** — a Google page count for **all 244** documents, engine-stamped
   `ee5a5b45773ee07f`, 0 unmeasured. The store records a page count only for a *refused* document, so
   before this table there was no baseline for the 229 clean ones — which is how a seventeen-document
   regression stayed invisible.
3. **Three store rows corrected**, by the tool that owns them (`gverify.collect`): `041122` **14 → 12**
   pages, `Prakashan` **19 → 13**, `Account_Opening_Form_Fillable_filled` **14 → 12**. All three
   claimed engine `ee5a5b45773ee07f` and all three were wrong; re-measured three times each,
   deterministic, and the 244-document baseline agrees. The refusals stand, but each surplus is 3
   pages, not 5 and 9.
4. **The handoff's refusal counts** — a hand-written "Google refused 16, LibreOffice refused 7" that
   no tool produces; the tool says **15** and **6**, and the 244-document baseline independently says
   15.

## The measurement wall is gone

Six runs in a row ended "measured, not landed" because the Google leg was quoted at ~50 s a document
— 3.4 hours for the corpus, longer than any slot. Measured this run, per step: upload-from-URL 5.5 s,
copy-to-Doc 3.8 s, export PDF 3.6 s, two deletes 2.7 s — **16.6 s wall for three documents**.

On the whole corpus, at concurrency 12:

    103 documents in 300 s (the call ceiling killed the call; all 103 were kept)
    101 in 255 s        40 in 92 s        = 244 of 244, 0 unmeasured, ~11 minutes

and 67 changed documents in one 169 s call. Any engine change can now have its full-corpus Google
leg inside one slot, which is what `OWNERSHIP.md` 4b has demanded and no run could afford.

## Rows closed

**0 documents became clean this run.** Google stays at 15 refused / 13 clean, LibreOffice at 6
refused; the LibreOffice leg reads 66 documents clean from the 229 that carry a Google pair. The arm would have closed 1 in Google and 4 in LibreOffice and
opened 17, so nothing was landed.

**1 attempt recorded**: `00_page_count`, attempt 52, outcome **reverted**, 0 of 15 moved — the
measurement above, with its patch and its reason. The ledger had the class skipped ("its attempts are
spent"); the attempt is recorded with `--force` because a measurement is not a re-opening of the class.

## What remains

Google 15 refused, LibreOffice 6 refused — Stage A, `[page-count]` only, 232 pending rows behind it.
The next arm on this class cannot be another spacing constant: the floor value is **13 tw** on
`78_mixed`, `legal-indian-court-03` and `script-tamil-01` alike, so the value does not discriminate,
and the construct is mechanically correct — what it lacks is knowledge of whether the *page* has the
room, which is `ctx.autoPage` / `googleLineExcessTw` territory.

Two documents are now known to be 3 pages over, not 5 and 9 (`041122` 12 against 9, `Prakashan` 13
against 10), and `pagecount.py` prints what each surplus page carries.

## The gate

`regress.py --check`: **PASS** — no document worse in both formats, google-safe clean, the debt
ratchet's two movements justified. The `.txt` gate **fails**, and it is not this run's: the same three
documents (`601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled`,
`checkbox-acroform-08`), the same cells, and the same `pass → pass` verdicts the 2026-12-11 21:14
blocker row proved were caused by no diff. `git diff HEAD -- app/` is empty, so the engine in the tree
is HEAD and nothing this run committed is an input to that gate. Cause: its baseline is 07 Dec's while
the engine moved five times since. Not re-recorded — re-baselining without a byte proof that the
`.txt` is unchanged since the baseline's own build is the move the pipeline exists to forbid. Recorded
in `BLOCKERS.md`, not silenced.

## The txt

| | |
|:--|:--|
| Measured | **5.6 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `explA-01` | audit hand-written numbers that disagree with the to | 16:10 | - | - |
| `geneB-02` | rank the next page-count arms from the surplus-page  | 16:10 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 15:20 → 16:11 · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **37.7 min** — from 15:22:20, after `relay: stage A, rebuilding the floored-box-exact arm per the 14 Dec ro` |
| Silences over 2 min | 4 |
| Time with no tool call | **47 min of 50 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Next run

STAGE A is still the only work: **Google refused 15, LibreOffice refused 6** (`pagecount.py`), so
`[page-count]` rows only and no new class. Take `page-count:041122-Account_Opening_Form` or
`300_prescription_rx`: `041122` is now known to be **12 pages against 9**, not 14, and `pagecount.py`
prints what each surplus page carries (p10 143 words, p11 125 words + 142 drawings + 665 images, p12
0 words + 1 drawing).

COMPARE EVERY ARM AGAINST `benchmarks/GOOGLE-PAGES.json`, not against the store's refused rows: the
store holds no page count for a clean document, and that is exactly how a 17-document Google
regression stayed invisible on the last two runs. Refresh it with `gpage-all.py` after every engine
build - **244 documents in about 11 minutes**, resumable, 2.5-2.9 s a document at concurrency 12.

DO NOT RE-DERIVE THE FLOORED-BOX MECHANISM. It is measured and correct (twips vs 240ths of a line);
its scope is the defect. The floor value is 13 tw on the winners and the losers alike, so no constant
discriminates - what the arm lacks is knowledge of whether the *page* has the room, which is
`ctx.autoPage` / `googleLineExcessTw` territory. Read
`FINDINGS/14DEC-THE-FLOORED-EXACT-ARM-ADDS-17-GOOGLE-REFUSALS-MEASURED-ON-ALL-84-RELATED-relay.md`
and the patch is at `PATCHES/14DEC-FLOORED-BOX-EXACT-ADDS-17-GOOGLE-REFUSALS.patch`.

THE `.txt` GATE FAILS ON AN UNCHANGED ENGINE and it is not any run's diff: same three documents, same
cells, same `pass -> pass` verdicts the 2026-12-11 21:14 blocker row proved. Its baseline is 07 Dec's.
Do not re-record it without a `.txt` byte proof against that baseline's own build.
