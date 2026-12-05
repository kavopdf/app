# 05 Dec - the gate blocks EVERY commit on a fresh pod, and three legs say why

Fixer run, 05 Dec 08:24 IST. Nothing was committed this run, and the reason is the finding: with
`tools/install-gate.sh` installed (it is step 4 of the standard recipe), `regress.py --check` refuses the
tree, and the pre-commit hook therefore refuses **every** commit - the claim, the state, the report, the
engine. The pipeline is blocked at the hook, not at the engine.

Measured on a fresh clone at HEAD `c34d5c83`, app/ clean (`git status --short` touches only
`tools/p2w-bench/`), corpus 244 PDFs, engine 80af8cbf (docx) / 6d0837da (txt).

    $ python3 tools/p2w-bench/regress.py --check
      ENGINE CHANGED (txt): table measured on d9851b5a9c18b3a3, the tree is 6d0837dafa7d83c0
      lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
      docx: not re-measured - the tree is the engine the table was measured on (80af8cbfd6c3df35)
      txt : 1 REGRESSION(S)
        price-list-2col-dense-right-aligned   new failing: t13_amount_columns
      REFUSED - a construct Google ignores has spread:
        w:spacing-letter: 27 documents carry it, the mark is 26
        w:drawing: 14034 instances, the mark is 13983
        wp:anchor: 14034 instances, the mark is 13983
        w:before-any: 22639 instances, the mark is 22595
        w:spacing-letter: 406 instances, the mark is 397
      REFUSED. This commit would land a regression or an unmeasured engine.

Three independent legs, and each one is real. They are recorded separately because each needs a
different run to close.

## 0. Why no run has ever seen this: the hook is never installed on a cold pod

`tools/install-gate.sh` runs `bash tools/p2w-bench/pod-prep.sh` **before** it writes `.git/hooks/pre-commit`
(`set -euo pipefail`, so a pod-prep that does not return stops the script). On a cold pod pod-prep fetches
the corpus, the JDK, the AAR and the libraries, and converts the corpus: measured this run, the
`install-gate.sh` call **exceeded the 300 s sandbox limit and was killed** - and the hook line had not run.
`ls .git/hooks/pre-commit` answered *No such file or directory*. On a warm pod the same call reached the
hook in one step and the hook immediately refused the tree.

So the gate has been documented, cited in every brief and installed on no fresh pod, which is the mechanical
reason unmeasured engine commits (`5f025c38`, `f4fc9555`, `b98fdb5d`) landed. The order in that script is the
bug: the hook costs one `cat`, and it is behind a five-minute prerequisite.

## 1. The .txt table is measured on an engine that no longer exists - and the commit that would fix it is blocked by the gate

`restamp_txt.py --run` re-scored all 244 documents on the tree in **35 s**:

    244 scored | 0 documents newly clean, 0 newly failing, 244 unchanged

So the published table is exactly what this engine produces; the numbers are not in question, only the
stamp. `--apply` wrote it (244 rows, 227 clean = 93.0%, baseline kept) and
`regress.py --stamp --only txt` then refused:

    REFUSED to stamp: a stamp says a table was measured on this engine, and it was not.
      txt: tools/p2w-bench/txt/RANKING-TXT.csv is older than the last engine change

`_newer_than_engine()` compares the table's last **commit** time (ffa91ef0, 05 Dec 01:46) with the
engine's (b98fdb5d, 05 Dec 02:25). The table cannot be committed after the engine while the hook refuses
the commit, and the hook refuses because the stamp does not match. `_measured_on_this_tree()` is the
designed escape for exactly this - it accepts `benchmarks/STATE.json` with a complete measurement layer -
but it is only consulted inside `stamp()`, never inside `check()`, so it cannot open the deadlock from the
hook's side. **This is the same shape as the 23 Nov deadlock, one layer down: the escape was added to the
half that was not blocked.**

## 2. A corpus conversion that reports success and writes no file

`pod-prep.sh` step 8 printed `89 converted, 0 failed in 202 s` / `DONE - 244 documents converted`.
`/scratch/work/p2w/out` held **243** `.docx` and **243** `.txt`. `416_many_tiny_pages` (300 pages,
900 paragraphs) produced neither. Converted by hand:

    java -cp out:libs/... ConvertOne 416_many_tiny_pages.pdf /scratch/work/p2w/out
    416_many_tiny_pages  pages=300  paragraphs=900      (8934 B .docx, 43198 B .txt)

Nothing is wrong with the engine on this document. The slice converter counted it converted without a
file appearing, and the restamp then recorded `{"error": "missing pdf or txt"}` for it.

