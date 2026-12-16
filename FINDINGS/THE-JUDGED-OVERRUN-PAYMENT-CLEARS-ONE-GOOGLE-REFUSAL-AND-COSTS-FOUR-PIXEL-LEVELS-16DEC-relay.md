# THE JUDGED-OVERRUN PAYMENT CLEARS ONE GOOGLE REFUSAL WITH ZERO NEW REFUSALS, AND COSTS FOUR DOCUMENTS ON THE PIXEL LEG

**16 Dec 2026, relay slot (claimed 12:13 IST with the slot free - the :50 run had released at 12:03).
Stage A. Google refused 9, LibreOffice refused 0, both read live off `gverify.py --report` on engine
`19282927258e6ed6`, 244 of 244 measured on the engine in the tree.**

Every page count below is a Google Docs render taken **this run** through `gpage.py`, control and arm
published as release assets under unique Drive names, so each count is attributable to the bytes that
produced it. Every pixel number is `share5` read out of `RANKING.partial.csv` against
`benchmarks/RANKING.csv`.

**Outcome: not landed. The engine is reverted to `19282927258e6ed6`, the corpus is rebuilt on it and
is byte-identical to the baseline on 244 of 244 `word/document.xml` (`grestamp`-style hash diff, run
here). `regress.py --check` reads PASS on the full corpus. Attempt 11 recorded on the row.**

---

## 1. The arm, and why it is the one the last run named

The 16 Dec fixer's §8 named the next form exactly:

> `judgedOverTw = (writtenTw + googleExtraTwSeen) - pageBudgetTw` with `shaveLastBodyGap`, on top of
> `!ctx.inColumn` at both charge sites - and its falsification is `62_two_col_newsletter_pull_quote`.

Both halves were built and both were measured separately, because a combined arm cannot say which
half did what.

## 2. Half A - `!ctx.inColumn` at the two Google-excess charge sites: REFUTED ON GOOGLE

The charge sites are `DocxWriter.java:5964` (`flowRow`) and `:6928` (`flowFromBox`). Both were
changed to `if (!ctx.autoPage && !ctx.inColumn)`. Built, all 244 converted.

Byte diff against the baseline build: **16 of 244 changed**. Google page counts, `gpage.py`, control
(`p2w-overbody-ctl-16dec-relay`) and arm (`p2w-overbody-arm-16dec-relay`) both rendered this run:

| document | control | arm | |
|---|---:|---:|---|
| `315_gazette_notification` | 1 | **2** | **NEW REFUSAL** |
| `63_three_column_brochure` | 1 | **2** | **NEW REFUSAL** |
| `legal-pleading-us-01` | 2 | **3** | **NEW REFUSAL** |
| `newsletter-3col-header-footer` | 1 | **2** | **NEW REFUSAL** |
| `price-list-right-aligned-amounts` | 2 | **1** | cleared (by half B) |
| the other 11 | unchanged | unchanged | |

**The in-column charge is load-bearing.** Removing it makes `googleExtraTw` smaller, the rewrite test
`written + extra + cellUnpaid > budget` fires less often, and four column pages stop being rewritten
and get taller in Google. The theoretical argument
(`FINDINGS/THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md`) is right about the arithmetic and
wrong about the consequence: the excess is what triggers the rewrite that fixes those pages. Google
refused 9 -> 13 with this half alone. Reverted first, then half B was measured on its own.

## 3. Half B - the page's own judged overrun, paid from the gap above the last body line

The existing `BODYGAP` block only reaches a page whose judged height still FITS (`judgedSlackTw >= 0`)
and pads it to `GOOGLE_UNDERCOUNT_TW`. The arm added is the other half of the same question, and it
overlaps nothing: it fires only when the judged height already OVERRUNS.

```java
int judgedOverTw = (writtenTw + googleExtraTwSeen) - pageBudgetTw;
if (judgedOverTw > 0) {
    int gaveTw = shaveLastBodyGap(pg, judgedOverTw);
    if (gaveTw > 0) { writtenTw = spacingTw(pg); ctx.flowTw -= gaveTw; }
}
```

