# FINDING — the page that owes its table's growth cannot be told from a page that fits

**Run:** 17 Dec, relay (`:10`), claimed 16:17 IST after a forced release of a slot whose heartbeat
was 52.8 minutes old (CLAIM_STALE_MIN 45).
**Stage:** A — Google refuses 7 of 244, LibreOffice refuses 0 of 244. `[page-count]` is the only row.
**Engine at HEAD:** `cc26032089ec6e51`. Nothing in this finding was landed; the tree is at HEAD.

---

## 0. The answer in one paragraph

Three things were measured through Drive on the emitted bytes, one Drive round trip per arm, and two
of them close questions the 17 Dec findings left open. **(1)** The anchored shapes are NOT what pushes
`eq-matrix-05` and `330_cad_drawing_sheet` onto a second sheet: delete every anchored run and Google
still renders 2 pages, with the last page's ink at exactly the same y. **(2)** `330` is over by about
**300 twips**, not 1 640 and not 3 013 — shaving 300, 600, 900 and 1 200 twips off its 1 981-twip top
gap returns 2 pages → 1 at every one of the four. The writer's model reads 1 926 twips of SLACK on
that page, so it under-charges `330` by roughly 1 200 twips. **(3)** The arm that pays that residue —
the overrun its own arithmetic names once the uncharged cell growth is added back — clears `330`
(Google 42 of 47, one page) and **costs `406_passport_mrz_page` 8.30 → 21.35 on the LibreOffice
share@5 for nothing**, because the two pages are the same shape to the model (`owed` 1 640 / `over`
875 against `owed` 1 743 / `over` 790) and one of them was already right on both renderers. The arm is
therefore refuted on its scope, not on its arithmetic, and is not landed.

---

## 1. Open question 1, settled: Google does not lay the anchors in flow

`FINDINGS/17DEC-THE-CHARGE-IS-THE-DEFECT-FOUR-SINGLE-PAGE-OVERFLOWS-agent.md` §"Open questions" 1
asked whether Google re-bases `wp:anchor` + `wrapNone` + `relativeFrom="page"` onto the sheet their
anchor paragraph lands on, or lays them as in-flow blocks of their own extent. Both readings put them
on sheet 2; only the second is *caused* by the construct.

Measured, HEAD bytes vs the same bytes with every run carrying a `wp:anchor` removed (lxml, the run's
parent, so a group goes with its children — 1 top-level run on each document, all 36 anchors of
`eq-matrix-05` and all 230 of `330`):

| arm | Google pages | last-page ink bottom |
|---|---|---|
| `eq-matrix-05` HEAD | 2 | 205.5 pt |
| `eq-matrix-05` no anchors | 2 | 205.5 pt |
| `330_cad_drawing_sheet` HEAD | 2 | 31.0 pt |
| `330_cad_drawing_sheet` no anchors | 2 | 31.0 pt |

The anchored shapes are not the cause. The construct is not what puts these two on sheet 2, and no
arm that re-shapes the anchors can clear them.

## 2. Open question 2, settled: `330`'s dose is ~300 twips, and the model is 1 200 short

`330_cad_drawing_sheet` at HEAD, `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`:

```
BUDGET written=11339 flow=11523 extra=766 pinned=654 cellGrow=1640 budget=11904
FOOTERGAP grow=1640 gave=0 auto=11746 budget=11904
AUTOPAGE exact=11339 google=12105 extra=766 budget=11904 auto=11746
AUTOSLACK slack=158 want=1373 gave=1373
AUTOPAGE-FINAL spacing=9978
```

The arm pays 1 373 of the 1 531 band, the page lands at 9 978 of an 11 904 budget — **1 926 twips of
slack by the model** — and Google answers with a second sheet carrying one line (last-page ink
31.0 pt). A payment sweep on the emitted bytes, one Drive round trip each, off the page's 1 981-twip
top gap:

| twips paid | Google pages | last-page ink |
|---|---|---|
| 0 (HEAD) | 2 | 31.0 pt |
| 300 | **1** | 588.9 pt |
| 600 | **1** | 573.9 pt |
| 900 | **1** | 558.9 pt |
| 1 200 | **1** | 543.9 pt |

