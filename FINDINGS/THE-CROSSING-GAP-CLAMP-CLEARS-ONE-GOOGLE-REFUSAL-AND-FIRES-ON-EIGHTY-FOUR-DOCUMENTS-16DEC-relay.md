# THE CROSSING-GAP CLAMP CLEARS `300_prescription_rx` ON GOOGLE - AND FIRES ON 84 OF 244 DOCUMENTS

**16 Dec 2026, relay slot (claimed 13:14 IST, slot free - the :50 run had released at 13:12).
Stage A. Google refused 9, LibreOffice refused 0, both read live off `gverify.py --report` on engine
`19282927258e6ed6`, 244 of 244 measured on the engine in the tree.**

This is the arm the 12:13 relay named in its §7.3 and did not build: *the clamp has to be applied
inside the rewrite's own pass, where `autoTw` and the page's excess are both known numbers, rather
than through `fitPage`.* It was built, it works on the renderer, and it is refused by the gate on
scope. Every number below is from this run.

---

## 1. What was built

One helper and one call site, both in `DocxWriter.java`:

* `clampCrossingGap(pg, wantTw, totalTw, extraTw, budgetTw)` - one pass over the page's own bytes,
  the same sum `spacingTw` takes the page's height with (`w:before` + `w:line` + `w:trHeight` at
  table/text-box depth 0), recording the height above each top-level `w:before`. The FIRST gap whose
  bottom - prefix, plus the page's excess spread over the page in proportion to how far down the gap
  sits, plus the gap itself - passes the sheet edge is the crossing point; the gap clamped is the
  LARGEST gap at or below that point, by `min(its value, the page's Google debt)`.
* the call site is the last statement of the `ctx.autoPage` rewrite block (after
  `writtenTw = autoTw; autoRewriteTw = autoTw;`), gated on `autoRewrote && crossDebtTw > 0`, with
  `writtenTw` re-read off the bytes afterwards.

**THE ARM CHANGES EXACTLY ONE INTEGER PER DOCUMENT**, which is the same shape as the 16 Dec Drive
measurement that proved the construct. Verified by diffing the emitted `word/document.xml` against
the control build:

   300_prescription_rx              1371 -> 0        (one changed region)
   price-list-right-aligned-amounts 1898 -> 1470     (one changed region)
   330_cad_drawing_sheet            2015 -> 1407     (one changed region)

## 2. The primary renderer: ONE CLEARED, NO NEW REFUSAL IN THE SAMPLE

`gpage.py`, release `p2w-crossgap-arm-16dec-relay`, unique suffix per build, each count attributable
to the bytes that produced it:

| document | control | arm | |
|---|---:|---:|---|
| `300_prescription_rx` | **2** | **1** | **CLEARED** |
| `374_org_chart` | 1 | 1 | held (source 1 page) |
| `gst-invoice-with-qr-code` | 1 | 1 | held (source 1 page) |
| `brochure-3col-with-sidebar-box` | 1 | 1 | held (source 1 page) |
| `table-of-contents-dot-leaders` | 1 | 1 | held (source 1 page) |

The four held documents are all in the 84-document changed set, so this is a real check that the arm
does not push a document Google already renders correctly over the edge. **Google 9 -> 8.**

## 3. And the scope is the whole defect: 84 of 244 documents change

    changed word/document.xml : 84 of 244, against a byte-identical control on the same pod
    of those 84, Google-refused: 1   (the nine refusals; 300 is the only one this arm reaches)

So the arm's target-selection is wrong by a factor of about 84 to 1. The reason is the number the
clamp is keyed on: `googleExtraTwSeen` is the ENGINE'S ESTIMATE of what Google will lay, and the
corpus already records it being wrong in both directions. Measured this run, `-Dp2w.debugFlow=1`,
the four documents it was expected to reach:

| document | exact | `extra=` (model) | budget | auto | Google truth |
|---|---:|---:|---:|---:|---|
| `300_prescription_rx` | 16002 | 2751 | 16836 | 16664 | 2 pages |
| `price-list-right-aligned-amounts` | 16056 | 1077 | 16836 | 16187 | 2 pages |
| `330_cad_drawing_sheet` | 11339 | 766 | 11904 | 11746 | 2 pages |
| `itr-computation-with-slab-table` | 16773 | 866 | 16836 | 17081 | 2 pages |

