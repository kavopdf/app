# The duplicated / hoisted / column-reversed table header in the .txt

**Verdict: the symptom described does not exist in the attached .txt, and one of the two
alleged bugs is real but is not in HEAD — it was found, measured and removed on 14 Nov 2026
(commit `3ee0e0be`). Nothing in the current tree can emit a table's header twice, and nothing
can hoist a line above the page's first line. There is therefore no engine fix to land for the
attached document; what I can land is the guard that would catch either fault if it returned,
plus the correction of a comment that asserts a mirroring which no longer happens.**

Everything below was measured, not read off the comments. The engine was built from the repo
(JDK 17, `pdfbox-android 2.0.27.0` from Maven Central, BouncyCastle 1.72, the repo's own
`tools/engine-verify/stubs`), and `tools/engine-verify/ConvertOne` was run on the attached PDF
and on purpose-built probes.

---

## 1. What the two files actually contain

| | value |
|---|---|
| PDF | 2 pages, A4 595 × 842 pt |
| header drawn on the PDF | **once per page**, at y = 117.3, columns at x = 45.5 (`Particulars`), 352.0 (`Note`), 428.7 (`31.03.2026`), 513.7 (`31.03.2025`) on page 1; 45.5 / 352.0 / 438.3 / 523.3 (`2025-26` / `2024-25`) on page 2 |
| attached .txt | 222 lines, **173 non-empty** |
| PDF's own text lines | **173 non-empty** (same count) |
| the .txt's line multiset vs the PDF's | **equal**, except `(  in lakh …` where the PDF carries a NUL byte that the writer correctly turns into a space (both occurrences) |
| lines present in the .txt and absent from the PDF | **0** |
| .txt line 1 | `ORBIT POLYMERS PVT. LTD.` — not a date row |
| header in the .txt | line 8 `Particulars`, 9 `Note`, 10 `31.03.2026`, 11 `31.03.2025`; page 2: 117, 118, 119 (`2025-26`), 120 (`2024-25`) |

So on the attached document: **one header, in place, in page order, and no line that the PDF
did not draw.** The thirteen strings that repeat in the .txt (`Particulars`, `Note`,
`ORBIT POLYMERS PVT. LTD.`, `180.00`, `Total`, …) repeat in the PDF at exactly the same
multiplicity — they are the two pages, not a duplication.

The described file — line 1 `31.03.2025   31.03.2026`, header again later in the reverse
order — is not the file that was attached.

## 2. Is the attached .txt what HEAD produces?

Yes, byte for byte.

```
md5 54a38ed93f3096f9f025b3e5cc72f15b   balance-sheet-and-profit-loss.txt (attached)
md5 54a38ed93f3096f9f025b3e5cc72f15b   …produced by HEAD (b94a002f, main, 4 Dec 2026)
```

`ConvertOne` reports `pages=2 paragraphs=17` and the .txt it writes is identical to the
attachment. The `.docx` written from the same `Result` carries `Particulars` exactly twice (once
per page) and each date once, so the two writers agree about this document.

## 3. How common is it — and what I could and could not measure

* **Measured:** 0 of 1 available documents, 0 of 2 pages, 0 of 173 lines affected. There is no
  txt-only duplicate line on the attached document at all.
* **Not measurable:** prevalence over the corpus. The corpus PDFs are not in this sandbox and
  are not repository content (`tools/p2w-bench/pod-prep.sh` step 1 fetches them from a release);
  `benchmarks/RANKING.csv` lists documents whose PDFs I do not have. **I did not census the
  corpus and am not claiming a rate.**
* **What I measured instead** — the trigger conditions, from the code, and what shape reaches
  each one:

| candidate mechanism | fires only when | document shapes that reach it |
|---|---|---|
| `TxtWriter.hoistLastPara` | the page's **last block is a `Para`** and the whole trailing run of blocks is `Para`s, and that para's `top` is smaller than a later para's `top` | pages where the model *parks* something at the end: the stamp/ring overlay (`PdfToWord.convert` appends `overlay` last). A page containing a `Table` cannot reach it — the run stops at the `Table`. |
| `TxtWriter.pageOrderByColumn` | **no `Table` on the page**, ≥ 6 paras, one wide x-gap, ≥ 3 right-hand paras sharing one left edge, right-hand lines sharing < 50 % of the left-hand baselines | two-column pages with a sidebar (`67_two_col_with_sidebar`); it *returns the page untouched* on any page with a table, and on the attached page it also returns untouched because the right-hand cells share baselines with the left-hand ones |
| the reversal (`rtlTable`) | a table with a cell whose RTL letters outnumber its LTR letters | Arabic/Hebrew tables (`77_arabic_rtl_document`). The attached document contains **zero** RTL characters, so it can never reach this one — see §4. |
| a repeated header row | the table pass adding a row twice, or the writer emitting one twice | nothing: no such code exists (see §4, "eliminated") |

