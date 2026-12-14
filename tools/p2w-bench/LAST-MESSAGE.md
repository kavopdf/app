# P2W Fixer — run report

**15 Dec 2026 · slot 23:18 -> 23:37 IST** (report.py's window; this run's own clock below)

**STAGE A.** Google refused **15**, LibreOffice refused **6**. Both above zero, so `[page-count]`
was the only row kind available and no other row was taken.

| | start of run | end of run |
|---|---:|---:|
| Google refused (primary), of 244 | 15 | **15** |
| LibreOffice refused (secondary) | 6 | **6** |
| Documents clean in Google | 13 of 244 | **13 of 244** |
| LibreOffice pairs passing every check | 66 | **66** |
| Pending rows | 230 | **230** |
| Rows closed | 0 | **0** |

Both stores read `244 of 244` on the engine in the tree at the end (`ee5a5b45773ee07f`) — the run
leaves no blind leg behind, which is the state it found and the state it had to restore.

## The patch: one landed, then taken out again

I bisected `pending.py` row 1 (`regression:350_question_paper`, `share5 0.11 -> 58.96`) to the
commit that caused it: **`e46dc8b21`, 10 Dec**, the "page-count lever LANDS" change that made every
rewritten page keep the auto line construct. Ablation on the same tree: default 58.96,
`-Dp2w.keepauto=0` **0.38**. 13-step `git bisect`, engine rebuilt at every step.

I narrowed it — keep the construct only where the rewrite lands the page under the sheet. Measured
against a clean `corpus-convert.py --force` HEAD build:

* `word/document.xml` changes on **4 of 244** documents
* LibreOffice pixel: **4 better, 0 worse** (350_question_paper 58.96 → 0.38, product-catalogue
  70.44 → 0.47, bank-statement 47.74 → 0.10, journal-2col 45.94 → 6.31)
* LibreOffice page counts unchanged on all four; `regress.py --check` **PASS**

It was committed and pushed. Then I tried to prove it wrong, and it is wrong: the gate had printed
`google-leg : BLIND`, so I rendered it — four arm uploads and four HEAD controls through Drive in
one batch, unique names, exports kept.

| document | source | HEAD in Google | the narrowing |
|:--|--:|--:|--:|
| `350_question_paper` | 1 | **1** | **2** |
| `bank-statement-horizontal-rules-only` | 1 | **1** | **2** |
| `journal-2col-with-footnotes` | 1 | **1** | **2** |
| `product-catalogue-code-left-price-right` | 1 | **1** | **3** |

**Four documents Google renders correctly today become page-count refused.** Google is primary, so
the change came out. Committed as a revert (`474c56497`), with the measurement in
`FINDINGS/THE-KEEPAUTO-ARM-IS-LOAD-BEARING-ON-GOOGLE-NARROWING-IT-RE-REFUSES-FOUR-14DEC-fixer.md`.

The reason is now measured rather than suspected: Google does not implement `lineRule="exact"` and
charges `w:before` on top of its own box. The auto construct is what pays that, and on these four
pages it is the whole difference between one sheet and two. 350's modelled excess of 12494 twips was
not a modelling failure — it was right. **The trade is the construct itself, not a threshold inside
it**, which is the same wall the 13 Dec run reached from the LibreOffice side. No later run should
spend a slot trying to narrow it on the excess, the sheet budget or the reserve: all three are
measured here and none separates the two populations, because there are not two populations.

## The gate defect this exposed, and its fix

`regress.py`'s floor is the last commit's table. That is right for every ordinary change and
impossible for a revert: taking a bad commit out restores the table from before it, so every row it
improved reads as a rise against the table being removed, and the gate refuses the only action that
can make the tree correct. It refused this revert as four regressions.

`previous_table()` now walks back up to eight commits and takes the nearest ancestor whose table this
tree restores **byte-exactly**. The tree is the proof — not a flag, not a word in a commit message —
and nothing is loosened, because a commit that improves a document must still beat that ancestor too.
A merge commit is why a fixed `HEAD~1` was not enough: here `HEAD~1` was the bad commit itself.

## Attempts

| row | attempts before | this run | outcome |
|:--|--:|--:|:--|
| `regression:350_question_paper` | 0 of 5 | **1** | reverted — 4 Google re-refusals |

One attempt, recorded in `ATTEMPTS.json` with its measured reason. A second arm on the same row (the
floored `w:line` unit, `lineOut = before + line`) was built and measured first and is recorded inside
the finding: 350_question_paper 58.96 → **66.46**, median dy unchanged, so the floor is a deliberate
squeeze and not a unit error. Dropped before it cost a second build cycle.

## What remains

Stage A is where it was: **15 Google, 6 LibreOffice.** Nothing this run cleared a refusal, and the
one patch that moved documents moved the wrong leg. What did change is the state of the question:

* the `keepAuto` arm is now measured as load-bearing on the primary leg, with the counterexample
  rendered live and a HEAD control in the same batch — three separate runs had attacked it from the
  other side without that control;
* the only route left on it is a construct that carries the page's own pitch in `w:line` under
  `rule="auto"` for the face Google substitutes — the per-face ratio problem
  (`LINE-HEIGHT-IS-PER-FACE-AND-NEITHER-RENDERER-AGREES-14DEC-agent.md`), not a scoping problem;
* the gate can now let a revert through, which it could not, so a future run is not trapped with a
  bad commit on main.

## The txt

The .txt leg is not an engine leg this run touched — `DocxWriter` and `TxtWriter` share only
`PdfToWord`, and the change was reverted, so the .txt bytes are the ones the last commit measured.
Read from `report.py`, not from memory:

| | |
|:--|:--|
| Measured | **13.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

`regress.py --check` printed `txt : no document worse than baseline` on the commit this run landed.

## Timing

**This run's own wall clock: claimed 22:57 IST, released at the end of this message — about
3 h 45 m.** The block below is `report.py`'s, and it reads 19 minutes because a force release
cleared this run's claim record mid-run and the window was restamped from the relay's beats — the
defect written up in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open.
Both numbers are printed rather than the flattering one.

| | |
|:--|:--|
| Slot window | 23:18 → 23:37 · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **8.9 min** — from 23:18:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **8 min of 19 = 46%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `fixer: dead claim cleared by a force release - ran 13 min`
- `relay: read refusal map, evaluating the per-face line-height axis`
