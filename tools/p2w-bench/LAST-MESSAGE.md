# P2W fixer — slot 22:59 -> running IST · 13 Dec 2026

**STAGE A.** Google refused **16**, LibreOffice refused **7** — both above zero, so Stage A is the
only work and `[page-count]` the only row kind. Stage B (pending) and Stage C (new documents) did
not run, and could not.

## The two numbers, side by side

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| Documents clean in Google | **13** | — |
| pass every check offered | **13** | **66** |
| refused on page count | **16** | **7** |
| refused by both | 4 | 4 |

`gverify.py --report`: `244 verified | 13 pass every check offered | 215 fail at least one | 16
refused (page count)`, on the engine in the tree `a8562a56bb5e7cb3`, with 244 of 244 Google and 244
of 244 LibreOffice results carrying that engine. `pagecount.py`: `Google refused 16, LibreOffice
refused 7, refused by both 4, Google-only 12`. The corpus is 244 documents; the renderer comparison
is drawn over the document pairs that carry both numbers.

Neither refusal count moved this run. **0 documents became clean in Google; 0 in LibreOffice.**

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| **1 check from clean** | **32** documents |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Patches in hand

**One, built and measured on both legs, and REFUTED — not landed.** `googleLineExcessTw`, the
per-line term every recovery arm is aimed with, was the formula for the old `LINE_FACTOR` box
(`1.11 * size` twips a line) and not for the hairline HEAD actually writes. It was rewritten to
Google's documented charge, built, and the 13 one-page refusals converted.

* **LibreOffice leg moved a long way the right way:** newspaper 2 pages → **1**, 300 bottom
  838.2 → 801.6 against a source 802.5, bus-timetable 686.8 → 807.7 against 809.4,
  price-list-2col 755.6 → 810.5 against 812.2. One document worse: price-list-right 804.7 → 766.2.
* **Google leg, one Drive round trip per document: 0 cleared.** 59_landscape_mixed_portrait
  **3 → 4 pages**, newspaper **2 → 3 pages**, the other 11 unchanged.

Refuted on the renderer that matters, reverted, tree at HEAD. The numbers, and what the refutation
proves about the auto rewrite being load-bearing in Google, are in
`tools/p2w-bench/FINDINGS/PAGE-COUNT-THE-13-RE-MEASURED-THE-PREDICTOR-REFUTED-AND-THE-GAP-THAT-GOOGLE-REPEATS-13DEC-fixer.md`.

**Two, and the second is the one that matters.** `lineRule="atLeast"` with the drawn pitch as
`w:line` — the one construct both renderers expand to `max(natural, w:line)` — with the guard asking
the **reader's** line height per family (Indic 1.555, Liberation Serif 1.277, Liberation Sans /
Arial / DejaVu 1.164) instead of the PDF's font descriptor, which is what refused the previous arm.
Built, 19 refused documents converted, LibreOffice-rendered, and all 19 rendered through Drive.

* **Google: 6 cleared, 13 unchanged, 0 worse.** 363_warranty_card 2 → **1**,
  59_landscape_mixed_portrait 3 → **2**, bus-timetable 2 → **1**, price-list-2col 2 → **1**,
  price-list-right 2 → **1**, script-devanagari 2 → **1**.
* **LibreOffice: 0 page-count movements on all 19** — the same seven refusals, no more, no fewer.

**It is not landed, and that is the honest outcome of this slot.** The commit gate's ink half
(`share@5` on the full corpus) was not run, and it is the half that refused the previous arm on 20
documents. One document proves the construct still fires somewhere: `script-devanagari-heavy-08`'s
`document.xml` md5 differs from HEAD (`6a77f84ff57f` → `78a7396ffc4d`). The patch, the numbers and the
six-step landing plan are in
`FINDINGS/PAGE-COUNT-ATLEAST-WITH-THE-READER-FACE-GUARD-CLEARS-SIX-AND-AWAITS-THE-INK-CHECK-13DEC-fixer.md`
and `FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch` (261 lines, applies cleanly).

The tree is at HEAD. Neither arm is committed.

## Rows and attempts

| | |
|---|---:|
| Document-moves this run | **0** — 2 attempt(s), 0 kept |
| Not scored - page count did not match | **16** of the 244 gverify saw |
| Rows closed | **0** |

Two attempts recorded, each with its measured number on both renderers: the predictor arm on
`page-count:bus-timetable-station-left-times-right` (attempt 3/5) and the atLeast arm on
`page-count:363_warranty_card` (attempt 1/5), plus one measurement pass that re-measured all 13
one-page refusals through Drive today rather than trusting the store.

## What this run actually established

1. All 13 one-page refusals still render 2 pages in Google on the current engine (59 → 3 of 2).
   The store is current, not stale.
2. **Six of them are geometrically right and still refused.** For 330, 363, 401, eq-matrix,
   price-list-right and script-devanagari the LibreOffice render reproduces the source to within
   1.4 pt, and Google still makes two sheets. No gap-shaving arm can clear those — there is no
   geometry error to shave. This is why 29 arms have not moved the class.
3. **Google repeats a space-before at the top of the page it breaks to.** 363_warranty_card carries
   `w:before = 7505` twips = 375.25 pt; LibreOffice renders it exactly (785.3 against the source's
   785.5), Google puts it on page 2 at y = 418.73, and 418.73 − 375.25 = 43.48 pt = the section's
   top margin. The page is only ~2 pt over. 300 (7754), 59 (4733, 4081), newspaper (3821 twice) and
   330 (2015) carry the same shape.
4. **Two documents cannot be reached by any existing arm**: eq-matrix-05 and
   script-devanagari-heavy-08 are pages the model says have 190–345 pt of slack, so nothing rewrites
   or shaves them while Google fills the sheet. eq-matrix's source page is two-thirds empty and
   Google still needs a second sheet, so Google is laying that table at roughly twice the drawn
   height — a gap shave cannot pay a 2x.
5. **`carriesRtlText(pg)` gates the only even-shave arm that has ever worked.** The mechanism has
   nothing to do with RTL; the gate exists because the one document it was proven on was Arabic — a
   rule written for one specific document. It must not be widened until (4) is fixed, because with
   the predictor over-stating the debt by up to 10x it would shave 96 pt where 14 pt is owed.

## The txt

| | |
|:--|:--|
| Measured | **16.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## What remains

Google refused 16 (12 of them one page that renders as two), LibreOffice refused 7. Pending 236
rows, 20 of them blocked on a Google measurement. Nothing in Stage B or Stage C was touched.

## Timing

| | |
|:--|:--|
| Slot window | 22:59 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **11.8 min** — from 23:03:48, after `stage A: reading page-count decision tree` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 32 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **11 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#######` |

Claimed 22:59 IST. Three engine builds (HEAD, the predictor arm, the atLeast arm), 48 documents
converted (13 at HEAD, 13 on the predictor arm, 19 on the atLeast arm, 3 HEAD controls), 45
LibreOffice renders, and 45 Drive round trips — 13 at HEAD, 13 on the predictor arm and 19 on the
atLeast arm, every one measured, none of them a retry of another.
