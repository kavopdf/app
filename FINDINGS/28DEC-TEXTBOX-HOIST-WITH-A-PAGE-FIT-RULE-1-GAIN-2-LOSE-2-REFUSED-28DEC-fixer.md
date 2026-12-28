# The textbox hoist with a page-fit rule: 1 document gains, 2 lose, 2 still refused

**28 Dec 2026 · fixer slot 14:54 IST · 04_chars_missing attempt 4 (row reset) · REVERTED**

## What was built

`git apply FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` (the hoist the 28 Dec 12:58 run measured
9 gain / 2 lose / 5 refused on) **plus** the two things that run's finding asked for:

1. **the stamp guard** - `ctx.inHoist = true` around `stampBox`'s `anchorShape` call, so a stamp's
   words are never hoisted (it was already in the 12:58 arm and is in this one);
2. **a page-fit rule** - `ctx.hoistOff` + `ctx.hoistCount` on `Ctx`, set in `writePage` right after
   the measuring pass: when the page's own written height plus the Google line excess
   (`writtenTw + ctx.googleExtraTw`) crosses `pageBudgetTw`, the pass is undone and `pageBody` is
   run again with `ctx.hoistOff = true`, so every box on that page stays the anchored box HEAD
   writes. The measuring pass alone cannot decide it: `fitPage` clamps the gap in measuring mode,
   so `ctx.flowTw` reads exactly the budget and never above it.

A per-line room test was built first and is **not** enough - measured on 322_mutual_fund_factsheet
with `-Dp2w.hoistDbg=1`: the page read flow 7640 of a 16836 budget when the first box was hoisted,
each of the eight lines fitted the room at the moment it was written (605, 885, 127, 127, 639, 511,
6072, 5232 twips), and the eight together were 14198. The rule is about the page, not the line.

Built, 244 converted (3 workers, 3.0 min). **32 of 244 `word/document.xml` moved** without the rule;
**11 of 244** with it - the rule returned 21 documents to HEAD's bytes exactly.

## Measured in Google, every moved document, through gcheck

| arm | moved | gain | lose | page-count refused |
|---|---:|---:|---:|---:|
| hoist only (12:58, re-measured here: release `p2w-txbxhoist-fit-28dec`) | 32 | 9 | 2 | 5 |
| hoist + page-fit rule (release `p2w-txbxhoist-fit2-28dec`, suffix `hoistfit2`) | 11 | 1 | 2 | 2 |

With the page-fit rule, the 11 moved documents against HEAD (`benchmarks/gverify/*.json` at HEAD):

| document | HEAD | this arm | |
|---|---:|---:|---|
| 323_credit_card_statement | 36/47 | **40/47** | gain |
| 400_comic_page_speech_bubbles | 35/42 | 33/42 | **lose** `34b_span_colour_match`, `53_embedded_faces` |
| legal-lineno-table-04 | 39/47 | 38/47 | **lose** `53_embedded_faces` |
| 331_pid_diagram | 33/42 p1 | page_count_refused p2 | **refused** |
| eq-matrix-05 | 32/42 p1 | page_count_refused p2 | **refused** |
| 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan, academic-paper-ieee-2col-abstract, eq-inline-01, policy-2col-spanning-section-heading | - | unchanged | - |

## Why it cannot land, and what the next run knows

* **The two losses are the hoisted run itself.** `hoistTxbx` builds
  `new PdfToWord.Run(text, false, false, size)` - no `font`, no `color` - so a hoisted line moves to
  the default face and Automatic black. `53_embedded_faces` reads the .docx's faces
  (`docx_faces(docx_path)`) and `34b_span_colour_match` the spans' colours, so both see the face
  and the colour the hoist threw away. The box's own `inner` XML carries the `<w:rFonts w:ascii=...>`
  and `<w:color w:val=...>` the run was drawn with; the next arm must build the hoisted `Run` with
  `font` and `color` (the `Run(String,boolean,boolean,float,String,int)` constructor exists) instead
  of the plain one. That is a general fix, not a document rule.
