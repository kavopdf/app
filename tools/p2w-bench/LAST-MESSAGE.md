# P2W Fixer — 15 Dec 2026 · slot 09:33 → running IST · 2 min
**STAGE A · Google refusals 13, LibreOffice refusals 5**

**STAGE A.** Both refusal counts are above zero, so `[page-count]` is the only row and nothing else
ran. The slot was dead when this run started: claim 79.8 minutes old, heartbeat 61.5 minutes old
against `CLAIM_STALE_MIN["fixer"] = 45`. `round.py --claim-fixer` recovered it ("ran 18 min",
archived to `RUN-HISTORY.json`).

## The two numbers that decide the stage, and the two clean counts side by side

Both gates, on the engine in the tree `877bcc93804498a0`, side by side:

* **refused (page count)** — Google **13 of 244**, LibreOffice **5 of 244**.
* **pass every check offered** — Google **13 of 244**; the second gate, LibreOffice, **68** on the
  paired documents that carry both legs (231 of them; the corpus is 244 and 243 are scored).

`gverify.py --report`: `244 verified | 13 pass every check offered | 218 fail at least one | 13
refused (page count)`, both halves measured on the engine in the tree. `gverify.py --matrix`:
`LibreOffice : 68 pass every check offered` against `Google Docs : 13`, over the 231 pairs. The five LibreOffice refusals are
`041122-Account_Opening_Form` (10 vs 9), `Account_Opening_Form_Fillable_filled` (10 vs 9),
`78_mixed_english_devanagari_line` (2 vs 1), `legal-indian-court-03` (3 vs 2), `script-tamil-01`
(2 vs 1). Three of those five are the floored-line documents whose only measured construct adds six
Google refusals, so that arm stays closed: Google is primary.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 144 documents |

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

The `.txt` leg was not touched by this run and no engine byte was changed, so it reads exactly what
it read at HEAD: 233 of 244 clean, 11 failing.

## Patches in hand: none on the engine. What landed

One commit, `737486b4f`, and it is a measurement, not a construct:

* `tools/p2w-bench/gink.py` — the missing instrument. It measures **Google's own exported render**
  (`gpage.py` leaves that PDF on disk) and prints its per-page ink beside the engine's judged height.
* `FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md` — the measurement.
* a correction at the head of `16DEC-PER-PAGE-AUDIT-...`: that file says "Google's own ink is not
  measurable from this pod", and every arm since 10 Dec has been chosen from LibreOffice because of
  it. It is measurable, and it was measured for all 13 refusals.

`regress.py --check`: **PASS** — nothing got worse, google-safe clean, the table matches this engine.
The tree is HEAD: no engine byte changed, so no document can have moved.

## Rows closed: 0. Attempts: 1, on `[page-count]`

The attempt is the one the class map names as next (`16DEC-PAGE-COUNT-ARMS-...`: "the next step is a
MEASUREMENT, not a construct"): Google's own render, all 13 refusals, twice for three of them, 13 of
13 measured with a provenance hash per document. It clears no refusal, and it says why:

* **All 13 spend more height in Google than the model charges, by more than the model's own room.**
  `300_prescription_rx` model 820.0 pt on an 842 pt sheet (+22.0 room) with Google ink at 836.4 and
  spilling; `itr` 802.5 / +39.5; `price-list-right` 760.0 / +82.0; `script-devanagari` 573.0 /
  +268.9; `eq-matrix-05` 339.9 / +502.1.
* **Two mechanisms.** Seven documents are simply over-full and spill the last chunk. Two —
  `363_warranty_card` page 1 ink **439.8** against a source that draws to 785.5, and `eq-matrix-05`
  page 1 **484.0** with 88 of its 173 words on page 2 — break at half height, and every row of both
  carries `w:cantSplit`. Removing `cantSplit` cannot close either: Google spends 882 pt on 363's 161
  words against the source's 785.5, so it is 2 pages at any break position.
* **The store is wrong about three of the thirteen.** `benchmarks/gverify` holds 12 / 12 / 13 for
  `041122`, `Fillable`, `Prakashan`; measured today, twice, on the tree's own bytes: **14 / 14 /
  19**. Eight of the 13 compare byte-identical by content hash to the corpus cache, so the build is
  the tree's. This settles the "12/12/13 vs 14/14/19 — UNVERIFIED" contradiction in the arms map in
  favour of 14/14/19. The refusal count is unaffected: all three are refused either way.

## What remains, and the arm the numbers name

13 Google refusals, 5 LibreOffice refusals, pending 246 of which 222 closeable by a patch. The next
arm on `[page-count]` is located, not guessed: on `300`'s own Google export the four medicine rows
lay at **21.5 pt** pitch where `w:trHeight` declares 340 tw = **17 pt**, and the cell's first
paragraph carries `w:before="221"` — the row is laid at `before + natural line box`, while
`flowTwOf` charges the cell's line at its declared `w:line="11"` (0.55 pt). Four rows × 4.5 pt is
18 pt of the 23 pt `300` needs, and the existing shave never fires because the model says the page
fits. `laidTw()` already models this for `w:trHeight`; the cell's own line box has no such model.

## Timing

| | |
|:--|:--|
| Slot window | 09:33 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 4 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 1 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| other - not attributed to a tool | **1 min** | `######################` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `gverify classify: regenerating DEFECT-CLASSES-GOOGLE.md`
- `classifier released`

**That timing block is not this run's, and the tool that printed it is reading someone else's slot.**
It reports a 09:33 slot window, 1 minute and 4 beats; this run claimed at 03:47Z (09:17 IST) and
released at 04:14Z. 09:33 IST is when the **classifier** cron took the timeline, and `report.py`
stamped its window from the newest slot record rather than this sandbox's own claim — the same
defect `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` names, now firing in the
other direction (a run's window replaced by another agent's). Measured by the claim clock, this run
ran **27 minutes**: 13 of them two Drive render rounds (13 documents, then 3 again), 8 the engine
build and 13 conversions, the rest reading the class map and writing the finding.

Nothing was deleted, nothing was exempted, no detector was loosened, no secret was written, and
nothing was written to the user's Drive root — `gpage.py` deletes its own copies in the staging
folder.