## 4. The two bugs, separated

### Bug 1 — "a header row is emitted twice, the second copy hoisted above the company name"

**Not reproducible, and no mechanism exists.** I eliminated every place that decides order or
writes a table:

1. **`TxtWriter.hoistLastPara` (TxtWriter.java:178)** is the only code in the writer that moves a
   block, and it is a **permutation**: `out.remove(last); out.add(at, para)` — one block in, one
   block out. It cannot copy. It also:
   * returns untouched unless the last block is a `Para` (a page ending in a `Table` is safe);
   * cannot cross a `Table` (`run` walks back only over `Para`s);
   * places the paragraph **before the first paragraph whose own `top` is greater** — so it is
     monotone in y, and a line whose `top` is 117.3 can never be placed before a line whose
     `top` is 43.4.
   Probe `B3` (a page whose last block is a header-shaped para at y = 117.3, with the company
   name at 43.4 and body lines at 135.7/160.0 above it in the list) writes that line **once**,
   after the caption and before the body — it does not go to the top of the page, and it is not
   duplicated. `TestTxtTableHeader.hoistCannotMoveALineAboveThePageTop` is that probe.
2. **`TxtWriter.appendTable`** walks `t.rows` **once** and each cell once; there is one `append`
   per cell per pass. No path writes a row twice.
3. **`PdfToWord.buildTables`** builds one `Table` per page; there is **no row-splitting, no
   continuation table and no repeated-header-row logic anywhere in the engine** — `grep` for
   `rows.get(0)`, `splitRow`, `contRow`, `headerRow` returns nothing, and `DocxWriter` never
   emits `w:tblHeader`. A table continued on the next page shows its header twice **only if the
   PDF draws it twice**, which is faithful, not a bug.
4. **`TxtWriter.pageOrderByColumn`** returns the page untouched when any `Table` is present
   (`if (b instanceof PdfToWord.Table) return natural;`) and otherwise only partitions into a
   left column then a right column — it can move a right-hand line *below* the left column's
   text, never above it, and it never reverses within a column.
5. **`LastLine`** de-duplicates a doubled draw; it can suppress a line, never create one.
6. **History**: `git log -S` over 5,673 commits for `hoistLastPara`, `tblHeader`, `rows.get(0)`,
   `headerRow` finds no revision that ever emitted a table row twice.

The model for the attached document confirms the premise is impossible: page 1's blocks are
`[0] Para 52.5 company … [4] Para 106.5 caption, [5] TABLE rows=25 row0=[Particulars, Note,
31.03.2026, 31.03.2025], [6] Para 582.5 notes, [7] Para 816.4 footer, [8][9] shapes`. The header
is **row 0 of the table**, in page order, and the table is the page's only table block; nothing
precedes the company name.

### Bug 2 — "its columns in reverse order"

**Real, but not in HEAD.** The reversal is `PdfToWord.rtlTable()`: for a table whose cells are
RTL-dominant it ran `Collections.reverse(row)` on every row and mirrored `colX`/`cellX` about the
table's own extent. It was added in `0d0660ed` (5 Nov 2026, "3.49.2: Arabic RTL reading order")
and **removed in `3ee0e0be`** (14 Nov 2026) because the mirrored geometry moved the `.docx` table
to the wrong side of the page; HEAD keeps the page's own left-to-right cell order and only sets
`Table.rtl` (`markRtl`, PdfToWord.java:1759).

Measured, on a probe PDF that draws an RTL header row right-to-left (`evidence-rtl-probe.pdf`,
grid + `البند الوصف الكمية السعر`, rightmost cell first):

| engine | .txt order of the header row (page column of each cell) |
|---|---|
| `3ee0e0be^` (reversal present) | `دنبلا` 20 → `فصولا` 42 → `ةيمكلا` 62 → `رعسلا` 83 — **reversed**: the page's rightmost cell is written leftmost |
| HEAD | `رعسلا` 16 → `ةيمكلا` 38 → `فصولا` 58 → `دنبلا` 79 — **page order**, model `cellX = [96, 226, 346, 473.5]` ascending |

That is the only code in the tree's history that can reverse a table's columns. It cannot fire
on the attached document: `rtlTable`/`markRtl` triggers on a cell whose RTL letter count exceeds
its LTR count, and this document's header is `Particulars / Note / 31.03.2026 / 31.03.2025` —
zero RTL characters. HEAD's model shows `rtl=false` for both tables.

