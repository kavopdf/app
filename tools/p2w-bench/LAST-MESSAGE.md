# P2W Fixer - Run Report

**16 Dec 2026 · slot 08:22 → running IST · 25 min**

**STAGE A. Google refused 9 of 244, LibreOffice refused 0 of 244** - the pair that decides the stage.
Both read live off `gverify.py --report` on `7cef7b3b4a2da27c`, 244 of 244 rows measured on the
engine in the tree. The pending list and every new class wait behind it.

**The two clean counts, side by side.** Google: **13** documents pass every check offered.
LibreOffice: **68** of the 235 pairs pass every check offered. Google is primary and it is the 13.
The .txt gate reads **233 clean, 11 failing** of 244.

**Slot.** The 08:03 claim never beat - `fixer_last_beat` read 07:01, 80 minutes old against a
45-minute `CLAIM_STALE_MIN`, and that run committed once and stopped. Force-released with the reason
in the finding, claimed 08:22 IST, released clean at the end.

**One patch in hand, not landed.** The line-box re-parameterisation: move the difference between the
declared exact line box and Google's own line height out of `w:before` and into `w:line`, so
`before + line` - what the page drew and what LibreOffice lays - is unchanged, while Google's charge
falls from `before + natural` to `before + line`. Gated and OFF as `-Dp2w.lineBox=1`.

Measured on Drive through `gpage-local.py`, HEAD control uploaded in the same session:

| document | source | HEAD control | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | **2** | **1** | **CLEARED** |
| `price-list-right-aligned-amounts` | 1 | store: 2 | **1** | **CLEARED** |
| `itr-computation-with-slab-table` | 1 | store: 2 | 2 | not cleared |

Two of three, on the primary renderer. Pixel leg, `screen.py --docs` on the first six changed
documents: **6 measured, 6 same, 0 better, 0 worse**. Byte audit, all 244: `word/document.xml`
changes on **112** and is identical on 132.

**Rows closed: 0. Attempts: 1** - attempt 77 on `00_page_count`, outcome `reverted`, 0 of 9 moved,
with the reason in `ATTEMPTS.json` and the full measurement in
`FINDINGS/THE-LINE-BOX-REPARAMETERISATION-CLEARS-TWO-OF-THREE-GOOGLE-REFUSALS-16DEC-relay.md`.
Two further arms were refuted inside it with numbers, not prose: `-Dp2w.autoSlackTw=4000` fires on
none of the nine refusals on this engine, and the judged-height gate is dead in both directions -
`eq-matrix-05` refused 3829 twips under budget, `62_two_col_newsletter_pull_quote` clean 6360 over it.

**What remains: 9 Google refusals, 0 LibreOffice refusals.** The next run has a construct that clears
2 of them, a measured 112-document blast radius and a 6-of-6 pixel screen. What it does not have is
the corpus pass. If `score-slice.py` on this arm reads no document worse on the pixel leg, Google goes
9 -> 7; if it reads one worse, the arm is refuted as a trade and that is its exhaustion reason.

**Run length: 25 minutes** held (claim 08:22 IST, release 08:47 IST), 29 minutes from clone to report.

## The txt

| | |
|:--|:--|
| Measured | **11.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 08:22 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 64 |
| Longest silence | **5.1 min** — from 08:28:27, after `corpus-slice: 20 of 201 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **16 min of 25 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| build - compiling the engine | **11 min** | `##########` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `######` |
