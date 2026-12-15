# The LO-faithful page test closes two of the three LibreOffice-only refusals, on 2 documents of 244

15 Dec 2026 · fixer slot · engine `cfc62ded2403cb34` (`a3a6379ab6cc8721` full) · **LANDED** `ac47574e2`

**Stage A.** Google refused **9** of 244, LibreOffice refused **5**. Both above zero, so `[page-count]`
was the only row and nothing else was touched. At the end of the run the tool reads LibreOffice
**3** of 244, Google **9** of 244.

---

## 1. The defect, and why no Google-side arm could reach it

Every arm in `DocxWriter`'s page model exists to answer one question: *what does GOOGLE lay that the
writer did not charge for?* `GOOGLE_LINE_EM`, `googleExtraTw`, `autoBoxDeficitTw`, the pinned cell
growth, the band shave — all of them are that question.

This is the same defect read the other way, and it is the reason three documents are refused in
LibreOffice while Google renders them at their **correct** page count:

    spacingTw()  (DocxWriter.java:670)  reads w:line as TWIPS whatever w:lineRule says.

That is exact for `lineRule="exact"`, which LibreOffice and Word honour to the twip. It is wrong for
`lineRule="auto"`, where the reader lays a multiple of the **face's own single line height** — and
LibreOffice additionally clamps proportional spacing at **half a line**, so a floored continuation
written `w:line="13" w:lineRule="auto"` lays 8.557 pt where the model charges 0.650.

Measured on this pod, probe paragraphs, pitch read off the rendered baselines:

| construct | LO pitch | model | Δ |
|---|---:|---:|---:|
| NotoSerifTamil 11, `line=13` auto (floored) | 8.557 | 0.650 | **+7.907** |
| NotoSansDevanagari 11, `line=13` auto (floored) | 7.157 | 0.650 | **+6.507** |
| NotoSerifTamil 11, `line=240` auto | 17.143 | 12.000 | +5.143 |
| NotoSans 11, `line=240` auto | 15.000 | 12.000 | +3.000 |
| Times New Roman 11.5, `line=240` auto | 13.243 | 12.000 | +1.243 |
| Times New Roman 8.5, `line=240` auto | 9.743 | 12.000 | **−2.257** |
| NotoSansDevanagari 11, `before=277`, `line=13` auto | 21.000 | 14.500 | +6.500 (before is 1:1) |

`w:before` is charged **1:1 by both readers** (before 277 + line 13 lays 21.000 = 13.85 + 7.157).
That is why the payer is a `w:before` shave and not a line rule: it removes the same points from
LibreOffice, from Google and from Word, and it **can only shorten the page**. The refused arm —
"write the floored token as `exact`" — lacked exactly that property: it cleared these same three
documents and made **six new Google refusals**, because Google does not honour `exact` and lays its
own 1.18 em box on a line the page drew at 0.65 pt.

## 2. What it closes

| document | before | after | source |
|---|---:|---:|---:|
| `script-tamil-01` | 2 | **1** | 1 |
| `legal-indian-court-03` | 3 | **2** | 2 |
| `78_mixed_english_devanagari_line` | 2 | 2 | 1 — **not closed**, see §5 |

LibreOffice refused **5 → 3**. The two that remain with the forms are `78_mixed` and the two
`Account_Opening_Form` documents, which are 9 → 10 and are a different mechanism.

**Google refused 9 → 9.** The shave cannot lengthen a page, so it cannot create a Google refusal;
but the Google leg was **not re-measured on this engine**, so 9 is a carried number, not a claim.

## 3. Blast radius — and a measurement trap worth recording

`word/document.xml` differs on **2 of 244**, and they are exactly the two the arm fixes.

That number cost two rebuilds to get right, and the reason is a defect of its own:

> **The pod's prebuilt `/scratch/work/p2w/out` is not a HEAD build.** Hashing it as a baseline said
> this arm changed 15, then 18, then 16 documents — three different blast radii for the same diff.
> A clean HEAD rebuild of the parent commit (`git stash`, `pod-prep.sh`, `corpus-convert.py --force`)
> compared against the arm's output gives **2**. Sixteen documents differ from the pod image *with
> the arm disabled*.

