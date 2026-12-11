# 11 Dec 2026 — relay/fixer, slot 19:14 → running IST · STAGE A · the last line-box variant measured and refused; one tool gap closed

## Which stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so nothing but `[page-count]` may be taken.

| | count | tool |
|:--|--:|:--|
| **Google refusals** (primary) | **26** of 244 | `gverify.py --report` |
| **LibreOffice refusals** (secondary) | **8** of 244 | `benchmarks/gverify-lo/*.json`, `status == page_count_refused` |
| Google clean, every check offered | **13** / 218 pairs | `gverify.py --matrix` |
| LibreOffice clean, every check offered | **64** / 218 pairs | `gverify.py --matrix` |
| Pending | **252** rows | `pending.py` |

Both numbers are unchanged from the run before this one (26 / 8). The engine is unchanged at
`318146e030145fdf`, and the corpus was warm on it: 244 of 244 converted before the first measurement.

## What was attempted, and what it measured

The one page-count mechanism the pipeline had never measured: **put the pitch's own box in `w:line`**,
keeping `lineRule="exact"`. It is the fourth and last member of the line-box family, and the only one
still compatible with `exact`.

Google Docs does not implement `exact`, so it lays its own line box and charges `w:before` on top of it —
measured 09 Dec on `313_power_of_attorney`, a 15.00 pt pitch advances 26.35 pt in Google, 11.35 pt a line,
434 pt over a page. The engine writes `before = pitch − hairline` with `line = hairline`; writing the
pitch's own box instead (`before = pitch − box`, `line = box`) leaves the advance untouched for any reader
that honours `exact` and takes the over-charge out of Google's charge.

It is in the bytes — `370_offer_letter`, second flow paragraph, `before="287" w:line="10"` becomes
`before="157" w:line="173"` — and it moves the LibreOffice corpus:

| document | RANKING.csv (HEAD) | arm 1.15 | arm 1.00 | arm 0.80 |
|:--|--:|--:|--:|--:|
| `52_one_cm_margin_wide_body` | 0.00 | 0.00 | — | — |
| `price-list-right-aligned-amounts` | 2.08 | 2.08 | — | — |
| `360_restaurant_menu` | 34.45 | 34.45 | — | — |
| `payslip-label-left-amount-right` | 12.82 | 12.82 | — | — |
| `370_offer_letter` | 8.58 | 8.60 | — | — |
| `bus-timetable-station-left-times-right` | 8.55 | 8.85 | 8.85 | 8.66 |
| `300_prescription_rx` | 4.76 | 5.62 | 6.57 | 6.57 |
| `363_warranty_card` | 7.63 | **17.57** | 16.31 | 14.43 |

**REFUSED: three of eight documents worse, worst +9.94, and no em in the sweep recovers them.** The
engine was reverted to `318146e030145fdf` byte for byte and the arm is kept as
`PATCHES/PITCHBOX-W-LINE-CARRIES-THE-PITCH-BOX-11DEC-refused.patch`.

**Why it cannot work, which is the result worth keeping.** `probe-exact-line.py` measured the law of an
exact box in LibreOffice: `pitch = before + line` **and** `first baseline = before + 0.8·line`, at every
height, with no clamp. Two equations, one pair of unknowns: the only pair that keeps both is the hairline
the engine already writes, and every larger box lifts the line by `0.2·(box − hairline)` — 2.7 pt at
12 pt, which is what `363_warranty_card` lost 9.94 points to. With this arm the family is closed from both
ends (three arms moving the pitch *between* the attributes: 24, 38, 50 worse; this one moving it *into* a
full box: 3 of 8 worse), and the arithmetic says no fifth member exists.

The class therefore has to be paid by **row height or the number of lines**. `pending.py`'s own text says
the same from the other side: `370_offer_letter`'s table is laid 1.37× taller in Google, and the writer
never writes `w:tcMar` at all (read this run: `w:tblCellMar` zeroed, `w:tcMar` zero occurrences).

