# THE GOOGLE-DEBT GAP CLAMP: BUILT, MEASURED, AND IT CANNOT REACH A PAGE THE PAGE TEST REWRITES

**16 Dec 2026, fixer slot. Stage A. **READ §7 FIRST: an adversarial check in the same run refutes two
claims in §3 - see the CORRECTION at the end.** Google refused 9, LibreOffice refused 0, both read live off
`gverify.py --report` on engine `7cef7b3b4a2da27c`, 244 of 244 measured on the engine in the tree.**

This run built the arm
`FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` asked for
(`min(before, room - reserve)` with the reserve taken from the page, not from a constant), measured
it on all 244 bodies, and reverted it. The construct stays proven; the engine route to it does not
exist, and the reason is structural and now measured rather than argued.

---

## 1. The arm that was built

The relay proved the construct by rewriting ONE `w:before` integer in a built `.docx` and nothing
else: `300_prescription_rx` 2 -> 1 and `price-list-right-aligned-amounts` 2 -> 1 in Google, with a
dose sweep clearing `script-devanagari-heavy-08` at 180 tw. What it could not do was say how the
writer reaches those numbers - `fitPage` clamps a gap to `budgetTw - flowTw - lineTw`, and on all
three documents the model thinks the gap and its line fit, so the clamp never fires.

The arm built here is the writer's own version of the same trade:

```java
private static int googleGapClamp(Ctx ctx, int roomTw, int beforeTw, int lineTw) {
    if (ctx.googleExtraTw <= 0) return roomTw;
    if (ctx.flowTw + ctx.googleExtraTw + beforeTw + lineTw <= ctx.budgetTw) return roomTw;
    return Math.max(0, roomTw - ctx.googleExtraTw);
}
```

called from both of `fitPage`'s room computations. `ctx.googleExtraTw` is the height Google has laid
OVER the model for the lines above the gap, so the room it returns is Google's room and not the
model's; the gap is clamped only when it would cross the sheet in GOOGLE's model, which is what keeps
it out of the refuted even-shave family. On a page whose lines Google does not stretch it returns the
gap untouched.

## 2. What it measured

Engine built (`build-engine.sh`, 7 s), corpus rebuilt with `corpus-convert.py --force` on the arm's
engine `11b3815140a85154`, 244 of 244 converted, every body diffed against the HEAD build
(`sha256` of `word/document.xml`).

| measurement | result |
|---|---|
| bodies changed, arm vs HEAD | **16 of 244** |
| of those 16, changed by the arm itself | at most **8** - see §4, 8 of the 16 differ between two builds of the SAME engine |
| of the 9 Google page-count refusals changed | **0 of 9** |
| `300_prescription_rx` body | **byte-identical** to HEAD |
| `price-list-right-aligned-amounts` body | **byte-identical** to HEAD |
| `script-devanagari-heavy-08` body | **byte-identical** to HEAD |

The clamp DID fire - on the measuring pass. `300_prescription_rx` read

    before : AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
    after  : AUTOPAGE exact=14320 google=17071 extra=2751 budget=16836 auto=16664

`exact` fell 1682 tw, which is the clamp working exactly as designed. And `auto` did not move by one
twip, and the written body is the same 111,881 bytes.

## 3. Why: the page that is written is not the page the clamp runs on

Every one of the 9 Google refusals is a page the page test REWRITES into the auto construct. Read
off `-Dp2w.debugFlow=1` on the tree engine this run:

| document | `AUTOPAGE` lines | `extra` (tw) | `auto` written |
|---|---:|--:|---:|
| `041122-Account_Opening_Form` | 6 | 5925 | 28894 |
| `Account_Opening_Form_Fillable_filled` | 6 | 5976 | 27136 |
| `Prakashan_Print_Fidelity_Handbook` | 5 | 1924 | 14998 |
| `300_prescription_rx` | 1 | 2751 | 16664 |
| `330_cad_drawing_sheet` | 1 | 766 | 11746 |
| `eq-matrix-05` | 2 | 4560 | 8324 |
| `itr-computation-with-slab-table` | 1 | 866 | 17081 |
| `price-list-right-aligned-amounts` | 1 | 1077 | 16187 |
| `script-devanagari-heavy-08` | 0 | - | fits |

