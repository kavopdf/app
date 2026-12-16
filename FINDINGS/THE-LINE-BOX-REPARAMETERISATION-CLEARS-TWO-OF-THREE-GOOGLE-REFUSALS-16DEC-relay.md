# THE LINE-BOX RE-PARAMETERISATION CLEARS TWO OF THREE GOOGLE REFUSALS, IS PIXEL-IDENTICAL ON 6 OF 6 SAMPLED, AND CHANGES 112 DOCUMENTS - NOT LANDED

**16 Dec 2026, relay slot (claimed 08:22 IST after force-releasing a claim that never beat). Stage A.
Engine in the tree `7cef7b3b4a2da27c`; Google refused 9, LibreOffice refused 0, both read live off
`gverify.py --report` with 244 of 244 rows on the engine in the tree.**

Every page count below is a Google Docs render taken **this run** through `gpage-local.py`, with the
HEAD control for the same document measured in the same session. Every other number was printed by
the tool named beside it.

---

## 1. What was tried first, and refuted with a number

`-Dp2w.autoSlackTw=4000` (a new inert property this run added to the `autoRewrote` arm, so the
landed 1531 shave is unchanged) fires on **none** of the nine refusals on this engine: `AUTOSLACK`
never printed, and `word/document.xml` is byte-identical to HEAD on all six single-sheet refusals
that were converted with it. The 14 Dec probe that measured 2 cleared on `5ac247dc` is spent - the
engine has moved since, exactly as the 15 Dec finding warned.

The judged-height gate is refuted on this engine by direct measurement (`-Dp2w.debugFlow=1`), which
is the number the 16 Dec fixer's §4 asked for and did not have:

| document | exact | extra | exact+extra | budget | Google pages (measured) |
|---|---:|---:|---:|---:|---:|
| `price-list-right-aligned-amounts` | 16056 | 1077 | 17133 | 16836 | **2** (refused) |
| `300_prescription_rx` | 16002 | 2751 | 18753 | 16836 | **2** (refused) |
| `eq-matrix-05` | 8447 | 4560 | **13007** | 16836 | **2** (refused) |
| `62_two_col_newsletter_pull_quote` | 16121 | 7075 | **23196** | 16836 | **1** (clean) |
| `305_vaccination_certificate` | 15688 | 1786 | 17474 | 16836 | **1** (clean) |

`eq-matrix-05` is refused with a judged height 3829 twips **under** budget, and
`62_two_col_newsletter_pull_quote` is one page with a judged height 6360 twips **over** it. The model
is not monotone with the outcome in either direction, so no threshold on `exact + extra` can separate
a broken page from a clean one. That closes the scoping question the 16 Dec fixer left open: the gate
it was looking for does not exist in that quantity.

## 2. The construct that was measured

The engine writes a flow line as `w:before = pitch - hairline` plus `w:line = hairline` with
`lineRule="exact"`. LibreOffice honours exact and advances `before + line`. Google does not clip an
exact box below the face's own line: it lays its own height and charges `before` on top, so the
advance becomes `before + natural` and the page runs long by `natural - line` on every such line.
Measured on `price-list-right-aligned-amounts`: 16 rows declare `w:line=156` exact (7.8 pt) under an
8.5 pt run and Google lays 9.775 pt, 1.975 pt a row, 31.6 pt of the 50.7 pt that push the footer onto
sheet 2 (`FINDINGS/GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md` §1).

The change is a re-parameterisation, not a shave:

```
before' = before - (natural - line)      line' = natural
before' + line' = before + line          <- what the page drew, unchanged
```

written only where `before` can pay for the whole difference. An exact box puts the baseline at
`line - descent` from the box top, so moving both terms by the same amount leaves the baseline where
it was. Every reader that honours exact lays the identical page; Google, which charges
`before + max(line, natural)`, now charges `before + line`. The page is never taller than it was, in
either renderer. `natural` is `GOOGLE_LINE_EM * size` (1.18 em), the constant the file already
carries.

Shipped gated and OFF as `-Dp2w.lineBox=1` (`DocxWriter.spacing`, the `!auto` branch).

## 3. Result on Google, control in the same session

| document | source | HEAD control | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | **2** | **1** | **CLEARED** (last-page ink bottom 704.6 pt of 842) |
| `price-list-right-aligned-amounts` | 1 | (store: 2) | **1** | **CLEARED** (last-page ink bottom 818.8 pt) |
| `itr-computation-with-slab-table` | 1 | (store: 2) | 2 | not cleared (last page carries 53.6 pt of ink) |