So every blast-radius figure in this file and in the commit comes from a clean HEAD rebuild. A run
that diffs against the pod's `out/` is measuring the image, not its own change.

## 4. The three scopings, each one paid for by a measurement

Each of these was a separate build, full-corpus convert, full pixel measurement and gate run.

**4.1 A page must carry a FLOORED fragment** (`lineRule="auto"` and `line < 120`). That is the
construct LibreOffice clamps and no other arm charges; a page without one reads a deficit of 0 by
construction and is left byte-identical.

**4.2 The reader charge must cross the paper, and the reserve may not exceed the debt.** With a flat
400-twip reserve on top of `budget − 400`, the arm deepened two documents that gained **nothing**:

| document | pixel score | deficit | slack | page count |
|---|---:|---:|---:|---|
| `admission-form-labels-left-boxes-right` | 20.96 → **27.59** | 191 tw | 209 tw | unchanged |
| `legal-pleading-us-01` | 44.10 → **49.40** | 1545 tw | 57 tw over | unchanged |

Capping the reserve at the debt it protects (`min(400, debt)`) removes both, because a reserve larger
than the debt is not a reserve — it is a shave of white space the page was entitled to.

**4.3 Only a face whose line height has been MEASURED.** With a 1.30 default, the two documents that
gained nothing were the two whose faces were not in the table:

| document | floored fragments | face | shaved | page count |
|---|---|---:|---:|---|
| `bank-statement-horizontal-rules-only` | 19 | **Arial 6.5** | 76.75 pt | unchanged |
| `350_question_paper` | 18 | **DejaVuSans 8.0** | 72.05 pt | unchanged |

Both already render at their source page count. An unmeasured face is not a guessed number — it is a
page that is not this arm's to move, and the arm now returns −1 for it and skips the paragraph.

## 5. What this establishes, and what it does not

1. **The LibreOffice-only refusals are reachable, and `w:before` is the lever that does not trade
   LibreOffice against Google.** That is the first arm in this class to clear a LibreOffice refusal
   without creating a Google one.
2. **`78_mixed_english_devanagari_line` is not closed by it, and the reason is a model error, not a
   scope error.** Its floored-fragment deficit is 2320 tw, but `spacingTw(page) + deficit` reads
   **16706** against a 16836 budget — 130 tw of *believed slack* — while LibreOffice lays the page
   **4.0 pt past the paper** and spills it. The model is ~6.6 pt low on this document (its mixed
   Latin/Devanagari lines are the residue). Closing it needs the model to be right about that
   document's lines, not a bigger shave.
3. **The `Account_Opening_Form` pair is untouched.** 9 → 10 in LibreOffice and 14 in Google: a
   deficit far larger than any gap the page holds. Still the largest single block of refusals.
4. **The Google leg was not re-measured.** Google 9 of 244 is carried from the previous engine. The
   next run must collect `benchmarks/gverify/` on `cfc62ded2403cb34` before quoting it.

## 6. The next arm this run would build

Not another page test. **`78_mixed`'s 130 tw is the same shape as the 1531 reserve the Google arms
use, and it is the only document in the corpus whose measured overflow (4.0 pt) is smaller than the
model's own error.** The measurable next step is to charge a mixed-script line at the height of the
**tallest face on it** rather than at `GOOGLE_LINE_EM × size` — the same defect as the floored
fragment, one level up, and it is the term that would make `78_mixed` and `script-devanagari-heavy-08`
both visible to a page test instead of invisible to it.

## 7. Gates

    regress.py --check                  PASS - 243 scored, docx and txt, no document worse,
                                        no construct Google ignores has spread, debt ratchet unchanged
    txt-gate/regress-txt-gate.sh        PASS - 244 of 244 compared

Full-corpus pixel measurement on the engine in the tree: `243/243 measured`.
