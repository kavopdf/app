# The glyph-claiming patch splits in two: part (A) is free on the .docx, part (B) costs `323_credit_card_statement`

**03 Dec 2026, fixer slot 01:11, measured by the fixer itself.** Base engine at HEAD `2d7332b40254490c`
(.docx) / `e0388ef4306576d8` (.txt). Pod prepared with `pod-prep.sh`, gate installed with
`install-gate.sh`.

## What this run set out to do

The 02 Dec 13:40 finding left the glyph-claiming patch as a live LEAD: `t12_word_invention` fixed on 3 of 3
failing documents, verified on the `.txt` over 16 documents, with the `.docx` leg named as the open risk.
This run measured the `.docx` leg for the first time, corpus-wide, and then split the patch because the
`.docx` leg said one of its two halves is not free.

## 1. The whole patch: 5 of 214 documents move, in BOTH formats

Method: the corpus was converted twice in one pod, on the unpatched engine and on the patched engine
(`build-engine.sh`, `corpus-convert.py --force -j 6`), and `word/document.xml` was hashed out of each
`.docx`. The patched run was then reproduced a second time from a clean rebuild and matched **214 of 214**.

| | |
|:--|:--|
| `.docx` `word/document.xml` changed | **5 of 214** |
| `.txt` bytes changed | **5 of 214** — the same five |

> A byte-hash of the `.docx` file itself says **214 of 214 changed**, and that is a trap: every rebuild
> writes fresh zip entry timestamps. `docProps/core.xml` and `docProps/app.xml` are stable. Only
> `word/document.xml` is a content measurement. The first blast-radius read of this run was thrown away
> for exactly that reason.

The five: `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`, `323_credit_card_statement`, `374_org_chart`.

## 2. The `.txt` half of the goal is met by the whole patch

Scored with the real instrument (`verify_txt.compare`), old file against new file, same source PDF:

| document | before | after | gained | lost |
|:--|:--|:--|:--|:--|
| `041122-Account_Opening_Form` | 7/10 | **8/10** | `t12_word_invention` | — |
| `Account_Opening_Form_Fillable_filled` | 7/10 | **8/10** | `t12_word_invention` | — |
| `Prakashan_Print_Fidelity_Handbook` | 7/11 | **8/11** | `t12_word_invention` | — |
| `323_credit_card_statement` | 8/8 | 8/8 | — | — |
| `374_org_chart` | 7/7 | 7/7 | — | — |

`restamp_txt.py --run --report` over all 214 on the patched engine: **214 scored, 3 documents newly clean,
0 newly failing, 211 unchanged.** `.txt` would be **214 of 214 clean**.

## 3. The `.docx` leg refuses the whole patch — on one document

`score-slice.py` over all 213 scored documents on the patched engine, then `rank.py`, then
`regress.py --check`:

```
  docx: 1 REGRESSION(S)
    323_credit_card_statement                    0.09 -> 1.05   share@5 up 0.09 -> 1.05 vs the last commit
  txt : no document worse than baseline
  REFUSED.
```

The cause is in the `.docx`, not in the metric. `323_credit_card_statement`'s amount column was paragraphs;
under the patch it becomes a real `<w:tbl>` (`tblW 5020`, `tblInd 5000`, `gridCol 4475/545`, top border
only, every other border `nil`) — the label/value rows promoted to cells. That is part **(B)**, the
`findTables` → `rowTables` hand-off, not part (A).

## 4. Split: (A) alone is free, (B) alone is what costs 323

Part (A) is the glyph-claiming guard at the `body` filter (`Set<Glyph> claimed` on `Table`, and the
`inkWritten` pass at `PdfToWord.java:1495`). Part (B) is the `ruledFound` / `ruledEarly` hand-off at
`PdfToWord.java:1073` that feeds `findTables` results into the row pass.

The variant **A-only** was built by removing part (B)'s three hunks and restoring the inline
`edges` construction at the old `findTables` call site. Patch kept as
`03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming.patch` (8 hunks, applies clean to HEAD).

| | whole patch | **A-only** |
|:--|--:|--:|
| `.docx` `document.xml` changed | 5 of 214 | **2 of 214** |
| `323_credit_card_statement` `.docx` | **changed** | **byte-identical to HEAD** |
| `374_org_chart` `.docx` | changed | byte-identical to HEAD |
| `Prakashan_Print_Fidelity_Handbook` `.docx` | changed | byte-identical to HEAD |
| A-only identical to the whole patch | — | 211 of 214 |

And on the `.txt`, A-only against HEAD:

| document | failed checks | gained | lost |
|:--|:--|:--|:--|
| `041122-Account_Opening_Form` | 3 → 2 | `t12_word_invention` | — |
| `Account_Opening_Form_Fillable_filled` | 3 → 2 | `t12_word_invention` | — |
| `Prakashan_Print_Fidelity_Handbook` | 4 → 4 | — | — |
| `323_credit_card_statement` | 0 → 0 | — | — |
| `374_org_chart` | 0 → 0 | — | — |

**So: (A) buys 2 documents in the `.txt` at zero `.docx` cost — it moves the same two documents it
improves, and nothing else. (B) buys the third `t12` (`Prakashan`) and pays for it with `323`.**

`Prakashan_Print_Fidelity_Handbook`'s `t12` is not the glyph-claiming defect at all: its cause is the
CLASSIFICATION panel written three times, which is (B)'s stated purpose. It is a separate class and should
be reported as one.

## 5. What the next run does

Part (A) is ready to land and needs one thing this slot did not have time for — a full `.docx` score on
the A-only engine (~16 min in five slices) plus `restamp_txt.py --run` (~1 min):

    git apply tools/p2w-bench/FINDINGS/03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --force -j 6
    python3 tools/p2w-bench/restamp_txt.py --run --budget 240
    python3 tools/p2w-bench/score-slice.py --budget 240     # x5
    python3 tools/p2w-bench/rank.py
    python3 tools/p2w-bench/regress.py --stamp --only docx && python3 tools/p2w-bench/regress.py --stamp --only txt
    python3 tools/p2w-bench/regress.py --check              # expect PASS

**Expect `.txt` 213 of 214** (not 214 — `Prakashan` stays). If the gate passes, commit and `attempt.py
--moved 2 --outcome kept`.

Then part (B) separately, with one question: can the `ruledEarly` hand-off skip a page whose only rule is
horizontal? `323`'s promoted table has `w:top single` and every other border `nil`, so the grid it was
built from has no verticals — the same shape the three `*-horizontal-rules-only` controls have, and those
are byte-identical. That contradiction is worth one document before any class-wide build.

## Evidence

- `xml-unpatched.json`, `xml-patched.json`, `xml-aonly.json` — `word/document.xml` sha256 per document, 214
  rows each, produced in this pod and kept in `/scratch/work` for this slot only.
- `03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming.patch` — the A-only variant, committed.
- `regress.py --check` output above, on engine `9944566bd362edee`, scope `docx, txt`.
- `restamp_txt.py --report`, 214 scored, 3 newly clean, 0 newly failing.
