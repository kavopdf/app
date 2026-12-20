# ROW 1 `regression:payslip-label-left-amount-right`: THE FOOT BAND IS 82 PT HIGH, THE PAGE HAS ROOM FOR IT, AND THE CHARGE THE ENGINE COMPUTES IS 1.9x WHAT THE RENDERER APPLIES

**20 Dec 2026, relay fixer slot (05:23 IST). Stage B, refusals 0/0 on both renderers, pending 194.
Row 1 taken, three engine arms and three byte arms measured on Google and on LibreOffice, nothing
landed. Every engine arm was measured on both renderers. Every number below came out of a tool in this run.**

---

## 1. Where the row stands, measured on the tree

    pending.py row 1        regression:payslip-label-left-amount-right   attempts 1 of 5
    share5 5.59 -> 9.27     (RANKING-BASELINE.csv -> RANKING.csv)
    measure1.py on HEAD     share5 9.27  share10 0.00  median 1.44  max 4.32
    LibreOffice             40/42, failing 18_displacement, 53_embedded_faces
    Google (record)         38/42, failing 17_matched_runs, 18_displacement, 47_margins,
                            53_embedded_faces; page count 1 of 1
    Google 18_displacement  med_dy 6.5, n_out 82, worst_dy 84.1

The worst single error is not the table, it is the foot band. In Google the two footer runs
(`This is a system generated pay slip and `, `NPI/PAY/2026/09/0447`) sit **84.06 pt above** where the
source drew them; every table run is within 19.01 pt. In LibreOffice the same two runs are
**107.08 pt** above. Both renderers agree the band is too high, so this is an engine placement error
and not a renderer difference.

## 2. The mechanism, read out of the emitted bytes

The foot band is the paragraph after the page's last `</w:tbl>`. On the tree's bytes it is written

    <w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>

so its gap is **zero**: it is placed by the flow, immediately under the table. `-Dp2w.debugFlow=1`
on this document says why nothing paid it:

    CELLGAP grow=3153 paid=0 written=15365 extra=1323 budget=16836

`cellGrowPinnedTw` is 3153 twips (157.65 pt) and `shaveTableGaps` returned **0** - the table's own
cell gaps cannot pay it. The page's flow plus Google's excess is 16688 of 16836, i.e. it FITS, and
adding the pinned growth overruns it - so the pinned-only auto rewrite fires and re-lays the whole
page. The re-lay recomputes the band's `before` from its own pitch (8 pt) and the growth is simply
not paid to the band. The band therefore lands wherever the model's table bottom is, and the model's
table is short of the renderer's by 82 pt.

## 3. Three byte arms: the page has room for the gap, and 82 pt is the number

No engine change. The tree's `.docx` for this document was edited in one attribute - the foot band's
`w:before` - and each build was rendered in Google through `probe-docx.sh`. Page count is the column
that decides whether the arm is legal at all.

| foot band `w:before` | Google checks | page count | footer run dy | worst run dy | n_out |
|---|---:|---:|---:|---:|---:|
| **0 (tree)** | **38/42** | **1 of 1** | **-84.06** | 84.1 | 82 |
| 600 tw (30 pt) | 38/42 | 1 of 1 | not read | not read | not read |
| 1000 tw (50 pt) | 38/42 | 1 of 1 | -34.1 | 34.1 | 82 |
| 1640 tw (82 pt) | 38/42 | **1 of 1** | **in tolerance** | 17.2 | 80 |

(The 600-twip row's per-run numbers were not read out of its JSON before the next arm overwrote the
probe file; only its check list and its page count were captured, and both are in the row.)

Read the last row: restoring the band's **whole** gap - 1640 twips, the 82 pt the source drew - keeps
the document at **one page in Google** and brings the footer inside `18_displacement`'s tolerance.
The check count does not move because two other defects remain (below), but the displacement is now
carried entirely by the table's totals band at **+17.2 pt**, not by the foot band at 84.

**This is the opposite of `mutual-fund-statement`**, where the same arm (restoring the footer gap in
full) rendered **3 pages** (`FINDINGS/ROW1-MUTUAL-FUND-...-20DEC-agent.md`, section 3). So the rule
"give the foot band its gap back" cannot be written unconditionally. What separates the two documents
is not the size of the gap but the direction of the model's own error, and section 6 shows the
quantity that decides it.

