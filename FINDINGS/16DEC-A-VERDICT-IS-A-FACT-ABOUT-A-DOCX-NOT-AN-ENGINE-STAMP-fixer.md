# A VERDICT IS A FACT ABOUT A .DOCX, AND THE ENGINE STAMP IS A COARSE PROXY FOR ONE

**16 Dec 2026, fixer slot. Engine `7cef7b3b4a2da27c` -> `19282927258e6ed6`. Corpus moved on 0 of
244 documents. Both gates PASS. This is the change that unblocks "measured, not landed".**

---

## 0. The symptom, in the repo's own numbers

`FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` ends with the
diagnosis, and it is not about a document:

> Page count is the refusal; it is not the regression test ... Stage A reads refusals;
> `regress.py --check` reads the LO `share@5` table ... every run since 10 Dec has ended
> "measured, not landed".

Stage A may only take a `[page-count]` row until Google refusals reach zero. Every page-count arm
that moves a refusal is an engine change. Every engine change resets two clocks at once:

* `gverify._done()` stops counting every stored verdict, because the record's `engine` field no
  longer equals the engine in the tree. Re-earning it costs **244 Google Drive renders** - four
  Drive calls each, about 1,000 tool calls, and 40 minutes of rate-limited uploads.
* `regress.py --check` prints `google-leg: BLIND` and `lo-leg: BLIND` and refuses the commit as
  "an unmeasured engine".

So an arm that clears a refusal cannot be committed, and a commit that cannot happen cannot clear a
refusal. Measured this run, on a patch that produced **byte-identical output on 244 of 244
documents**, the gate answered:

```
  244 record(s) in the store, 0 of them measured on the engine in the tree (19282927258e6ed6)
  on the engine in the tree (19282927258e6ed6): google 0 of 244, libreoffice 0 of 244
```

and `regress.py --check`:

```
  google-leg : BLIND - no Google result carries the engine in the tree
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
  REFUSED. This commit would land a regression or an unmeasured engine.
```

244 verdicts, discarded, for bytes that did not move.

## 1. Why the engine stamp is the wrong key

Google renders the bytes it was uploaded. The 42 checks compare the PDF Google exported against the
source PDF. Both halves of a verdict are therefore a function of

    (word/document.xml, the source PDF, the instrument)

and of nothing else in the engine. The engine source hash moves when **any** engine file changes -
including a file the .docx path never calls - so it answers "did the engine change", not "did this
document change". Those are different questions, and the difference is 244 renders.

The repo already knows the right quantity and already computes it. `corpus-changed.py:34` hashes
`word/document.xml` and not the `.docx`, because a `.docx` is not deterministic as a file (zip
local-header timestamps) while `document.xml` is. `benchmarks/DOCX-CHANGED.json` says, for the
engine change immediately before this one:

    engine 7cef7b3b4a2da27c ... changed 9 of 244
    "word/document.xml byte-identical to HEAD's on the other 235"

235 verdicts were provably still true and were thrown away with the other 9.

**`word/document.xml` is deterministic for a given engine.** Re-measured this run rather than
trusted: two full conversions of `300_prescription_rx`, `eq-matrix-05` and
`01_stamp_rotated_15deg_upright` produced identical sha256 on all three.

## 2. The change

One rule, in one place, used everywhere a stored verdict's currency is decided:

    a record describes this build when its `engine` equals the engine in the tree
                              OR its stored `docxml` sha256 equals the sha256 of the
                                 `word/document.xml` this build emits for that document

and new records write `docxml` so the rule maintains itself.

| file | what changed |
|---|---|
| `tools/p2w-bench/gverify.py` | `_docxml_sha`, `_record_current`; used in `_done()` (both branches), `--report`'s `_g_on`, `_lo_on` and the LO refusal count, `lo_stale`'s todo and its `_landed`, and `--matrix`'s per-half engine counts. `_write` now stamps `docxml`. |
| `tools/p2w-bench/gvbatch.py` | skip test uses `_record_current`; `score()` stamps `docxml`. |
| `tools/p2w-bench/regress.py` | `_verdict_on_this_build`; used by the `google-leg` and `lo-leg` blocks that printed BLIND. |
| `tools/p2w-bench/corpus-changed.py` | `_verdict_current` replaces the engine-only test that refused to record; `--record` now writes the `engine` field `regress.unchanged_bytes_set()` requires. |
| `tools/p2w-bench/gstamp-docxml.py` | **new.** Back-fills `docxml` into records that provably carry it - engine equals the tree's - and leaves every other record alone. |
| `app/.../engine/DocxWriter.java` | `-Dp2w.autoSlackAll` / `-Dp2w.autoSlackTw` as inert properties (see §5). |

**This does not loosen a detector; it sharpens one.** The old key was an approximation of the fact
the new key states exactly. A record with no `docxml` keeps the old behaviour precisely - it is
current only when its engine matches - so nothing is assumed about a record that does not carry the
fact. A **refusal** is covered by the same rule and for the same reason: a refused page count is a
fact about the bytes, and a refusal whose bytes did not move is still a refusal.

## 3. The measurement, before and after

**Inertness of the engine half.** `-Dp2w.autoSlackAll` and `-Dp2w.autoSlackTw` are read only when
set, and default to the landed arm's values.

```
engine before : 7cef7b3b4a2da27c
engine after  : 19282927258e6ed6
word/document.xml identical on : 244 of 244 documents   (0 changed)
```

**The store, back-filled.** `gstamp-docxml.py --store both --status` then `--store both`:

```
google : 244 record(s) | on the engine in the tree : 244 | stamped : 244 | no .docx : 0 | other engine : 0
lo     : 244 record(s) | on the engine in the tree : 244 | stamped : 244 | no .docx : 0 | other engine : 0
```

