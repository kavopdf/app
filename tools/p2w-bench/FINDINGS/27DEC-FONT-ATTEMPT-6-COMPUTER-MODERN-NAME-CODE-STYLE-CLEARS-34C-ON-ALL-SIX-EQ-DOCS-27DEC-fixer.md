# 27 DEC — `defect-group-big:font` attempt 6/10: the Computer Modern name code is the style

Fixer slot, 27 Dec 2026 (claimed 18:59 IST). **LANDED.**

## The change

`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, in
`GlyphCollector.processTextPosition` at the run-level style test (`:2348-2350`):

```java
g.bold   = n.contains("bold") || n.contains("black") || n.contains("heavy")
           || n.contains("semibold") || n.contains("demi");
g.italic = n.contains("italic") || n.contains("oblique");
// + Computer Modern name codes, subset prefix stripped:
String nf = n;  int plus = nf.lastIndexOf('+');  if (plus >= 0 && plus <= 7) nf = nf.substring(plus + 1);
if (nf.startsWith("cmmi") || nf.startsWith("cmti") || nf.startsWith("cmsl")
        || nf.startsWith("cmsy")) g.italic = true;
if (nf.startsWith("cmbx")) g.bold = true;
```

The TeX faces name their style as a code, not as a word: `CMMI10`/`CMMI8` (math italic),
`CMSY10`/`CMSY8` (math symbols), `CMTI` (text italic), `CMSL` (slanted), `CMBX` (bold extended).
None of those strings contains "italic", "oblique" or "bold", so the engine wrote them as plain runs
and the render reported what the docx asked for. The source span's own flag (PyMuPDF bit 16 / 2,
read off the font descriptor) says italic, the render's says not — which is
`34c_span_weight_match`, failing on 7 of 244 (`eq-display-02`, `eq-fraction-03`, `eq-inline-01`,
`eq-integral-04`, `eq-matrix-05`, `eq-mixed-06`, `305_vaccination_certificate`).

## Population (counted this run, PyMuPDF over the 244 corpus PDFs)

Exactly 6 of 244 documents carry a `cm*` face: the six `eq-*` files. Spans: **296 CMMI10, 38 CMMI8,
32 CMSY10, 14 CMSY8** — all four names flagged italic by the source; CMR10/CMR8/CMEX10 not. So the
arm is a six-document scope by construction, not by a document list.

## Measured

| | before (HEAD, engine dc5072e4a11656a6) | after (engine 60fe837710dee002) |
|---|---:|---:|
| word/document.xml moved | — | **6 of 244** (the six eq-*) |
| Google `34c_span_weight_match` failing docs | 7 | **1** (305 only) |
| Google per-document | display 36, fraction 33, inline 32, integral 31, matrix 31, mixed 31 | **37, 34, 33, 32, 32, 32** (all +1, `34c` gained, 0 lost) |
| LibreOffice per-document | 33, 32, 31, 30, 30, 30 | **34, 33, 32, 31, 31, 31** (all +1, `34c` gained, 0 lost) |
| page count, both renderers | 1 page each | 1 page each (0 refusals) |
| Google clean of 244 | 28 | 28 (the eq-* still fail other checks) |
| LO clean of 244 | 75 | 75 |
| refusals Google / LO | 0 / 0 | 0 / 0 |

Google leg: release `p2w-cmstyle-27dec`, suffix `cmstyle27`, `gcheck.py` 6 of 6 measured, 0 refused.
LO leg: `gverify.py --lo-stale` re-measured 244 of 244 on 60fe837710dee002 (the previous LO records
were stamped on dc5072e4a11656a6 and regress.py refused the commit without them).
TXT leg: PdfToWord.java is shared by the .txt path, so the txt engine moved
(75fe1788e5113f0c -> b305f297a37e8857); `restamp_txt.py --run/--report/--apply` re-scored all 244:
**0 newly clean, 0 newly failing, 244 unchanged** — the .txt bytes did not move.
`regress.py --check` PASS (docx: no document worse, no new debt; txt: no document worse);
`txt-gate/regress-txt-gate.sh` GATE PASS.

## Why it is a new arm and not a repeat of attempts 2-5

Attempts 2, 3 and 5 were all the `Tf`-vs-drawn-size field (`g.size` arithmetic, `PdfToWord.java:2302-2308`)
and the half-point quantisation (`DocxWriter.halfPointsDown`). This arm touches **neither size nor
position**: it reads the face's own style code. Attempt 4 was per-span sizes inside table cells.
None of the five had touched the bold/italic test at `:2348-2350`.

## What it does NOT clear

`305_vaccination_certificate` still fails `34c` (its weight mismatch is not a CM face) and the six
eq-* documents still fail their other checks, so **no document became clean**. The row is not closed
by this attempt — it is 6 of 10 attempts with the ledger now recording a kept one.

## Reproduce

```
gh release create p2w-cmstyle-27dec
gh release upload p2w-cmstyle-27dec /scratch/work/p2w/out/eq-*.docx
python3 tools/p2w-bench/gcheck.py --tag p2w-cmstyle-27dec --suffix cmstyle27 \
    --stems eq-display-02,eq-fraction-03,eq-inline-01,eq-integral-04,eq-matrix-05,eq-mixed-06 --jobs 4
python3 tools/p2w-bench/gverify.py --lo-stale 244
python3 tools/p2w-bench/restamp_txt.py --run --budget 250 && restamp_txt.py --apply
python3 tools/p2w-bench/regress.py --stamp && regress.py --check
bash tools/p2w-bench/txt-gate/regress-txt-gate.sh
```