**8 of the 9 carry the auto construct.** And the excess the clamp is built on is accumulated by
`DocxWriter.java:5887` and `:6851` under `if (!ctx.autoPage)`. So on the pass that writes the
rewritten page, `ctx.googleExtraTw` is **zero**, the first line of `googleGapClamp` returns the room
untouched, and the gap is written exactly as before. The measuring pass clamps; the rewrite discards
it. That is why the numbers above are identical, and it is not a tuning problem - any clamp whose
input is `googleExtraTw` is invisible on precisely the pages that are refused.

`script-devanagari-heavy-08` is the one refusal that is NOT rewritten, and its page carries no
excess at all (`FLOW flowTw=12896 budgetTw=16836`, `extra` never printed), so the clamp has nothing
to give up there either.

## 4. A second defect found on the way: the corpus build is not reproducible across shardings

Two `corpus-convert.py --force -j 1` runs on the SAME engine (`7cef7b3b4a2da27c`) produce
**identical** bodies - 0 of 244 differ, measured. But 8 documents differ between this run's build and
the build `pod-prep.sh` left in `/scratch/work/p2w/out` at 23:34, on that same engine:

    311_fir_police_form   318_court_summons_form   323_credit_card_statement
    65_two_col_full_width_figure_caption   69_two_col_legal_numbered_clauses
    Prakashan_Print_Fidelity_Handbook   admit-card   gst-invoice-horizontal-rules-only

and those 8 are 8 of the 16 the arm appeared to change. So **at most 8 of the 16 are the arm's**, and
"changed N of 244" is only trustworthy when the two builds used the same sharding. This is a
measurement defect in the pipeline, not a document defect: the same engine writes two different
bodies for `Prakashan_Print_Fidelity_Handbook` depending on how the corpus is batched into JVMs
(`corpus-convert.py` batch=10, `pod-prep.sh` another). It is recorded here for the next run and was
not chased this slot.

## 5. The measurement that does point somewhere: the top margin, bisected

