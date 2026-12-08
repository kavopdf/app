**08 Dec 2026 · slot 23:11 → running IST · 6 min**

# Fixer run - one patch measured, none landed

## What was in hand, and what landed

| patch | where it came from | measured | landed |
|:--|:--|:--|:--|
| the row rung gated on `rungRepairs()` | this run | 23 better / 6 worse on the current base | no |

Nothing landed on main. The tree carries the HEAD engine, `regress.py --check` passes on it, and the
working tree is clean.

## The attempt

`pending.py` row 1, `regression:10_stamp_as_image`. The change: take the row rung only where
`rungRepairs()` says it repairs, never where it merely has foot room. Measured twice, on two bases,
because origin moved between them.

On base `3a070a009` it moved exactly one document - `price-list-2col-dense-right-aligned` 6.67 -> 2.50 -
with 0 worse. It was committed, the push was rejected because origin had moved, and it survives only as
local branch `save/rung-repairs-2215`: a measurement of a base that no longer exists.

On base `53085d5f3`, which carries the unruled-table type-floor commit, the same patch moves 29
documents: 23 better, 6 worse. Better - `311_fir_police_form` 5.59 -> 0.00, `marksheet-university-consolidated`
27.14 -> 4.48, `mobile-bill` 20.22 -> 6.39, `salary-slip-factory-wages` 35.15 -> 22.65. Worse -
`itr-computation-with-slab-table` 17.08 -> 45.85, `table-inside-two-column-page` 30.72 -> 36.86,
`600_reviewed_invoice_with_annotations` 49.97 -> 52.50, `text-held-twice-shadow-text` 29.15 -> 29.50,
`64_newspaper_uneven_columns_ad_boxes` 3.00 -> 3.46, `77_arabic_rtl_document` 11.57 -> 11.89.

Refused by the no-document-worse rule and reverted. Nothing of it is in the tree.

The honest part: this is the same approach the 20:54 run recorded as its attempt 3, and it measures the
same numbers. I took row 1 without reading `LAST-MESSAGE.md` first and spent a build and two corpus
passes re-deriving a refutation that was already in the repository. That is a process failure and it is
the reason this run has no patch to show.

## The second attempt - the same construct, a different question

The first attempt asked *which rows* the rung should be taken on. The second asked whether the
bucket test `rungRepairs()` is the wrong shape of test, and replaced it with a distance test: take
the rung only where shortening the declaration moves the laid height NEARER the page's own pitch,
whichever `laidTw` bucket either height falls in. The hypothesis was that
`itr-computation-with-slab-table` depends on the rung because `rungRepairs` is false there while the
rung was still landing the row nearer the page.

It is **inert**. Built, converted and scored across the whole corpus: 0 documents moved, 0 better,
0 worse, 64 clean before and after, `RANKING.csv` identical to HEAD. That is a result, not a failed
build - on every row where the rung fires at HEAD, the shortened height is *already* nearer the
measured pitch than the declared one, so a distance test can never remove a rung, and the drift the
rung-off arm shows is not a row-level sign error. Whatever the rung-off arm is paying for, it is not
that the rung moves rows away from their pitch.

Recorded as attempt 3 and reverted; the tree is at HEAD.

## What this run did establish

1. **The rung and the unruled-table type floor interact.** The identical patch moved one document on
   `3a070a009` and 29 on `53085d5f3`. A measurement of a row-level change taken before that commit says
   nothing about the engine after it, which is why two runs measured the same predicate and got
   different answers.
2. **`eq-display-02` is no longer a regression.** It reads 2.35 now, 9.45 at the start of this hour and
   4.35 on 15 Nov. The landed type-floor commit closed it - verified in `RANKING.csv`, not my work.
3. **The rung-off arm's 38/11 split is partly noise.** Four of the 38 "improvers" contain no table at
   all, have a byte-identical `document.xml` in both arms, and still move about 0.35 share5 - the same
   size as two of the three regressions that refused that patch. Recorded with the lists in
   `FINDINGS/2026-12-08-rung-no-discriminator.md`.
4. **The txt gate is red on a clean clone.** `magazine-2col-pullquote-spanning` 29/35 -> 27/35 intact
   rows, identical with my change stashed. Pre-existing, and it needs a .txt slot, not this one.

**The clock in this header is not the run's length.** The run claimed the slot at 22:12 IST and worked
for about 100 minutes; at 23:11 a `git reset --hard` onto origin left the local claim file behind and
the re-claim restarted the slot clock, so `report.py` now measures from 23:11. The 6 min in the Timing
table is that restart, not the work - the two corpus passes, two builds and the subagent round are
behind it.

## Numbers

| | |
|:--|:--|
| .docx became CLEAN this run | **0** |
| .txt became CLEAN this run | **0** |
| attempts recorded | **3** |
| patches in hand | 2 |
| patches landed | 0 |
| rows still pending | 275 |
| run duration | 57 min |

## Subagents

| id | what it answered | stamps |
|:--|:--|:--|
| `10_srung-discriminator-01` | no row property separates the rung's improvers from its worseners, and the arm's noise floor is about 0.35 share5 | deployed 23:09, landed 23:09 - the stamps are 0 min apart because both were written when the record was made; the real run was 25 min |
| `eq-dsuperscript-fold-01` | `5f025c38` added `attachSuperscripts()`, which folds exponents into their host line and loses the raise; ablating it returns `eq-display-02` to 4.35 | deployed 23:09, landed 23:09 - same, 0 min apart; the real run was 8 min |

## What the next run should do

1. Do not retry the `rungRepairs` gate. It was measured twice today and refused twice.
2. `itr-computation-with-slab-table` is the one document between `fixer/fill-retired-08dec` and a clean
   gate, and it is also the worst casualty of the rung. Print that fill's own firing list on it against
   a document the patch helps, and diff the two - the 20:54 run's instruction, still not done.
3. Before fitting any predicate to the rung's 38/11, re-measure the arm with the four table-free
   documents removed. Until then the count is inside the instrument's own noise.

## The txt

| | |
|:--|:--|
| Measured | **57 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 23:11 → running · 6 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 31 |
| Longest silence | **3.8 min** — from 23:13:30, after `p2w.py: scoring Account_Opening_Form_Fillabl (6 in this pass)` |
| Silences over 2 min | 1 |
| Time with no tool call | **3 min of 6 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `#######` |
