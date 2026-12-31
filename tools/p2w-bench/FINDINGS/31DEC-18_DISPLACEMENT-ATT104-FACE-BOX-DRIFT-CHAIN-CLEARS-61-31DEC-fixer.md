# 18_displacement, attempt 104 (31 Dec 2026) — the pitch-exact face box under a DRIFT-CHAIN scope: 61 CLEAN, landed

**One line.** Attempt 103 (the pitch-exact face box under the document scope tallest w:sz <= 18 pt
and auto-dominant) read `61_two_col_abstract_spanning` CLEAN but `regress.py --check` refused it on
two fidelity losses, `55_sidebar_box_beside_body` and `table-of-contents-dot-leaders`. This run
narrowed the SAME construct by two measured predicates — the box shift must be at least 4 twips
(the half-point floor, not the 1.1499 rounding) and the line must follow another pitch-exact line
(a drift chain) — and it landed: **61 CLEAN in Google AND LibreOffice, 4 of 244 moved, no check
lost, no document worse, refused 0/0.**

## The change (landed, engine 0bb317f05f7da4c8)

`DocxWriter.java`, all inside the auto branch's `autoBoxFaceEm` argument (the `ctx.inColumn` call
is untouched — the landed attempt-95 construct):

```java
// write(): the document scope, read off the first-pass bytes (HEAD byte for byte)
autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= WIDE_MAX_PT && autoDominant(documentXml);
// ... and reset to false at the top of write() beside the sibling scope statics: ConvertAll
// converts a folder in one JVM and a stale true rewrites the NEXT document's first pass
// (sub-agent B measured 39 paragraphs of an out-of-scope document change without the reset).

// flowFromBox and flowRow, after `beforeTw = fit[0]; lineTw = fit[1];`
final boolean pitchExact = pitch > 0f
        && Math.abs((long) beforeTw + lineTw - Math.round(pitch * TWIPS_PER_PT)) <= 2L;
final boolean faceBoxOn = autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact
        && faceBoxShiftTw(p, size) >= FACEBOX_MIN_SHIFT_TW;   // 4
ctx.prevPitchExact = pitchExact;
// spacing call:  (ctx.inColumn || faceBoxOn) ? autoBoxFaceEm(p, size) : 0f
// after every anchorBox(...) call: ctx.prevPitchExact = false;  (an anchored line is not a flow line)
```

`faceBoxShiftTw(p,size)` = round(1.15*size*20) - round(1.1499*halfPointsDown(size)/2*20), 0 when the
face has no measured box. Two predicates, each measured:

| predicate | what it excludes | why |
|---|---|---|
| shift >= 4 twips | `55_sidebar_box_beside_body` (every shift 0 or 1) | below 4 twips the difference is the rounding of 1.1499 against 1.15 (0.0001 em = 0.02 tw at 10 pt), not the half-point floor. 55's changes were 7 spacing elements of -1..+3 twips, 36 -> 37 runs out, worst 10.20 -> 10.60 pt |
| previous line pitch-exact (drift chain) | `table-of-contents-dot-leaders` (its pitch-exact lines are each followed by a pitch=0.0 line) | the face box repairs an ACCUMULATING drift; in toc the corrected lines alternate with uncorrected ones, so the 20 shifts summed to +114 twips and pushed a full page over (runs out 17 -> 61, worst 5.80 -> 172.70 pt) |

## Measurement

Engine `0bb317f05f7da4c8`, 244/244 converted, **4 of 244 `word/document.xml` moved** (attempt 103
moved 19, attempt 102 moved 70), all 4 rendered through Google and LibreOffice (release
`p2w-att104-facechain-31dec`, suffix `att104facechain`, `gcheck.py`):

| document | before (Google) | after (Google) |
|---|---|---|
| `61_two_col_abstract_spanning` | 41/42, 18_displacement, n_out 26 worst 3.4 | **42/42 CLEAN** (n_out 0, worst 2.7) — and 42/42 in LibreOffice |
| `admission-form-labels-left-boxes-right` | 3 checks fail, n_out 34 worst 74.6 | identical |
| `journal-2col-with-footnotes` | 4 checks fail, n_out 67 worst 104.0 | same checks, n_out 66 worst 81.5 |
| `question-paper-marks-right-margin` | 2 checks fail, n_out 17 worst 48.9 | same checks, n_out 16 worst 67.2 |

61's five corrected paragraphs are +7 twips each (35 twips total); the +1 twip paragraph attempt 103
also moved is left at HEAD by the 4-twip floor.

| | before | after |
|---|---:|---:|
| Google clean, every check | 45 | **46** of 244 |
| LibreOffice clean, every check | 79 | **80** of 244 |
| Google / LibreOffice page-count refused | 0 / 0 | 0 / 0 |
| documents moved | — | 4 |
| checks lost | — | 0 |

Gates: `regress.py --check` PASS (docx table rescored 243/243 on engine `0bb317f05f7da4c8`,
`rank.py` published, `measure_gate` READY, `--stamp` done), txt gate PASS (244 compared, 2
improved), `google-safe` clean.

## Why the two scopes are not a dose

Both predicates come from the two documents attempt 103 lost, not from a fitted number: 55's shifts
are 0/1 twip (rounding, no floor), and toc's pitch-exact lines never follow one another (no chain).
The document scope (tallest w:sz <= 18, auto-dominant) is kept from attempt 103: it excludes
70_magazine_drop_cap_photo_caption (34 pt drop cap) and balance-sheet-and-profit-loss (17 auto vs
191 exact), which attempt 102 lost.

## What the two sub-agents found (read-only)

* **A** — census over the 47 documents that fail ONLY 18_displacement: on the literal chain test
  (a pitch-exact pair with shift >= 4) 19 of 47 qualify, but 43 of 47 fail the document scope
  (39 exact-dominant). Only 2 are admitted by the whole guard: `61` and
  `table-inside-two-column-page` (the latter not moved by this build). The next lever, if any, is
  the auto-dominance clause, not the chain.
* **B** — refutation pass on the change: found that `autoBoxFaceDocOk` was not reset at the top of
  `write()` (a static read during the first pass; a stale true rewrites the next document in the
  same JVM — fixed this run with the reset line) and that the anchor returns did not clear
  `ctx.prevPitchExact` (fixed: every anchorBox call clears it). It also measured that `pitchExact`
  alone filters little: the weight is carried by the chain bit and the 4-twip floor.

## Numbers left

Google clean **46 of 244**, LibreOffice **80 of 244**, refused **0 / 0**, .txt 243 of 244.
Engine `0bb317f05f7da4c8`. Attempt recorded on `18_displacement` as **kept**, 4 of 244 moved,
1 completed (clean), 0 lost.
