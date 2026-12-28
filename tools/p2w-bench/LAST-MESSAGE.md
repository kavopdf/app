# P2W Fixer - Run Report

**29 Dec 2026 · slot 01:56 → running IST · 38 min**

## Which stage, and the two numbers that decide it

**STAGE C — new document fixing.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count, so Stage A has nothing to work. `snapshot.py` reads **68 frozen, 0 still open** —
CLEAR — so Stage B has nothing to work either.

**Google clean 30 of 244. LibreOffice clean 77 of 244** — at the start of the run and again at the end
(the one attempt was reverted). Google first; the 77 is the second gate and is never quoted alone.
Both counts are on the engine in the tree `d18f7d0f42813e8d`; `truthnow.py` reads the same 30.

## The gate this run opened

`classpick.py` read the ceiling at **38 of 244** while `18_displacement` was skipped at 51 attempts:
206 of 244 documents fail a check that class owns and no class classpick could hand out reached 243.
The run reopened it (`skip.py --reset 18_displacement`) — ceiling **244 of 244, 0 documents held back**.
After the attempt below was reverted the class is skipped again at 52 of 10 (ceiling 38 of 244).

## Attempt 52 — the SIZE-KEYED DejaVuSerif auto line box. 3 CLEAN, 0 clean lost, 1 check lost, 1 REFUSED, LO loses 3.

`AUTO_LINE_EM` (1.15 em) became `autoLineEm(face, size)`: **1.2002 for DejaVuSerif at size >= 9.5 pt**,
1.15 elsewhere. This is the next shape the 29 Dec attempt 51 left: at 1.2002 the 6.5 pt
`315_gazette_notification` was over-shot and the 8.5 pt `303_discharge_summary` lost a check, so a
size threshold should keep both at the floor. The face is the paragraph's largest run
(`boxFace(b.runs)`, `boxFaceOf(cols)`, the cell's `face`, `cp.face`) at all four `spacing()` sites.
Engine `813aa3fe7ab24340`, **25 of 244** `word/document.xml` moved (31 at attempt 51 — 303 and 315 no
longer move), all 25 measured in Google (release `p2w-sizeem-29dec`, suffix `sizeem29dec`).

| | HEAD `d18f7d0f42813e8d` | attempt 52 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| documents becoming CLEAN | - | **3** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`) |
| documents gaining a check | - | 7 (310, 313, 321, 352, 370, 371, 405) |
| documents losing a check | - | **1** (`312_affidavit_stamp_paper` +59_shape_anchor) |
| clean documents lost | - | **0** (303 and 315 no longer move; 315 stays clean) |
| page-count refused | 0 | **1** (`370_offer_letter` 1 → 2) |
| LibreOffice clean | 77 | **74** (310, 313, 321 LOSE 18_displacement in LO) |

**REVERTED.** The size key did what it was proposed to do — it removed the two sub-9.5 pt losses —
but the arm is still refused on two grounds: `312` loses 59_shape_anchor and `370` becomes a
page-count refusal in Google, and the three Google gains lose 18_displacement in LibreOffice (the
face box is 1.2002 in Google and 1.1641 in LO, and `w:before` is one number both honour 1:1). That
is the same wall the 20 Dec finding measured, not a dose error, so no further dose of this arm
should be built.

## Patches in hand: 0. Landed: 0. Rows closed: 0. Attempts: 1 (52, reverted).

## Sub-agents: 1 deployed, landed

* `57SZ9Z5RHT828AE5HHMC2YJ74H` — "has a size-keyed or pixel-rounded auto line box been tried?"
  Answer: no size-keyed arm exists in `ATTEMPTS.json` or `FINDINGS/` (only the proposal left by
  attempt 51); it listed the eight prior `autoEm` arms and the only size evidence (321 at 9.5 pt,
  consistent with 1.2002; 315 at 6.5 pt, no ratio measured). That is why attempt 52 was a threshold
  at 9.5 pt. The second sub-agent was not deployed: the slot's remaining work was one measured
  attempt and the .txt lead below.

## What remains

* `18_displacement` is skipped again at 52 of 10; the ceiling is 38 of 244. The auto-box family is
  refused on the shared `w:before` carrier — the next attempt needs a different construct, not a
  new dose.
* **.txt: 242 of 244** (`txt_gate.py`), both failures `t01_word_accuracy`. A lead, not built:
  `eq-inline-01`'s 19 lost words (`= u2 + 2as, which is` and others) are missing from the **.docx
  too** — the loss is in `PdfToWord`'s run collection, not in TxtWriter
  (`FINDINGS/29DEC-TXT-T01-EQ-INLINE-01-THE-LOST-WORDS-ARE-MISSING-FROM-THE-DOCX-TOO-29DEC-fixer.md`).
  A model change needs the Google leg, so it is a full attempt next run.

## Restored

`DocxWriter.java` at HEAD, engine rebuilt to `d18f7d0f42813e8d`, corpus reconverted 244/244,
`benchmarks/gverify/`, `benchmarks/gverify-lo/`, `DOCX-CHANGED.json`, `DOCX-HASHES.json` restored
from git. `regress.py --check` PASS, `regress-txt-gate.sh` PASS, `selfcheck.py --save`: 221 tools,
0 broken. Attempt 52 recorded `reverted` in `ATTEMPTS.json`.


## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 01:56 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 87 |
| Longest silence | **6.3 min** — from 02:15:44, after `attempt 52: measuring 25 moved documents in Google` |
| Silences over 2 min | 4 |
| Time with no tool call | **17 min of 35 = 48%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#######` |
| build - compiling the engine | **7 min** | `#####` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `####` |
| record - attempt, handoff, class rows | **4 min** | `###` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `attempt 52: size-keyed DejaVuSerif auto box (>=9.5pt), building`
- `attempt 52: measuring 25 moved documents in Google`
- `18_displacement -> reverted`