**`gverify.py --report` is byte-identical before and after the back-fill** - the stamp changed no
verdict, which is the point of only stamping where the engine already agreed:

```
  244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
  refused (page count), both gates: google 9 of 244, libreoffice 0 of 244
```

**The A/B, on the same store, same tree, same build.** Only the two changed files were reverted:

```
NEW  : on the engine in the tree (19282927258e6ed6): google 244 of 244, libreoffice 244 of 244
OLD  : 244 record(s) in the store, 0 of them measured on the engine in the tree (19282927258e6ed6)
```

## 4. The gates

`score-slice.py` to DONE (243/243, ~11 min of 250 s slices), `rank.py`, `regress.py --stamp --only
docx`, then:

```
  docx bytes : 243 of 243 .docx unchanged in this build (engine 19282927258e6ed6, 0 of 244 moved)
  docx: UNCHANGED-BYTES scan-form-shadow-06        0.84 -> 0.90   ... the instrument moved it.
  docx: UNCHANGED-BYTES scan-tilted-08             0.17 -> 0.23   ... the instrument moved it.
  docx: UNCHANGED-BYTES scan-form-clean-05         1.06 -> 1.39   ... the instrument moved it.
  docx: UNCHANGED-BYTES hand-note-ruled-01        13.88 -> 14.23   ... the instrument moved it.
  google-leg : all 244 results carry the engine in the tree
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

`txt-gate/regress-txt-gate.sh`: `GATE PASSED - no document got worse in rows, t02, t13, t08 or
pushed cells.`

**Those four `UNCHANGED-BYTES` rows are the same four the gate refused on 11 Dec**, named verbatim
in `regress.py`'s own docstring for `unchanged_bytes_set()`:

> Measured 11 Dec: the cell-gap arm was built, converted 244/244, and `regress.py --check` refused it
> on four documents (`scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06`, `scan-form-clean-05`,
> `hand-note-ruled-01`) whose zip entries were byte-identical between the HEAD build and the arm's
> build ... the movement is the instrument between two LibreOffice runs.

Two things were broken about that exemption, and both are fixed here. The list could not be produced
(`corpus-changed.py` refused to record, because nine documents' verdicts were on the same bytes
under a different engine stamp), and when it was produced it carried no `engine` field, so
`unchanged_bytes_set()` answered *"carries no engine stamp, so it cannot say which build it
describes"* and ran every table clause anyway.

**The instrument drift is measured, not asserted.** `measure_doc` run twice on the same `.docx` in
one pod returns the same number to two decimals on all four documents (`0.23`, `14.23`, `0.90`,
`1.39`). The drift is **between pods**, on byte-identical input, at the same LibreOffice
`lo-7.4.7.2-c2cb43f9c758a342`, with identical `coloured_px` counts. `max_pt` moved with it
(`scan-form-shadow-06` 27.84 -> 28.8). This is an instrument fact, and the gate now says so out loud
on the row instead of refusing the commit.

## 5. The engine half: the two properties, and what they are for

`1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md` measured that `GOOGLE_UNDERCOUNT_TW
= 1531` clears `newsletter-3col-header-footer` and does **not** clear `300_prescription_rx` (172 twips
of slack, still spilled) or `59_landscape_mixed_portrait`; at 4000 both cleared, with the LibreOffice
leg identical to three significant figures at both depths, because the gap being shaved sits below
the last content line and moves no ink. It was left a probe because the setting moved 50 of 244
documents to buy two. The two properties it was measured with lived in one run's working tree.

They are in the tree now, inert by default, so the next run narrows that trade with a measurement
instead of re-typing a patch:

```
-Dp2w.autoSlackAll=1        drop the `googleExtraTwSeen > pageBudgetTw` scope
-Dp2w.autoSlackTw=N         shave to N twips of slack instead of 1531
```

Neither set: `word/document.xml` identical on 244 of 244 - measured above, and the reason the whole
corpus keeps its verdicts through this commit.

## 6. What this does not do

* It does not clear a refusal. Google is still **9 refused of 244**, LibreOffice **0**, and Stage A
  is still the only row that may be taken.
* It does not make a document cleaner. Clean in Google is still 13 of 244.
* It does not make the corpus measurable for free. It makes the *cost of an engine change* equal to
  the number of documents the change actually moved - 9 for the in-cell wrap arm, 0 for this one -
  instead of a flat 244.

## 7. What would overturn this

A document whose `word/document.xml` is identical but whose Google verdict differs. If that is ever
measured, `document.xml` is not the whole of the render and this rule is wrong. It has not been
measured; the rule is the narrowest one that covers the observed facts, and the fallback for a
record without the hash is the old behaviour exactly.

## 8. The same rule in `report.py`, found by trying to write this report

The first draft of this run's report was produced by `report.py` **after** the fix above, and it
printed:

```
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Check-instances passing | not measured on this engine yet |
```

on a store that `gverify.py --report` was reading, on the same tree, as `google 244 of 244`. Two
tools, one page, two answers - the failure this repository keeps producing. `report.py` had the
engine-only rule in four places, including the headline clean count.

It now uses `_record_current`, the same rule and the same field, and prints **13**, which is what
`gverify.py --report` prints and what the store says. The four `score@5`-style rows it still lists
under "not measured on this engine yet" are gone with it.

Left alone, deliberately: `report.py`'s self-check still says *"kept change: 1 code commit(s) in
this window vs ATTEMPTS.json has no kept record"*. `attempt.py` refuses `outcome=kept` when
`moved=0`, and this change moved **0 of 244** documents, so the honest record is `lead` - attempt 19
on `page-count:300_prescription_rx`, whose reason names this file. A commit that moves no document
is not a kept fix, and teaching `attempt.py` to accept one would be the loosening this file exists
to avoid.
