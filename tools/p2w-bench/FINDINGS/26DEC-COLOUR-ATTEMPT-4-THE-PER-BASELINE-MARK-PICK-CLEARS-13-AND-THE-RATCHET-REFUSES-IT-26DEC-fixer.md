# 26 DEC — `defect-group:colour`, attempt 4/6: the per-baseline colour-mark pick CLEARS `13_text_colours` on `text-held-twice-shadow-text` in both renderers (Google 42/47 -> 43/47, LO 42/47 -> 44/47) and is REFUSED BY THE RATCHET — p2w share@5 on that document rises 56.12 -> 59.95. REVERTED.

**Run:** fixer, 26 Dec 05:20 IST slot · **Row:** `defect-group:colour`, frozen ·
**Outcome: reverted** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **11 of 68 frozen rows still open** (header-footer closed at 10/10 by the concurrent run).

The lever was named by a read-only sub-agent deployed this run
(`FINDINGS/26DEC-colour-next-arm-agent.md`): rank the candidate colour marks in
`PdfToWord.ColourWalker.colourAt()` by the across-baseline distance (`|perp|`) before the present
"nearest along the baseline wins" rule.

## The change (one file, `PdfToWord.java`)

`colourAt()`: new `behindPerp` / `samePerp`; a mark replaces the current "behind" answer when its
`|perp|` is smaller (tie -> the old `along <= behindAlong` rule, so every ordinary page reads
exactly as before). A page that draws a line twice - a white copy 2 pt above the black one - puts
both marks inside the `tol` band, and the along-only rule hands the glyph the copy that sits
further right.

Engine `8cc08dca2096ae86` (7 s), corpus converted 244/244 (3.6 min).
`word/document.xml` moved on **5 of 244**: `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `305_vaccination_certificate`, `350_question_paper`,
`text-held-twice-shadow-text`.

## Measured — Google (primary)

release `p2w-colour4-26dec` (5 .docx) ·
`gcheck.py --tag p2w-colour4-26dec --suffix col4-26dec` (5 of 5 scored, 0 refused-or-failed):

| document | HEAD Google | this arm | change |
|---|---:|---:|---|
| `text-held-twice-shadow-text` | 42/47 | **43/47** | **gained `13_text_colours`** |
| `041122-Account_Opening_Form` | 26/47 | 26/47 | — |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 24/47 | — |
| `305_vaccination_certificate` | 39/47 | 39/47 | — |
| `350_question_paper` | 39/42 | 39/42 | — |

0 lost, 0 refused.

## Measured — LibreOffice (whole corpus restamped on the arm engine, 244/244)

`text-held-twice-shadow-text` 42/47 -> **44/47** (+`13_text_colours`, +`25_invisible_text`);
`305_vaccination_certificate` 45/47 -> **46/47** (+`59_shape_anchor`); every other document
unchanged. **0 documents lost a check.**

## Why it does not land — the p2w ratchet

The full-corpus p2w table was re-measured on the arm engine (`benchmarks/gate.py --budget 200`
repeated until 243 of 243 were scored - the soffice render cache makes the repeats resume):

    regress.py --check -> REFUSED
      docx: 1 REGRESSION(S)
        text-held-twice-shadow-text   56.12 -> 59.95   share@5 up
      debt ratchet: 2 document(s) move the debt and are NOT justified in this commit

`gate.py` itself calls the rise "within noise" (noise floor 6.8, delta +3.83), and the check count
improved in both renderers. But `regress.py --check` treats any share@5 rise as a regression and
OWNERSHIP 4d says no document gets worse. The arm is therefore **reverted**, not landed, and the
lever is recorded as measured-and-refused rather than as an untried idea.

## What the same full re-measure surfaced (NOT from this arm)

    form16-part-b    share@5 3.74 -> 33.86     (debt 29.32 -> 33.86)

`form16-part-b`'s `word/document.xml` did **not** move under this arm (it is not one of the 5), so
that number is the tree engine's own and predates this run. The committed `RANKING.csv` was last
measured on 25 Dec 12:02 (`a4720e876`, STATE.json engine `7e51a9136+29942e2546`); the engine
commits since are `0aec4aac0` (txt only) and `74430aba9` (25 Dec 15:33, header-footer attempt 7/10
LANDED, the FOOTERGAP shave cap). The table was stamped but not re-measured, so the debt ratchet
could not see the deepening until this run ran the measurement.

That is a pipeline finding in its own right: **a landing that is certified only by the gverify
checks can deepen the p2w debt silently.** The next run should re-measure `form16-part-b` on
`108b18688a15b3fc` alone (one document, the render cache is warm) and, if 33.86 stands, treat the
25 Dec FOOTERGAP landing as the suspect.

## Reverted state

    git checkout HEAD -- PdfToWord.java benchmarks/gverify benchmarks/gverify-lo \
        benchmarks/RANKING.csv benchmarks/STATE.json benchmarks/CENSUS.csv \
        benchmarks/CENSUS.md benchmarks/DOCX-CHANGED.json benchmarks/DOCX-HASHES.json
    build-engine.sh -> engine 108b18688a15b3fc; corpus-convert --ensure -> 244 at 108b
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean, 75 LO clean

## Artifacts

    release   p2w-colour4-26dec (5 .docx)
    ledger    ATTEMPTS.json defect-group:colour attempt 4/6, reverted