## 4. The engine's charge is 1.9x the model's own error - and ~79x the growth the renderer applies

    engine's cellGrowPinnedTw on this page        3153 twips = 157.65 pt
    gap the band needs to land on its source y    1640 twips =  82.00 pt   (ratio 1.92x)
    Google's actual residual once that is paid      ~2 pt                  (ratio ~79x)

**This section first said "1.9x the growth the renderer applies". That was wrong and the correction
matters.** 1640 twips is not a measure of the renderer's growth - it is the size of the converter's
own placement error, which the +82 pt arm cancels. The renderer's real growth at that point is the
~2 pt left over once the error is cancelled, so the engine's charge over-predicts the thing it is
named for by roughly two orders of magnitude on this page. The 1.92x is a real ratio between two
real numbers; it just is not the ratio the sentence claimed.

That is the same direction as the corpus fit the 02:19 relay's agent produced (`med_dy = k * lines *
size`, k fitted at 0.0180 em/line against 0.1906 em/line implied by the engine's own charge on
`mutual-fund-statement` - 10.1x there, 1.9x here). **A charge model that over-predicts by 2x to 10x
cannot place a foot band**: paying it in full puts the band 75 pt too LOW on this document, and not
paying it puts it 82 pt too HIGH. There is no setting of the existing arms
that lands it, and that is why this row has now survived four attempts.

## 5. Two engine arms, both measured, both refuted

| arm | LibreOffice share5 | Google | verdict |
|---|---:|---|---|
| HEAD | 9.27 | 38/42, 1 page, med_dy 6.5 | the state being fixed |
| `-Dp2w.autoEm=1.10` | **5.52** | 38/42, 1 page, med_dy 6.5 -> **7.1**, n_out 82 | **Google no-op, LO win only** |
| `-Dp2w.pinnedrewrite=0` (new property) | **4.44** | 38/42 -> **33/42**, `01_page_count source=1 render=2` | **re-opens a Stage A refusal - refused** |
| `-Dp2w.autoBox=advance` | 7.36, but share10 **0.00 -> 1.59** and max **4.32 -> 8.64** | 38/42, 1 page, `17_matched_runs` render 87 -> 86 | **Google no-op and two LO thresholds worse - refused** |

The third arm is the pre-existing flag that makes the auto box exactly the 240-twip advance the reader
puts back (`before' = before`). It buys share5 9.27 -> 7.36 and pays for it with share10 0.00 -> 1.59
and max 4.32 -> 8.64. Two thresholds worse to buy one is a regression on this document whatever the
headline share5 does, and Google does not move at all.

**`autoEm` had never been measured on the Google leg** - the 02:44 attempt recorded "not landed
because the corpus Google page count is unverified this run". It is measured now: the arm does
nothing in Google (same four failures, med_dy 6.5 -> 7.1, n_out unchanged at 82) while it is a large
LibreOffice-proxy win. Google is primary, so the 185-document page-count pass this arm needs would
buy nothing on the renderer the user opens. That question is closed.

**`pinnedrewrite=0` is the load-bearing one.** Removing the pinned-only rewrite takes the LO leg to
4.44 - the best LO number any arm has produced on this row - and takes Google from 1 page to 2. The
rewrite is what buys the page count, and it is what displaces the band. The two are the same trade
seen from both sides.

The property was added to `DocxWriter.java`, the engine rebuilt, and the **default proven inert**:
`payslip-label-left-amount-right.docx` content sha256 `5c44b3d2b240e143` on both builds. It was then
reverted rather than kept, because a property that exists only to be measured has no business in the
tree.

## 6. What is left, precisely - and the rule I first wrote here was WRONG

**The rule this run first proposed, and why it is inert.** I wrote:
`before' = before + min(cellGrowPinnedTw, slack)` with
`slack = pageBudgetTw - (writtenTw + googleExtraTwSeen)`. An independent check (section 8) put the
arithmetic to it: `slack = 16836 - (15365 + 1323) = 148 twips = 7.4 pt`, so `min(3153, 148)` is
**148 twips**, and that admits neither the 1640 twips the measurement says the band needs nor the
3153 the engine computed. The bound is not corrective, it is inert - it would refuse the fix. The
sentence "the bound admits the whole gap here" that stood in the first draft of this section was
false, and the number it rested on was in my own debug line.

