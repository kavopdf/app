# A duplicated line in the `.txt`: what catches it, what does not, and the check that does

Repo: `github.com/kavopdf/app` @ `b94a002` (shallow clone).
Artifacts: `balance-sheet-and-profit-loss.pdf` / `.txt` as supplied.
Verifier: `tools/p2w-bench/verify_txt.py` (12 checks, `t01`–`t13`).
Writer: `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, fed by
`PdfToWord.toLines` / `page.blocks`; `tools/engine-verify/ConvertOne.java` writes both
`.docx` and `.txt` from one `PdfToWord.Result`.

Every number below was produced by running the code in this repository on the supplied
files. Nothing is asserted from reading alone without saying so.

---

## 0. Two corrections to the brief, measured first

**0.1 The attached `.txt` does not contain the duplicated header.**

The brief says the table header appears twice, once hoisted above the company name as
`31.03.2025  31.03.2026`. It does not. Measured:

| measure | page 1 | page 2 |
|---|---|---|
| lines drawn by the PDF (y-sorted, top→bottom) | 85 | 88 |
| lines in the `.txt` block for that page | 85 | 88 |
| the two sequences are identical, line for line | **yes** | **yes** |

The only difference anywhere is `(␀ in lakh unless otherwise stated)` in the PDF against
`(  in lakh unless otherwise stated)` in the `.txt` — the PDF declares a NUL as the first
character of that line, and the writer correctly renders it as a space.

Counting text multiplicities across the whole document (every drawn text vs every `.txt`
line) gives **zero** texts where the `.txt` carries more copies than the page drew. There
is no hoisted copy, no reversed copy, and the first line of the file is the company name:

```
1   '                                                   ORBIT POLYMERS PVT. LTD.'
8   '           Particulars'            (col 11)
9   '                                                                                    Note'   (col 84)
10  '                                                                                                      31.03.2026'  (col 102)
11  '                                                                                                                       31.03.2025'  (col 122)
```

`31.03.2026` occurs **once** in the `.txt`; the PDF draws it once, at y = 117.3 on page 1.
`Particulars` and `Note` occur twice — and the PDF draws each of them twice, once at
y = 117.3 on page 1 (Table 1) and once at y = 117.3 on page 2 (Table 2). That repetition
is correct.

So the symptom the brief describes is **not present in the artifact I was given**. Either
it is already fixed in `b94a002`, or it came from a different build. This matters for
requirement 4 and is dealt with in §5.

**0.2 "No existing check can detect a duplicated line" is false as stated.**

One existing check does detect it, and by design: **`t12_word_invention`**. Its own source
comment says so — *"MULTIPLICITY: a line the writer emits twice doubles its characters,
which is the fault this check was built for (38_faux_bold_italic_synthesised writes its
subtitle twice)"* — and it does it by comparing the **non-space character multiset** of the
whole document. I injected six different duplications into the attached `.txt`; **all six
fail `t12`** (§2.3).

What *is* true, and is the useful version of the brief's claim, is this:

> No existing check can **locate** a duplicated line, and there is a realistic shape in
> which a `.txt` carrying a duplicated line **passes all eleven applicable checks**.

Measured, §2.4: take the attached `.txt`, put a second copy of the `Particulars` cell on
page 1 and delete page 2's copy. Result: `11/11 applicable, 11 passed, 0 failed` — the
identical verdict, and identical numbers, to the faithful file. The duplicate is offset by
the loss because the two are the same text; `t12` sees a character multiset that is exactly
unchanged, and `t01` sees no character deficit so it charges no lost word.

That shape — a line appearing twice where it should appear once, and once where it should
appear twice — is precisely "hoisted from where it belongs to somewhere else", which is
what the brief describes.

---

## 1. Why each existing check misses it

### 1.1 `t09_page_furniture` — out of scope by two independent mechanisms, and it abstains here

The header is a table header, not a running head, and `t09` only looks at the top and
bottom bands of the page:

```
FURNITURE_BAND = 0.12
page height       841.89 pt
band edge         101.03 pt          (0.12 × 841.89)
table header y    117.3  pt  = 13.94 % of page height
misses the band   by 16.3 pt
```

So the four header cells are not even candidates for `t09`. Independently:

```
FURNITURE_MIN_PAGES = 3   ;  this document has 2 pages
t09 result on the attached pair:  source=0  txt=0  applicable=False
```

`t09` **judges nothing at all on this document** — it abstains, and the verifier reports
`11/12 applicable, 1 abstained`. A check that abstains cannot catch anything.

`t09` does cover duplication *inside* its band: on the 3-page fixture (§4.C) writing the
running head twice on page 2 makes `t09` fail (owed 6, present 7). Writing the **table
header** twice on page 2 leaves `t09` at 6/6 PASS while `t14` fails. That is the boundary,
measured in both directions.

### 1.2 `t08_line_order` — a duplicate does not break order, and it shrinks the check's population

The brief is right that a duplicate does not violate order. The code says something
stronger, which I measured: `t08` **skips every line whose text is not unique**.

```python
if src_occ[ln["text"]] != 1 or txt_occ.get(ln["text"], 0) != 1:
    continue
