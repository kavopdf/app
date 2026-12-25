# defect-group-big:column attempt 3/10 — TXT-P2-RAISED is INERT on all 244 documents

26 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:column`.

## What was in the way

`snapshot.py`: 68 frozen, **13 still open**, 134 deferred. `classpick.py` → `PENDING FIRST`.
Both refusal counts are 0 (`gverify.py --report`), so Stage A is clear and Stage B is the work.

The 25 Dec next-arm audit (`FINDINGS/25DEC-defeA-25-FROZEN-ROW-NEXT-ARM-AUDIT-THIRTEEN-ROWS-25DEC-agent.md`)
named exactly one untried arm left in this row: `FINDINGS/TXT-P2-RAISED.patch` (162 lines,
`PdfToWord.mergeRaisedFragments` + its call site in `toLines`, a raised-superscript merge).
It applied cleanly to HEAD (`git apply --check` exit 0). Attempts 1 and 2 of this row used a
different patch (`TXT-RESIDUAL-REBASED`), so this change had never been built.

## The attempt — measured, then reverted

1. Applied `FINDINGS/TXT-P2-RAISED.patch` to `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`
   (+146 lines: `mergeRaisedFragments`, `isRaisedFragment`, and the call site `lines = mergeRaisedFragments(lines);`).
2. `bash tools/p2w-bench/build-engine.sh` → engine **8b4165abfc7767c2** (HEAD is 108b18688a15b3fc).
3. `corpus-convert.py --force -j 6` → 244/244 converted, 1.7 min.
4. `corpus-changed.py --record` → **0 of 244 `word/document.xml` changed**, 0 never measured,
   0 to measure. The docx half did not move a single byte.
5. The .txt half measured directly: `sha256sum` of all 244 `.txt` from the patched build against
   the same 244 from a HEAD build (patch stashed, engine rebuilt at 108b18688a15b3fc, corpus
   reconverted 244/244) → **0 of 244 differ**.
6. `restamp_txt.py --run` then `--report` on the patched .txt → **244 scored | 0 newly clean,
   0 newly failing, 244 unchanged**.

| | HEAD 108b18688a15b3fc | patched 8b4165abfc7767c2 |
|---|---:|---:|
| `word/document.xml` changed | — | **0 of 244** |
| `.txt` changed (sha256) | — | **0 of 244** |
| .txt clean | 240 of 244 | **240 of 244** |
| Google clean | 28 | 28 (docx bytes identical) |
| LibreOffice clean | 75 | 75 |

**The predicate never fires.** `isRaisedFragment` requires a fragment that is one glyph, raised
above the next line by less than 0.55 em, inside the host's horizontal span (or a zero-advance
mark before it) and, when inside, immediately after sentence punctuation. No line pair in any of
the 244 documents satisfies it — including `journal-2col-with-footnotes`, the document the patch
was written for (its `.txt` is byte-identical before and after).

Reverted: patch dropped, engine rebuilt at HEAD 108b18688a15b3fc, corpus reconverted 244/244,
`regress.py --check` PASS (docx: no document got worse; txt: no document worse than baseline).

## What this proves for the next attempt

The raised-superscript merge is not a lever on this corpus: the fragment and its host are already
in the same `Line` here, so a merge pass downstream of clustering has nothing to merge. The row has
7 attempts left; do not rebuild this arm again, and do not rebuild `TXT-RESIDUAL-REBASED`
(attempt 2: Google 7 checks lost, 2 clean documents lost).
