# Attempt 136 (2 Jan, fixer) - attempt 135's spacer-auto scope widening LANDED

**Stage C, class `18_displacement`. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR.
Outcome: LANDED, commit bc6e13d05. Engine 8eaed717a7692fbb.**

## What landed

`PATCHES/ATT135-SPACER-AUTO-WIDENED-ANCHORS-LE2-GAP200-02JAN.patch`, engine file only
(`DocxWriter.java`, 41 insertions). The state-file hunks the patch also carried (ROTATION.json,
RUN-LOG.md, TRACE.md) were dropped before applying - they were a previous run's bookkeeping,
not part of the construct.

The landed spacer-auto construct (attempt 112/114) writes the body-level empty
`w:lineRule="exact"` spacer as `w:before = spacerTw - 27`, `w:line = 27`, `w:lineRule="auto"`.
Its document scope was `!w:drawing && !w:pict`, and all 44 of the 44 solo-18 documents carry a
`w:drawing`, so the construct never fired on the class it was built for.

Widened by one docx-visible predicate, read off the first-pass bytes:

    anchored shape count (<wp:anchor) <= 2   AND   spacer gap > 200 tw

`<= 2` excludes every grid; the 200 tw floor excludes the two losers of the first build
(74_balance_sheet gap 65 tw, report-2col gap 163 tw).

## The gate this run had to clear, and did

Attempt 135 was measured and improving but NOT LANDED: `regress.py --check` refused with
"ENGINE CHANGED (docx): table measured on 67b6838169db6e7a, the tree is 8eaed717a7692fbb".
This run paid that price:

1. `build-engine.sh` - engine rebuilt (7 s).
2. `corpus-convert.py --ensure -j 6` - 244 converted in 2.1 min, engine 8eaed717a7692fbb.
3. `measure-parallel.py -j 3 --budget 245` x3 - 243 of 243 measured, 0 errors.
4. `rank.py` - RANKING.csv published, STATE.json engine 749a18cfc+82d64d4c09, verdict
   "OK: no regressions against baseline"; rank.py itself answered "regress.py accepts this
   STATE.json as evidence - --stamp can be earned".
5. `regress.py --stamp --only docx` - stamped docx to engine b3c0ff8727cdb06a.
6. `regress.py --check` - REFUSED first: "7 document(s) have NO measurement of the bytes this
   change produces". The 7 moved documents had to be re-measured in Google.
7. `gcheck.py --tag p2w-att135b-02jan --suffix att135c-land --stems-from chunk7.txt --jobs 4`
   - 7 of 7 scored. The release assets were verified byte-identical to this build's
   `word/document.xml` for all 7 before the run (sha256 prefix match).
8. `regress.py --check` - PASS. `txt-gate/regress-txt-gate.sh` - PASS (2 improved, 0 worse).

**RANKING.csv is byte-identical to HEAD after the re-measure** - the arm is LO-neutral by
design (LO lays the sz=2 paragraph's own 1.35 pt box either way), which is the confirmation
that the 243/243 measurement really did run on the new engine and not on a cache.

## Measured, Google + LibreOffice (engine 8eaed717a7692fbb)

7 of 244 `word/document.xml` moved:

| document | Google | LO |
|---|---|---|
| 73_marksheet_subject_marks_grade | 41/42, n_out 54 -> 6 | 42/42 |
| table-with-no-header-row | 46/47, n_out 196 -> 180 | 46/47 |
| 72_bank_statement_no_rules_right_amounts | 40/42, n_out 73 -> 68 | 42/42 |
| 25_signature_block_underscores_txtpos | 41/42, n_out 26 -> 24 | 41/42 |
| itr-computation-with-slab-table | 44/47, n_out 114 -> 108 | 44/47 |
| text-held-twice-shadow-text | 43/47, n_out 43 -> 43 | 44/47 |
| 40_devanagari_shaping_font | 45/47, n_out 50 -> 50 | 45/47 |

0 checks lost, no document worse. **Google clean 48 of 244 (unchanged), LO 81 of 244
(unchanged)** - the arm improves displacement without taking any document across the line.

## What this leaves

`73_marksheet_subject_marks_grade` is the class's nearest document: 41/42, 18_displacement,
n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt.
Two sub-agents measured it this run - see
`FINDINGS/18_dmarksheetbefore-01-73-MARKSHEET-HEADER-WBEFORE-200-TO-120-CLEARS-IT-02JAN-agent.md`
and `FINDINGS/18_dheaderbefore-01-HEADER-WBEFORE-NOT-SYSTEMATIC-NO-PREDICATE-02JAN-agent.md`:
the header cells carry `w:before=200` and `w:before` is charged 1:1 by both renderers, so
200 -> 120 twips moves the header baseline up exactly 4.000 pt in Google and in LibreOffice
and is predicted to take the document to 42/42. **But the census says this is a
per-document value, not a systematic error**: the modal header-row cell `w:before` over the
44 solo-18 documents is 69 twips (3.45 pt), exactly 200 in one document, and the only
docx-visible predicate that isolates it (`w:before >= 200` on every row-0 cell) admits
1 of 44 and 11 of 244. No other solo-18 document is predicted to clear on this lever.