**What the byte arms actually say.** The +50 pt arm moved the footer down by exactly 50 pt
(predicted -34.06, measured -34.10, residual 0.04 pt), and at +82 pt the footer leaves the out-list
entirely while `worst_dy` falls to the totals band's 17.2 pt. So the band's error is a **rigid
offset that the model's own flow sum carries**: the model places the table's bottom 82 pt above where
the source drew it, and the renderer draws the table at the source's height, not at the model's. The
residual left at +82 pt is ~2 pt, i.e. Google's real table growth at that point is about 2 pt - not
the 157.65 pt the engine charges.

**So the arm is a SOURCE ANCHOR, not a charge.** The converter already holds the source PDF's own y
for every text run, including this one. Placing the band at its source y - writing
`before' = sourceY - flowY`, clamped so it cannot exceed the sheet - cancels the model's own error
by construction and does not need a fitted constant, a per-renderer term, or `cellGrowPinnedTw` at
all. It also explains the thing that made no sense: the model reports only 7.4 pt of slack, yet 82 pt
of extra gap still fits on one page. It fits because those 82 pt are **phantom slack** - the model
thinks the page ends 82 pt higher than the source does. Consuming phantom slack cannot push a page
over, which is why the page count held.

**The clamp is what stops it becoming a refusal.** Where the model over-counts instead of
under-counting, the same subtraction would push the band down past the sheet. The arm must refuse
rather than clamp silently, so a page it cannot place is written as it is today.

**And it does not fix LibreOffice.** The same .docx needs about 84 pt of gap in Google and about
107 pt in LibreOffice - a 23 pt spread that no single `w:before` can satisfy. The anchor makes Google
exact and leaves LO ~23 pt high. Google is primary, so that is the right side to be exact on, and the
LO residual must be reported, not hidden.

**Two defects on this document are not the band** and no band arm touches them: `47_margins` (7
unregistered runs, worst page median dx 7.0 against 0.4 in the source) and the totals band at
**+17.2 pt** (`Total deductions`, `Net pay credited`, `TDS deducted`). Both survive every arm in
section 3 unchanged - including the one that fixed the footer - which is the evidence that they are
a separate defect and not a side effect of the band.

## 6a. The anchor arm is NOT safe corpus-wide, and the repo already measured why

This has to be written down next to the recommendation, because the recommendation is dangerous on
its own. `FINDINGS/ROW1-MUTUAL-FUND-...-20DEC-agent.md` section 3 records a byte arm on
`mutual-fund-statement` that restored the foot band's gap to the value the previous engine wrote -
`w:before="5677"`, which places the band at **817.8 pt against a source at 811.4**. Google rendered
that document at **3 pages**.

So on `mutual-fund-statement` the band's source position is within **6.4 pt** of a configuration that
is measured to refuse, while on `payslip-label-left-amount-right` the same kind of arm is measured
safe at one page. The engine cannot tell the two apart: the difference is how much taller the
renderer draws the table above the band, which is exactly the quantity the engine does not have.

**Which means the anchor arm cannot be proven safe from inside the model**, and this run does not
recommend landing it blind. The honest form of it is: place the band at its source y **only** where a
measurement says the page still renders at its source page count - i.e. a per-document verdict, not
an engine rule. That is a real design, but it is a different one from "write `sourceY - flowY`",
and the next run must not read section 6 as licence to write the latter.

## 6b. The single cheapest measurement that decides the anchor arm

Take the tree's `.docx` for this document and set the band's `w:before` to the value the anchor rule
would compute - `(sourceY - flowY)` in twips, which the debug output gives as ~1681 for Google's
84.06 pt - then render it in **both** renderers and record each residual beside each renderer's
`rendered table bottom - flow y`. If the two residuals differ by the same ~23 pt as the two table
bottoms do, the disagreement is renderer table height and not placement, and no charge function can
ever close it. That is one probe, not a corpus pass.

