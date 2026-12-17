# THE SIGN GUARD IS NOT `itr`'s BLOCKER, AND A1's PREMISE IS ALREADY IN THE TREE — two arms closed without a Drive call

**17 Dec 2026, relay fixer slot (claimed 23:23 IST). Engine at the start `562b4558250de5d3`, at the
end `562b4558250de5d3` — the patch was reverted and the corpus rebuilt on HEAD. Attempt 133,
`00_page_count`, `reverted`, 0 of 5 moved.**

Stage A: Google 5 refused of 244, LibreOffice 0 of 244, Google clean 13, LO clean 68 at the start and
at the end.

## 1. Arm 133 — drop the `autoSlackTw >= 0` sign guard (REFUTED, 2 documents, 0 refusals)

The premise came from `FINDINGS/17DEC-THE-75-TWIP-RESIDUE-...`: `itr-computation-with-slab-table`
carries `written=17081` against `budget=16836`, so `autoSlackTw = -245` and `AUTOSLACK`'s guard
(`DocxWriter.java:2861`, `if (autoSlackTw >= 0 && wantTw > 0)`) pays zero twips on the one page whose
whole defect is that it is over the sheet. The change removed the sign term, leaving `wantTw > 0`:
the payer (`shaveGapThatCanPay`) already refuses a partial payment and takes only a top-level gap of
at least `FOOTER_SHAVE_MIN_TW` (1500) outside a table, so the sign added no bound the payer lacked.

**The guard was not what blocked it.** The engine's own ledger, `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`,
tree engine, `itr-computation-with-slab-table`:

    BUDGET written=16773 flow=17288 extra=866 pinned=1657 cellGrow=6619 budget=16836
    AUTOPAGE exact=16773 google=17639 extra=866 budget=16836 auto=17081
    AUTOPAGE-FINAL spacing=16049

The rewrite lands the page at **16049 of 16836 — 787 twips of slack**, so `autoSlackTw` is POSITIVE
(+787) and the old guard already admitted it. `wantTw = 1531 - 787 = 744` is computed, and
`shaveGapThatCanPay(pg, 744)` returns **0**: the page has no top-level gap of 1500 or more outside a
table to take it from. The sign was never the term that failed; the payer was. **`itr` is not
reachable by any variant of this shave, signed or unsigned.**

**Footprint, measured on the full corpus, both builds:** 244 converted on each engine, every
`word/document.xml` hashed and compared — **2 documents differ**: `admit-card` and
`property-tax-receipt`. Neither is refused on either renderer. LibreOffice on the three documents the
arm was aimed at (measure1.py, patched build): `itr` 80.12 (unchanged), `eq-matrix-05` 23.87 against
23.67 at HEAD, `Prakashan` 68.95 against 68.53 — both slightly WORSE, for no page.

Reverted. `regress.py --check` on the rebuilt HEAD corpus: "docx: no document got worse".

## 2. A1 — "anchor-only carriers get no line box" — ALREADY IN THE TREE, and the census that named it is wrong

`FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` ranks A1 first and says "the 17 Dec
census shows 17 separate paragraphs" on `eq-matrix-05`. Measured on the emitted bytes of the current
build, counting paragraphs that contain a `wp:anchor` and no `<w:t>` with text:

| document | paragraphs | with `wp:anchor` | **anchor-only** | `wp:anchor` total |
|:--|--:|--:|--:|--:|
| `eq-matrix-05` | 169 | 4 | **0** | 72 |
| `041122-Account_Opening_Form` | 1 263 | 20 | **2** | 5 306 |
| `Prakashan_Print_Fidelity_Handbook` | 892 | 24 | **2** | 1 004 |

The carrier merge is in the tree at `DocxWriter.java:8201` (`ctx.shapeCarrier.append(box, runAt, ...)`)
and at `:5307` for `shape()`, and it is doing its job: `eq-matrix-05` has **no** anchor-only paragraph
at all, and the two forms have two each. A1 as written has nothing left to merge on the document it
was aimed at, so it cannot clear `eq-matrix-05` — the 17-carrier census it rests on does not describe
this build. **Do not spend a Drive round trip on A1.** (The remaining 72 / 5 306 / 1 004 anchors are
inside paragraphs that also carry text, which is the intended shape.)

## 3. What this leaves

The five Google refusals and what the repository has measured against each, unchanged by this run:
`041122` + `Fillable` (one template, one defect, 3 surplus sheets), `Prakashan` (+2),
`eq-matrix-05` (+1), `itr` (+1). Every arm in the 16 Dec roadmap that reaches them is either in the
tree already (A1) or refuted by measurement (`lineBox`, `pinnedNudge`, `exact`→`auto`, the dose
sweep, the sign guard above).

## 4. A pipeline defect found at the top of this run, with its measurement

The :50 run claimed the fixer slot at 17:30:16Z and never beat again — `fixer_last_beat` was 75.6
minutes older than the reading and belonged to the previous run; no commit followed the claim. That
is a beat-less claim 22 minutes old, past `CLAIM_NO_BEAT_GRACE_MIN` (15), and `--claim-fixer` should
have said so. It answered **"fixer busy - last activity 2 min ago"**, because this relay's own
pre-claim startup `--heartbeat` pushed `refs/heads/beacon-fixer` at 17:49:41Z while holding no claim,
and `claim()`'s beacon test accepts any beacon at or after the claim stamp (`round.py:984`,
`if _b >= _claim_ts`). A relay that beats before it claims therefore certifies the dead slot it came
to replace, for up to `CLAIM_STALE_MIN`. The slot was recovered with `--release-fixer --force` and
the reason is in `BLOCKERS.md`; the fix is to write that pre-claim beat to a ref `claim()` ignores
(e.g. `beacon-unclaimed-fixer`), or to require the beacon's own sandbox to hold the claim.