Two of three. The control is the point: `script-devanagari-heavy-08` reads 2 pages from the HEAD build
uploaded in this session and 1 page from the arm, so the count is attributable to the bytes.

## 4. What it costs, measured

`screen.py --docs` on the first six changed documents, pixel leg:

    6 measured, 6 same, 0 better, 0 worse

Byte audit, all 244: `word/document.xml` **changes on 112 documents**, is byte-identical on 132.
LibreOffice page counts were not re-measured this run.

## 5. Why it is not landed

`regress.py --check` cannot pass on a tree whose engine has moved until the corpus is re-measured
(OWNERSHIP §4b), and that is `score-slice.py`, about 43 minutes. Two refusals bought with 112 changed
documents is the same shape of trade the 15 Dec arm (1 refusal, 181 documents) and the 16 Dec arm
(2 refusals, 47 documents) were both refused for, and 106 of the 112 have no pixel measurement on the
arm. The tree is reverted to `7cef7b3b4a2da27c`, the corpus rebuilt on it, `regress.py --check` reads
**PASS**, and the property is not in the tree.

**The next run has what it needs:** a construct that clears 2 of 3 refusals on the primary renderer,
a measured 112-document blast radius, and a 6-of-6 pixel screen. What it does not have is the corpus
pass. If `score-slice.py` on this arm reads no document worse on the pixel leg, the construct is
landable and Google goes 9 -> 7. If it reads even one worse, the arm is refuted as a trade and this
paragraph is its exhaustion reason.

## 6. What this refutes

* `-Dp2w.autoSlackTw=4000`: 0 of 6 fired on `7cef7b3b4`. The 14 Dec "4000 is the boundary" number
  belongs to `5ac247dc` and does not transfer.
* The judged-height gate: `eq-matrix-05` refused 3829 twips under budget, `62_two_col_newsletter`
  clean 6360 twips over it. Not a gate, in either direction.
* The "fold the top gap into the margin" arm is already refuted (16 Dec) and is not re-opened here.

## 7. CORRECTION - an independent audit refuted §2's rationale, not the measurement

`FINDINGS/AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md` (sub-agent, same run, read-only) was
asked to prove §2 wrong. It partly did, and the correction belongs here rather than in a later run.

**§2 said the exact-line baseline sits at `line - descent` from the box top, so moving equal amounts
out of `before` and into `line` leaves the baseline fixed. That is wrong.** The engine's own measured
law is `DocxWriter.java:393-400`: "in every case `boxHeight - baselineY` came to 0.2 of the box …
the space from the box top to the baseline is `LINE_BASE * box`" with `LINE_BASE = 0.8`. Under that
law the residual is `(1 - LINE_BASE) * delta`, about 1.89 pt at 8.5 pt and 2.35 pt at 10.5 pt. It
does not accumulate only because `delta` cancels between neighbours when both are re-parameterised -
which is why the 6-of-6 pixel screen read "same" while the sentence that predicted it was false.

**Worse for the arm, and decisive:** `DocxWriter.java:9769-9775` already measured this exact
transform at the row level and rejected it - "writing `before = rowLineTw - box` instead moved every
cell 0.2 * row pitch lower and 18_median_dy went 64 -> 100 documents". `before = rowLineTw - box` is
this arm's invariant. So the construct has a measured failure on the pixel leg that the 6-document
screen was too small to see.

**§2 also asserted Google's charge as `1.18 em`. The measurement it cites is `1.15 em`** -
`GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md` §1 reads 17.574 pt = 7.8 + 1.15 x 8.5 on an 8.5 pt run. The two
constants in `DocxWriter` describe different constructs (cell row vs flow paragraph), and the cell
case is not even uniform: 16 of 38 rows grew by one line and 22 did not.

**And `googleLineExcessTw` (`:6195`) never reads the emitted `w:line`** - it is
`(1.18*size - hairlinePt(size)) * 20`, a function of the run size alone - so the writer's own
accounting is blind to this arm. That is why `AUTOPAGE exact=` read identically on HEAD and on the
arm for all nine refusals: the model did not move, only the bytes did.

**What survives:** the two Google renders in §3 - `script-devanagari-heavy-08` 2 -> 1 against a HEAD
control uploaded in the same session, and `price-list-right-aligned-amounts` -> 1. Those are measured
page counts, not reasoning, and the audit did not touch them. **What does not survive:** the claim
that the change is layout-neutral by construction. It is not, and the next run must treat the
112-document pixel leg as the question, not as a formality. See §5: the corpus pass decides it either
way.
