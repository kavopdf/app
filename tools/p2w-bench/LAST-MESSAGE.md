# 11 Dec 2026 — fixer, slot 17:59 → 19:02 IST · STAGE A · one gate defect fixed and landed, three page-count arms measured and refused, and the probe that proves the line box cannot pay a refusal

## Which stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so nothing but `[page-count]` may be taken.

| | count | tool |
|:--|--:|:--|
| **Google refusals** (primary) | **26** of 244 | `gverify.py --report` |
| **LibreOffice refusals** (secondary) | **8** of 244 | `benchmarks/gverify-lo/*.json`, `status == page_count_refused` |

```
gverify.py --report : 244 verified | 13 pass every check offered | 205 fail at least one | 26 refused
                      every record on engine 318146e030145fdf - the engine in the tree
gverify.py --matrix : LibreOffice 64 pass every check offered (218 pairs)
                      Google Docs 13 pass every check offered (the same 218 pairs)
pending.py          : PENDING (252) - 206 closeable by a patch, 44 blocked on a Google measurement
classpick.py        : PENDING FIRST: 56 item(s) - nothing new starts while that list has rows
```

Google is the truth and LibreOffice is the proxy. **Both numbers are unchanged from the run before
this one (26 / 8).** No document became clean today; what changed is that one whole class of false
refusal is out of the gate, and the line-box avenue is now closed with a measurement instead of an
opinion.

## What landed

**One commit: `17345c576` — "gate: a document whose .docx content did not move cannot be a
regression — and the changed-list now carries the engine that made it".**

`regress.py` was refusing real engine work on documents whose `.docx` zip entries were byte-identical
between the HEAD build and the arm's build. The relay recorded it on 11 Dec with four documents and a
`diff -rq` that printed nothing. The artefact that would have said so — `benchmarks/DOCX-CHANGED.json`
— was from 29 Nov and carried no engine stamp, so the gate could not use it and there was no rule.

Three files changed:

