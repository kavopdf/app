# P2W Fixer - Run Report

**20 Dec 2026 · slot 16:03 -> running IST · the fixer cron, agent Onyx-Node**

## Stage, and the two numbers that decide it

**STAGE B - pending zero.** Nothing new starts.

| | |
|---|---:|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| **Documents clean in Google - every check offered** | **21 of 244** |
| Documents clean in LibreOffice - every check offered | 70 of 244 |
| Pending rows | **184** - 159 closeable by a patch, 25 with no verdict |

Google is primary and it is the number that matters; the LibreOffice count is the second gate and is
quoted beside it, never alone. Both refusal counts read zero, so Stage A is done and Stage B is the
work: `classpick.py` refuses every new class while `pending.py` has rows, and it refused this run too.

## What landed - two patches, both measured

**1. `pending.py` could not see 235 of the 244 verdicts.** It answered "is this Google verdict
current" three times, three ways, in one file: the `open` catch-all and the summary each compared the
record's `engine` STRING with the tree's engine hash, and the regression rows asked nothing at all. A
string compare can see only the 8 records that carry the tree's engine stamp; `gverify._record_current`
also accepts a record whose `word/document.xml` is the hash this build emits - a byte proof - and on
that proof reads the same store as 244 of 244 current. So `gverify --report` said "243 of 243 current"
while `pending.py` said "0 closeable, 137 with no verdict", about one directory.

One rule now, in one place, taken from the tool that owns it:

| | before | after |
|---|---:|---:|
| PENDING | 137 | **184** |
| closeable by a patch | 0 | **159** |
| with no verdict | 137 | **25** |

The total went up and that is the point: the `open` branch dropped a document on `share5 <= 1.0`
whenever it believed Google had never seen it, so **47 documents Google fails were in no row at all**.
The closeable count 0 -> 159 is the number that changes what a run does - it is the first time since
the store moved engine that the list could name a row a patch can close.

**2. The one genuinely stale Google record, re-measured.** `gverify --report` read 243 of 244 current:
`very-long-single-column-table` carried `docxml 1ac641e8` while this build emits `2dde22b3`, so its
verdict described bytes the tree no longer writes. Re-built through `probe-docx.sh` (byte-identical to
the shipped `out/` bytes), exported and collected: 45/47, failing 18_displacement and 44_header_footer.
`gverify --report` now reads **google 244 of 244 current, libreoffice 244 of 244 current, 0 refused**.

## The row I worked, and why it did not close

Row 1, `regression:table-across-page-break-repeated-header`, attempt **2 of 5**. Its recorded blocker
is that the page-fit post-pass must stay, because undoing it costs `59_shape_anchor` while buying
31.86 of pixel score. This run built the un-fitted bytes and reproduced that in Google exactly:
**44/47, failing 18, 44, 59**.

Then one general rule - floor every `w:lineRule="exact"` box at the run's natural 1.2 em box and take
0.8 of the increase back out of `w:before`, which holds LibreOffice's baseline constant to a twip:

| bytes | share5 | Google |
|---|---:|---|
| raw engine | 2.01 | 44/47, 59 FAIL |
| raw engine + the repair | **2.01** | **45/47, 59 PASS** |
| shipped (page-fit) | 32.40 | 45/47 |

Identical pixel score before and after is the LibreOffice-neutrality proof, measured. On this document
the repair is strictly better than the fit. Five more documents that fail 59 were probed: 1 gained it,
4 unchanged, **0 lost a check, 0 changed page count**.

**Not landed, on purpose.** The rule rewrites `word/document.xml` on **193 of 244 documents** and
OWNERSHIP 4d needs all of them. A second agent rendered 18 of them (14 of the heaviest, 4 controls)
through `soffice` before and after: on its substituted build two Account Opening Forms went 9 -> 10
pages, and both were then re-verified on this pod's HEAD build and hold at **9 -> 9 against a source
of 9**. So the bound on HEAD is **18 measured, 0 page-count changes** - and 18 is still not 193, while
the two movers prove the failure mode is reachable. It ships as an idempotent post-pass with the
rollout order written down instead.

### How narrow the arm is - eight documents, not one

The repair was probed on eight documents in Google. **2 gained `59_shape_anchor`**
(`table-across-page-break-repeated-header`, `342_packing_list`), **6 came back check-for-check
identical**, and **none of the 8 lost a check**. Three of the six were probed on the hypothesis that
the line-box construct was their defect - `06_rect_paid_stamp_red_transparent`,
`80_gstin_pan_cin_ifsc_table` and row 1's own document - and two of those were unchanged. So this is a
narrow lever, not a corpus-wide one: at this rate it buys about a quarter of the 77 documents that
fail 59, in exchange for re-measuring every document whose bytes move. Worth taking; not the change
that reaches 243.

### Row 2, and why it is not the same document

`regression:06_rect_paid_stamp_red_transparent`, 37/42. The same repair was applied to it as the one
that carries row 1 - 84 paragraphs rewritten, row-slack guarded - and re-rendered: **37/42, failing
the same five checks, check for check**. The construct does not carry this document, so the row is not
one patch away. Its own numbers say where it is instead: 101 of the 108 runs it matched out on one page, the worst
159.9 pt from its baseline against a tolerance 57.09 pt over, on a page that also fails
`35_rotation` and `13_text_colours` - a rotated stamp drawn as text, and a page-level reflow, not a
line-box offset.

## Rows, attempts, and what remains

| | |
|---|---:|
| Rows closed | **0** |
| Attempts recorded | **4** - row 1 attempts 2 and 3, row 2 and row 3 attempt 2 |
| Patches landed | **2** |
| Patches proven and not landed | **1** - `postpass-cellbox-natural.py` |
| Pending after this run | **184** (159 closeable, 25 no verdict) |
| Corpus clean in Google | **21 of 244**; the target is 243 |

`regress.py --check` printed **PASS** on the full corpus before each of the two commits - debt ratchet
unchanged at 170, no document worse in either format, `google-safe` clean.

## What the next run should take

Row 1 is one measurement away from closing: re-measure the 193 affected documents in Google, wire
`postpass-cellbox-natural.py` into `postpass.py` before `_page_fit`, then drop the entry in
`page-fit-restore-cost.json`. The other 183 rows are now visible for the first time - 159 of them a
patch can close, and 216 of 243 documents still fail `18_displacement`, which is the corpus's biggest
single check and now the one the rotation names.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 14:51** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 16:03 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **12.6 min** — from 16:24:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **30 min of 37 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **5 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `row1 attempt2: probing raw engine bytes in Google to isolate the 59_shape_anchor run`
- `row1 attempt 3 recorded: row-slack guard, page counts hold, 59 clears`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 185. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 185 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
