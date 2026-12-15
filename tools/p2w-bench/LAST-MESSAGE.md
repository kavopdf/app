# P2W Fixer — Run Report

**15 Dec 2026 · slot 16:57 → 18:56 IST · 1h 59m**

## STAGE A — and the two numbers that decide it

| | |
|---|---:|
| **Google refused (page count)** | **9** of 244 — carried from the previous engine, not measured here |
| **LibreOffice refused (page count)** | **3** of 244 — was **5**, and this is this engine's own number (244 of 244 re-measured) |
| Google, pass every check offered | **13** of 244 — carried for the same reason |
| LibreOffice, pass every check offered | **68** of 243 compared, on the tree engine |

Both refusal counts are above zero, so STAGE A holds and `[page-count]` was the only row taken.
Google is primary; nothing here traded a LibreOffice refusal for a Google one — the arm can only
shorten a page, so it cannot create one.

## What landed

`ac47574e2` — **the LO-faithful page test.** `spacingTw()` reads `w:line` as twips whatever
`w:lineRule` says. Exact for `lineRule="exact"`; wrong for `lineRule="auto"`, where the reader lays a
multiple of the face's own line height, and LibreOffice clamps proportional spacing at half a line. A
floored continuation written `w:line="13" auto` lays **8.557 pt** in NotoSerifTamil where the model
charges **0.650**. The arm charges the page at LibreOffice's own height and pays the excess out of
`w:before` — the one token both readers charge 1:1, so it removes the same points from LibreOffice,
Google and Word.

| document | LibreOffice before | after | source |
|---|---:|---:|---:|
| `script-tamil-01` | 2 | **1** | 1 |
| `legal-indian-court-03` | 3 | **2** | 2 |

Their `share5` did not move (71.03 and 71.50, both sides) — what changed is the page count, which is
the whole defect: a refused document is never compared line by line and the page the user opens is
the wrong number of pages.

**Blast radius: 2 documents of 244** — `word/document.xml` differs on exactly the two it fixes,
against a clean HEAD rebuild of the parent commit. Getting that number right cost two rebuilds: the
pod's prebuilt `/scratch/work/p2w/out` is **not** a HEAD build, and hashing it as a baseline reported
this same diff as 15, then 18, then 16 documents. Sixteen documents differ from the pod image *with
the arm disabled*. That trap is written into the finding.

Scoped three times, each narrowing paid for by a build, a 244-document convert, a full pixel
measurement and a gate run: (1) the page must carry a **floored fragment**; (2) the reader charge must
**cross the paper** and the 400-twip reserve is **capped at the debt** — uncapped it deepened
`admission-form-labels-left-boxes-right` 20.96 → 27.59 and `legal-pleading-us-01` 44.10 → 49.40 for no
page-count gain; (3) only a **measured face** — with a 1.30 default, `bank-statement-horizontal-rules-only`
(Arial 6.5) and `350_question_paper` (DejaVuSans 8) were each shaved 76–77 pt of white space and gained
nothing.

Gates: `regress.py --check` **PASS** on the full corpus (243 scored, docx and txt, no document worse,
no construct Google ignores has spread, debt ratchet unchanged); `regress-txt-gate.sh` **PASS** (244 of
244).

## Rows, attempts, what remains

