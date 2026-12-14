# The spacer split is load-bearing in the direction nobody tried — and the cumulative ledger is inert

**16 Dec 2026 · relay fixer slot (claim 04:20 IST) · STAGE A · `[page-count]` rows · engine in tree
`ee5a5b45773ee07f` · nothing landed on the engine · two arms measured, both refuted**

## The numbers this run started on, read from the tools

```
gverify.py --report : 244 verified | 13 pass every check offered | 216 fail at least one | 15 refused (page count)
                      on the engine in the tree (ee5a5b45773ee07f): google 244 of 244, libreoffice 244 of 244
                      refused (page count), both gates: google 15 of 244, libreoffice 6 of 244
gverify.py --matrix : LibreOffice 68 of 229 pass every check | Google 13 of 229
pending.py          : PENDING (233) - 220 closeable by a patch, 11 blocked on a Google measurement
classpick.py        : refused, PENDING FIRST
round.py --phase    : fix        round.py --status: round 1 of 3, 243 of 244 scored
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.
The 15 Google refusals, from the store (`benchmarks/gverify/*.json`, `status == page_count_refused`):

| document | Google | source | LibreOffice |
|---|---:|---:|---:|
| `041122-Account_Opening_Form` | 12 | 9 | 10 refused |
| `Account_Opening_Form_Fillable_filled` | 12 | 9 | 10 refused |
| `Prakashan_Print_Fidelity_Handbook` | 13 | 10 | — |
| `59_landscape_mixed_portrait` | 3 | 2 | — |
| `newspaper-2col-fullwidth-headline` | 2 | 1 | 2 refused |
| `300_prescription_rx`, `330_cad_drawing_sheet`, `363_warranty_card`, `401_trifold_brochure`, `bus-timetable-station-left-times-right`, `eq-matrix-05`, `itr-computation-with-slab-table`, `price-list-2col-dense-right-aligned`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08` | 2 | 1 | — |

The six LibreOffice refusals are those four plus `78_mixed_english_devanagari_line`,
`legal-indian-court-03` and `script-tamil-01`.

## What this run did before touching anything

Read `OWNERSHIP.md` in full, then `FIXER-BRIEF.md`'s page-count handoff blocks, then the last four
days of findings on this class. Deployed one read-only sub-agent to separate **measured** arms from
**argued** ones across both findings directories (547 + 965 files), because 15 runs have now been
spent on this class and the failure mode is re-deriving a refuted arm. It returned
`FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`: **52 arms, 44 tried
and measured, 8 untried**, with every line number re-read in the tree. That file is the map this run
worked from and it is the most useful artefact either attempt produced.

Instrument check first, on the six documents the per-page rewrite fires on:

```
-Dp2w.debugBudget=1 -Dp2w.debugFlow=1, ConvertOne, corpus PDF -> .docx
300_prescription_rx   exact=16002 google=18753 extra=2751 budget=16836 auto=16664  (172 slack)
330_cad_drawing_sheet exact=11339 google=12105 extra= 766 budget=11904 auto=11746  (158)
363_warranty_card     exact=15681 google=18666 extra=2985 budget=16836 auto=16465  (371)
newspaper-2col        exact=16389 google=29252 extra=12863 budget=16836 auto=16674 (162)
price-list-right      exact=16056 google=17133 extra=1077 budget=16836 auto=16187  (649)
eq-matrix-05          exact= 8447 google=13007 extra=4560 budget=16836 auto= 8324 -> ABANDONED
```

The rewrite fires on five of the six and lands each page under the sheet; Google answers every one
with a second sheet. That reproduces the 14 Dec measurement to the twip, so the state of the class
was confirmed before anything was changed.

## ARM 1 — the cumulative spacer ledger (`Ctx.spacerSplitTw`) — REFUTED, inert on both renderers

**The defect is real.** `Ctx.spacerSplitTw` is declared at `DocxWriter.java:1680` with the javadoc
"the guard is cumulative: a page with two tables spends its slack once, not twice". It is reset at
`:3049`, written at `:8269` — and **read nowhere**. The `roomTw` clamp at `:8237` was replaced by
`SPACER_SPEND_FRAC = 0.70` on 27 Nov, and with it went the only thing that ever consulted the page's
remaining slack. So every gapped table on a page spends 70 % of its own gap with no reference to
what an earlier gap already took. A split gap is delivered to Google as `w:before` 1:1 against
21.6 % for `w:line` alone, so the split makes Google draw up to 55 % **more** of every gap it spends.

**The arm** implemented the promise literally, scoped so that the first gap on a page is untouched:

```java
if (ctx.spacerSplitTw > 0) {                       // the page has already spent some of its slack
    int ledgerRoomTw = Math.max(0, slackTw - rowExcessTw - ctx.spacerSplitTw);
    if (spendTw > ledgerRoomTw) spendTw = ledgerRoomTw;
}
```

**Measured, full corpus.** Engine `1b3e487536ad2f49`. True changed set, `word/document.xml` hashed
against a clean HEAD build copied before the edit: **19 of 244 changed, 0 of 244 `.txt` changed.**
The clamp fired on 39 pages of `041122`, 15 of `itr`, 8 of `Prakashan`, 4 of `mobile-bill`, 3 of
`admit-card` (`-Dp2w.debugSpacer=1`, e.g. `041122 slack=84 spent=98 rows=105 want=68 clamped=0`).

| leg | result |
|---|---|
| LibreOffice pixel leg, all 19 changed documents, `p2w.measure_doc` | **0 worse, 0 better** — every `share5` identical to two decimals (`mobile-bill` 29.56, `041122` 98.65, `itr` 80.81, …) and every page count unchanged |
| Google page count, all 19 through Drive (`gpage.py`, unique suffix, 19 of 19 measured) | **0 of 15 refusals cleared** — `041122` 12, `Fillable` 12, `Prakashan` 13, `itr` 2, all unchanged from HEAD |

**Why it is inert, and why that is the useful part.** The construct keeps `before + line =
spacerTw` to the twip, so LibreOffice and Word lay the identical page — the arm cannot regress the
pixel leg by construction, which is exactly what a page-count arm needs. And in Google it removes
68–95 twips (3.4–4.8 pt) from each of those gaps and **does not move a single page count**, because
the pages it touches are over budget by more than that.

## ARM 2 — the direction arm 1 implies, tested directly — REFUTED, catastrophically

Arm 1 only works by *reducing* the split, so the next question is whether the split is the lever at
all. `SPACER_SPEND_FRAC` was made a system property (`-Dp2w.spacerFrac`, default 0.70 = HEAD bytes)
and set to **0** — the pure `w:line`-only declaration the engine had before 27 Nov. Four refused
table documents, converted and rendered through Drive with unique names:

| document | HEAD | `spacerFrac=0` | |
|---|---:|---:|---|
| `041122-Account_Opening_Form` | 12 | **15** | 3 pages worse |
| `Account_Opening_Form_Fillable_filled` | 12 | **16** | 4 pages worse |
| `Prakashan_Print_Fidelity_Handbook` | 13 | **20** | 7 pages worse |
| `itr-computation-with-slab-table` | 2 | 2 | unchanged |

**Removing 70 % of the split costs three documents 3, 4 and 7 pages.** The split is load-bearing,
and it is load-bearing in the opposite direction to the one every shave arm on this class has been
pushing. That is the finding: **no arm on the 15 may reduce the spacer split.** The 70 % fraction
is not a compromise that can be trimmed — at 0 it is worse by up to 7 pages on a document that was
already 3 over.

## Verdict

Both arms refuted by measurement on both renderers. `git checkout -- DocxWriter.java`, rebuilt,
corpus re-converted, `.stamp` back on `ee5a5b45773ee07f`, corpus verified **0 of 244**
`word/document.xml` and **0 of 244** `.txt` differing from the clean HEAD build.
`regress.py --check`: **PASS — nothing got worse in both formats, and the table matches this
engine.** Nothing landed on the engine. Google refusals 15, LibreOffice refusals 6, before and after.

## What the next run should know

1. **The spacer split cannot be reduced.** Measured, four documents, Drive: 12→15, 12→16, 13→20.
   Any arm whose net effect is a smaller `w:before` on a table gap has to clear that bar first.
2. **The cumulative ledger is not a lever and its absence is not the defect it looks like.** It is
   a real dead field and making it live is safe (byte-different, pixel-identical on 19 documents),
   but it moves no page. Do not spend a run on it again.
3. **The seven documents the rewrite lands under the sheet are not waiting on slack.** 172, 158,
   371, 162, 649 twips of slack and Google still spills them, and the 14 Dec band arm already
   measured that shaving to `GOOGLE_UNDERCOUNT_TW` clears one of seven and moves ink on the other
   six. The model is wrong about these pages by more than the band.
4. **`-Dp2w.spacerFrac` is the cheap way to measure any spacer arm**: one build, `ConvertOne`, and
   `gpage.py` on four documents. It was not kept (an engine commit on a reverted arm is a change
   nobody measured); rebuild it in one `sed` when needed.
5. The ranked untried arms, with verified line numbers, are in
   `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`. The top three
   are the newspaper band double-charge (`:3935`, `:4019`, `:6255-6272`), 401 as a shaded
   single-cell table instead of a page-relative anchored rectangle (`:3062`), and one shape per
   drawn path instead of one per fragment (`:1571`, `:7814` — 2,653 shapes for one source image on
   `041122`).

## What would overturn this

A Google render in which `spacerFrac=0` clears or holds a refusal on a document where the split was
being spent — the mechanism above predicts the opposite on every page whose slack the split
exhausted, and three of four documents confirmed it. Or a page whose overrun is smaller than the
68–95 twips the ledger removes, which would make arm 1 live; none of the 19 changed documents has
that shape.

## ARM 3 — the hairline vertical anchor lift — REFUTED, and it corrects the audit's headline

The per-page audit committed this run (`FINDINGS/16DEC-PER-PAGE-AUDIT-OF-THE-15-GOOGLE-REFUSALS-
41-PAGES-MEASURED-agent.md`) reported that **exactly one page of the 41 is over the paper in a
measurable renderer**: `401_trifold_brochure` page 1, LibreOffice ink 595.35 pt on a 595.30 pt
sheet, over by 0.05 pt = 1 twip, with the model claiming 3,597 twips of slack because a
page-positioned anchored box is charged nothing to the flow. That reads like the cheapest refusal in
the corpus.

The arm lifted an upright anchored box back onto the sheet when it overhangs the foot by at most
2 pt — `offYpt -= (offYpt + hPt) - pageHeightPt` inside the existing horizontal clamp in
`anchorShape`, scoped so a box that already fits is byte-identical.

**It is inert: 0 of 244 `word/document.xml` changed, 0 of 244 `.txt`.** Instrumented with
`-Dp2w.debugAnchorBottom=1`, the lowest anchored box bottom on that page is **545.40 pt** on a
595.28 pt sheet. Nothing overhangs. The 595.35 pt reading is LibreOffice's own stroke on a band
drawn to the page edge, not a box the document put outside the paper.

**So the audit's headline is a rendering artefact, and this is the correction.** Its page table and
its six named mechanisms stand — they are arithmetic off the model and the LibreOffice ink, and they
reproduce. Its ranking does not: there is **no** page of the 15 refusals that is over the paper by a
twip, and the "cheapest document to clear next" is therefore not `401`. A future run must not spend
itself on a 1-twip overhang that does not exist.

Reverted. Rebuilt, re-converted, 0 of 244 differing in either format, `regress.py --check` PASS,
`.stamp` back on `ee5a5b45773ee07f`.
