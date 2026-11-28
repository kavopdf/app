# ag-google-line-01: "Google rewrites `lineRule="exact"` to a multiple of natural pitch" — the arithmetic is right, the claim is already REFUTED by this repo's own Google numbers

**28 Nov 2026 · relay slot 19:15 · one delegated research agent (`ag-google-line-01`) · no engine change**

## What the agent was asked

Whether Google Docs, on import, degrades `w:spacing/@w:line` with `@w:lineRule="exact"` into a *multiple*
of the font's natural line height, and keeps `w:before` verbatim — which, if true, would mean every
hairline `w:line="11"` box this engine writes is re-read by Google as `(11/240) × naturalPitch` and every
baseline drifts by a face-dependent amount.

## What it answered

1. `w:trHeight/@w:val` runs from the row's top edge to the bottom of the content area; with
   `hRule="exact"` Word adds the largest bottom cell padding on top of it. The ECMA-376 text does not say
   whether padding is inside the number; the Microsoft implementation note does.
2. Google Docs has no exact line spacing — the claim: on import it keeps `w:line` but rewrites the rule
   to `auto`, so the value becomes a multiple of the paragraph's natural line height; the Docs API exposes
   `lineSpacing` only as a percentage of normal. It keeps `before`/`after` verbatim.
3. Google's row height is a **minimum**, not a maximum: a row whose content exceeds the declaration grows,
   nothing is clipped. (This agrees with `FINDINGS/18_displacement-GOOGLE-IGNORES-TRHEIGHT-1045`.)
4. Ranking of Google-safe vertical controls: `w:before` (absolute, kept as-is) > empty spacer paragraph
   (quantised to a whole pitch) > `w:vAlign` (three states only) > `w:line` exact (degraded — do not rely).
5. Formula offered: `w:before = y_target − padTop − (P_docs − D)`, with `P_docs = (w:line/240) × (A+D+G)`.
   The agent marked its own baseline-anchoring and rounding as **inference**, and said to calibrate once.

## Why claim 2 does not change anything here

The repo has already measured this exact question on the Google side, and the answer is the opposite:

> `FINDINGS/18d-WLINE-GOOGLE-MEASURED-AGENT-28NOV.md` §5, on `35_four_typefaces_one_page`: cells are
> emitted as `w:line="12" w:lineRule="exact"` (0.60 pt), and the **measured** row pitch in Google is
> **18.75 pt against 19.00 pt asked** — not 10.4 pt, which is where a natural-pitch substitution would put
> it. The agent that wrote that finding called the substitution claim falsified "by about 13 pt".

So the "Google charges `r × naturalPitch`" model is **not** what Google does to these cells, and acting on
it would have replaced a construct whose error is 0.25 pt with one whose predicted error is 13 pt. This is
the fourth time a natural-box substitution has been proposed and the first time it has been checked against
the Google numbers already in the repo.

**What survives is item 4, and it is worth keeping:** `w:before` is the only sub-line vertical control
Google honours 1:1. That is already the engine's own doctrine — `DocxWriter.java:6975-6985` says exactly
this and cites `18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005-agentA` — so the agent's answer corroborates a
decision already taken rather than proposing a new one.

**And item 3 is a live hazard worth naming:** a row grows in Google when its content exceeds the
declaration. Every "make the cell fill its row" change in `DocxWriter` therefore adds height to the
document as soon as its arithmetic is one twip over, which is the shape of the `402_calendar_month_grid`
breakage already recorded in that file. Any future deficit change must assert `before + box <= trHeight`
before it ships.

## Recorded as

Agent `ag-google-line-01`, class `18_displacement`, registered in `HANDOFF.json`. It ran inline (this is a
scheduled run: a background agent's result has nowhere to land), 43 s, no file written by it.