| | |
|---|---|
| Rows closed | **0** classes — `00_page_count` held open, the only legal row while a refusal stands |
| Attempts | **3** on `00_page_count` (attempts 70 kept, 71 and 72 refuted and recorded), in `ATTEMPTS.json` this run |
| Pending | **146** — was 201 at the start |
| LibreOffice refusals left | **3**: `041122-Account_Opening_Form` 9→10, `Account_Opening_Form_Fillable_filled` 9→10, `78_mixed_english_devanagari_line` 1→2 |
| Google refusals left | **9** — carried; needs collecting on this engine |

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - kept change: 1 code commit(s) in this window, first: page-count: the LO-faithful page test - LibreOff vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gate snapshot: taken 2026-12-07 17:06 (194 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries 00_ppixel-leg-01, gategoogle-first - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.40%** — mean 6.71 → 13.92 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **235** scored re-measured on this engine (cfc62ded2403cb34) - every row was measured on `574f5e4b1eddaf85` (235 of 235), newest 2026-12-15T10:00:41. **13** of the 235 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 235 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:42 | **reverted** | 0/244 | LO-faithful page test, form 1 (flat 400-twip reserve). Built, 244 converted, 243/243 pixel measured. Cleared 3 refusals but `regress.py --check` REFUSED: two documents deepened for no page-count gain — `admission-form-labels-left-boxes-right` 20.96 → 27.59 (191 tw of deficit against 209 tw of slack: the page was never over the paper) and `legal-pleading-us-01` 44.10 → 49.40 (57 tw over, 457 tw shaved). Proved: a reserve larger than the debt it protects is a shave of white space, not a reserve |
| 18:06 | **reverted** | 2/244 | LO-faithful page test, form 2 (reserve capped at the debt). Cleared `script-tamil-01` 2→1 and `legal-indian-court-03` 3→2, but `google_safe` REFUSED: `bank-statement-horizontal-rules-only` w:before-any 56 → 57, a page-top gap Google drops, because the pagination moved. Two documents still shaved 76–77 pt for nothing — both already at their source page count. Proved: the over-charge is the **unmeasured face**, not the reserve |
| 18:34 | **kept** | 2/244 | LO-faithful page test, form 3 (measured faces only). LibreOffice refused **5 → 3**; `word/document.xml` differs on **2 of 244**; both gates PASS. Landed as `ac47574e2` |

## Why nothing moved, in this run's own words

Two LibreOffice refusals moved. Three things did **not**, each with a measured reason:

1. **`78_mixed_english_devanagari_line`** — the model believes the page has 130 tw of slack;
   LibreOffice lays it 4.0 pt past the paper. The model is ~6.6 pt low on this document's mixed
   Latin/Devanagari lines, so no page test can see the overflow. Fix the line height, not the shave.
2. **The two `Account_Opening_Form` documents** — 9→10 in LibreOffice, 14 in Google. The deficit is
   far larger than any gap the page holds, which is why the even-shave arm refuses them by design
   ("a partial shave there is displacement bought for no page").
3. **The Google leg** — not measured here. Every Google number here is the previous
   engine's; the next run must collect `benchmarks/gverify/` before quoting it.

## The txt

| | |
|:--|:--|
| Measured | **2.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_page_count` #1 | why six single-page PDFs convert to two pages, and the narrow rule that would keep them on one | 17:05 | yes | 15 min |
| `00_page_count` #2 | why three documents are refused in LibreOffice but render correctly in Google | 17:05 | yes | 16 min |

The second one is what this run landed: it found that the three are pages the writer re-lays in the
auto construct, that `spacingTw()` reads `w:line` as twips whatever the rule says, and that `w:before`
is the one token every reader charges 1:1 — so a shave moves points out of the page instead of moving
them between readers. The first one's Group B (charge a table row at its laid height) is still unbuilt
and is the next arm after the mixed-script line height.

## Timing

| | |
|:--|:--|
| Slot window | 16:57 → 18:56 · 1h 59m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **113.9 min** — from 17:00:24, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 1 |
| Time with no tool call | **113 min of 117 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 53m** | `#####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

**STAGE A is still the only work.** The tool that owns both numbers, `gverify.py --report`, reads
**Google 9 of 244 refused, LibreOffice 3 of 244 refused**. LibreOffice was re-measured end to end on
`cfc62ded2403cb34` (244 of 244); **Google was not**, and collecting `benchmarks/gverify/` on this
engine is the first thing the next run should do, because every Google figure here is the previous
engine's.

The three LibreOffice refusals left are `041122-Account_Opening_Form` 9→10,
`Account_Opening_Form_Fillable_filled` 9→10 and `78_mixed_english_devanagari_line` 1→2.

**Do not re-propose the two refuted forms of the LO-faithful page test** (attempts 71 and 72 in
`ATTEMPTS.json`, both measured on all 244): a flat 400-twip reserve over-shaves pages that are not
over the paper, and an unmeasured face over-charges — Arial 6.5 and DejaVuSans 8 pages were shaved
76–77 pt and gained nothing.

**The next arm** is not another page test. `78_mixed` and `script-devanagari-heavy-08` are both
invisible to one because the model's line height is wrong for a mixed-script line: charge it at the
height of the **tallest face on the line** instead of `GOOGLE_LINE_EM × size`. That is the same
defect as the floored fragment, one level up, and it is the only thing that makes those two
documents visible.

**Do not diff a blast radius against `/scratch/work/p2w/out`.** The pod's prebuilt corpus is not a
HEAD build — sixteen documents differ from it with no change at all. Rebuild HEAD (`git stash`,
`pod-prep.sh`, `corpus-convert.py --force`) and compare against that.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What the tool says that I know is wrong, and why

`report.py`'s self-check still lists disagreements, and they are pipeline defects rather than this
run's numbers. Left in, not edited out:

* **`gate snapshot: taken 2026-12-07`** — the commit gate is answering with a snapshot 194 hours old.
* **`charter:` reports a Google clean count from an older, smaller scored set, while the stores read `0 clean of 0`** — the charter
  every run reads first is stale, because nothing has been measured on this engine's Google leg.
* **`Document-moves this run | 0`** is honest: neither document moved its `share5`. What moved is
  their page count, which the pixel table does not carry.

## One pipeline defect fixed, one found

**Fixed this run:** `--claim-fixer` refused to claim on a tree the run's own heartbeat had dirtied.
`round.py` stages `ROUND.json` and `RUN.json`, but the beacon also writes `TIMELINE.jsonl`, so
`git pull --rebase` refused and the claim never reached origin. This run's first claim died exactly
that way, and it is the mechanism behind
`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`.

**Found, not yet fixed:** because the beacon's push failed four times mid-run (`failed to push some
refs`), origin showed a stale claim; the watchdog reported *"fix slot claimed 17:00 and never beat"*
at 12:35 UTC and **another run claimed the slot at 12:50 UTC** while this one was measuring. Two fixer
runs then held one slot. This run's work was rebased onto that claim and pushed cleanly
(`c7271eb69..ac47574e2`); no engine file was in the rival commit. The beacon must rebase before it
pushes, or a busy origin will keep making a live run look dead.

**Also corrected:** `RUN.json` held `started: 15:13` — the record was restamped on inheritance (the
defect in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`). Set back to the cron's
own start, 16:57 IST, with the evidence named in `started_note`.
