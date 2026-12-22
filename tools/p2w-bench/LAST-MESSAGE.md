# Fixer run, 22 Dec 2026 - the separator run between two fields carried no type

**23 Dec 2026 · slot 23:58 → running IST**

**Stage B.** Both refusal counts read 0, so Stage A is closed and the work is the pending list. The
row taken was pending's row 1, `open:bank-statement-5-pages` - not a class off the ranking, not a
regression row, not a txt row.

**The two numbers that decide it, side by side:** Google clean **21 → 26** of 244, LibreOffice clean
**70 → 70**, page-count refusals **0 and 0**. Google is primary and it is the one that moved.

**The patch, and that it landed.** One engine commit, `d891234b6`: the separator run between two
tabbed fields carried no `w:rPr`. `flowRow()` writes a `<w:r><w:t> </w:t><w:tab/></w:r>` between
fields with no `rPr`, so the run took docDefaults (11 pt) and a line box - sized by its TALLEST run -
laid every tabbed row 15.4 pt tall whatever the page drew it at, accumulating down the block. The
run now carries the font and size of the field before the tab. On the row, one Google render per arm:
header dy -0.76 / +3.70 / +8.63 → -3.94 / -4.17 / -4.05, table top +24.68 pt → +10.85 pt.
Full corpus: `regress.py --check` PASS, no document worse, no new debt.

`bank-statement-5-pages` is **not** clean yet - it still fails 18_displacement, 25_invisible_text,
44_header_footer, 59_shape_anchor. What is left on it is measured: its table body still starts
10.85 pt low in Google and drifts +0.75 pt per row, because declared `trHeight` 360/380/375 all land
in Google's 375/390 laid buckets.

**A second commit, because the measurement could not be trusted without it.**
`tools/p2w-bench/drive-sweep.py`. VERIFY-GOOGLE.md has prescribed "list the folder and delete anything
in it" since 13 Nov and no tool did it, while `drive-manifest.json` accumulates ids across runs. This
run it produced two false page-count refusals - `07_stamp_over_table` read "2 pages for a 1-page
source" and `041122-Account_Opening_Form` "13 for 9", from `.docx` built three days ago - the one
condition that stops every other stage. Swept 579 stale leaf files (folders kept), re-measured both
from this build's bytes: 1 page and 9 pages, both correct.

**Two sub-agents, and what each found.** (1) 18_displacement's arithmetic is faithful, but its
denominator is a *match count*, not the page's run count: a two-run page 2.2 pt low fails where the
same displacement on 20 runs passes, and a page that matches nothing is failed with no dy measured.
217 of the 218 failing documents fail this check. (2) Google lays a declared `trHeight` at
`(round(d/15)+1)*15`, so the gap is never under 8 twips and the two renderers cannot both be bounded -
for a 368-twip pitch the shortest tracking pattern is period 15, max 7 twips in Google. Both findings
are in `FINDINGS/`, neither was acted on in this slot.

**What remains.** Stage A closed; Stage B 167 pending rows, 142 closeable by a patch; Stage C not
started - Google 26 of 243, LibreOffice 70 of 243, txt 235 of 244; Stage D 23 tools still BROKEN.
`selfcheck.py --save` exits 0 after the commits.

## Progress

| Check-instances passing | **9787** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **851** |
| Kept attempts vs documents clean | **21** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries openA-03, openB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 57 restamped row(s): 57 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:39 (107 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **26** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:bank-statement-5-pages` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 01:02** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 23:58 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 85 |
| Longest silence | **50.2 min** — from 00:01:34, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **56 min of 66 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `#################` |
| record - attempt, handoff, class rows | **4 min** | `##` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 48 min, last heartbeat`
- `landed separator-rPr fix + drive-sweep; Google clean 21->26`
- `open:bank-statement-5-pages -> kept`