## 7. Correction to this run's own first read


The first Google render of this run was of the `autoEm=1.10` build and it reported
`17_matched_runs source=117 render=87`. I first read that drop from 117 to 87 as the arm's damage.

It is not attributable to the arm, and I cannot say what HEAD's matched-run count is: the stored
Google record for a document keeps only the check ids that FAILED (`checks` is a run-id string, not
the values), so `17_matched_runs`' render count at HEAD is not in the store and was not measured this
run. What IS measured and comparable is `18_displacement`, which the store does keep: `med_dy 6.5`,
`n_out 82`, `worst_dy 84.1` at HEAD against `med_dy 7.1`, `n_out 82`, `worst_dy 82.2` on the arm.
That is the pair quoted in section 5, and it is the whole of the arm's measured Google effect.


## 8. The two independent checks, and what they changed

Two sub-agents were deployed this run with the numbers only (they cannot read this repository - see
the 22:50 entry in `BLOCKERS.md`). Both returned, and between them they overturned two sentences of
my first draft:

* **The slack bound is inert, not corrective.** `slack = 16836 - (15365 + 1323) = 148 twips = 7.4 pt`,
  so `min(cellGrowPinnedTw, slack)` is 148 twips and would have refused the very fix the byte arms
  prove works. My first draft claimed the bound "admits the whole gap here". It does not. Section 6
  now carries the correction, and the arm is a source anchor with no fitted bound at all.
* **"1.9x the growth the renderer applies" compares two different quantities.** 3153 twips is the
  engine's charge; 1640 twips is the converter's own placement error, not the renderer's growth. The
  renderer's growth is the ~2 pt left after the error is cancelled. Section 4 now says that.
* **A tolerance figure I had been assuming is now pinned.** The +50 pt arm predicted -34.06 and
  measured -34.10 (residual 0.04 pt), and the linear model puts the footer at -2.06 pt at +82 pt -
  so `18_displacement`'s tolerance on a 7 pt run is at least 2.06 pt, and the footer's exit from the
  out-list at +82 pt is consistent with the same rigid-offset model. The relation is 1:1 and unbiased.
* **`n_out` is a threshold count and cannot be read as a magnitude.** 82 -> 82 -> 80 across a 50 pt
  improvement means the count is insensitive until a run crosses the tolerance; it is evidence that
  the footer runs crossed, and evidence of nothing else. It is not evidence that the fix "worked" on
  the other 80 runs, and the check count staying at 38/42 is the honest summary.
* **One thing the checks agree the arms do not touch:** the largest LibreOffice gain this run
  (`pinnedrewrite=0`, share5 4.44) comes from removing the page re-layout, not from any gap or box
  tuning, and it costs a Google page. On this document the two renderers want opposite things from
  the same paragraph, and the only place that can be settled is Google, which is why nothing landed.

## 9. A pipeline defect this run found and fixed: the clone is shallow and `pending.py` printed a wrong headline

While re-reading the queue at the end of this run, `pending.py` printed

    PENDING (243) - this is the work

against the `PENDING (194)` the same tree had printed three hours earlier. The list had not grown by
49 rows. The clone the fixer cron works in is **shallow** - `git rev-parse --is-shallow-repository`
answers `true`, six commits, five entries in `.git/shallow` - even though the run cloned without
`--depth`. `pending.py` needs the pre-rung git history to split a share5 rise that lost a Google
check from one that did not, and a shallow clone cannot answer, so it falls back to listing every
share5 row as work:

    PENDING (243)   shallow clone
    PENDING (194)   after `git fetch --unshallow`

`pending.py` already detected this and printed a NOTE saying the proxy split did not run - but the
note sat under a headline 49 rows too big, and a run reads the headline. This run did. `gverify.py`
has deepened its own clone since 19 Dec for the same reason; the tool that decides **which row a run
works** had no such guard.

Fixed here: `_google_before_rung()` now runs `git rev-parse --is-shallow-repository` and, when the
answer is `true`, `git fetch -q --unshallow` before it reads the log - best-effort, never fatal, so a
pod with no network still gets the note and the honest caveat. Verified on this tree: `PENDING (194)`
before and after, and `regress.py --check` PASS.
