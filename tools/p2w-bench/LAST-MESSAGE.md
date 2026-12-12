# P2W Fixer - Run Report

**12 Dec 2026 · slot 06:32 → running IST · 7 min**

## Which stage, and the two numbers that decide it

**STAGE A.** Google refused **21**, LibreOffice refused **7**. While either is above zero the only
row a run may take is a `[page-count]` row, so that is the whole of this run's work.

Clean counts, side by side, on the engine in the tree (`73963ce9cfcf57b9`), from
`gverify.py --matrix`:

    Google Docs : 13 of 244 documents pass every check offered
    LibreOffice : 66 of 244 documents pass every check offered

Google is the primary and the number that matters; the LibreOffice number is here because it is the
second gate, never on its own.

## What moved before this run touched anything

The measurement caught up while the fixer slot was dead. At 00:59Z the baseline released with the
`.txt` refreshed and the LO leg at 244/244 on the tree engine, and at 01:01-01:02Z a live gverify run
took the Google leg from 140 to **244 of 244 measured on `73963ce9`**. Before that, 243 of 244
records sat on `fd52b320` and, under OWNERSHIP 4b, no corpus number was true. Every figure above is
from after that pass.

## The slot

The `:50` claim (00:25:27Z, `d3d1262bd`) produced **no beat, no tool call, no commit of its own** for
36.8 minutes. Its only liveness field was the claim stamp: `fixer_last_beat` was 53.6 minutes old and
belonged to the previous run, which released at 00:04:44Z. A sweep covering 131 fixer claims (07-12 Dec, sub-agent)
puts the silence of dead claims at median 3.2 min, p90 18.2, and the five that actually held the slot
were cleared at 35.8-54.4 min. 36.8 is past all of them, so the slot was released `--force` (reason
in `BLOCKERS.md`) and re-claimed at 06:33 IST.

A baseline run claimed at 00:38:39Z in the same window and was **left alone**: `health.py --json`
said `stages.txt.current = False`, so BASELINE-BRIEF section 0 ordered it the full conversion, a job
that by design pushes nothing for tens of minutes. Its silence was explained by its instruction set;
the fixer's was not. It finished at 00:59Z.

## Patches in hand, and which landed

**None landed. One attempt, reverted, with its numbers.**

`page-count:77_arabic_rtl_document` (attempt 1 of 5): the source is 1 page, the Google render of the
tree's `.docx` is 2. Change tried: `<w:rtl/>` on every run and table cell whose text contains an RTL
character. Built (engine compiled, 228 documents converted), measured through Google, compared
against HEAD:

    HEAD                    2 pages, 88 text lines
    with w:rtl              2 pages, 88 text lines
    source                  1 page,  39 text lines

It moved nothing, so it was reverted: the reversal is a paragraph-level property, and a bidi
paragraph re-reads `w:ind w:left` as the START edge, which is this writer's whole positioning model.

**Then the mechanism was measured, and it is not the glyphs and not the footer.** The same line
measures 183.5 pt wide in the source and 185.2 pt in the Google render - the Arabic is shaped. The
surplus sheet carries the signature block, and the body ends at 782.3 of a 842 pt page. The page is
written in the **auto construct**, whose line box is `AUTO_LINE_EM = 1.15` em for every face; on the
same document, `-Dp2w.autoEm=1.7` renders **1 page** in Google (last body block 782.3 -> 742.1 pt).
The auto box for a NotoNaskhArabic face is bigger than 1.15 em, so the paragraph pitch is
under-charged by ~6 pt a paragraph and 20 paragraphs is the 118 pt overrun.

Not landed, on purpose: a per-face auto box changes every document written in that construct and
needs the full-corpus regression before it can be committed, and this run did not have the window.
Written up in `FINDINGS/PAGE-COUNT-THE-AUTO-BOX-IS-FACE-SPECIFIC-12DEC-relay.md`, recorded in
`ATTEMPTS.json` as `reverted`.

## Rows closed

**0.** One attempt, on one `[page-count]` row; the row stays open at attempt 1 of 5.

## What remains

    21 Google refusals, 7 LibreOffice refusals, 0 of 244 exempt apart from 416_many_tiny_pages
    pending.py: 248 rows - 211 closeable by a patch, 33 blocked on a Google measurement, 26 with no verdict
    clean: 13 of 244 Google, 66 of 244 LibreOffice, against a target of 243 of 244 on both

## How long

Slot 06:33 IST to now; the run itself began at 06:12 IST and spent its first 21 minutes establishing
that the `:50` claim was dead rather than working.

## The txt
| | |
|:--|:--|
| Measured | **16 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing
| | |
|:--|:--|
| Slot window | 06:32 → running · 8 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 65 |
| Longest silence | **2.4 min** — from 06:33:20, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 7 = 33%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#########` |
| build - compiling the engine | **4 min** | `#############` |

