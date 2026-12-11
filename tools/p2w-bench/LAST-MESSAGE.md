# P2W Fixer - Run Report

**11 Dec 2026 · slot 14:15 → running IST · 23 min**

**STAGE A. Refusals are not zero, so nothing else ran and `[page-count]` was the only row taken.**
Google refused **26** of 244; LibreOffice refused **8** of 244.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 136 documents |

Google first, and it is the number that decides: 26 refused of 244 against LibreOffice's 8. The 18
documents LibreOffice calls fine and Google does not are broken, whatever the proxy says.

## The two refusal counts that decide the stage

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| refused for page count | **26** of 244 | **8** of 244 |
| pass every check offered (paired set, 218 documents) | **13** | **64** |
| measured on the tree engine `e513d5ae864272c7` | 242 of 244 | 244 of 244 |

## The slot was dead and I recovered it

`42d406926` ("claim: fixer takes the slot") at 08:32:24 UTC set `fixer_started` and wrote nothing
else: `TIMELINE.jsonl` has no beat between 13:55:26 and 14:13:02 IST, no attempt, no commit, and
`fixer_last_beat` in HEAD was still 08:17:55 from the run before it. A claim with no beacon is the
wedged-slot signature the prompt names. Reason written to `BLOCKERS.md`, released with `--force`
("releasing after 12 minute(s) with 1 attempt(s)"), then claimed. Phase read `fix` before any work.

## Patches in hand: one, measured, and NOT landed

Row 233, `page-count:80_gstin_pan_cin_ifsc_table` (0 of 5 attempts). One page in the source, **one
page in LibreOffice, two in Google**; the surplus sheet carries one line - the Deputy Commissioner
signature - and Google's page 1 ends at 818.7 pt of 841.9.

**The arm.** The writer tracks the page's Google height as three terms - the page's own height, the
excess Google lays on prose lines, and the excess it lays inside table cells (`cellGrowTw`) - and the
geometric test that decides whether to rewrite a page read only the first two. A page made of tables
is a page whose whole Google excess is invisible to it: **nine of the 26 refusals carry no prose
excess at all and no arm fired on any of them.**

**Measured before and after, on Google, through Drive:** `80_gstin_pan_cin_ifsc_table` **2 pages ->
1 page**, content ending at 785.1 pt. Arms fire on **24 of the 26** refusals instead of 17. Touched
set computed by entry-content hash of all 244 `.docx`: **25 of 244 differ**.

**It was reverted, because it made three documents worse:**

| document | share@5 before | after |
|:--|--:|--:|
| `script-devanagari-heavy-08` | 1.69 | **93.31** |
| `76_devanagari_table` | 12.47 | **63.28** |
| `360_restaurant_menu` | 43.78 | **52.24** |

`rank.py` on the full 243-document score: `REGRESSION: 3 document(s) worse than baseline`.

**Why it failed, in one line:** `cellGrowTw` over-counts the cell path, so the three-term gate
rewrites pages Google renders fine - and the constant is already measured in this repository.
`tools/p2w-bench/FINDINGS/11DEC-THE-FOOT-BAND-GAP-IS-THE-LAST-LINE-OF-A-REFUSED-PAGE-fixer.md`
records **192 twips charged a row where Google lays 110** (1.74x) and says the over-charge "is what
makes every arm built on it fire on documents Google does not refuse". This run is that consequence
from the other side: the arm fired on `76_devanagari_table`, which Google does not refuse, and took
its share@5 from 12.47 to 63.28.

The tree is back at HEAD: engine rebuilt, `RANKING.csv` restored, `regress.py --check` **PASS**,
`lastmessage.py` clean. Nothing from the arm was committed; the finding and the attempt were.

## Rows closed: 0. Attempts: 1

| row | attempts | outcome |
|:--|:--|:--|
| `page-count:80_gstin_pan_cin_ifsc_table` | 1 of 5 | `reverted` - refuted by the full-corpus score, not by reasoning |

The row stays open. Its refusal is reproducible and its fix is one Drive round trip away; the term
that pays for it is not yet a number.

## Progress

| Check-instances passing | **8667** of 9440 (91.8%) on 217 documents |
| Check-instances still failing | **773** |
| Document-moves this run | **0** - 0 attempt(s), 0 kept |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Regressions | **135** |
| Not scored - page count did not match | **26** of the 244 gverify saw |
| Exempt from the LibreOffice comparison | **1** - 416_many_tiny_pages |

## The txt

| | |
|:--|:--|
| Measured | **1.6 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 14:15 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 191 |
| Longest silence | **5.7 min** — from 14:16:31, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **5 min of 22 = 25%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 123 to go`
- `score-slice: slice 1 starting, 5 to go`

## What remains

* **Stage A.** Google 26 refusals, LibreOffice 8. Pending **253**, of which 206 are closeable by a
  patch, 43 blocked on a Google measurement and 26 have no verdict.
* **The next run's first job is not another arm on this class**: it is calibrating `cellGrowTw` for
  the absolute-y cell path (192 -> 110 measured, per row, and a row is 1 to 4 lines), because the
  three-term gate is right and the third term is wrong. After that the same gate is worth 1 proven
  refusal and 24 armed pages.
* Two instrument notes are in the finding: the `BODYGAP` arm pays a partial debt its own comment
  says it must refuse, and `-Dp2w.debugFlow=1` prints a page's Google height only inside the rewrite
  block, which is why nine pages were invisible until each was converted on its own.

**Slot released.**