So the page is over by about 300 twips and the writer's model says it is 1 926 under. The uncharged
`cellGrow` (1 640) is the missing term and it is roughly the right size: 9 978 + 766 + 1 640 = 12 384
against an 11 904 sheet = **480 over**, which brackets the measured 300. This is the first number that
says how far out the model is on this document rather than which arm to try next.

## 3. The arm, built and refuted: pay the residue, and it cannot tell which page needs it

Built at `DocxWriter.java` after the `AUTOSLACK` block: when the page rewrote, owes unpaid cell growth
and its residue `written + googleExtraTwSeen + owed - budget` is inside `GOOGLE_UNDERCOUNT_TW` (1 531,
the existing measured constant), pay that residue with `shaveGapThatCanPay`. `-Dp2w.owedPay=0` restores
the old bytes.

**Blast radius, full corpus, `corpus-convert.py --force`, 244 documents: 2 changed** —
`330_cad_drawing_sheet` and `406_passport_mrz_page`.

| document | model | Google | LibreOffice |
|---|---|---|---|
| `330` HEAD | slack 1 926, owed 1 640 | **2 pages, refused** | 1 page, share@5 7.08 |
| `330` arm | `OWEDPAY owed=1640 over=875 paid=875 written=9498` | **1 page, 42 of 47 checks pass**, ink 560.1 pt | 1 page, share@5 **13.18** |
| `406` HEAD | — | 1 page, 38/42, same 4 failing checks | 1 page, share@5 8.30 |
| `406` arm | `OWEDPAY owed=1743 over=790 paid=790 written=13693` | 1 page, 38/42, same 4 failing checks | 1 page, share@5 **21.35** |

`330` is a real win — a page-count refusal cleared, and the document goes from scoring nothing to 42
of 47. `406` is a real loss — **the same Google score, 13 points of LibreOffice position given away**,
on a document that was already right on both renderers.

The two pages are indistinguishable to the rule that reaches them: owed 1 640 vs 1 743, over 875 vs
790, both inside the band, both with a footer-scale gap to pay it from. No arithmetic in the writer
separates them, and the pipeline may not take a rule that fires on both — `regress.py --check` says so
in its own words: *"406_passport_mrz_page DEEPENED 8.30 -> 21.35"*, and the debt ratchet refuses.

**What would have to be true to land it:** a discriminator the writer can compute that says `330` is
over Google's real height and `406` is not. The writer has none: both pages' declared sums are inside
the sheet, both carry ~1 700 of uncharged growth, and Google's own behaviour is the only thing that
differs. This is the same wall `FINDINGS/17DEC-THE-REWRITE-IS-LOAD-BEARING-ON-THE-FORM-DOCS-AND-THE-SIGNED-DEBT-ARM-IS-INERT-17DEC-fixer.md`
hit from the other side, and it is now measured on the LibreOffice leg as well as the Google one.

## 4. Open question 3, settled: an over-sheet rewrite is load-bearing

§"Open questions" 3 asked whether a rewrite that lands over the sheet should be kept at all.
`041122-Account_Opening_Form` keeps rewrites that the `AUTOPAGE` line prints as 28 894, 26 760, 27 223
and 33 437 against an 16 836 budget, and `Prakashan_Print_Fidelity_Handbook` keeps 20 739 and 18 173.

**CORRECTION, 17 Dec 12:05, from the printed-vs-emitted audit this run commissioned** (see
`FINDINGS/17DEC-PRINTED-NUMBERS-THAT-DO-NOT-DESCRIBE-THE-BYTES-audit.md`): **those figures are not the
height of the page that is written.** `AUTOPAGE auto=` is printed at `DocxWriter.java:2677` *before*
the shaves below it run; the emitted `word/document.xml` for `041122` page 4 sums to **18 510**, not
33 437, and page 5 to **18 240**, not 27 223. The page that is written is over the sheet by 1 674 and
1 399 twips — about one line — not by 16 600. So the sentence "the rewrite's own sum is twice the
sheet" was a number read off the wrong site, and it is exactly the defect this repository keeps
meeting: a printed number that does not describe the bytes. The **arm** below is unaffected: it was
built on the printed comparison and it measured what it measured.

