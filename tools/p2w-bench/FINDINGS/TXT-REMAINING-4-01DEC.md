# The four remaining .txt failures — 01 Dec 2026

Corpus **is in the clone** (`benchmarks/realworld/`, `benchmarks/corpus-extra/`). No `.txt` outputs and no
JDK, so I re-derived the **source side** with `verify_txt.glyph_truth`; the `.txt` side is quoted from
FINDINGS (*(verified)* = mine).

## 1–2. `041122-Account_Opening_Form` / `Account_Opening_Form_Fillable_filled`

Failing: `t06` (47477 glyphs / **127**) **CHECK** · `t09` (owed **29**/present **125**) **CHECK** ·
`t12` (48845 chars / **14**) **ENGINE**.

**t06 — the check fails a faithful writer for the PDF's defect.** Effra's subset maps CIDs
0x123/124/126/127 to U+FFFD (ff/fi/ffi/ffl); *(verified)* the reference itself carries **127 U+FFFD** in
48845 chars and the writer emits the same. Zero is reachable only by breaking other checks (t01→98.2,
t07→596). *Change:* `verify_txt.py:glyph_truth` (~630) — an unnameable CID gives **no** character on
both sides; engine half in `PdfToWord`'s glyph decode.

**t09 — pure instrument artefact.** *(verified)* elements are `Date`(3)/`D`(8)/`M`(6)/`Y`(12) = owed 29,
the date mask; **all four keys also occur in body text**, while `present` counts every line of the file (`verify_txt.py:1425,1441`). *Change:* `verify_txt.py:compare` line **1423** — drop a key that
also appears outside the band (document then abstains, 0/0).

**t12 — real duplication.** *(verified)* the page draws `(Authorised signatory)` **once** (x=133.05,
y=705.85); the mask's 8th `Y` (x=136.76) sits inside it. The carry rule `PdfToWord.tableFromCells`
(~7897: same-line `0.5` pt, gap `<=max(9,1.1*size)`, no inside-the-table test) welds the phrase into a
cell while the paragraph keeps it → 14 surplus chars. *Change:* cell-edge test (`g.x<=cellRight+2`,
floor 2.5 pt) **plus a spill path** — the spill is load-bearing (`itr` and `mutual-fund` lose
characters without it).

## 3. `601_fillable_admission_form` — `t01` 97.6 % — **BOTH**

*(verified)* widgets `enclosed_1/2` are `Yes`; ticks live in `/AP /N` as ZapfDingbats 0x33 at
(48.9,326.5)/(48.9,346.5). The reference calls them the digit **`3`** (539 glyphs, two `3`s); the engine
emits nothing. The check misnames the character; the engine drops a drawn mark.

**The 29 Nov instrument patch was inert for a different reason than recorded:** the ZaDb face is absent
from `get_page_fonts` (only `hebo`/`helv`), so `facts` has no key, `base==""`, and neither `_annex_d`
nor the `undeclared_face` branch fires — though the spans **are** in `get_texttrace`. *Change:*
`verify_txt.py:glyph_truth` (~688) key the face off `span["font"]`; engine half: `PdfToWord`'s
`widgetValue` (~2531) walks `/AP /N` for a checked widget.

## 4. `Prakashan_Print_Fidelity_Handbook` — `t01` 98.5, `t03` 421/390, `t07` 1171/1120, `t12` 88

**t01/t03/t07 — CHECK.** *(verified)* 43 `/ToUnicode` entries have an **empty** destination across 14
faces; the reference substitutes `chr(CID)` (`ό`×14, `¬`, `è`…), 421 distinct non-ASCII = t03's 421. The
`.txt` is right. *Change:* `verify_txt._unnameable_codes` (~396) `continue`s on an empty destination
today — treat it as unnameable, emit nothing.

**t12 88 — ENGINE.** Page 10's `RECORD OF ISSUE` grid is detected twice (model block 8, 4 columns from
x=307), so 8 lines are written twice (the `.docx` too). *Change:* `PdfToWord` table builder — drop a
table whose rows and left edge lie inside an emitted one.

## Ranked: one change, most documents clean

| # | single change (file) | clean / checks | confidence |
|--:|:--|:--|:--|
| 1 | annotation hoist pair (`PdfToWord:956`) | **1** / 1, 83→0 | high, out of scope |
| 2 | t09 body-exclusion (`verify_txt.py:1423`) | 0 / 2 | high |
| 3 | empty-ToUnicode rule (`_unnameable_codes`) | 0 / 3 | high |
| 4 | cell carry + spill (`PdfToWord:7897`) | 0 / 2 | medium |
| 5 | widget `/AP` ticks (`PdfToWord:2531`) | 0 / 1 | medium |

**Nothing in my four goes clean on one change:** the forms need three (t06 pair + t09 + t12), 601 and
Prakashan two each. Best in-scope lever is #2 — one clause, no build, verified. **Not verified:** no
`.txt` was produced here, so `.txt`-side figures are quoted; the model dumps (forms' 149 `Y` vs 148
drawn; Prakashan block 8) were not re-run.