## Two more measurements, taken after the arm was refused

**The surplus sheet carries ONE line, not a page.** Live Drive round trip on the tree build
(`GOOGLEDRIVE_CREATE_FILE` → `EXPORT_GOOGLE_WORKSPACE_FILE`, engine `318146e030145fdf`) on
`370_offer_letter`: page 1 holds 29 text blocks and ends at **y = 839.4 of 841.9**, page 2 holds
**one block** at y = 75.3. The document overflows by about **10 pt** — so every arm in the line-box
family was paying a page-sized debt against a one-line bill, and the LibreOffice leg was charged for
all of it.

**Per-cell `w:tcMar` is inert in Google.** The writer never emits `w:tcMar` (only `w:tblCellMar` = 0 at
table level), so Google was suspected of adding its own cell padding. Injecting `w:tcMar` top/left/
bottom/right = 0 into all 16 cells of `370_offer_letter`'s build leaves the document **unchanged**:
LibreOffice 8.58 → 8.57, Google still 2 pages, 29 blocks + 1. The cell-margin family is now measured
from both attributes and both are dead.

## Rows and attempts

8 attempts recorded with `skip.py --attempt`, one per page-count row this arm touched, each carrying the
measured number. Rows closed: **0** — the attempt proved a construct cannot pay the class, not that a row
cannot be closed.

## Progress

| Check-instances passing | **8702** of 9482 (91.8%) on 218 documents |
| Check-instances still failing | **780** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 8 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **218** re-measured on this engine - **0** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What landed

**One commit: `fe7599d1f`** — the finding above, the refused patch, and a tool fix:
`measure1.py` had no way to pass a `-D` engine flag, so every arm this pipeline has run needed a hand
conversion outside the tool. `P2W_JAVA_OPTS` now reaches the JVM, and the arm reproduces in one command:

    P2W_JAVA_OPTS="-Dp2w.pitchbox=1.15" python3 tools/p2w-bench/measure1.py 363_warranty_card

`regress.py --check` PASS on the full corpus (docx no document worse, txt no document worse than
baseline, debt ratchet 4 justified movements, google-safe no spread) and the pre-commit hook accepted it.

## One thing that is broken at HEAD, recorded not worked around

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` exits **1** on this tree — `244 compared, gate FAIL`,
`601_fillable_admission_form` t08 18 → 17, `Account_Opening_Form_Fillable_filled` t02 532 → 527, and the
rest in the same shape. It is **not this run's change**: `git status` shows no file under `app/` modified,
so the engine source is byte-identical to HEAD and this gate builds from the tree. It is in `BLOCKERS.md`
with what would overturn it. The baseline was not re-recorded — that is the one move that would make a
gate pass without proof.

## What remains

* Google **26** refusals, LibreOffice **8**. Both must reach zero before Stage B.
* The next arm, on the evidence this run adds: **`fitPage`/`fitreserve` deciding where the last line
  goes using the height Google will really lay** — the debt is ~10 pt on a full page, not a page, and
  the last gap is where one line of it can be given back before it is written. Do not rebuild any of
  the four line-box arms, and do not spend another round trip on cell margins: `w:tblCellMar` is
  already zero and `w:tcMar` is measured inert.
* `pending.py` (252) is untouched, correctly: Stage A does not allow it.

## How long the run took

Cloned 19:13 IST, slot released at the end of this report — about **72 minutes**, of which the corpus was
already warm on the tree engine (pod-prep converted 244 of 244 in the first four minutes), 12 minutes were
engine builds and per-document conversions for the arm, and 5 were the full-corpus regression gates.

## The txt

| | |
|:--|:--|
| Measured | **12 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 19:14 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 47 |
| Longest silence | **7.2 min** — from 19:17:11, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **7 min of 14 = 51%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#########` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `###########` |