The estimate is what decides whether a gap "crosses", so the clamp fires wherever the estimate is
large - which is 84 documents, not 9. **The construct is not the problem; the discriminator is.**
This is the same wall the class has hit all week, reached from a new direction.

## 4. The gate refuses it, and it is right to

`regress.py --check`, full corpus, both formats, on the arm engine `96c5dafe0f0d7369`:

    docx: no document got worse, and no new one joined the debt
    txt : no document worse than baseline
    debt ratchet: 3 movement(s), every one justified - allowed
      041122-Account_Opening_Form       98.65 -> 99.02   JOINED
      300_prescription_rx                0.35 -> 4.76    DEEPENED
      Account_Opening_Form_Fillable_fill 98.65 -> 99.02  DEEPENED
    google-safe: w:before-any 84 now, the mark has 83  (brochure-3col-with-sidebar-box)
                 ... the same +1 on gst-invoice-with-qr-code, question-paper-marks-right-margin,
                 report-2col-table-spanning-both-columns, table-inside-two-column-page,
                 table-of-contents-dot-leaders
    REFUSED. This commit would land a regression or an unmeasured engine.

**Only 3 of the 84 changed documents move a pixel level**, and the ratchet allows all three - so the
ink cost of the construct is genuinely near zero, which is the best news in this file. What refuses
the commit is the `w:before-any` ratchet: clamping a gap shortens the page, the page then has slack,
a downstream arm takes a different branch, and one more paragraph carrying a `w:before` is emitted.
`w:before-any` is documented in `google_safe.py` as *"not a defect on its own (Google honours it 1:1
except at a page top)"*, and the mark may only fall - so a legitimate cascade is indistinguishable
from a spread at that mark.

## 5. State after this run

* Engine reverted to `19282927258e6ed6`; corpus rebuilt on it and **0 of 244** `word/document.xml`
  differ from the control this run started on.
* `regress.py --check` **PASS** on the full corpus, both formats.
* Google refused **9 of 244**, LibreOffice refused **0 of 244** - unchanged.
* Release `p2w-crossgap-arm-16dec-relay` kept as evidence (5 arm documents). Nothing deleted.
* Attempt 23 recorded on `page-count:300_prescription_rx`.

## 5b. Two agents were deployed, and both answered

**`FINDINGS/16DEC-THE-EXTRA-W-BEFORE-IS-FOOTPART-KEEPING-THE-FOOT-IN-THE-BODY-agent.md`** - the +1
`w:before` on the six documents is `footPart()`, `DocxWriter.java:3160`: `if (before < (int) (0.04 *
pageHeightTw)) return xml;`. The foot band is lifted into `word/footer1.xml` and leaves
`word/document.xml` only while its gap clears 673 twips on an 842 pt sheet. Clamp that gap below the
floor and the paragraph stays in the body - one more counted element, no other change. So the ratchet
refusal is a **known cascade with a named site**, not a spread: it is answerable by excluding the foot
band's own gap from the clamp, or by measuring with `-Dp2w.nofootpart=1` (which needs no build).

**`FINDINGS/CROSSING-GAP-CLAMP-NO-MODEL-QUANTITY-SEPARATES-THE-NINE-16DEC.md`** - measured over the
whole corpus on engine `19282927258e6ed6`, per-page numbers in
`FINDINGS/crossing-gap-trigger-per-page.csv`: **no quantity in the engine's own model separates the
nine refusals from the rest.** The refused range sits strictly INSIDE the clean range on every
quantity - `extra` 766-7189 refused against 834-19957 clean; `extra/exact` 0.052-0.430 against
0.051-1.411; judged overrun 0.025-1.413 against 0.015-1.305. At zero false positives, `extra`,
`extra/exact`, the clamped gap and gap/budget catch **0 of 9**; the overrun and the debt catch 2 of 9;
`(auto-budget)/budget` and the firing-page count catch 3 of 9 - and those three are the multi-page
refusals this construct does not clear, while the one it does clear sits inside the clean range. Two
of the nine are structurally out of reach (one abandoned by its own rewrite, one never rewritten).
That agent also measured the trigger firing on 125 documents where this run's byte diff found 84
changed; both are right about different things - the trigger fires, and 84 of those firings actually
move a byte.

