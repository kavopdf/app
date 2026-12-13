# P2W Fixer - Run Report

**13 Dec 2026 · slot 16:22 → running IST · 44 min**

## Stage and the two numbers that decide it

**STAGE A - both refusal counts are above zero, so nothing else ran.**

| | |
|---|---:|
| **Google refused (page count)** | **16** of 244 |
| **LibreOffice refused (page count)** | **7** of 244 |

## Clean, side by side

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| **Pass every check offered** | **13** of 244 | **66** of 244 |
| Fail at least one | 215 | 171 |
| Refused - page count, never compared | 16 | 7 |

All 244 Google records and all 244 LibreOffice records sit on the engine in the tree
(`a8562a56bb5e7cb3`): `gverify.py --report` prints `google 244 of 244, libreoffice 244 of 244`.

## Patches in hand, and which landed

| | |
|---|---|
| Arms built and measured | **4** |
| Landed on the engine | **0** |
| Reverted | **4** - the first with its diff kept at `PATCHES/13DEC-BAND-GAP-PAYS-THE-GOOGLE-OVERRUN-REFUTED.patch` |
| Rows closed | **0** - `page-count:300_prescription_rx` is exhausted at 5 of 5 attempts and still OPEN; `newsletter-3col-header-footer` is at 3 of 5 |

The arm made the band's placement gap pay the model's own Google overrun
(`googleTw - pageBudgetTw`) instead of the cell growth. On `300_prescription_rx` it is **exactly
right**: sweeping the real bytes through Drive (six variants, one upload each, `gpage.py`) gives
2/2/2/2/2/**1** pages at these gap reductions (twips): 200, 400, 800, 1200, 1535, **1917** - and 1917 is
`google(18753) - budget(16836)` to the twip. With the arm that document renders **1 page in Google**.

It was reverted for what it costs elsewhere. 10 of 244 documents change at `word/document.xml`
against a HEAD control build, and `share@5` measured same-pod on both legs (`measure1.py`) shows
four of them worse for that one refusal:

    04_stamp_180deg_upside_down                3.28 -> 4.83
    56_table_indented_from_margin             12.08 -> 14.12
    gst-invoice-3line-items                   13.19 -> 19.17
    42_table_coloured_header_alternating_rows  0.00 -> 0.56   (a clean document, lost)

The HEAD column was re-measured in this pod and reproduces `RANKING.csv` row for row, so the cost is
real and not a comparison across builds. `regress.py --check` refuses that trade and is right to.

It was **refuted, not narrowed**. On those four pages Google already renders the source page count,
so the overrun the arm trusts is a false alarm of 1600-2900 twips and the shave moves the band
80-145 pt for nothing. The structural discriminator does not exist: the four regressions are *more*
foot-anchored in the source (95.9-97.1 % of the sheet) than the win (95.3 %). The other separators
tried - overrun/growth 1.25 against 1.01-1.10, gap share 46 % against 33 % - are fitted thresholds
with a 6-13 % margin, which is a rule for one document.

## The other three attempts

**Attempt 2** - `shaveBandGap` pays the first gap that can *hold* the debt instead of the first it
meets. 2 of 244 change, LibreOffice `share5` identical on both (4.76, 1.11), and the Drive sweep in
§1 already reads 2 Google pages at the 1535 twips this pays. **0 refusals cleared** - a byte change
with no number behind it.

**Attempt 3** - `shaveLastGap` takes the last `w:before` that *holds* something, not the last one in
the string. On `300_prescription_rx` the page's last `w:before` is a trailing `0`, which is why the
landed chain gave up nothing there. 11 of 244 change, 5 of them refused documents. Google, measured
through Drive: 300_rx 2, bus-timetable 2, newsletter 2, price-list-right 2, Prakashan 13 -> 12 -
**0 refusals cleared**. LibreOffice same-pod: newsletter **90.37 -> 7.02**, property-tax-receipt
**32.49 -> 4.95**, admit-card **31.93 -> 12.66** better; 80_gstin **5.41 -> 12.99**, Prakashan
68.53 -> 68.95, 350_question_paper 58.96 -> 59.07 worse. Reverted for the three it costs, and the
lead is written down: the trailing-zero read is a real defect and the LO payoff on three documents
is the largest this class has produced.

**Attempt 4** - a foot-band guard on `shaveLastGap` (pay only a gap whose paragraph lands at 0.90 of
the sheet), to keep attempt 3's fix away from `80_gstin`. **0 of 244 documents change**, and it also
blocks the four wins the landed 13 Dec arm rests on: `spacingTw()` over the page prefix is the
writer's own flow sum, and that sum cannot see a table's real row height, so no paying gap ever reads
as landing in the band. A position test computed from a sum that is wrong about position cannot work.

## Two sub-agents, and a number they got wrong

Both ran inside the first ten minutes, on separate clones: A censused the 16 refused documents at the
byte level (what each body carries after its last table, its gaps, its page geometry); B rendered all
16 through Drive with `gpage.py`.

B reported `041122-Account_Opening_Form` at 14 pages and `Prakashan_Print_Fidelity_Handbook` at 19,
i.e. "the store is stale". Re-rendered here from bytes this run built itself (suffix `relay1`, HEAD
engine): **12 and 13**. The store was right, the sub-agent was wrong, and the only thing that
separated them was re-running the measurement on this run's own build. Nothing was corrected into a
false number.

## The slot

The `:50` fixer claimed at 14:41 and died: last heartbeat minutes later, 3 minutes of life, no
commit, no timeline line past its own beacons. `round.py --claim-fixer` archived it to
`RUN-HISTORY.json` and closed it on `TIMELINE.jsonl` at 16:22. Nothing was force-released.

## What landed

No engine patch. One finding, one patch kept for the record, one attempt row, one BLOCKERS line, and
two sub-agents recorded in HANDOFF.json:

* `FINDINGS/THE-OVERRUN-IS-EXACT-ON-ONE-PAGE-AND-COSTS-FOUR-ON-THE-REST-13DEC-relay.md`
* `PATCHES/13DEC-BAND-GAP-PAYS-THE-GOOGLE-OVERRUN-REFUTED.patch`
* `ATTEMPTS.json` - `page-count:300_prescription_rx` attempts 4 and 5 (row now exhausted at 5 of 5)
  and `page-count:newsletter-3col-header-footer` attempts 3 and 4, all `reverted`, each with its reason
* `BLOCKERS.md` - the dead claim and this run's numbers

`regress.py --check` **PASS** - no document worse in either format, and the table matches this engine.

## The txt

| | |
|:--|:--|
| Measured | **9.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 16:22 → 17:07 · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 63 |
| Longest silence | **25.8 min** — from 16:23:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **40 min of 45 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| fix - diagnose and change the engine | **35 min** | `####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |

## What remains

Both refusal counts are above zero, so the order has not moved: **Google 16 refused, LibreOffice 7
refused**, and `[page-count]` is the only row until both read 0.

The page-count class has one measured, unlanded lead: `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-
MEASURED-GATE-BLOCKED.patch` - the band as a real section footer instead of a 387.7 pt space-before.
It was written against `dfddf5798` and has never been built on this tree, and its 20-refusal figure
is from `fd52b32025558764`; it needs a build, a full-corpus `regress.py --check` and a Drive pass
before it can be cited as anything. `300_prescription_rx` is 1 of 16 and its own gap is 46 % of the
sheet - a band anchored to the paper's bottom is a footer or a bottom-aligned row, not a space-before.