```

| measure | value |
|---|---|
| drawn lines in the document | 173 |
| excluded from `t08` because their text is not unique | **28 (16.2 %)** |
| partners `t08` actually ordered | 145 |
| partners after duplicating one label line | **144** |

The excluded 28 include exactly the lines in question: `Particulars`, `Note`,
`ORBIT POLYMERS PVT. LTD.`, `Total`, `5,398.33`, the footer. So duplicating a line does not
merely fail to fail `t08` — it **removes that line from the population `t08` judges**, and
the check reports a clean pass over a smaller set.

### 1.3 `t12_word_invention` — catches it, cannot locate it, and has two measured blind spots

`t12` counts non-space characters on both sides and fails when the `.txt` has more of any
character than the page drew. It is a whole-document multiset: it reports an integer, not a
line.

```
WORD_INVENTION_MIN_CHARS = 200
attached document:  src_text = 2776 characters
baseline character balance:  txt − src = −2   (the two U+0000 the PDF declares)
```

Two measured blind spots:

**(a) The gate.** Below 200 source characters `t12` abstains. On a 51-character document
(§4.D) the faithful `.txt` and the duplicated `.txt` both leave `t12` at
`applicable=False` — the duplicate is invisible to it. `t14` fails the duplicated one.

**(b) Netting.** `t12` compares multisets, so a duplication accompanied by an equal loss of
the same characters nets to zero. Measured on the attached pair: duplicate `Particulars` on
page 1, delete page 2's copy → `t12 = 0 surplus, PASS`, and the whole verifier returns
`11/11 passed`.

### 1.4 The rest, by construction

| check | why a duplicated line does not move it |
|---|---|
| `t01_word_accuracy` | counts **lost** words only; it zeroes the loss whenever the `.txt` has no character deficit |
| `t02_position` | indexes the `.txt` by text and pops the first match, so a second copy is simply never looked at |
| `t03_symbols`, `t06_encoding`, `t07_symbol_counts` | symbol presence, encoding validity, per-symbol counts on the non-ASCII side only |
| `t04_structure` | a ratio of line counts; one line in 174 is inside any ratio band (demoted by its own header comment) |
| `t10_page_completeness` | asks whether each page contributed **some** words |
| `t11_page_breaks` | counts U+000C separators |
| `t13_amount_columns` | checks the alignment of amount columns |

---

## 2. The check: `t14_line_duplication`

Implemented in `t14_line_duplication.patch` against `tools/p2w-bench/verify_txt.py`
(+110 lines, no existing line changed, no existing verdict changed).

### 2.1 Definition

> For every page *p*, for every line identity *k*: let **M** be the number of times page *p*
> draws *k*, and **N** the number of times the `.txt`'s block for page *p* writes *k*.
> **The document fails iff N > M for any (p, k).**

Line identity *k* = (normalised text, column). The column is the `.txt`'s leading-space
count on one side and `round(x / mid)` on the other, with `mid` the same ruler `t02`
calibrates — so both sides are measured with one ruler, and a line written one column off
is still recognised as the same line.

Reported pair: `(identities judged, copies beyond what the page drew)`. Abstains
(`applicable=False`) when there is no ruler or when the `.txt` does not carry one U+000C
block per page.

### 2.2 How it avoids false positives

1. **Per page, never per document.** A running head on 60 pages, or a table header the PDF
   prints at the top of every page of a long table, is owed **once per page**. The page
   supplies M, the page's own block supplies N, and N == M. Counting the whole document
   instead would fail every such document — this is the single most important design
   decision and it is what makes requirement 2's "repeated table headers are legitimate"
   true by construction rather than by a whitelist.
2. **Only a surplus fails.** N < M is a *lost* line and belongs to `t01`; charging it here
   would put two ids on one fault. A page that genuinely draws a line twice (a double-struck
   cell, a stamp over a heading) has M = 2 and owes two copies.
3. **Only identities the page drew on that page.** A `.txt` line whose text the page never
   drew is an invented line, `t12`'s finding, and is skipped. This also means a writer that
   repeats a header on a continuation page the PDF did not repeat it on is not condemned.
4. **Nearest-column assignment with `POS_TOLERANCE`.** Each `.txt` column is assigned to the
   nearest drawn column, so a copy at a slightly different indent is charged to its own
   drawn copy instead of reading as a new copy at a new column. A `.txt` column with no
   drawn column within tolerance is unpaired and skipped — that is a position fault, and
   `t02` owns it.
5. **Normalisation of exactly the two sides' known disagreements**: whitespace runs collapse
   to one space (the `.txt`'s padding is `t02`'s question), and U+0000 becomes a space. The
   second is required by measurement: the PDF declares U+0000 as the first character of
   `(␀ in lakh unless otherwise stated)`, and a key that keeps the NUL pairs nothing, so
   that line would never be judged at all.
6. **Abstain rather than guess.** No page markers, or no ruler → `applicable=False`. A
   document-wide fallback would report every legitimate per-page repeat as a duplicate.

### 2.3 Stated limitation

`t14` judges **copies of lines the page drew**. A hoisted copy that was *merged* into a
single new line (`"31.03.2025  31.03.2026"`) is not a copy of any drawn line, so `t14`
skips it and `t12` catches it instead (measured: mutant "hoisted line, columns reversed" —
`t12` fails, `t14` passes). The two checks are complementary; neither alone covers both
shapes. If the hoisted copy keeps the individual cells at their own columns — which is what
the brief's `Particulars / Note / 31.03.2026 / 31.03.2025` describes — `t14` catches it with
a surplus of 4.

Also measured: `t14` needs `t02`'s ruler. On the three reference pairs in
`tools/engine-verify/real/` it abstains (`mid = None`, the reference `.txt` files carry no
indentation), so it adds nothing there. That is honest abstention, not a pass.

---

## 3. Validation

Reproduce with:

```
python3 t14_validate.py --verify .../tools/p2w-bench/verify_txt.py \
                        --pdf balance-sheet-and-profit-loss.pdf \
                        --txt balance-sheet-and-profit-loss.txt
