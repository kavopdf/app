# 30 DEC (fixer) — the .txt carries the row-mate its owner never took: `eq-inline-01` t01 92.3 -> 100.0, .txt clean 242 -> 243 of 244

Stage C (Google refused 0, LibreOffice refused 0, snapshot CLEAR).
`.txt` clean **242 -> 243 of 244**. Google clean 39 of 244, LibreOffice 76 — unchanged: the
change is `.txt`-only and **0 of 244 `word/document.xml` moved** (measured against
`benchmarks/DOCX-HASHES.json`).
Engine txt `13ab8be8d0b04bb7` -> `e8a03dcfe268f70d`; docx `6766bc0114fdab3b` -> `5ff76e96bfc1f1db`.

## Why the `.txt` half, not the classpick suggestion

`classpick.py` suggested `51_field_values` (1 document, `Account_Opening_Form_Fillable_filled`,
which fails 23 checks — 51_field_values is one of them and cannot close it). The `.txt` half
stood at 242 of 244 with ONE document failing ONE check, and the 30 Dec sub-agent had already
simulated the merge: t01 92.3 -> 100.0 with t04 unchanged. That is the only one-check gap in
any of the three measurements that a single construct could close.

## The mechanism

`PdfToWord.toParagraphs` claim loop marks a line `b.mate = true` when `sameRow(a, b)` says the
page drew it on `a`'s baseline in another column. `addRowMates(group, line)` only attaches
mates **when the paragraph is ONE line** (`group.size() != 1 -> return`), and the grouping loop
then drops every mate: `if (line.mate) continue;`. So a mate claimed by a line in the middle of
a flowing paragraph is written **nowhere**.

On `eq-inline-01` the prose line
`s = ut + 1at2. Eliminating ... gives v2 = u2 + 2as, which is` is cut into three segments by the
fallback gutter; the tail becomes a row-mate of a line that is not the first line of its
paragraph, and is dropped: **19 lost tokens**, t01 92.3.

## The change (PdfToWord.buildPara, ONE statement)

After `String tt = txtTextOf(line).trim();` (the `.txt`'s copy of the line, `p.lines`), the
mates of `line` that are **not in the group** (i.e. `addRowMates` never attached them) have their
text appended to `tt`, sorted by x. A **merge** adds no `p.lines` entry, so the line count does
not move — the 24 Dec arm that released the orphan as its own line pushed `t04_structure` to
36 lines against a 34.5 ceiling and failed.

`p.lines` is read by `TxtWriter` and by nothing else (`grep -n '\.lines' DocxWriter.java` -> no
line), so the `.docx` bytes cannot move. `scope.py` METHOD_FORMAT gains
`"PdfToWord.buildPara": "txt"` with the proof recorded, so the gate reads
`docx: out of scope - scope.py proved this change cannot move it`.

## Measurements

| | before | after |
|---|---:|---:|
| `eq-inline-01` t01_word_accuracy | 92.3 FAIL | **100.0 PASS** |
| `.txt` clean | 242 of 244 | **243 of 244** |
| txt gate (244 compared) | — | **PASS**: 2 improved, 0 worse |
| docx `word/document.xml` moved | — | **0 of 244** |
| Google clean / LO clean / refused | 39 / 76 / 0,0 | 39 / 76 / 0,0 |

txt gate: `400_comic_page_speech_bubbles` rows 14 -> 15, `legal-pleading-us-02` t08 fail -> pass;
no document worse on rows, t02, t13, t08 or pushed cells.
`restamp_txt.py --run` (244 scored): 1 newly clean, 0 newly failing, 243 unchanged.
`regress.py --check` PASS (after `restamp_txt.py --apply` + `regress.py --stamp --only txt`),
google-safe PASS, debt ratchet unchanged at 174.
`corpus-changed.py --record`: 0 changed since the last record.

## Left

- `Prakashan_Print_Fidelity_Handbook` — the last `.txt` failure (t01_word_accuracy; the narrow
  empty-`/ToUnicode` fallback is the untried arm, 30 Dec sub-agent B).
- Google clean 39 of 244 and LibreOffice 76 — the `18_displacement` wall (196 open, 51 documents
  one check from clean, all on 18_displacement).