* `docx-content-changed.py --write` stamps the list with the engine that made the **build** (read
  from `p2w/.stamp`, not from the tree, so a stale build cannot be stamped with a new engine's hash),
  refuses a build whose engine is not the tree's, and refuses an all-unchanged list;
* `regress.py` excuses a document from the two **table** clauses only when the build says its content
  hash did not move, prints every such row as `UNCHANGED-BYTES` with both numbers, and disables the
  rule with a printed reason when the list has no stamp or another engine's stamp. **A new Google
  refusal is never excused;**
* `benchmarks/DOCX-CHANGED.json` written honestly for this commit (engine unchanged, 0 of 244 moved).

Falsified both ways before it was trusted: the 29 Nov file already in the tree is refused as unusable
and the gate behaves exactly as before; and both arms measured today were refused on **24** and **38**
documents that *are* in their own changed lists, so the rule rescued no real regression.

## What was attempted, and what each attempt measured

Three arms of one construct: the cell line box. Google Docs does not implement
`lineRule="exact"` and lays the run's own 1.30 em box, so a table page is charged
`before + 1.30 em` per line where the engine wrote `before + 0.069 em`.

| arm | `before'` | engine | `rank.py` on the full corpus | verdict |
|:--|:--|:--|:--|:--|
| 1 — as first written | `before + line − natural` | `932ff8e1c888addc` | **REGRESSION: 24 worse** | REFUTED |
| 2 — fixed descent 0.236 | `before + max(0,line−d) − natural + d` | `6acb035943ed34f3` | **REGRESSION: 38 worse** | REFUTED |
| 3 — `LINE_BASE` neutral | `before + 0.8·(line − natural)` | `a333fc28d0ffa0f5` | **REGRESSION: 50 worse** | REFUTED |

Each was built, converted 244/244, scored 243/243, and compared against HEAD. Arm 2's worst rows are
all non-Latin faces (script-bengali-02 2.84 → 83.10, script-telugu-03 3.67 → 74.67) — a descent is a
property of the face, not a constant, which is the same defect that made `9f299c3cd` unlandable and
got it reverted at `d54dcf12b`.

**Arm 1 was also measured in Google, live through Drive, on 13 of the 26 refused documents:**

```
370_offer_letter                  source 1 page, 2 at HEAD -> 1   CLEARED
price-list-right-aligned-amounts  source 1 page, 2 at HEAD -> 1   CLEARED
script-devanagari-heavy-08        source 1 page, 2 at HEAD -> 1   CLEARED
52_one_cm_margin_wide_body        source 1 page, 2 at HEAD -> 1   CLEARED
payslip-label-left-amount-right   source 1 page, 2 at HEAD -> 1   CLEARED
041122-Account_Opening_Form       9 -> 12 (was 13)                better, still refused
Prakashan_Print_Fidelity_Handbook 10 -> 12 (was 15)               better, still refused
320_balance_sheet_statutory, itr-computation-with-slab-table, 360_restaurant_menu,
401_trifold_brochure, newsletter-3col-header-footer                still 2
```

**Five refusals from thirteen sampled** — the largest single-build leverage measured in this
repository. None of it could land, because the same change moves the LibreOffice corpus, and the
user's rule is that no document gets worse.

## The probe that explains why, and closes the avenue

Fifteen one-paragraph `.docx`, an 8 pt run, `lineRule="exact"`, `w:before` and `w:line` swept
independently, rendered through `soffice`, baselines read with PyMuPDF.
`tools/p2w-bench/probe-exact-line.py` reproduces it in one command.

    pitch          = before + line              at every height, including 0.05 pt boxes
    first baseline = before + 0.8 * line        LINE_BASE, no clamp anywhere

Google charges `before + 1.30 em`. Keeping LibreOffice's pitch needs `before' + natural = before +
line`; keeping its first baseline needs `before' + 0.8·natural = before + 0.8·line`. Subtracting
gives `natural = line` — the case that needed no fixing. **There is no `(before', line')` that
lowers Google's charge and leaves LibreOffice where it was.** A single spacing pair cannot produce
two pitches, and the saving Google needs is exactly the pitch LibreOffice is already paying.

That is a negative result, and it is worth more than another arm: it says the page-count class has
to be paid by **row height or by the number of lines**, not by the line box.

## Rows and attempts

Attempts recorded with `skip.py --attempt`, one per row, each with the measured number above:

| row | attempt | result |
|:--|--:|:--|
| `page-count:041122-Account_Opening_Form` | 2/5 | 13 → 12 pages in Google, still refused |
| `page-count:360_restaurant_menu` | 2/5 | still 2 pages, unchanged |
| `page-count:01_stamp_rotated_15deg_upright` | 2/5 | not in the refused set after the rebuild |

Rows closed: **0.** A row closes by an attempt that lands or by attempts that prove it cannot; these
proved a *construct* cannot, which is recorded as a finding rather than a closed row.

## Patches in hand

| patch | state |
|:--|:--|
| gate: unchanged-bytes rule + engine-stamped changed list | **LANDED and pushed**, `17345c576` |
| cell line box, arm 1 (`PATCHES/CELL-NAT-LINE-BOX-11DEC-unlanded.patch`) | measured, refused (24 worse) — stays a patch |
| cell line box, arm 2 (fixed descent) | measured, refused (38 worse) — reverted, not kept |
| cell line box, arm 3 (`LINE_BASE` neutral) | measured, refused (50 worse) — reverted, not kept |

The engine is unchanged at `318146e030145fdf`. Every arm was reverted and the corpus re-converted on
HEAD, so `/scratch/work/p2w/out` and the committed tables describe the tree.

## What remains

* Google **26** refusals, LibreOffice **8**. Both must reach zero before Stage B.
* 21 of the 26 Google refusals are one-page sources Google renders onto two. The measured cause is
  the table's cell line box, and the line box is now proven unable to pay it.
* The next arm, on the evidence: **row height both renderers honour** — `w:tcMar` or a genuinely
  smaller cell content height — or a build that puts one fewer line on the page. Do not rebuild any
  of the three arms above.
* `pending.py` (252) is untouched, correctly: Stage A does not allow it.

## How long the run took

Cloned 17:58 IST, slot released at the end of this report — about **62 minutes**, of which roughly
20 were corpus conversion and measurement (4 conversions of 244 documents, 4 full-corpus scorings of
243) and 13 were live Google round trips through Drive.

## Two things this run fixed that the pipeline could not do before

1. **A Google verdict on a NEW build is now a written path.** Every earlier run that needed one hit
   the same wall. It is three calls — `upload` (platform, path under `/scratch/output`) for an
   `s3key`, `GOOGLEDRIVE_UPLOAD_FILE` into a scratch folder inside the verify folder,
   `GOOGLEDRIVE_COPY_FILE_ADVANCED` with `mimeType=application/vnd.google-apps.document`, then
   `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` for the PDF. Measured on 13 documents in one batch.
   Nothing was written to the Drive root.
2. **`probe-exact-line.py`** turns the renderer question into a 20-second local measurement instead
   of a 13-document Drive round trip.

## The txt

| | |
|:--|:--|
| Measured | **46 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 17:59 → 19:02 · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 413 |
| Longest silence | **11.0 min** — from 18:21:09, after `p2w.py: scoring Prakashan_Print_Fidelity_Han (8 in this pass)` |
| Silences over 2 min | 5 |
| Time with no tool call | **29 min of 62 = 46%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **55 min** | `####################` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `STAGE A: cell-nat line box built on 932ff8e1, measuring the corpus for the regression check`
- `STAGE A: descent-corrected cell line box built on 6acb0359, measuring the corpus`
- `STAGE A: gate fix landed and pushed; building the per-face descent arm for the cell line box`
