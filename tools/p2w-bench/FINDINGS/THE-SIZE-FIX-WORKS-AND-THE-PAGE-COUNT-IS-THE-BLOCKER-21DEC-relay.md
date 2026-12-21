# The text-matrix size fix works — and the page count is still the blocker

**Run:** relay, 21 Dec 2026, 23:10 IST. **Stage:** B — Google refused 0 of 233, LibreOffice
refused 0 of 244, pending 183. **Row worked:** pending row 1 `regression:041122-Account_Opening_Form`.

**Outcome: the engine change is correct and measured, and it is REVERTED because it turns a
page-count pass into a page-count failure.** The measurement below is new: it is the first time the
size fix has been measured with the bytes it actually produces.

---

## 1. The first thing this run found: the finding's own cell contents do not match the tree

`FINDINGS/font-size-missing-text-matrix-BLOCKED-BY-PHANTOM-TABLE-COLUMN-21DEC-fixer.md` §4 states
that on the `FORM NO.60` table "both slivers receive a copy of the row's full-width text", and
quotes row 1 as `c0 '' / c1 'Annexure-1 …' / c2 'Annexure-1 …'`.

Parsed with an XML parser, not a regex, the emitted table `grid = [363, 10636, 456]` is:

```
row 1  c0 (363)  ''      c1 (10636)  271 chars  'Annexure-1 Income-tax Rules, 1962 FORM NO.60 …'  c2 (456) ''
row 2  c0 (363)  '1'     c1 (10636)   30 chars  'First Name Middle Name Surname'                   c2 (456) ''
row 3  c0 (363)  '2'     c1 (10636)   42 chars  'Date of Birth / Incorporation of declarant'       c2 (456) ''
```

Column 0 is the form's **serial-number gutter** and carries real text in 22 of 24 rows. Column 2 is
empty in **every** row. There is no duplicate text in either sliver. A regex over `w:tc` had split
the nested table wrongly and the write-up inherited that error. **Do not delete column 0** on the
strength of that sentence — it holds the row numbers.

## 2. The size fix, measured on its own

`PdfToWord.GlyphCollector.tmScale(tp)` reads the text matrix from `tp.getTextMatrix()` and
`g.size` is multiplied by its magnitude. Instrumented build, `-Dp2w.debugSize=1`, 47 477 glyphs:

```
tfs=1.0 tm=6.0  17237      tfs=1.0 tm=6.5  11210     tfs=1.0 tm=6.532419 10006
tfs=1.0 tm=10.0  6909      tfs=1.0 tm=8.0   1446     tfs=1.0 tm=7.0   310
```

`getTextMatrix()` on the collector returns 1.0 for every glyph — **the matrix has to come from
`tp`, not from the collector.** The first version of this patch read the collector's field and the
output was byte-identical to HEAD (`sz {2}` alone, 1408 runs), which is how the error was caught.

Emitted sizes, `041122-Account_Opening_Form`:

```
HEAD       {'2': 1408}
PATCHED    {'2': 290, '6': 1, '10': 12, '11': 4, '12': 1009, '13': 164, '14': 4,
            '15': 1, '16': 36, '18': 1, '20': 198}     <- 10 distinct sizes, source has 10
```

## 3. Both renderers, before and after

| document | HEAD | patched | `01_page_count` | `10_font_sizes` |
|---|---|---|---|---|
| 041122-Account_Opening_Form | 29/47 | **30/47** | 9 -> **13** FAIL | FAIL -> **PASS** |
| Account_Opening_Form_Fillable_filled | 28/47 | **25/47** | 9 -> **FAIL** | FAIL -> **PASS** |

The size check is repaired on both, exactly as predicted. The page count is not: LO renders 13 pages
where the source has 9. A page-count failure is a refusal, which is the worst state a document can
be in, and it is worse than the 29/47 it started from. **Reverted in this run.**

## 4. Why 13 pages — not settled, and not the sliver

At 1 pt the 24-row `FORM NO.60` table fits in 9 pages because every row is one point tall. At the
correct 6 pt each row is six times taller, so the same table needs more paper. Whether the source
fits it in 9 because its rows are shorter, or because the table is not supposed to be a table at
all, was **not** established this run. The sliver columns are 18.15 pt (real, holds the numbers) and
22.80 pt (empty) — removing the empty one is worth a few points of row height, not four pages.

**Do not re-test the size theory — it is settled and correct. The next run must explain the row
height, not the size.**

## 5. A pod-level trap that cost this run forty minutes

`corpus-convert.py --force` and `corpus-slice.py --only … --force` both report `N converted` and
then leave `/scratch/work/p2w/out/<name>.docx` byte-identical. Verified twice: md5 before
`cbfda0e9`, md5 after `b4586ee5` only once the conversion was run directly through
`ConvertAll` with an absolute classpath. A run that trusts the "converted" line measures the
**previous** engine's bytes and stamps them with the new engine hash. That is the same disease as
`gverify --lo` reading `gv-auto` (§6 of the 21 Dec finding), one layer down.

Working invocation, recorded so it need not be rediscovered:

```
cd tools/engine-verify && python3 -c "
import importlib.util,subprocess
spec=importlib.util.spec_from_file_location('cc','/scratch/work/CS/tools/p2w-bench/corpus-convert.py')
cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
subprocess.run([cc.java_bin()]+cc._jvm_props()+['-cp',cc.DEFAULT_CP,'ConvertAll',SHARD_DIR,OUT_DIR])"
```

`corpus-convert.py --force -j 1` with `JAVA_TOOL_OPTIONS=-Xmx600m` **does** rebuild all 244 in
2.2 min and is the reliable path; the `--only`/`--force` pair on `corpus-slice.py` is not.

## 6. A second agent measured the row height — and found the duplicate where the first finding said it was

Measured with PyMuPDF on the source and an ElementTree parse of the emitted `.docx`:

* The source draws the FORM NO.60 table as **20 numbered rows**, pitch **17.51 pt**, block height
  **458.2 pt**, all on **one page**. The emitted table is **24 rows** and `w:trHeight` sums to
  **16 649 tw = 832.45 pt**.
* **Row 22 (Verification) is the whole of the growth: 231.5 -> 479.8 pt, +248.3 pt of the +396.0.**
  Its middle cell holds 258 words at `w:line="24" exact` (1.2 pt) in **17 paragraphs**, and the same
  258 words appear a **second time in the 22.8 pt column** — identical token sequence. In a 22.8 pt
  measure those 258 words lay out as **252 line boxes** at 1.2 pt each = **302.4 pt** against a
  declared 231.5 pt row.
* The code: `DocxWriter.java:10518` `cellParaXml(...)` writes each page line as its own paragraph
  inside the 456-twip cell; `DocxWriter.java:10800` turns the clamped 1 pt into the 24-twip line
  box; `DocxWriter.java:10609` is the `w:sz` floor.

**So the phantom column is real — it is row 22, not every row.** §1 of this file is right that
column 2 is empty in rows 1-7 and wrong to conclude there is no duplicate anywhere: rows 8-23 were
not examined. The next run should attack the duplicate-into-a-sliver construct in row 22, which is
general (a cell that repeats a sibling's text into a measure it cannot fit) and is independent of
the size fix.

Also measured, and it corrects this file: the source's body text is **10.0 pt**, not 6 pt. Setting
every run in the document to 6 pt renders **21 pages**; the FORM NO.60 table alone at 6 pt renders
10; the non-table body at 6 pt renders 11. The 13 this run measured came from the `tmScale` patch
and is a different transformation from all three.