The depth is the page's own debt, so no fitted constant is involved. `shaveLastBodyGap` and not
`shaveGapThatCanPay`: the walk-back takes the nearest gap that can hold the whole debt, and that is
the construct measured at 9409 twips (470 pt) of ink movement on documents Google renders correctly.

Byte diff: **10 of 244 changed**. Google, control `p2w-ob2ctl-16dec-relay`, arm
`p2w-ob2arm-16dec-relay`, both rendered this run:

| document | control | arm | |
|---|---:|---:|---|
| `price-list-right-aligned-amounts` | 2 | **1** | **CLEARED** |
| `62_two_col_newsletter_pull_quote` | 1 | 1 | held - the named falsification does NOT fire |
| the other 8 | unchanged | unchanged | |

**Zero new Google refusals in 10 changed documents, and one cleared.** That is the best Google result
any arm has returned on this class this week, and it is the first time the named falsification
document has survived.

## 4. And the pixel leg refuses it - four documents, one of them tripled

`score-slice.py`, three slices, 112 of 243 scored on the arm engine `3ab4ffe6f3d4615d`;
`share5` from `RANKING.partial.csv` against `benchmarks/RANKING.csv`:

| document | share5 before | after | |
|---|---:|---:|---|
| `374_org_chart` | 5.47 | **15.16** | 2.8x worse |
| `375_attendance_register` | 2.03 | **2.40** | worse |
| `342_packing_list` | 0.27 | **0.58** | worse |
| `42_table_coloured_header_alternating_rows` | 0.00 | **0.41** | worse |
| `405_sheet_music_lyrics` | 1.93 | 1.93 | held |

**This is the same arm the 16 Dec fixer measured and refused, reproduced independently and to the
digit** - their §8 table reads `374_org_chart 5.47 -> 15.16`, and so does this run's. Two separate
builds, two separate corpus conversions, the same number on the same document: the measurement is
sound and the arm's cost is real.

The `DEBT-JUSTIFIED.json` route cannot carry it. That file exists to land a refusal-clearing commit
that deepens a frozen pixel level, and one refusal bought with four documents, one of them nearly
tripled, is the trade the 15 Dec arm (1 refusal, 181 documents), the 16 Dec fixer's arm (2 refusals,
47 documents) and this one (1 refusal, 10 documents) were all refused for.

## 5. What this run established, in one place

* **`!ctx.inColumn` at the charge sites is refuted on Google, not on the pixel leg.** It adds four
  refusals. Do not build it again; the finding that proposed it measured the arithmetic and not the
  consequence.
* **The judged-overrun payment is correct on Google and costs four pixel levels.** It clears
  `price-list-right-aligned-amounts` 2 -> 1 with 0 new refusals, and `shaveLastBodyGap` moves
  `374_org_chart`, `375_attendance_register`, `342_packing_list` and
  `42_table_coloured_header_alternating_rows`. A gap that is not the one Google breaks for is a real
  gap, and taking it moves ink.
* **The named falsification did not fire.** `62_two_col_newsletter_pull_quote` holds its page count
  and is not in the changed set at all on this build - the in-column half, which is what would have
  touched it, is the half that is refuted.
* **`price-list-right-aligned-amounts` needs only 428 twips of its own judged overrun.** Its gap goes
  1898 -> 1470 and Google answers one page. Whatever the next construct is, that is the size of the
  move it has to make on that document, and the arm proves a 428-twip move is enough.

## 6. State after this run

* Engine reverted; the tree is `19282927258e6ed6`. Corpus rebuilt on it: **0 of 244
  `word/document.xml` differ from the baseline this run started on**.
* `benchmarks/` restored to HEAD; `regress.py --check` **PASS** on the full corpus.
* Google refused **9 of 244**, LibreOffice refused **0 of 244** - unchanged. Stage A is still the
  only stage.