```

### A. The attached pair, as delivered

| | |
|---|---|
| before the patch | `11/12 applicable, 11 passed, 1 abstained (t09)` |
| after the patch | `12/13 applicable, 12 passed, 1 abstained (t09)` |
| `t14` | judged 166 identities, **surplus 0, PASS** |

The document is right and the check says so.

### B. Duplication mutants of the attached `.txt`

| mutant | `t14` | fails |
|---|---|---|
| header block (4 cells) duplicated at the top of page 1 | judged 166, surplus **4** | `t12`, **`t14`** |
| hoisted line with reversed columns, one merged line | judged 166, surplus 0 | `t12` only |
| one label line duplicated at the top | judged 166, surplus **1** | `t12`, **`t14`** |
| one data row (label + note + 2 amounts) duplicated | judged 166, surplus **4** | `t12`, **`t14`** |
| a line duplicated in place, next to itself | judged 166, surplus **1** | `t12`, **`t14`** |
| header duplicated in place, below its own copy | judged 166, surplus **4** | `t12`, **`t14`** |
| **header cell moved page 2 → page 1 (net character zero)** | judged 165, surplus **1** | **`t14` only** |

The last row is the case the brief is about: a line that appears twice where the page drew
it once and once where the page drew it twice. Before the patch it scored **11/11 passed**.
After the patch, `t14` is the only check that fails, and it fails on the right page with the
right identity.

### C. Repetition that is correct — a table header on every page of a 3-page table

Synthetic PDF, built in the validator: a running head, a footer, and a table whose header
row (`Item / Qty / Amount`) and two data rows are drawn on each of three pages.

| `.txt` | `t09` | `t14` | verdict |
|---|---|---|---|
| header once per page (faithful) | 6 owed / 6 present PASS | judged 33, surplus 0 **PASS** | **all checks pass** |
| table header written twice on page 2 | 6/6 **PASS** | surplus **3** FAIL | `t12`, `t14` |
| running head written twice on page 2 | 6/7 **FAIL** | surplus **4** FAIL | `t09`, `t12`, `t14` |

Row 1 is the false-positive test the brief asks for: a header repeated on every page of a
table is **not** a duplication, and `t14` passes it while judging 33 identities. Row 2 shows
`t09` does not cover table headers; row 3 shows `t09` covers only its own band.

### D. Below `t12`'s 200-character gate

A 51-character document, 9 drawn lines:

| `.txt` | `t12` | `t14` | verdict |
|---|---|---|---|
| faithful | `applicable=False` | judged 9, surplus 0 PASS | all pass |
| header row written twice | `applicable=False` | surplus **3** FAIL | **`t14` only** |

`t14` extends duplication coverage to documents `t12` cannot judge at all.

---

## 4. Root cause of the hoisting

**I could not prove it, because the defect is not in the artifact and the engine cannot be
built in this sandbox** (no JDK, no Android SDK, no PDFBox aar, no Maven network path —
`java`/`javac` are absent and no `.jar`/`.aar` exists in the tree). I therefore cannot
instrument `page.blocks` for this PDF. What follows is what I *did* establish, and what I
eliminated.

### 4.1 Established by measurement

The `.txt`'s page-1 sequence is **identical** to the PDF's y-sorted drawn sequence, 85 lines
to 85. Nothing was hoisted, duplicated, or reordered in the build that produced this file.
Any candidate mechanism must therefore be **inactive on this document**, and I cannot make
it fire without running the engine.

### 4.2 Established by reading the writer

On a page that contains a `Table`, `TxtWriter` has exactly **one** reordering path:

```java
// TxtWriter.java:224-228
private static List<Object> pageOrderByColumn(PdfToWord.Page page) {
    List<Object> natural = page.blocks;
    for (Object b : natural) {
        if (b instanceof PdfToWord.Table) return natural;   // :228
```

The two-column reflow is disabled for any page carrying a table, so this page goes straight
to `hoistLastPara` (`TxtWriter.java:178-202`). That function moves the **last** block of the
page up to its own y if it is a `Para`:

- `:187` `if (Float.isNaN(top) || top <= 0f) return blocks;` — a zero or NaN top is refused;
- `:190` `if (run >= last) return blocks;` — it never crosses a `Table`;
- `:200` `out.add(at, para);` — it re-inserts at the first earlier `Para` with a larger `top`.

**This eliminates `hoistLastPara` as the mechanism for the described symptom.** On page 1
the `Table` sits at index 5, so the trailing run of `Para`s begins after it; `at` is
therefore always ≥ 6 and the moved paragraph can never land above the table title, let
alone above the company name at index 0. For `at` to be 0 the page would have to contain no
table at all.

### 4.3 Remaining candidate, and why the reversed columns point at it

`PdfToWord` assembles `page.blocks` at `:1732` in the order of `ordered`, after two block
sorts: the two-column interleave `Collections.sort(again, by topOf)` at `:1686` (and `:1624`
for its inner pass), and the overlay move that parks stamped paragraphs at the end
(`:1707-1715`). The interleave sorts **every** block, tables included, by `topOf`; a block
whose `top` came out smaller than 43.4 (the company name's baseline) would be written first.

Measured: the interleave does **not** fire on page 1 — the seven paragraphs have lefts
42, 42, 42, 206, 212, 216, 251 (largest gap 164 ≥ 24, so L = 3 and R = 4), but **0** of the
three left paragraphs shares a baseline within 3 pt with any right paragraph, so
`share = 0 < 0.85` and the pass is skipped.

I cannot go further: nothing in either class **duplicates** a block — they only reorder.
For the header to appear *twice*, a second block carrying the header's text must already
exist in `page.blocks`, and the only code that creates text blocks is the table pass and
`ringPara`. The **reversed column order** in the brief's description is the one clue that
survives: a copy written from the same `Table` block would keep the page's left-to-right
order (`31.03.2026` at x = 428.7 then `31.03.2025` at x = 513.7). A copy that reads
`31.03.2025  31.03.2026` was built from a cell list consumed **right to left**, which is
what `PdfToWord.Table.cellX` does for a mirrored/Word-column-order table (see the field's
own comment at `PdfToWord.java:493-499`, and `markRtl` at `:1753`). That is consistent with
a *separate* block built from the header row by the table pass — but it is inference from
one data point, and I am not calling it proven.

### 4.4 What I eliminated, with the evidence

| candidate | status | evidence |
|---|---|---|
| `TxtWriter.hoistLastPara` | **eliminated** | cannot cross a `Table` (`:190`) and cannot reach index 0 on a page whose `Table` precedes the trailing `Para` run; measured order is identical to drawn order |
| `TxtWriter.pageOrderByColumn` | **eliminated** | returns `natural` untouched on any page containing a `Table` (`:228`) |
| `PdfToWord` two-column interleave | **did not fire on this page** | aligned-paragraph share measured at 0, threshold 0.85 |
| `t09`'s band rule | **not the cause, but explains the blindness** | header is 16.3 pt outside the band and the document is below `FURNITURE_MIN_PAGES` |
| an engine-side insert at index 0 | **not present** | `grep` for `insert(0` / `.add(0` in `PdfToWord.java` returns only `edges.add(0f)` at `:4976` |

---

## 5. What this means for the brief

1. **Which check could catch a duplicated line?** `t12_word_invention`, and only it — 6 of 6
   plain duplications fail it. `t09` cannot (out of its band, and it abstains on this
   document entirely); `t08` cannot, and duplicating a line actively shrinks what it judges
   (145 → 144 partners).
2. **Does any check catch the *described* fault?** No. A `.txt` that carries the header
   twice on page 1 and not at all on page 2 scores **11/11 applicable, 11 passed** before
   the patch. That is the measured proof of the gap.
3. **The check.** `t14_line_duplication`: fail iff, on any one page, the `.txt` writes a line
   more times than that page draws it. Per page is what makes repeated table headers and
   running heads legitimate by construction; measured on a 3-page table whose header is
   drawn on every page, it judges 33 identities and passes.
4. **Root cause.** Not proven. The described defect is absent from the attached `.txt`
   (page 1 is 85/85 identical to the drawn order), and the engine cannot be built here. The
   only reordering path that can act on this page, `hoistLastPara`, is eliminated by its own
   guard against crossing a table. The reversed column order is consistent with a second
   block built right-to-left by the table pass, and that is where I would instrument first —
   it is a lead, not a finding.

## 6. Not established

- Whether `b94a002` still produces the hoisting on any document. One pair was supplied; it
  does not show the fault. The corpus (`benchmarks/`) was not scored — that needs the
  Android build.
- The provenance of the `.txt` I was given: `not stated` anywhere in the repo or the files.
- `t14`'s false-positive rate on the 211-document corpus. Measured on 4 documents plus 4
  synthetic fixtures here; the corpus run is the next step and it needs `ConvertOne`.
