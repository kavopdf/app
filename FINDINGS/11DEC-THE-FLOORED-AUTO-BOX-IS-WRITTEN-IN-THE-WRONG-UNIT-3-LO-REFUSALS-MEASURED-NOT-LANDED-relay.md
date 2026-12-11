# A floored auto box is written in the wrong unit — and it is worth one LibreOffice page on three documents

**11 Dec 2026 · relay slot, 20:11 IST start · STAGE A · engine in tree `318146e030145fdf` (unchanged)**

Stage A, read live this run: **Google refuses 26 of 244** (`benchmarks/gverify/`), **LibreOffice
refuses 8 of 244** (`benchmarks/gverify-lo/`). 29 distinct documents — see the counter fix below.

## What this run landed

`tools: the refusal count printed 34 over 29 documents - it summed two stores` (`ae0c96f62`).
`attempt.py` and `skip.py` both added the two stores, so a document refused by BOTH renderers was
counted twice. The 16:11 finding read that 34 as a tool disagreement (gverify 26 vs attempt 34) and
named it a defect to chase; there was no disagreement, only a double count. Both halves are printed
now, because Stage A needs both at zero and Google is primary.

## What this run measured, and did not land

`spacing()`'s auto branch has a floor case: when a paragraph's pitch is under one box, `before` is
floored at zero and `lineOut = beforeTw + lineTw` is written into `w:line`. That value is **twips**,
but the element is written with `w:lineRule="auto"`, where `w:line` is **240ths of a line**. So the
advance the engine solved for (0.65 pt on `script-tamil-01`) is declared as 13/240 of a line, and no
reader lays a paragraph shorter than its own glyphs — the paragraph advances a full natural line.

Measured, on the three documents where the AUTOPAGE rewrite fires and Google already renders at the
source page count (`-Dp2w.noautopage=1` isolates the rewrite; the floor case written as
`lineRule="exact"` is the arm):

| document | source | HEAD, LO | no-AUTOPAGE, LO | floor as `exact`, LO |
|---|---:|---:|---:|---:|
| `78_mixed_english_devanagari_line` | 1 | **2 refused** | 1 | 1 |
| `legal-indian-court-03` | 2 | **3 refused** | 2 | 2 |
| `script-tamil-01` | 1 | **2 refused** | 1 | 1 |

Three LibreOffice refusals close, on documents Google is not refusing. `script-tamil-01` carries 25
floored paragraphs, `78_mixed_english_devanagari_line` 10.

## Why it was reverted

Blast radius. The change rewrites `document.xml` on **99 of 244 documents** (measured by converting
the corpus on HEAD into `/scratch/work/head-out` and diffing `word/document.xml` per document — 99
differ). The LibreOffice leg of the full corpus was not re-measured and the Google leg cannot be
re-measured inside a slot (244 documents × 3 Drive calls), and the rule is full corpus, both
renderers, never a sample. An engine change with a 99-document radius that only three documents were
measured on is not landable, so the tree is back at HEAD and the corpus is rebuilt on
`318146e030145fdf`.

## What the next run should do with this

1. **Narrow the floor to the shape it was measured on before rebuilding it.** The floor fires where
   the solved advance is under one box; on `script-tamil-01` that is a continuation fragment with no
   gap of its own. The 96 other documents that change are the question this run did not answer —
   measure the LibreOffice leg on the full corpus first (244 soffice runs, ~6 min, `gverify.py
   --lo-stale`), and if that holds, the Google leg on the changed set only.
2. **The AUTOPAGE rewrite fires on 174 of 244 documents** (`w:lineRule="auto"` appears in 174 corpus
   `.docx`), while only 11 of the 26 Google refusals are rewritten pages. On `script-tamil-01` the
   model reads `AUTOPAGE exact=13680 google=23794 extra=10114 budget=16836 auto=13482` — a Google
   height 1.74× the exact one — and Google renders that document at **one page**. The rewrite's
   trigger is a model, and on this document the model is wrong by a whole page. That is the same
   question `11DEC-THE-REWRITTEN-PAGE-IS-JUDGED-ON-A-DEAD-PAGE-AND-1531-IS-A-PORTRAIT-NUMBER-relay.md`
   left open, seen from the other side.

## What is NOT claimed

No document became clean. Google refusals **26 → 26**, LibreOffice **8 → 8**. No engine change is in
the tree. The only landed change is the refusal counter, which moves no document and makes one
number stop lying.