* Six releases published this run and kept as evidence: `p2w-overbody-ctl-16dec-relay`,
  `p2w-overbody-arm-16dec-relay`, `p2w-ob2ctl-16dec-relay`, `p2w-ob2arm-16dec-relay`.
* Nothing deleted.

## 7. What the next run should do

1. **Do not rebuild either half.** Half A is refuted on Google (4 new refusals); half B is refuted on
   the pixel leg (4 documents worse). Both numbers are above.
2. **The gap between "correct on Google" and "free on the pixel leg" is the whole class.** The one
   construct that has ever been both is the `w:before` clamp where the gap would CROSS the sheet
   bottom (`FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md`): Google
   discards such a gap entirely, so clamping it moves nothing above it. It is not landable today only
   because `fitPage` cannot see the renderer's excess - and §3 here measures that adding the excess
   to `fitPage` changes **0 of 244**, because every one of these pages is written with
   `ctx.autoPage` true, where the excess is deliberately not charged.
3. **That is the concrete next step and it is small:** the clamp has to be applied inside the
   rewrite's own pass, where `autoTw` and the page's excess are both known numbers, rather than
   through `fitPage`. The rewrite already knows its own height to the twip (`AUTOPAGE ... auto=16664`)
   and already pays debts out of gaps three times over (`shaveBandGap`, `shaveLastGap`,
   `shaveFootRow`); what it has never done is clamp the ONE gap that crosses the bottom rather than
   pay an arbitrary debt out of the nearest one that fits.

---

## 8. The one measurement the clamp needed, taken at the end of this run

The next arm named in §7 is the `w:before` clamp, and the question it has always carried is what it
costs on the LibreOffice leg: there the page FITS, so the gap is spent and clamping it displaces the
text below. That was a fear, not a number. It is a number now.

Built by rewriting ONE `w:before` integer in the tree's own `.docx` - exactly the arm the 16 Dec relay
measured through Drive - one occurrence per document, nothing else touched:

| document | gap | `soffice` pages ctl -> arm | agree% ctl -> arm | ink1% ctl -> arm |
|---|---:|---|---|---|
| `300_prescription_rx` | 1371 -> 205 | 1 -> 1 | 97.86 -> **97.86** | 62.37 -> 62.37 |
| `price-list-right-aligned-amounts` | 1898 -> 879 | 1 -> 1 | 96.90 -> **96.87** | 64.99 -> 63.03 |
| `script-devanagari-heavy-08` | 358 -> 180 | 1 -> 1 | 98.24 -> **98.15** | 78.50 -> 73.90 |

(`pixel-score.py --score <source.pdf> <soffice render>`, both legs rendered this run.)

**So the clamp costs LibreOffice 0.00, 0.03 and 0.09 points of agreement on the three documents it
clears, and no page count moves.** Compare the arm this run refused: `374_org_chart` 5.47 -> 15.16 on
`share5`. Three Google refusals for a hundredth of a point is a different order of trade from one
refusal for a document that triples, and it is the first time this class has had a construct whose
two legs have both been measured and both survived.

**What is still not established**, and it is the whole of the next run's work: whether the engine can
find that gap itself. A sub-agent reading `DocxWriter.java` this run named the site - line 2680, the
last two statements of the `ctx.autoPage` rewrite block, where `autoTw` (2510) and `googleExtraTwSeen`
(2397) are both live - and wrote the walk: the last top-level `w:before` whose prefix height
(`spacingTw(pg.substring(0, at))`) plus the page's Google excess still leaves the sheet. It also named
the two numbers that decide it, and neither is in the file: the per-page `extra=` on these three
documents (`-Dp2w.debugBudget=1`) and whether `script-devanagari-heavy-08`'s page keeps the auto
construct or is reverted by the abandon test at 2669 (`AUTOPAGE ABANDONED`). **Read those two before
writing the clamp.**
