# P2W Fixer - Run Report

**29 Dec 2026 · slot 01:16 → running IST · 36 min**

## Which stage, and the two numbers that decide it

**STAGE C — new document fixing.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count, so Stage A has nothing to work. `snapshot.py` reads **68 frozen, 0 still open** —
CLEAR — so Stage B has nothing to work either.

**Google clean 30 of 244. LibreOffice clean 77 of 244** — at the start of the run and again at the end
(both attempts were reverted). Google first; the 77 is the second gate and is never quoted alone.

## The gate this run opened

`classpick.py` read the ceiling at **38 of 244** while `18_displacement` was skipped at 49 attempts:
206 of 244 documents fail a check that class owns and no class classpick could hand out reached 243.
The run reopened it (`skip.py --reset 18_displacement`) — ceiling **244 of 244, 0 documents held back**.
After the two attempts below were reverted the class is skipped again at 51 of 10.

## Attempt 50 — the reader's auto line box is PER-FACE (Google-measured table). 4 CLEAN, 9 LOST, 1 REFUSED.

`AUTO_LINE_EM` (1.15 em, one constant for every face) became `autoLineEm(face)`, the box Google was
measured to lay for that face: DejaVuSerif 1.2002, DejaVuSans 1.215, Liberation Serif/Sans 1.200,
NotoSans 1.362, NotoSansDevanagari 1.304, NotoSerifDevanagari 1.555, NotoSerifTamil 1.561,
NotoSansTelugu 1.352, NotoSansTamil 1.240, Courier New 1.1328, CMR10 1.236; Arial and Times New Roman
stay 1.150. The face is the paragraph's largest run (`boxFace` → `faceName`), passed at all four
`spacing()` sites. Engine `04d809184c649a5f`, **60 of 244** `word/document.xml` moved, all 60 measured
in Google (release `p2w-faceem-29dec`, `gcheck.py --suffix faceem29`, 3 chunks of 20).

| | HEAD `d18f7d0f42813e8d` | attempt 50 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| documents gaining a check | - | 13 |
| documents becoming CLEAN | - | **4** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `legal-pleading-us-01`) |
| documents losing a check | - | **9** |
| page-count refused | 0 | **1** (`370_offer_letter` renders 2, source 1) |
| LibreOffice clean | 77 | **69** |

## Attempt 51 — narrowed to DejaVuSerif only. 4 CLEAN, 3 LOST, 1 REFUSED.

The rule is "if it refuses, drop the one change responsible and land the rest": DejaVuSerif is the face
with the cleanest measurement, and 310 / 313 / 321 are DejaVuSerif-only and all three became clean with
no other face in the table. Engine `fbfbcf72c2d278ca`, **31 of 244** docxml moved, 30 measured + 1
refused (release `p2w-faceem2-29dec`, suffix `faceem2-29`).

| | HEAD | attempt 51 |
|---|---:|---:|
| Google clean | 30 of 244 | **33 of 244** |
| became CLEAN | - | **4** (310, 313, 321, 370) |
| lost a check | - | **3** (`303_discharge_summary` +25_invisible_text, `312_affidavit_stamp_paper` +59_shape_anchor, `315_gazette_notification` +18_displacement, `n_out` 0 → 11) |
| page-count refused | 0 | **1** (`370_offer_letter` 1 → 2) |
| LibreOffice clean | 77 | **70** |

Both arms are **REVERTED**: `DocxWriter.java` at HEAD, engine rebuilt to `d18f7d0f42813e8d`, corpus
reconverted 244/244 and hash-checked 0 documents away from the HEAD build, `benchmarks/gverify/` and
`benchmarks/gverify-lo/` restored from git, `regress.py --check` PASS. `gverify.py --report` reads
**Google 30 of 244, LibreOffice 77 of 244, refused 0 of 244 both**. Attempts 50 and 51 are recorded
`reverted` in ATTEMPTS.json; `FINDINGS/29DEC-18_DISPLACEMENT-ATT50-51-...-29DEC-fixer.md` holds the
numbers and the next shape (a SIZE-keyed table: 315 is DejaVuSerif 6.5 pt and 1.2002 over-shoots it).

## Sub-agents: 2 deployed, both landed

* `7Z4NNX946N834RXYPW0Z74KMAM` — every Google-measured per-face line-box ratio in the record: the 17 Dec
  per-face table and the 20 Dec per-line step (DejaVuSerif 1.2002 in Google against 1.1641 in
  LibreOffice), plus the conflicts (Arial 1.150 vs 1.200; Liberation Serif 1.200 vs 1.277). That table
  **is** attempt 50.
* `3W78Z7JEH69MRVYB9TNQZ00TJA` — per-document face, size, auto/exact count and drift slope for the 53
  solo-18 documents: 35 of 53 are Times New Roman or Arial (em 1.150, so the table is a no-op on them);
  predicted 5 clears (310, 313, 321, 342, 370) and 1 made worse (320); measured — 310, 313, 321, 370
  cleared, 342 lost 26_text_overlap and 59_shape_anchor. Its finding that the drift is mostly table-row
  growth (6–38× the predicted slope on 341, 381, 374, 325, 320) is why 51 of the 60 moved documents did
  not become clean.

## Patches in hand: 0. Landed: 0. Rows closed: 0. Attempts: 2 (50 and 51, both reverted).

## What remains

* `18_displacement` is skipped again at 51 of 10; the ceiling is 38 of 244 until a run reopens it.
  The next attempt is the **size-keyed** auto line box: `315_gazette_notification` is DejaVuSerif
  6.5 pt and 1.2002 over-shoots a document 1.15 already places, while 313 (10 pt) and 321 (9.5 pt)
  need 1.2002 — the 1.2002 figure was measured at 10 pt only and must be measured per size first.
* Google 30 of 244 → goal 243; LibreOffice 77 → 243; .txt 242 of 244.

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **49** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| Self-check | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-06, 18_dB-06 |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (33 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:50 | **reverted** | 60/244 | attempt 50: autoLineEm(face), the Google-measured per-face auto line box, at all four spacing() sites. 60 of 244 docxml moved, all 60 in Google. 13 gained a check, 4 became CLEAN, 9 lost a check, 1 page-count refused, LO 77 -> 69 |
| 01:50 | **reverted** | 31/244 | attempt 51: the same table narrowed to DejaVuSerif 1.2002 only. 7 gained, 4 became CLEAN, 3 lost a check, 1 page-count refused, LO 77 -> 70 |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 21:23** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 01:16 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **26.6 min** — from 01:23:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **30 min of 36 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `################` |
