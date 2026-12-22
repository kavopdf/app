**22 Dec 2026 · slot 05:16 → 06:12 IST · 56 min**

**STAGE B — both refusal counts are zero, so the pending list is the work.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

**Google is the number that matters: 21 of 244 clean. LibreOffice is the second gate: 70 of 244.**
Both on the engine in the tree, 244 of 244 pairs. Neither count moved this run: no document became
clean and none became refused.

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries read18_displacem, readpending-list - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (88 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:22_invoice_four_columns_txtpos` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 05:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 05:16 → 06:12 · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 146 |
| Longest silence | **9.8 min** — from 05:16:54, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 6 |
| Time with no tool call | **27 min of 56 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| build - compiling the engine | **27 min** | `###########` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `######` |
| record - attempt, handoff, class rows | **1 min** | `#` |

## What was done

**Three attempts, every one measured in Google before and after, every one reverted.** The
construct is one idea, tested three ways: a table cell paragraph written `w:before=B w:line=L
w:lineRule="exact"` is laid at `B + L` by Word, by LibreOffice and by this engine's own model, but
Google ignores `exact` and lays `B + r*size`. Setting `L' = r*size` and `B' = (B+L) - L'` makes the
pitch **identical in all three readers** and moves only the split — a Google-side arm that cannot
move LibreOffice, unlike the one-em-constant arms refuted on 16 Dec. `r` is the measured per-face
table (Times New Roman 1.150, Arial 1.150, Liberation Serif 1.152).

| document | median abs(dy) | max abs(dy) | cleared |
|---|---:|---:|---|
| `22_invoice_four_columns_txtpos` (row 1, attempt 5) | 15.40 → **11.23** | 42.50 → **16.48** | no |
| `362_price_list_dense` | 7.70 → **4.64** | 11.10 → **9.47** | no |
| `52_one_cm_margin_wide_body` | 8.00 → **6.17** | 10.30 → **8.10** | no |
| `02_stamp_rotated_15deg_upleft` | 27.90 → **24.45** | 183.60 → **27.56** | no |

A fourth measurement is a clean negative: giving every empty spacer paragraph a run carrying its
own `w:sz` changed the Google export **byte-identically**. Google already honours the paragraph
mark, so the spacer is not the cause and that lead is spent.

**What the four measurements prove is the useful part.** On every document the per-row accumulation
is gone — item rows land on exactly 19.00 pt pitch against a source of 19.00 — and what is left is a
**constant, not a slope**: one placement at the top of each table. On `22_invoice` it is a single
**+9.36 pt step at the first row** (header-to-first-item gap 21.67 pt in the source, 31.03 pt in the
render), carried down unchanged to every out-run below it. This is the "step at the table top" the
20 Dec sub-agent finding named, now measured at its true size on a second document and bounded to
one construct.

## Rows, patches, attempts

* **1 row closed**: `regression:22_invoice_four_columns_txtpos`, pending row 1, **exhausted at 5 of
  5 attempts**. Skipped rows 26 → 27.
* **3 attempts recorded** — 1 `reverted` (0 of 1 moved), 2 `lead`. Attempt 6 (spacerun) was refused
  by the ledger because the row it was measured on had just been exhausted by this same run; its
  result is in the finding and in this message rather than in the ledger.
* **1 patch in hand, none landed.** The cellbox arm is kept at
  `FINDINGS/22DEC-CELLBOX-PITCH-INVARIANT-NOT-LANDED-22DEC-relay.patch`, gated off by default
  (`-Dp2w.cellbox=1`), because it improves four documents and clears none.
* **1 commit landed** (`7664998dc`): the finding, the patch and the attempt records.
* Pending **178 → 178**: 149 closeable by a patch, 0 blocked on a Google measurement, 27 with no
  verdict.

## Verification, not trust

With the gate off the build is **byte-identical**: all 244 documents carry the same
`word/document.xml` hash as the verdict that scored them, and `regress.py --check` reads **PASS**.

Two read-only sub-agents ran in parallel and both returned real findings — and one was tested
against the tools rather than trusted. The pending-list audit reported most rows carrying a
stale verdict by comparing **engine stamps**; `gverify` judges currency on `word/document.xml`, and
row 1's document hashes to exactly the value its verdict was measured on, so the verdict is live.
The same audit confirmed a genuine instrument defect for a later run: `share5` in
`benchmarks/p2w.py` masks pixels below `INK=68` out of **both** numerator and denominator, so a grey
band scores 0.00 whether it is right or missing.

## Run

Claimed at 05:16 IST after recovering a dead claim (started 04:26, 50 minutes without a beat).
Released with `--force` at 06:12 with 178 rows still pending; the reason is in `BLOCKERS.md`.
No engine change landed and no document got worse.
