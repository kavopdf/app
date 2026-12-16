# P2W Fixer - Run Report

**16 Dec 2026 · slot 10:56 → running IST · 66 min**

## Stage, and the two numbers that decide it

**STAGE A.** `gverify.py --report`, copied:

```
refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
```

Google is primary and refuses **9**, LibreOffice refuses **0**, so `[page-count]` is the only legal
row and nothing else was taken.

The nine: `041122-Account_Opening_Form`, `300_prescription_rx`, `330_cad_drawing_sheet`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `eq-matrix-05`,
`itr-computation-with-slab-table`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`.

## Clean count, both renderers side by side

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| pass every check offered | **13** of the 235 scored | **68** of the 235 scored |
| refused (page count) | **9 of 244** | **0 of 244** |
| measured on the engine in the tree | 244 of 244 | 244 of 244 |

`gverify.py --matrix` puts the two halves side by side: LibreOffice 68 documents pass every
check offered and Google 13, both out of the 235 that carry a Google verdict. `gverify.py --report`:
`244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)`.

## Patches in hand — one, and it did not land

The auto-construct floor in `DocxWriter.spacing()` writes the page's drawn *pitch* into `w:line`, and
under `lineRule="auto"` that field is 240ths of a line, not twips. Clamped to at most one line. Built,
whole corpus converted, 15 of 244 `.docx` changed, full 243-document pixel leg scored and published,
Google measured for `300_prescription_rx` against its HEAD control in the same session:

* **Google:** medicine header 249.8 → **219.0** pt, signature 778.9 → **748.1** pt — **-30.8 pt of the
  79 pt** the page is over. Page count 2 → 2; page-2 ink bottom 41.8 pt on both.
* **LibreOffice pixel leg:** 14 better or equal — `312_affidavit_stamp_paper` 64.13 → **1.49**,
  `341_shipping_manifest` 5.80 → 1.46, `300` 4.76 → 3.89, `381_incident_report_timeline` 1.43 → 0.56,
  `390_wide_data_appendix` 4.84 → 4.54, `375_attendance_register` 2.03 → 1.85 — and **1 worse**:
  `newspaper-2col-fullwidth-headline` 30.14 → **34.39**.

```
  debt ratchet: 1 document(s) move the debt and are NOT justified in this commit
    newspaper-2col-fullwidth-headline        DEEPENED 30.14 -> 34.39
  REFUSED. This commit would land a regression or an unmeasured engine. There is no override.
```

No discriminator between the winners and that one document was found that is not a fitted constant,
so none was invented. **Engine reverted, corpus rebuilt to HEAD, `regress.py --check` PASS on the
full corpus.** The patch and every number are committed as
`FINDINGS/16DEC-THE-AUTO-FLOOR-WRITES-A-LENGTH-INTO-A-MULTIPLE-16DEC-fixer.md` (commit `79a8f6ee`).

## Rows closed

**0.** Two attempts recorded, one of which paid 30.8 of the 79 pt the row needs without closing it,
and one of which proved the blocking regression is real.

## Attempts

| row | attempts | outcome | the measured number |
|---|---:|---|---|
| `page-count:300_prescription_rx` | 21 (held open — a refusal stands) | reverted | Google -30.8 pt, 2 pages → 2 pages; LibreOffice 15 docx changed, 14 better / 1 worse |
| `page-count:300_prescription_rx` | 22 | reverted | `newspaper-2col-fullwidth-headline` bisected: the clamp moves `CIVIC INFRASTRUCTURE` 139.2 → 97.5 pt in LibreOffice, same 1 page, same ink bottom 819.8 — the +4.25 is a real loss of drawn space, not a page-count artefact |

## What remains

* Google refuses **9**, LibreOffice **0**; `pending.py` reads `PENDING (160)`.
* `300_prescription_rx` is now 30.8 of 79 pt paid in one line of code. The two defects left are the
  ones already located and still unbuilt: the empty paragraphs that emit a full line in Google and
  none in LibreOffice (~22 pt) — the reader-side merge, no line box declared at all — and the UHID
  cell wrap that happens in Google only (10.4 pt). All three together were measured at **1 Google
  page** by hand on the byte (`AUTO-SLACK-ARM-…-16DEC-fixer.md` §4c).
* Any arm carrying this clamp must also carry that one document's leading back, or the gate refuses it.

## Subagents

None deployed. This run worked one angle alone and says so rather than claiming two: the pod
has one CPU and the slot went to a full-corpus conversion, a 243-document pixel pass and two Google
exports, which a second agent would have queued behind. Released with `--force` on that reason.

## Pipeline notes, measured this run

* A killed run leaves `.git/index.lock`; every later git call — **including `round.py --heartbeat`'s
  beacon push** — then fails with "remove the file manually to continue", and the slot looks dead
  while it is working. Hit twice this run.
* `corpus-slice.py -j 4` and `p2w.py` OOM on this 1.9 GB pod at the default JVM heap;
  `JAVA_TOOL_OPTIONS=-Xmx600m` with `-j 1` converts the whole corpus in 33 s.
* A full pixel pass is ~10 minutes when the corpus is already converted, not the 43 minutes
  `score-slice.py`'s header claims: four `p2w.py --budget 240` calls took the table from 0 to 243 of 243.
* `runclock.py` said `elapsed : 6 min`; the pod's own `started_at` says 66 minutes at the release. That is the open
  defect in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`.

## The txt
| | |
|:--|:--|
| Measured | **45 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing
| | |
|:--|:--|
| Slot window | 10:56 → 12:03 · 1h 06m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 281 |
| Longest silence | **9.8 min** — from 11:51:15, after `pending.py: reading the pending gate` |
| Silences over 2 min | 8 |
| Time with no tool call | **31 min of 66 = 47%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **27 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `##########` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 38 min, last heartbeat`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 239 to go`