**Related to Bug 1?** No. They live in different methods (the table pass vs the writer's block
ordering), they are triggered by different properties (cell script vs block position), and
neither can produce the other's symptom: a reversed row is still written once, and a hoist cannot
change a column's x.

## 5. Related to row-splitting, or independent?

**Independent, and in fact there is no row-splitting construct to be related to.** Evidence:

* No code splits a table's rows across a page or carries rows to a following table — `grep` for
  `splitRow|rowSplit|splitTable|contRow|headerRow|rows.get(0)` over `app/src/main/java` returns
  nothing, and `Table` is built once per page from that page's rules and baselines.
* The two candidate mechanisms do not touch row geometry at all: `hoistLastPara` moves a whole
  `Para` and **cannot cross a `Table`** (`while (run > 0 && blocks.get(run-1) instanceof Para)`),
  so a table's row count cannot influence it; `rtlTable`'s trigger is a property of the cell's
  **text**, not of where the row sits.
* Measured on the attached document, whose balance sheet is 25 rows and 22 rows and fits one
  page each: no split occurs, and no header duplication occurs.

A split *would* matter only in one honest way: if a document draws its header again at the top of
a continuation page, the `.txt` will show it twice — once per page — because the PDF does. That
is faithful output, not this fault, and it would put the second copy at the top of **page 2**,
never above the company name on page 1.

## 6. Patches

Two files in `/scratch/output/`. Neither changes any output byte.

1. **`txt-header-comment-fix.patch`** — `PdfToWord.Table#cellXPage` and `TxtWriter.cellLeft` are
   corrected. Both still described the world with `rtlTable` in it ("`rtlTable` reverses the row
   and then mirrors the cell's x … cellXPage is the number this file needs"). That is now false:
   `cellXPage` **has no producer anywhere in the tree** (`grep cellXPage` finds the declaration
   and the two reads in `TxtWriter.cellLeft`, nothing else), so `cellLeft`'s first branch is a
   permanent no-op and `cellX` is already the page x. The stale comment is exactly the kind of
   thing that gets a reversal re-introduced by the next fixer, so it is worth correcting.
   Comment-only: rebuilt, and the attached document's `.txt` is still
   `md5 54a38ed9…` (byte-identical), `TestTxtTableHeader` still 9/9.
2. **`txt-header-regression-test.patch`** — new self-contained JVM test
   `tools/engine-verify/TestTxtTableHeader.java`, in the style of the repo's other `Test*`
   classes (no PDF, no corpus, no assets). Nine checks in three groups:
   * the hoist may move a parked paragraph to its own top, may write it once, and may **not**
     put it above the page's first line;
   * a table's header row is written once, immediately after its caption, with columns
     ascending;
   * a table flagged `rtl` is written in page order, not reversed.

   **Negative controls, run:** reinstating the reversal in `appendTable` (iterate the row
   backwards for `rtl` tables) → `FAIL 8/9`, failing exactly `rtlTableIsNotReversed`
   (`cell0 col=37 cell3 col=94`). Changing `hoistLastPara` to `out.add(0, para)` → `FAIL 6/9`,
   failing exactly the two hoist checks (`name=1 head=0`). HEAD → `PASS 9/9`. The guards are
   live and specific, not decorative.

## 7. What I eliminated, and what I cannot prove

Eliminated, with evidence above: `hoistLastPara`, `pageOrderByColumn`, `appendTable`,
`buildTables`, `LastLine`, `DocxWriter` (no `w:tblHeader`), and 5,673 commits of history as a
source of a duplicate emission. Also eliminated: the document itself — its `.txt` is a
line-for-line faithful rendering of the PDF (173 = 173, multiset equal).

Cannot prove, and will not claim:

* **Prevalence.** No corpus here. My rate is 0/1 document, which is not a rate.
* **Where the quoted .txt came from.** The quoted lines (`31.03.2025 31.03.2026` on line 1)
  appear in no build of this engine that I could run, and they contradict the PDF's own y
  ordering (a line drawn at y = 117.3 cannot precede one at 43.4 under any of the three
  orderings in the writer). It may be a different engine version, a different tool's output, or
  a transcribed example rather than a captured file. I could not identify it, so I am not
  attributing it to a cause.
* **Whether an RTL document also shows a *duplicated* header.** I proved the reversal on the
  fixture and proved there is no duplication mechanism, but I did not have an RTL document with
  a multi-page table to try.