* **The two refusals are pages whose Google overrun the model does not see.** With the hoist on,
  331_pid_diagram reads `written=11532 extra=300 budget=11904` (72 twips of room) and
  eq-matrix-05 reads `written=9807 extra=5970 pinned=3904 budget=16836`. The first is 99.4 % full -
  the same page a `p2w.fitreserve`-sized reserve (96 twips) would already have refused; the second
  only crosses the sheet when its pinned cell growth is counted. Adding the pinned term turns the
  one gain (323_credit_card, `written=14990 extra=1264 pinned=1468`) off as well, so no threshold on
  this model separates them: the honest criterion is Google's own page count, not the model.
* **What the next run should try first:** hoist with the run's `font` and `color` preserved, and
  measure the 11 moved documents again (the two losses should return to HEAD); then decide the
  page-fit scope from the measured page counts, not from `writtenTw + googleExtraTw`.

## State after the revert

engine `2adf93eb9e144e04` (HEAD), corpus reconverted 244/244, `docx-moved.py` 0 moved,
`regress.py --check` PASS, stores restored from HEAD. The full patch is kept at
`FINDINGS/TXBX-HOIST-PAGEFIT-28DEC.patch`.

---

## v3, measured after two sub-agents answered - and refused by the gate

Two sub-agents (this run) named the two defects the v2 arm still had:

* **`hoistFace` / `hoistColor`** - the hoisted `Run` was built with no font and no colour; reading
  the box's own `<w:rFonts w:ascii>` and `<w:color w:val>` restores them (sub-agent 1).
* **the Google line excess was never charged for a hoisted line** - `flowRow` (:6507) and the field
  row (:7553) both do `ctx.googleExtraTw += googleLineExcessTw(size)`; `flowFromBox` never did, so
  a hoisted line added 0 to `googleExtraTw` where one line at 10 pt is ~223 twips - three times
  331_pid_diagram's 72 twips of slack (sub-agent 2).

Both were built (`FINDINGS/TXBX-HOIST-V3-28DEC.patch`), 244 converted, **8 of 244 moved**, all 8
measured in Google (release `p2w-txbxhoist-fit3-28dec`, suffix `hoistfit3`):

| document | HEAD | v3 | |
|---|---:|---:|---|
| 323_credit_card_statement | 36/47 | **42/47** | +6 checks, no loss |
| policy-2col-spanning-section-heading | 32/42 | **34/42** | +2 checks, no loss |
| 400_comic_page_speech_bubbles | 35/42 | 35/42 | the two losses of v2 are GONE |
| legal-lineno-table-04 | 39/47 | 39/47 | the loss of v2 is GONE |
| 331_pid_diagram, eq-matrix-05 | - | not moved | both refusals GONE (the charge turned the hoist off) |
| 041122, Account_Opening_Form_Fillable_filled, Prakashan, eq-inline-01 | - | unchanged | - |

Google: **2 documents gain 8 checks, 0 lose, 0 page-count refused.** Both sub-agent diagnoses were
right.

**And it is refused by the docx gate anyway.** `rank.py` over the full re-scored table (243 scored
on the new engine, 3 score-slices + `corpus-changed.py --record`) reports
`REGRESSION: 2 document(s) worse than baseline` on the LibreOffice share5 proxy:

    eq-inline-01                            33.09 -> 47.57
    policy-2col-spanning-section-heading     6.38 -> 13.80

So the hoist, in every form built today, makes two documents worse on the LO leg while gaining on
Google. OWNERSHIP 4d forbids it and the gate refuses the stamp. Engine reverted, corpus at HEAD
(244/244), `regress.py --check` PASS, stores and table restored from HEAD.

**What the next run should know:** the hoist now gains Google checks with no Google loss and no
refusal - the blocker has moved from Google to the LibreOffice share5 of two documents
(eq-inline-01 and policy-2col-spanning-section-heading). The next arm has to explain why a hoisted
line scores worse on the LO pixel proxy there (a hoisted line is placed by `flowFromBox`'s own
`w:before`, which for a box in the middle of the page is the pitch to the previous flow line, not
the box's own top).