**So the answer to "is the discriminator in the model" is no, and that is the run's most useful
result.** What the class needs is not a threshold but a calibration: the per-construct error
`r = Google's laid height - (exact + extra)`, measured separately for body flow, table cells and
in-column layout tables.

## 5c. Two narrower arms were built and measured after the agents landed

**Attempt 24 - the foot band excluded.** The agent named `footPart():3160` as the cascade site, so
the clamp stopped treating the page's last top-level gap (the foot band's own) as a candidate. The
diagnosis was right and the measurement is unambiguous:

| | arm 1 | arm 24 |
|---|---:|---:|
| documents whose `word/document.xml` changes | 84 of 244 | **37 of 244** |
| `w:before-any` rises | 6 documents | **0** - google-safe PASSES |
| `300_prescription_rx` on Google | 2 -> 1 | 2 -> 1 (bytes identical) |

So 47 of the 84 changes and all six ratchet rises were the foot band keeping its paragraph in the
body. And the pixel leg still refuses it: **7 documents worse**, `21_form_labels_x60_values_x300_txtpos`
1.49 -> 9.54, `316_contract_with_schedules` 2.60 -> 4.91, `350_question_paper` 58.96 -> 64.40,
`371_experience_certificate` 0.00 -> 2.65 (JOINED), `checkbox-mixed-07`, `eq-integral-04`,
`report-2col-table-spanning-both-columns`.

**Attempt 25 - scoped by `!hasColumnBands(page)`.** A multi-column page's height is not a sum of gaps,
so the clamp was restricted to single-column pages. This is the best arm this class has had:

    changed           12 of 244   (300_prescription_rx, the two Account_Opening forms, and nine others)
    Google, all 12    measured on Drive this run: 0 new refusals
                      300_prescription_rx 2 -> 1  CLEARED
                      the other 11 all at their source page count
    google-safe       PASS
    full corpus       243 scored, table stamped, verdict "OK: no regressions against baseline"
    gate              REFUSED on two pixel rises only:
                        310_court_judgment     1.01 -> 1.68
                        313_power_of_attorney  0.37 -> 2.20

Two documents at +0.67 and +1.83 of `share@5` for one Google refusal cleared. That is a far better
trade than any earlier arm in this class (1 refusal for 4 pixel levels, one of them tripled; 2
refusals for 47 documents) - and it is still a trade, so it is not landed.

**The three arms together say where the remaining work is:** the construct is real and cheap, the
cascade is solved, and the residual cost is two documents that carry a foot band the clamp shortens
without clearing. A fourth arm that leaves the foot band's *page* alone entirely - rather than only
its gap - is the next thing to build, and it is small.

## 6. What the next run should do

1. **Do not rebuild the clamp's mechanism.** It clears a Google refusal with one integer and a
   near-zero pixel cost. What it needs is a discriminator that separates the 9 pages Google spills
   from the 75 it does not.
2. **The two numbers that would give it, both cheap:** the per-page `extra=` the model charges on the
   nine refused documents versus the 75 non-refused ones it also fires on - if the model's estimate
   is the discriminator it will separate there; and the `w:before-any` cascade (which downstream arm
   emits the extra paragraph) so the ratchet can be answered with a measurement rather than a
   bypass.
3. **Build the fourth arm: `!hasColumnBands(page)` AND no foot band on the page.** Attempt 25's only
   two costs are `310_court_judgment` and `313_power_of_attorney`; both are documents whose foot band
   the clamp shortened. Excluding pages that carry one is the same shape of scope that took 84
   documents to 12.
4. **`price-list-right-aligned-amounts` is one gap away and the arm proves the size of the move it
   needs: 428 twips** (1898 -> 1470 clears it, measured 16 Dec by the judged-overrun arm, and this
   run's debt arithmetic lands on the same 428 independently).