Built as "abandon a rewrite whose own sum is over the sheet and taller than the exact page it
replaced" (no constant, cannot fire on a page that fits) — it fires 5 times on `041122` and 2 on
`Prakashan`, and **measured through Drive it is far worse**:

| document | HEAD | arm |
|---|---|---|
| `041122-Account_Opening_Form` | 12 pages (source 9) | **19 pages** |
| `Prakashan_Print_Fidelity_Handbook` | 12 pages (source 10) | **20 pages** |

LibreOffice is unchanged by it (9 and 10, the source counts). Abandoning a rewrite hands Google the
exact page it overflows far worse, whatever the printed height says. **Do not revisit this.** An
over-sheet rewrite must be kept.

**What the correction points at instead.** The audit's rank-1 finding is that `041122`'s pages 5 and 6
are emitted **1 674 and 1 399 twips over the sheet** — one line each — with the rewrite kept and no arm
firing, because the page never entered the `writtenTw > pageBudgetTw - fitReserveTw` test at a height
the shave could see. That is a real over-sheet page, unlike the printed figure, and it is a better
target than the abandon rule.

---

## 5. Where this leaves the seven refusals

| document | renders / source | what is now known |
|---|---|---|
| `041122-Account_Opening_Form` | 12 / 9 | rewrite is load-bearing (§4); the pages it keeps are not over Google's real height |
| `Account_Opening_Form_Fillable_filled` | 12 / 9 | same bytes family as `041122` |
| `Prakashan_Print_Fidelity_Handbook` | 12 / 10 | same (§4) |
| `330_cad_drawing_sheet` | 2 / 1 | over by ~300 tw; model says 1 926 slack (§2); payable, but only with a discriminator the writer does not have (§3) |
| `eq-matrix-05` | 2 / 1 | not the anchors (§1); model says 3 829 slack while Google spills |
| `itr-computation-with-slab-table` | 2 / 1 | owes 6 619 of cell growth, has no gap ≥ 1 500, so no footer-scale shave can pay it |
| `script-devanagari-heavy-08` | 2 / 1 | the 205-twip clamp is proven and not landable (the writer cannot compute the room) |

Google 7, LibreOffice 0, unchanged by this run. Two open questions are now closed and one arm is
refuted with its numbers, so the next run does not spend a slot re-deriving them.

---

## 6. The next arm, specified: the room the page's own ink leaves

The discriminator this run could not find by arithmetic was found by the research sub-agent, over all
606 emitted pages of the corpus (`FINDINGS/17DEC-THE-DISCRIMINATOR-QUESTION-audit.md`):

```
pageRoomTw = pageBudgetTw - round(ctx.pageInkBottomPt * TWIPS_PER_PT)
```

`330` carries **254 twips** of white below its last ink (12.7 pt — a CAD sheet drawn edge to edge);
`406` carries **2614** (130.7 pt below the MRZ). `GOOGLE_UNDERCOUNT_TW` = 1531 sits inside that window,
1 277 above `330` and 1 083 below `406`. It is the only per-page quantity the writer holds that
measures the *paper* rather than the flow, and the engine already computes it (`slackTw`, `:8807`).

Scoped as `pageRoomTw < GOOGLE_UNDERCOUNT_TW` on the OWEDPAY arm, the blast radius at HEAD is
**1 document of 244** — the six pages the narrow AUTOSLACK scope fires on carry 254, 365, 482, 762,
789 and 1 164 twips of room, and `406` (2 614) is the one page the conjunct keeps out. That is the arm
the next run should build and measure: it should clear `330` (Google 2 → 1, 42 of 47) and leave `406`
untouched. It was **not** built this run — landing anything requires a full 243-document re-measure
(23 min of `p2w.py`) plus a Drive render per changed document, and this run ran out of slot before it
could pay that bill honestly.
