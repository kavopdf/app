# 1 Jan 2027 — the mixed-size clause: an INDEPENDENT scope for the pitch-exact face box (measured, not landed)

**One line.** The attempt-104 pitch-exact face box was measured this run under a *different*
document scope — **no paragraph whose text-bearing runs carry more than one `w:sz`** — and it gives
the same gain (61_two_col_abstract_spanning CLEAN in Google **and** LibreOffice) with **no document
worse in either renderer**. It landed by another route (drift-chain scope, commit 71c1c17b4); this
file records the second scope and the measurement that justifies it, because the clause is the one
thing that removes the only loss the wider arms kept producing.

## The measurement (both legs, the full corpus, 1 Jan)

Engine `f5193414609c56b2` (fingerprint `38b601b0fbf82a8d`), 244/244 converted.
Change: `flowFromBox` computes

```java
final boolean pitchExact = pitch > 0f
        && Math.abs((long) beforeTw + lineTw - Math.round(pitch * TWIPS_PER_PT)) <= 2L;
```

and the `spacing()` call passes `autoBoxFaceEm(p, b.size)` where
`ctx.inColumn || (pitchExact && facePitchDocOk)`. Document scope: `tallestRunPt(result) <= 18 pt`,
`ctx.shaveTw == 0` on the first pass **and** the arm pass (new `Ctx.shaveTw` counter at
`shaveToFit` / `shaveEvenly` / `shaveLastGap` / `shaveFootRow` / `shaveBandGap`),
`tableRowCount(result) <= 1`, and `!hasMixedSizeLine(firstPassXml)`.

### Without the mixed-size clause: 12 of 244 moved

| document | mixed-size paragraphs | Google | LO | LO share5 |
|---|---:|---|---|---|
| 61_two_col_abstract_spanning | 0 | 41/42 -> **42/42** | 41/42 -> **42/42** | 18.27 -> **3.42** |
| 39_small_caps_letter_spacing | 6 | 37/42 unchanged | 38/42 unchanged | 57.37 -> **59.03 (WORSE +1.66)** |
| 09_stamp_font_not_embedded | 2 | same | same | same |
| checkbox-mixed-07 | 3 | same | same | same |
| checkbox-ticked-06 | 4 | same | same | same |
| the other 7 moved | 0 | same | same | same |

### With the clause: 8 of 244 moved

All 12 re-measured through Google and LibreOffice (release `p2w-att104b-facescope-1jan`, suffix
`att104bfacescope`): **only 61 changed** — 41/42 -> 42/42 on both legs, `18_displacement` cleared,
nothing lost, nothing refused. LO pixel instrument (`measure-moved.py`): **WORSE 0, BETTER 1,
SAME 11**. Google clean 45 -> 46, LibreOffice 79 -> 80, refused 0/0.

## Why the clause is principled, not a fitted threshold

The face box is `r_face * (the w:sz the reader is given)`. The arm takes the **face** from the
paragraph's tallest run (`tallestFace`) and the **size** from the paragraph's box (`b.size`). On a
single-size paragraph those are the same number. On a mixed-size paragraph they are not, and the
line box the reader lays is the tallest run's — so the arm's arithmetic is only exact where the
paragraph has one size. 39 is the document with six such paragraphs and it is the only document the
unscoped arm made worse.

## What this saves

Without the clause the arm is refused by `regress.py --check` on
`39_small_caps_letter_spacing` LO share5 57.37 -> 59.03 (a DEEPENED debt row). The documented route
exists — a rewritten `DEBT-JUSTIFIED.json` entry plus `--freeze-debt` in the same commit, as
attempt 85 did for `legal-pleading-us-01` 44.10 -> 50.48 — but the mixed-size clause removes the
need for it entirely: no debt deepened, no justification spent.

## Note on concurrency

This run's own commit (engine `f5193414609c56b2`, same 61 gain) was not pushed: by the time it was
ready, attempt 104 had landed on main from a concurrent run (commit 71c1c17b4, drift-chain scope,
engine `0bb317f05f7da4c8`, 4 of 244 moved, Google 46 / LO 80). The two are independent predicates
that reach the same clean document. This file records the second one so it is not lost.
