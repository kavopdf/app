# txt:eq-inline-01 attempt 3 - the CLAIMED FLAG is refuted, on the .txt itself

**24 Dec 2026 · fixer slot 10:38 IST · engine f909929be1cbc03c (unchanged at the end) · Stage B ·
row txt:eq-inline-01 closed at 3 of 3 attempts, no fix landed**

## What the row was

`txt:eq-inline-01` was the one frozen row on the .txt half. HEAD .txt: 244 scored, 240 clean,
`eq-inline-01` failing one check - `t01_word_accuracy` (8 of 9).

## The two attempts before this run (both reverted)

* ATTEMPT 1 (23 Dec) - the claim loop wrote `b.mate = true` for a claimed row-mate; changed to
  `b.claimed`, `mate` set only where `addRowMates` really attaches. .txt `t01` 92.3 -> 100.0, but
  google-safe refused `w:drawing` 15 -> 16 on eq-inline-01.
* ATTEMPT 2 (24 Dec) - `Line.mateAttached` so a claimed mate whose owner never started a paragraph
  is emitted as an ordinary line. t01 92.3 -> 100.0 but `t04_structure` FAILS (36 lines vs 33).

## ATTEMPT 3 (this run) - the claimed flag

Change: `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, `toParagraphs()` claim loop
(`b.mate = true` -> `b.claimed = true`, new `boolean claimed` on `Line`, `mate` set only in
`addRowMates`). A claimed line whose owner never starts a one-line paragraph is no longer skipped by
the grouping loop.

Built 8 s, corpus converted 244/244 in 4.2 min. **6 .docx changed** (corpus-changed.py --record):
`041122-Account_Opening_Form`, `67_two_col_with_sidebar`, `69_two_col_legal_numbered_clauses`,
`Account_Opening_Form_Fillable_filled`, `eq-inline-01`, `eq-integral-04`.

| | HEAD | attempt 3 |
|:--|--:|--:|
| .txt clean of 244 | **240** | **238** |
| eq-inline-01 failing | t01_word_accuracy | **t04_structure** |
| 69_two_col_legal_numbered_clauses | clean | t12_word_invention |
| eq-integral-04 | clean | t12_word_invention |

**REFUTED, and on the .txt half itself** - which is the new fact this run adds. Attempt 1's record
said "txt gate PASSED full corpus ... 0 worse"; measured now on the same change the gate reads
240 -> 238 with two NEW t12_word_invention failures. The .txt gate was re-run twice from a fresh
`restamp_txt.py --run --apply` on a full 244-document conversion, so the number is not a stale one.

## ATTEMPT 4 (this run, second variant, also reverted)

Attempt 3 proved the tokens come back but cost 3 .txt lines and two t12 failures. Variant: keep
`Line.claimed`, and in `buildPara` append an orphan's text to the previous `p.lines` entry instead
of adding a line, skip its `sb.append` (docx text unchanged) and skip its `Box`.

Built, converted 244/244 (4.2 min), same 6 .docx changed. **TXT GATE 238 of 244** - `eq-inline-01`
is back to `t01_word_accuracy` (the joined text does not recover the tokens the check counts) and
the two t12 failures remain. Worse than HEAD on both counts.

Attempt 4 could not be written into `ATTEMPTS.json`: the ledger is keyed by a class name in
`benchmarks/DEFECT-CLASSES.md` and `txt:eq-inline-01` is not one of them, so `attempt.py --force`
refuses it ("not a class in benchmarks/DEFECT-CLASSES.md"). It is recorded here instead.

## State after the run

Engine reverted to `f909929be1cbc03c`, corpus reconverted 244/244 on that engine, the .txt store
restored from HEAD (`RANKING-TXT.csv`, `RESTAMP-TXT.jsonl`, `STATE-TXT.json`, `HISTORY-TXT.jsonl`).
`regress.py --check` PASS. `txt_gate.py --gate` reads 240 of 244 clean.

`txt:eq-inline-01` reached its 3-attempt limit and is now SKIPPED by the ledger
("reached 3 attempts without closing").