## 3. That missing file is what hid the google-safe leg, and the leg then refused the tree

`google_safe.py --corpus --check` exits 3 - SKIPPED, not refused - when the mark's `corpus_docs` does not
equal the number of `.docx` on disk. Mark: 244. Corpus: 243. So the one check that exists to stop a
construct Google ignores from spreading had not run at all. With 416 built, it ran and refused:

    w:drawing          228 docs  14034   mark 13983  (+51)
    wp:anchor          228 docs  14034   mark 13983  (+51)
    w:spacing-letter    27 docs    406   mark 397    (+9, and one more document)
    w:before-any       244 docs  22639   mark 22595  (+44)

The mark was recorded 04 Dec 14:47 (`d32e63ef`) and may only fall, so `--mark` refuses too
(`REFUSED - the mark may only fall, and this would raise it`). The population is unchanged (244 = 244),
so the re-base path does not open either.

### What the +51 is, measured exactly

Rebuilt the engine at the mark's commit (`d32e63ef`) into a separate tree and converted the corpus with
`ConvertAll` - the same converter the corpus uses, so `sidecarHook(in)` and `ReadingOrder.apply` are
identical on both sides - then scanned both sets. The old side reproduces the mark **to the digit**
(13983 drawings, 13983 anchors, 397 letter-spacing instances in 26 documents, 357 page-top gaps), which is
what makes the comparison trustworthy:

    construct            d32e63ef -> HEAD (244 docs)
    w:drawing             13983 -> 14034   (+51, carriers 228 -> 228)
    wp:anchor             13983 -> 14034   (+51)
    w:spacing-letter        397 ->   406   (+9,  carriers  26 ->  27)
    w:before-any          23964 -> 22639   (-1325, a large improvement, not a regression)
    w:before-after-pagebreak 357 ->  357   (0)

**Every instance of the spread is in six documents, and five of them are equations:**

    w:drawing   checkbox-acroform-08   18 -> 44  (+26)   a ticked widget's appearance state
                eq-matrix-05            1 -> 36  (+35)
                eq-inline-01            5 -> 15  (+10)
    w:spacing-letter  eq-display-02     3 -> 11   (+8)
                      eq-integral-04    1 -> 4    (+3)
                      eq-inline-01      0 -> 2    (+2)
                      eq-mixed-06       1 -> 2    (+1)

Mechanism: `w:drawing` is how DocxWriter writes **any glyph it cannot put in the line flow** - one anchored
text box per glyph. The glyph-truth work of 04-05 Dec (`5f025c38` widget appearance states, `f4fc9555`
ZapfDingbats) reads characters the engine previously dropped - a tick, a mathematical symbol - and every
one of them arrives in the .docx as a floating drawing that **Google drops on import**. So the .txt gains
characters and the .docx gains constructs that the user's renderer throws away.

That is the whole of non-negotiable 4's refusal: six documents, +51 drawings and +9 letter-spacings, all of
them the price of a .txt-side glyph-truth gain.

## 4. The one real .txt regression, measured on the document

    python3 -c "... v.compare('price-list-2col-dense-right-aligned.pdf', '<out>.txt')"
    t13_amount_columns   src 4   txt 1   ok False   applicable True

Four source amount columns, one preserved. `t13` asks that the rows of one column end at one character
column in the .txt; the row-per-line writer (`b8447c4a`, 04 Dec 18:04) puts a whole table row on one line
and pads cells with a single space, so a column's amounts end wherever the preceding text happened to end.
The baseline row (`5af1da34`, 03 Dec 11:23) passes it. This is the cost of the row format, on the one
document where the columns are the whole content.

## What the next run should do, in this order

1. **Unblock the hook first, or nothing else can land.** Either (a) make the widget/glyph-truth glyphs
   reach the .docx as inline runs rather than anchored boxes - Google keeps an inline image or run and
   drops a floating drawing, so this is the direction the charter points, and it lowers the construct
   count instead of raising it - or (b) make `_measured_on_this_tree()` available to `check()`, so a
   measured tree can commit and stamp itself. (a) is the goal; (b) is the plumbing that lets any of it land.
2. Fix `t13` for the row format by padding cells to the column, not with one space. The .txt leg is cheap
   to measure (35 s for the corpus) - this is the cheapest real document win available.
3. Fix the slice converter so a document that produced no file is counted as failed, and so
   `google_safe --check` cannot be silenced by a corpus that is one file short. A gate that skips itself
   when the population is off by one is a gate that reports PASS on the leg nobody is watching.