The probe release `probe-top-16dec-relay` was published at 22:56 by a run that died before writing
its result. It was measured this run through `gpage.py` (Drive, unique name per arm, Drive copies
deleted, each count tied to the asset's own hash):

| document | `w:top` in the file (tw) | Google pages |
|---|---:|--:|
| `price-list-right-aligned-amounts` | 987 (base) | **2** |
| `price-list-right-aligned-amounts` | 787 | **1** |
| `price-list-right-aligned-amounts` | 587 | 1 |
| `price-list-right-aligned-amounts` | 187 | 1 |
| `itr-computation-with-slab-table` | 387 (base) | 2 |
| `itr-computation-with-slab-table` | 287 | 2 |
| `itr-computation-with-slab-table` | 187 | 2 |
| `itr-computation-with-slab-table` | 7 | 2 |

**`price-list-right-aligned-amounts` is 1 page in Google when the top margin is 200 tw smaller, and
2 pages at its own margin.** The phantom room the 16 Dec six-mechanisms finding named - "the engine
believes in 264-1649 tw of room that no line can occupy" - is therefore real and, for this document,
worth 200 tw of it. `itr-computation-with-slab-table` does not move at any margin down to 7 tw, so it
is not a margin defect and the same arm cannot be expected to touch it.

That is the arm the next run should build: the page budget is the WHOLE sheet
(`budgetTw = ph - 2`), the flow cannot use the top margin, and the top margin is decided by a later
pass. The measurement above says how much of that room is decisive on one document; it does not say
the writer can write the smaller margin without moving ink, which is why it was not built here.

## 6. State after this run

* Engine **reverted**; the tree is `7cef7b3b4a2da27c` again, corpus rebuilt on it (244 of 244, 1.4 min).
* `regress.py --check`: PASS on the full corpus.
* Google refused **9 of 244**, LibreOffice refused **0 of 244** - unchanged, and Stage A is still the
  only stage.
* Attempt recorded on `page-count:300_prescription_rx` as `reverted`, `moved: 0`.

---

## 7. CORRECTION, same run: an adversarial check proved two of the claims above wrong

`FINDINGS/VERIFIER-GAP-CLAMP-CLAIM-16DEC.md` re-implemented the arm in its own copy, rebuilt the
engine, converted all 244 and read the code at every site. It **refutes two of the claims in §3** and
found the route this finding said did not exist. Read that file before acting on §3. The corrections:

1. **7 of the 9 carry the auto construct, not 8.** `eq-matrix-05` prints
   `AUTOPAGE ABANDONED - the rewrite paid nothing` and `DocxWriter.java:2631-2639` throws the rewrite
   away and restores the measuring pass (`:2441`); the emitted `word/document.xml` has
   `auto=0, exact=204`. The `auto written 8324` in my §3 table is a number that is in no file.
2. **`script-devanagari-heavy-08` DOES carry a measured excess - 2717 tw.** My "extra never printed"
   was an instrument error: the `AUTOPAGE` print at `:2610` sits *inside* the rewrite branch, so a
   page that is not rewritten never prints its excess. `-Dp2w.debugBudget=1` shows
   `BUDGET written=12791 flow=12896 extra=2717 ... budget=16836`. The page is not rewritten because
   12791+2717 = 15508 < 16836, not because it has no excess.
3. **The generalisation in §3 is FALSE, and this is the one that matters.** `googleExtraTwSeen`
   (`:2357`) is the same excess snapshotted BEFORE the rewrite and never cleared, and it is already
   spent on the WRITTEN rewritten page by three arms: `AUTOSLACK` (`:2665`, gated on `autoRewrote`),
   `BODYGAP` (`:2710`) and `EVENSHAVE` (`:2751`). `EVENSHAVE` fired on a refused, rewritten page in
   that run: `Prakashan_Print_Fidelity_Handbook ... AUTOPAGE extra=1860 auto=15976` then
   `EVENSHAVE over=1000 paid=995 written=14981` - 995 twips taken out of the page the rewrite had just
   written, driven by that excess. **So the engine route exists; it has to be a post-rewrite byte
   shave, not a `fitPage` clamp.** The next run should build it there.
4. **And the clamp misses 4 of the 9 for a different reason than §3 gives**: its own guard
   `flowTw + googleExtraTw + beforeTw + lineTw <= budgetTw` returns early on any page that is under
   budget mid-line, so `eq-matrix-05` (13007 of 16836) and `script-devanagari-heavy-08` (15508) never
   reach it at all - `CLAMPFIRE=0`. Measured corpus-wide: 648 clamp fires, every one
   `measuring=true auto=false`, 174 of them on the 9.
5. **The 8 bodies the arm changed are the arm's, not shard noise.** The verifier reproduced the same
   8 of 244 (e.g. `balance-sheet-and-profit-loss`, `CLAMPFIRE ... extra=1108 ... measuring=true`, no
   `AUTOPAGE` line). §4's sharding observation is a separate, real defect - two builds of the same
   engine at the same sharding are identical (0 of 244) while `pod-prep.sh`'s build differs from
   `corpus-convert.py`'s on 8 documents - but it is not what those 8 were.

**What survives unchanged:** Google refused 9 of 244 and LibreOffice 0 of 244 on engine
`7cef7b3b4a2da27c`; the arm cleared 0 of 9 and was reverted; the top-margin bisection in §5 stands.
**What does not survive:** the claim that a clamp fed by the excess cannot reach a rewritten page. It
can, through `EVENSHAVE`'s door, and that is where the next run should put it.
