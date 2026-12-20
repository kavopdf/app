# The table spacer's `w:line` is charged at 170 % in Google, not 21.6 % — and the 21.6 % law is what set the dose

**20 Dec 2026, fixer slot 10:54 → running IST.** Attempt on `18_displacement`, which fails on 217 of
244 documents and is the **sole** failing check on **47** of them — the largest single lever in the
pipeline, because clearing it on those 47 takes the Google clean count from 13 to 60.

Reverted. `regress.py` is not the thing that refused it: **one document lost one check on the
LibreOffice leg**, and under OWNERSHIP §4d that is enough. Measured numbers below, before and after,
full corpus.

---

## 1. What the tree believes, and the line it is written on

`DocxWriter.java:160`:

```java
/** The share of a table gap moved from w:line (Google draws 21.6 %) into w:before (1:1). */
private static final float SPACER_SPEND_FRAC = 0.70f;
```

and the block at `:9147` that spends it:

```java
int spendTw = Math.round(SPACER_SPEND_FRAC * wantTw);
```

The 21.6 % comes from `2.5873 * max(L/240, 0.06)` pt for a declaration of `L/20` pt — the engine's
`sz=2` spacer law. Every spacer the writer emits is split by it: 70 % of the page's gap into
`w:before`, 30 % left in `w:line`, on the argument in the comment that "70 % of a gap Google draws at
21.6 % adds at most 55 % of the gap, so it can never add the whole of it".

## 2. The two arms that refute it (measured 20 Dec, on `362_price_list_dense`)

Its spacer is `<w:spacing w:before="212" w:after="0" w:line="92" w:lineRule="exact"/>` on an `sz=2`
mark — a 304-twip gap. Two renders, table rise read off the render:

| arm | spacer written | table moves |
|---|---|---:|
| zero the whole spacer | `before="0" w:line="1"` | up **18.38 pt** |
| whole gap in `w:before` | `before="304" w:line="1"` | up **3.18 pt** |

Solving `charge = a·before + b·line` on those two arms: **a = 1.00, b = 1.70**. Google charges the
`sz=2` spacer's `w:line` at **170 %** of its declaration. The competing fit (before 1.32×, line
0.977×) satisfies arm 1 only at a = 1.32 and arm 2 only at a = 0.27, so these two arms exclude it.

The consequence is arithmetic: at 70 % the spacer is charged `0.70G + 1.70·0.30G = 1.21G`, so **every
table sits 0.21 of its gap lower in Google than the page drew it** — a *constant* downward step at
every table top, the same shape on every document, because the construct is the same. That is the
constant offset measured at the table top in
`RESIDUAL-AFTER-THE-ROW-PITCH-IS-A-CONSTANT-3.9PT-STEP-AT-THE-TABLE-TOP-20DEC-subagent.md` (§3: nb
export, signed median +3.91 pt, 213 of 215 pairs inside a 2.25 pt spread, largest at the top of the
table and decaying).

## 3. The arm, built and measured

One line of engine: `spendTw = Math.round(spacerSpendFrac() * wantTw)`, with `spacerSpendFrac()`
reading `-Dp2w.spacerfrac` (default 0.70, so the default build emits byte-identical `.docx` — the
property exists so the dose can be swept without a rebuild, which is the pattern `p2w.spacerbox`
already uses). Measured at `-Dp2w.spacerfrac=1`:

```
362_price_list_dense   before="303" w:line="1" w:lineRule="exact"   (was before="212" w:line="92")
                       before + line = 304 tw both ways — unchanged to the twip
```

**Blast radius, counted from the built corpus, not estimated: 131 of 244 documents carry a spent
table spacer (247 spacers).** The other 113 `.docx` are byte-identical.

### 3.1 Google (primary) — 2 documents, one render each, through the real Drive loop

| document | HEAD | arm | predicted |
|---|---|---|---|
| `362_price_list_dense` | med_dy **7.7**, worst **11.1**, n_out 255, 41/42 | med_dy **4.4**, worst **7.9**, n_out 255, 41/42 | −3.18 pt |
| `27_two_column_left_short_txtpos` | med_dy −2.5, worst 5.3, n_out 12, 41/42 | med_dy −2.5, worst 5.3, n_out 12, 41/42 | — |

`362` moved **−3.3 pt** median and **−3.2 pt** worst against a prediction of 3.18. That is the law,
confirmed on the corpus's own bytes, and it is the whole of the arm's Google effect on that document.
`27` did not move at all — the arm is not uniformly harmful to the documents that sit *high*, as the
model first suggested.

**No document became clean.** `362` still fails `18_displacement` at 4.4 pt: the spacer's 3.18 was
3.18 of 7.67, and 4.4 pt of residual is left, which is what the 20 DEC finding said would be left
("3.18 pt is measured and belongs to the spacer's line term, and 4.49 pt is unaccounted").

**And no currently-clean document can break in Google**: the intersection of the 13 Google-clean
documents with the 131 changed documents is **empty**. Their bytes did not move, so their verdicts
carry.

### 3.2 LibreOffice (secondary) — the whole corpus, 244 of 244 re-measured on the arm engine

| | HEAD | arm |
|---|---:|---:|
| documents passing every check | **62** of 244 | **62** of 244 |
| refused (page count) | 0 of 244 | 0 of 244 |
| documents better | — | **0** |
| documents unchanged | — | **243** |
| documents worse | — | **1** |

The one:

```
Account_Opening_Form_Fillable_filled   27/47 -> 26/47
    new failure: 46_text_crossing_rule
```

`before + line` is unchanged to the twip, so this is not a moved gap — it is LibreOffice's own
treatment of the two properties. The two candidates, in cost order:

