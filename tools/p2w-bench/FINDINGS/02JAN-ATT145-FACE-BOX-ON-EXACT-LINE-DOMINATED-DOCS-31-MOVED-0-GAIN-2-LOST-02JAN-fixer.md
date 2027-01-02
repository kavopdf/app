# Attempt 145 (18_displacement): the pitch-exact face box on an exact-line-dominated document — 31 moved, 0 gained, 2 lost

**02 Jan 2027 · Stage C · class `18_displacement` · outcome: REVERTED.**
Google 49/244 clean, LibreOffice 81/244, page-count refusals 0/0, snapshot CLEAR, .txt 243/244.

## The question the run started from

Sub-agent `acquisition-point` (02 Jan) localised the +10..+20 pt Google-only offset the class has
never attributed. It does **not** cluster on one element: 23 of the 43 solo-18 documents acquire it
at an empty `w:lineRule="exact"` spacer (mean excess +4.75 pt) and **16 at a text paragraph with
`w:lineRule="auto"`, mean +0.48 pt per paragraph, accumulated** — the 1.15 em the writer takes out
of `w:before` against the `r_face` em the reader lays.

That term has a named mechanism already in the engine: the pitch-exact face box
(`autoBoxFaceEm`, attempt 95/104/113) writes `boxTw = round(r_face * halfPointsDown(size)/2 * 20)`
instead of `round(1.15 * size * 20)`. It is gated by

    faceBoxOn = autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact
                && (shift >= 4 || (faceBoxNegOk && shift <= -4))
    autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= 18 && autoDominant(documentXml)

and **`autoDominant` (auto lines > exact lines) is false on 41 of the 43 solo-18 documents** — the
class is the exact-line-spaced table-row family (exact-line share median 0.92). So the engine's only
pitch-exact mechanism for the auto branch is switched off on the very documents the class is about.
Counted from the built corpus: autoBoxFaceDocOk true on **2 of 43**.

## The arm

`-Dp2w.faceboxAllDocs=1`: `autoBoxFaceDocOk = tallest <= 18 && (autoDominant || flag)`, at both
call sites unchanged. Engine `e517ce593c09243b`, 244 of 244 converted (P2W_PROPS passed to
corpus-convert), **31 of 244 `word/document.xml` moved**. All 31 measured in Google AND LibreOffice
(release `p2w-att145-facebox-alldocs-02jan`, suffix `att145fb2`, 31 of 31 scored, 0 refused).

## The measurement

| | |
|---|---|
| documents whose passed count rose | **0** |
| documents whose passed count fell | **2** — `balance-sheet-and-profit-loss` 46 -> 45, `landscape-page-inside-portrait-document` 46 -> 45, both losing `44_header_footer` |
| `med_dy` movement | median **+0.3 pt**, range -1.0 .. +2.0 — the arm moves the offset the wrong way on 19 of 31 |
| `n_out` | unchanged on 20 of 31, up on 5, down on 6 |

The face box is the right size for Google (1.2153 em, confirmed by sub-agent `dejavu-face-box`,
n = 15 pairs, 95 % CI [1.2149, 1.2157]) and it makes the advance **smaller** by
`(1.2153 - 1.15) * size` per paragraph — but the measured offset on these documents is a drift the
arm does not reach: `med_dy` barely moves (0.5 pt) because the acquisition is at ONE paragraph and
the offset is then flat, so removing 0.48 pt of a 15 pt page-wide shift changes no verdict.

**Reverted**: engine back to HEAD `2b499e4bd64c16df`, corpus reconverted (0 of 244 `word/document.xml`
differ from the pre-arm build), store restored, `regress.py --check` PASS.

## What the class has left

Attempts 112–145 have now closed every named term: the spacer (ceiling 1 of 43), the face box on
exact-dominated documents (this attempt, 0 of 31), the proportional-line clamp (attempt 143), the
rung and the row pitch (130/139), the anchor cap and the gap floor (141/142), the top-gap reserve
(132), the rPr-less run (132), the DejaVuSans constant (144, refuted). The compensation ceiling
measured on 02 Jan is 2 of 44.
