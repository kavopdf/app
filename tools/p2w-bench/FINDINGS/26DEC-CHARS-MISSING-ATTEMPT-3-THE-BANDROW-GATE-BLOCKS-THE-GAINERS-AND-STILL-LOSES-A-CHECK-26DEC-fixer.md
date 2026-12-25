# 26 DEC — `defect-group-big:chars-missing`, attempt 3/10: the gap-cap arm GATED ON `Ctx.bandRow` — the gate blocks 8 of the 10 carriers (they are band-row pages too), leaves 330 +2 checks and Prakashan −1. REVERTED.

**Run:** fixer, 26 Dec slot 04:00 IST · **Row:** `defect-group-big:chars-missing`, frozen ·
**Outcome: reverted** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **12 of 68 frozen rows still open**.

## Why this attempt, and how it differs from attempt 2

Attempt 2 (25 Dec, ledger) measured the **ungated** gap-cap arm: `-Dp2w.gapcap=20000` cleared 7
documents (one CLEAN) and turned `newspaper-2col-fullwidth-headline` (1→2 pages) and
`Prakashan_Print_Fidelity_Handbook` (10→11 pages) into **page-count refusals**, at both doses
20000 and 4000. (This run re-ran that arm before reading the ledger's last entry — see
`26DEC-CHARS-MISSING-GAP-CAP-ARM-REPLICATED-SAME-AS-ATTEMPT-2-26DEC-fixer.md`; it is the same
result and is not counted.)

Attempt 3 asks the question attempt 2 left: **is there a predicate that separates the 7 gainers from
the 2 refusers?** A sub-agent read (`26DEC-gapcap-discriminator-agent.md`, deployed this run) answered
**yes: the page is written by `columnPage()` as a fixed-height column-band layout-table row**
(`DocxWriter.java` `columnPage()` ~:4381, `w:cantSplit` + `w:hRule="exact"`). Both refusers are
band-row pages (newspaper: one 2-cell row `w:trHeight 11667 exact`; Prakashan: one 9006-tw row of 80)
and the agent's structural read said none of the 7 gainers is.

## The change built

* `Ctx.bandRow` — latched `true` at the top of `columnPage()` (after the `n < 2` guard), cleared in
  the per-page reset beside `ctx.inColumn`.
* `gapCapTwEff(ctx)` (the `-Dp2w.gapcap` instrument, re-derived onto HEAD) returns the old
  `GAP_CAP_TW` when `ctx.bandRow` is true, so a band-row page is never raised.

Engine `8bde57489fa5a25a` (with `P2W_PROPS=-Dp2w.gapcap=20000`), corpus converted 244/244.

## Measured — the gate blocks 8 of the 10 carriers

`word/document.xml` vs the HEAD manifest: **only 2 of 244 moved** (330, Prakashan) — the ungated arm
moved 10. The agent's structural claim is **refuted by measurement**: with `-Dp2w.debugCols` the
gainers are band-row pages too —

| document | pages with `bandRow=1` | ungated arm | gated arm |
|---|---:|---|---|
| `20_numbered_list_separate_column_txtpos` | 1 | 6 failed → **0 CLEAN** | blocked (HEAD bytes) |
| `magazine-2col-pullquote-spanning` | 1 | 9 → 4 | blocked |
| `newspaper-2col-fullwidth-headline` | 2 | REFUSED 1→2 pages | blocked (no refusal) |
| `Prakashan_Print_Fidelity_Handbook` | 15 | REFUSED 10→11 pages | **moved** |
| `66_two_col_footnotes_bottom` | 0 | 7 → 2 | blocked by the corpus post-passes |
| `330_cad_drawing_sheet` | 0 | 4 → 2 | **moved** |
| `gst-invoice-horizontal-rules-only` | 0 | 10 → 4 | blocked by the corpus post-passes |

The corpus path runs the post-passes (`_merge_carriers`, `_merge_baselines`, `_page_fit`, `_rowgap`,
`_linebox`) after ConvertAll; the raw ConvertAll output of the gated build DOES differ from HEAD on
66/20 (checked by hand), and the post-pass brings those bytes back to HEAD's.

## Measured — Google (primary), both moved documents

`gcheck.py --tag p2w-gapcap-bandrow-26dec --suffix gcapbr26`, 2 of 2 scored, **0 refused**:

| document | HEAD | this arm |
|---|---|---|
| `330_cad_drawing_sheet` | 43/47 (fails `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor`) | **45/47** — gained `04_chars_missing`, `45_char_accuracy` |
| `Prakashan_Print_Fidelity_Handbook` | 29/47 | **28/47** — LOST `23_line_pitch` |

Google refused 0 → 0. Clean 28 → 28. **A document gets worse by one check → reverted.**

## Reverted state

    git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo
    build-engine.sh -> engine 108b18688a15b3fc; corpus-convert --ensure -> 244 at 108b
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean

## What attempt 3 proves

* The `bandRow` predicate is **not** the discriminator: the gainers are band-row pages too (the
  agent read the docx `w:tbl` structure, and a band row is not the same thing as the `w:trHeight
  exact` row it expected). A `bandRow` gate leaves 2 carriers and costs a check on one of them.
* The gap-cap ceiling stays a real lever on `04_chars_missing` (330 gains 2 checks under the gate
  alone) but no scope found so far keeps the 7 gains without the 2 refusals.
* **Do not re-spend**: the ungated dose sweep (20000, 4800 — and attempt 2's 4000), and the
  `bandRow` gate. The row is now **3/10**.

## Artifacts

    releases  p2w-gapcap-bandrow-26dec (2 .docx)   [also p2w-gapcap-26dec, p2w-gapcap4800-26dec from the replication]
    ledger    ATTEMPTS.json defect-group-big:chars-missing attempt 3/10, reverted
    agent     26DEC-gapcap-discriminator-agent.md (read-only; its structural claim measured false)