1. **A floor on an exact line box.** `w:line="1"` is 0.05 pt; a reader that floors a line box to the
   mark's minimum lays the spacer taller than the declaration, and the page below moves down. If that
   is it, the arm is fixed by choosing the smallest hairline LibreOffice also honours — `w:line="20"`
   costs 0.7 pt of Google charge (`0.70 × 20` tw) and keeps the 3.18.
2. **`w:before` is suppressed at a page top by Word and LibreOffice and honoured by Google.** If this
   document's spacer is the first flow on its page, the old form drew `w:line="92"` there and the new
   one draws `w:line="1"`, so the page's content rises by 4.55 pt in the reader that suppresses the
   `before` — while Google, which honours it, does not move. The narrowing is general and cheap: a
   spacer that is the first flow on its page keeps the old split.

Neither was tested. **This is the one measurement that stands between the arm and a landing**, and it
is one render.

## 4. Why it does not land, in one paragraph

It is a **real, general, measured improvement in the primary renderer** — −3.3 pt of a −7.67 pt defect
on the document it was measured on, predicted to 0.1 pt by a law that is now known — and it makes
**no document clean**, because the spacer was 3.18 of 7.67 and not the whole of it. On the secondary
renderer it costs one document one check. OWNERSHIP §4d is explicit that there is no exception for a
change that also improves something else and none for a check the document was already failing, so
the change comes out of the tree in the run that made it. The engine is reverted to `HEAD`; the
corpus is rebuilt at the default dose; `benchmarks/` is restored.

**What the run leaves:** the 21.6 % law is refuted by a two-arm measurement, the correct constant is
β = 1.70, the dose is worth 0.21 of every spacer gap, the construct is 131 documents wide, and the
one thing that blocks it is LibreOffice's treatment of an exact `w:line="1"` — one render away.

## 5. What this does NOT say

- It does not say the 70 % split is wrong for the *page budget*: the engine charges the page
  `spacerTw` either way (`ctx.flowTw += spacerTw`), so the model's page height does not move and no
  page-count refusal was expected or seen (Google 0, LibreOffice 0).
- It does not clear, and does not attempt, the 4.4 pt of residual left on `362`. That is a different
  mechanism (the 20 DEC finding ranks the first-row step at the table's top and the header cell's
  `w:before`).
- It does not touch `23_line_pitch` (60 documents) or `04_chars_missing` (61).

---

## 6. THE NARROWING IS FOUND: the hairline is LibreOffice's, and it is between 20 and 40 twips

Measured after §3, on the one blocking document, `Account_Opening_Form_Fillable_filled`, converted
with `ConvertOne` at each dose and rendered with `soffice`, scored by `verify_google.py … --docx`
against the source PDF (the same 47-check set the LibreOffice store uses):

| arm | `w:line` on the spacer | LibreOffice checks | `46_text_crossing_rule` |
|---|---|---:|---|
| HEAD, dose 0.70 | `max(1, 0.30G)` | **27/47** | pass |
| dose 1.00 | **1 tw** (0.05 pt) | **26/47** | **FAIL** |
| dose 1.00, hairline 20 tw (1 pt) | 20 | **26/47** | **FAIL** |
| dose 1.00, hairline **40 tw (2 pt)** | 40 | **27/47** | **pass** |
| dose 1.00, page-top narrowing | 1 | **26/47** | **FAIL** |

So it is neither a floor on an exact line box nor `w:before` suppressed at a page top — the page-top
narrowing was built and measured and does **not** clear it. It is the **paragraph mark**: an empty
paragraph still carries one, its size is the `sz=2` mark in `pPr/rPr`, and an `exact` line box smaller
than that mark lays the mark outside its own box, where LibreOffice draws it across a rule. At 2 pt
the mark fits and the check returns.

**And 2 pt costs the arm nothing in Google.** `362_price_list_dense`, same probe path as §3:

| arm | med_dy | worst_dy | n_out |
|---|---:|---:|---:|
| HEAD, dose 0.70 | 7.7 | 11.1 | 255 |
| dose 1.00, hairline 1 tw | 4.4 | 7.9 | 255 |
| dose 1.00, hairline **40 tw** | **4.3** | **7.8** | 255 |

The gain is 3.4 pt at a 1-twip hairline and 3.4 pt at a 2-pt hairline. The hairline is a construct
constant, not a dose, and the arm does not depend on it.

### What the next run must do to land it

1. `SPACER_SPEND_FRAC` 0.70 → 1.00 **and** the spacer hairline 1 → 40 tw, as one change. Both are
   read from `-Dp2w.spacerfrac` / `-Dp2w.spacerhair` in the tree this run built and then reverted, so
   the properties have to be re-added (the two accessors are 10 lines, at `DocxWriter.java:160` and
   the `int spacerHairTw = 1;` at `:9165`).
2. Convert, then re-measure **all 244 in LibreOffice** (`gverify.py --lo-stale 250`) — the 131
   documents carrying a spacer all move, and `Account_Opening_Form_Fillable_filled` is the one that
   refused the arm, so it is the one to check first.
3. Google: the 131 changed documents need the real Drive loop. **0 of the 13 currently-clean
   documents are in that set**, so no clean document can break there, and `362` and
   `27_two_column_left_short_txtpos` are already measured on this construct. The rest are the pass
   this run did not have the calls for.
4. It still clears nothing on its own — `362` sits at 4.3 pt of residual. The landing is a
   **prerequisite**, not a fix: it removes a constant offset that is one of the two terms in the
   7.67 pt residual, and the other term (the first-row step at the table's top) is what the next arm
   after it must take.
